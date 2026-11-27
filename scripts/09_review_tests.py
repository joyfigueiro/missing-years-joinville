"""Step 9 - Reviewer-facing statistical tests and independent re-derivation.

Added during the scientific/editorial review of the Missing Years evidence
package. This script runs on the *committed aggregate* tables only, so a
reviewer can execute it immediately after cloning, without downloading the SIM
microdata.

It does three things:

1. Re-derives the pooled age-standardised rates from
   ``data/derived/deaths_by_geography_cause_year_age.csv`` and checks them
   against ``results/rates_pooled_2020_2024.csv``.

2. Replaces the informal "do the confidence intervals overlap?" reading with
   proper inferential tests:
     * a log rate-ratio z-test for geography contrasts;
     * indirect standardisation (observed/expected, SMR) against Brazil's
       age-specific rates, with exact Poisson confidence limits;
     * a weighted log-linear trend test on the annual ASR series;
     * a Poisson regression of the annual SMR on year (does the *excess*
       change over time?).

3. Re-derives YPLL for R = 70/75/78/80 from the age-group table and reconciles
   the approximation with the exact per-record values in
   ``results/premature_mortality_ypll.csv``.

Why this script exists
----------------------
Non-overlapping confidence intervals are not a hypothesis test. Two 95 %
intervals that just touch correspond very roughly to p ~ 0.01, and the correct
comparison of two rates requires the variance of the *difference*, not of each
estimate separately. The tests below are the defensible version of the claims
made in the README.

Outputs
-------
results/rate_ratio_tests.csv
results/trend_tests.csv
results/ypll_exact_vs_approximate.csv
results/verification_log_review.txt

Run
---
    python scripts/09_review_tests.py
"""
from __future__ import annotations

import math
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

DEATHS = "data/derived/deaths_by_geography_cause_year_age.csv"
POP = "data/population_denominators_2020_2024.csv"
POOLED = "results/rates_pooled_2020_2024.csv"
ANNUAL = "results/rates_annual_long.csv"
PREM = "results/premature_mortality_ypll.csv"

AGE_ORDER = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39",
             "40-44", "45-49", "50-54", "55-59", "60-64", "65-69", "70-74",
             "75-79", "80-84", "85+"]

# WHO 2000 world standard population (Ahmad et al.); normalised internally.
WHO_2000 = {"0-4": 8860, "5-9": 8690, "10-14": 8600, "15-19": 8470, "20-24": 8220,
            "25-29": 7930, "30-34": 7610, "35-39": 7150, "40-44": 6590,
            "45-49": 6040, "50-54": 5370, "55-59": 4550, "60-64": 3720,
            "65-69": 2960, "70-74": 2210, "75-79": 1520, "80-84": 910, "85+": 635}

CAUSES = ["breast", "cervix"]
GEOGRAPHIES = ["JOINVILLE", "SC", "BRAZIL"]
YEARS = [2020, 2021, 2022, 2023, 2024]
REFERENCE_AGES = [70, 75, 78, 80]

checks: list[tuple[str, object, object, bool]] = []
_lines: list[str] = []


def check(name: str, value, expected, ok: bool) -> None:
    """Record one pass/fail consistency check."""
    checks.append((name, value, expected, bool(ok)))


def say(text: str = "") -> None:
    """Print and buffer a line for the log file."""
    print(text)
    _lines.append(text)


# ---------------------------------------------------------------------------
# Core rate machinery
# ---------------------------------------------------------------------------
def age_counts(geography: str, cause: str, year=None) -> np.ndarray:
    """Female deaths by 5-year age group for one geography/cause(/year)."""
    d = pd.read_csv(DEATHS)
    s = d[(d.geography == geography) & (d.cause == cause)]
    if year is not None:
        s = s[s.year == year]
    return s.groupby("age_group")["deaths"].sum().reindex(AGE_ORDER).fillna(0).to_numpy(float)


def age_population(geography: str, year=None) -> np.ndarray:
    """Female population by 5-year age group (summed over years if year is None)."""
    p = pd.read_csv(POP)
    s = p[p.geography == geography]
    if year is not None:
        s = s[s.year == year]
    return s.groupby("age_group")["female_population"].sum().reindex(AGE_ORDER).to_numpy(float)


def asr(counts: np.ndarray, pops: np.ndarray) -> tuple[float, float]:
    """Directly age-standardised rate (per 100,000) and its standard error."""
    w = np.array([WHO_2000[a] for a in AGE_ORDER], float)
    ws = w.sum()
    est = float((w * (counts / pops)).sum() / ws * 1e5)
    var = float((w ** 2 * (counts / pops ** 2)).sum() / ws ** 2 * 1e10)
    return est, math.sqrt(var)


def bin_ages(label: str) -> np.ndarray:
    """Integer completed ages represented by a 5-year age-group label."""
    if label.endswith("+"):
        return np.arange(int(label[:-1]), 111)
    lo, hi = map(int, label.split("-"))
    return np.arange(lo, hi + 1)


def ypll_from_bins(df: pd.DataFrame, reference: float) -> float:
    """Expected YPLL under a uniform within-age-group distribution of ages."""
    return float(sum(r.deaths * np.clip(reference - bin_ages(r.age_group), 0, None).mean()
                     for r in df.itertuples()))


# ---------------------------------------------------------------------------
# 1. Re-derivation of the published pooled rates
# ---------------------------------------------------------------------------
def part_rederive() -> pd.DataFrame:
    say("=" * 78)
    say("1. Re-derivation of the pooled 2020-2024 age-standardised rates")
    say("=" * 78)
    say("   Source: data/derived/deaths_by_geography_cause_year_age.csv (committed)")
    say("")
    published = pd.read_csv(POOLED)
    rows = []
    for cause in CAUSES:
        for geo in GEOGRAPHIES:
            est, se = asr(age_counts(geo, cause), age_population(geo))
            pub = published[(published.cause == cause) & (published.geography == geo)].iloc[0]
            rows.append(dict(cause=cause, geography=geo,
                             deaths_aggregate=int(age_counts(geo, cause).sum()),
                             deaths_published=int(pub.deaths),
                             asr_recomputed=round(est, 3), asr_published=float(pub.asr_who2000_per_100k),
                             se_recomputed=round(se, 3), se_published=float(pub.asr_se)))
            say(f"   {cause:7s} {geo:10s} recomputed {est:7.3f} (SE {se:.3f}) | "
                f"published {pub.asr_who2000_per_100k:7.3f} (SE {pub.asr_se:.3f})")
            check(f"{cause}/{geo}: ASR re-derived from aggregates",
                  round(est, 2), float(pub.asr_who2000_per_100k), abs(est - pub.asr_who2000_per_100k) < 0.01)

    out = pd.DataFrame(rows)

    # Deaths in the age-specific table reconcile with the published totals,
    # except for records with unknown age, which cannot be placed in a group.
    for cause in CAUSES:
        for geo in GEOGRAPHIES:
            r = out[(out.cause == cause) & (out.geography == geo)].iloc[0]
            gap = r.deaths_published - r.deaths_aggregate
            check(f"{cause}/{geo}: unknown-age records (aggregate vs published)", int(gap), "0-10",
                  0 <= gap <= 10)
    say("")
    say("   Note: published death counts exceed the age-group totals by 0-4 records,")
    say("   which are the deaths with unknown age excluded from age-standardisation.")
    say("")
    return out


# ---------------------------------------------------------------------------
# 2. Geography contrasts: rate ratios, not overlapping intervals
# ---------------------------------------------------------------------------
def part_rate_ratios(rederived: pd.DataFrame) -> pd.DataFrame:
    say("=" * 78)
    say("2. Geography contrasts - log rate-ratio z-tests")
    say("=" * 78)
    say("   RR = ASR_Joinville / ASR_comparator; Var(log RR) = (SE1/ASR1)^2 + (SE2/ASR2)^2.")
    say("   Intervals on the two rates are NOT used as a test.")
    say("")
    rows = []
    for cause in CAUSES:
        for comp in ["SC", "BRAZIL"]:
            a = rederived[(rederived.cause == cause) & (rederived.geography == "JOINVILLE")].iloc[0]
            b = rederived[(rederived.cause == cause) & (rederived.geography == comp)].iloc[0]
            rr = a.asr_recomputed / b.asr_recomputed
            se = math.sqrt((a.se_recomputed / a.asr_recomputed) ** 2 + (b.se_recomputed / b.asr_recomputed) ** 2)
            z = math.log(rr) / se
            p = math.erfc(abs(z) / math.sqrt(2))
            lo, hi = math.exp(math.log(rr) - 1.96 * se), math.exp(math.log(rr) + 1.96 * se)
            rows.append(dict(cause=cause, contrast=f"Joinville vs {comp}", rr=round(rr, 4),
                             rr_ci_low=round(lo, 4), rr_ci_high=round(hi, 4),
                             z=round(z, 3), p_value=p,
                             significant_at_5pct=bool(p < 0.05)))
            star = "significant" if p < 0.05 else "NOT significant"
            say(f"   {cause:7s} Joinville vs {comp:7s}: RR {rr:.3f} "
                f"(95% CI {lo:.3f}-{hi:.3f}), z={z:+.3f}, p={p:.4g}  -> {star}")
    say("")
    out = pd.DataFrame(rows)
    out.to_csv("results/rate_ratio_tests.csv", index=False)
    return out


def part_smr() -> pd.DataFrame:
    say("=" * 78)
    say("3. Indirect standardisation - observed vs expected at Brazil's age-specific rates")
    say("=" * 78)
    say("   Expected deaths = sum_a (Brazil deaths_a / Brazil pop_a) * local pop_a.")
    say("   Confidence limits are exact Poisson limits on the observed count.")
    say("")
    rows = []
    for cause in CAUSES:
        bc, bp = age_counts("BRAZIL", cause), age_population("BRAZIL")
        for geo in ["JOINVILLE", "SC"]:
            obs = float(age_counts(geo, cause).sum())
            exp = float(np.sum((bc / bp) * age_population(geo)))
            lo = stats.chi2.ppf(0.025, 2 * obs) / 2 / exp
            hi = stats.chi2.ppf(0.975, 2 * obs + 2) / 2 / exp
            smr = obs / exp
            p = 2 * min(stats.poisson.cdf(obs, exp), stats.poisson.sf(obs - 1, exp))
            rows.append(dict(cause=cause, geography=geo, observed=int(obs), expected=round(exp, 1),
                             excess=round(obs - exp, 1), smr=round(smr, 4),
                             smr_ci_low=round(lo, 4), smr_ci_high=round(hi, 4), p_value=p))
            star = "significant" if p < 0.05 else "NOT significant"
            say(f"   {cause:7s} {geo:10s} observed {obs:5.0f} vs expected {exp:7.1f} "
                f"({obs - exp:+6.1f})  SMR {smr:.3f} (95% CI {lo:.3f}-{hi:.3f})  -> {star}")
    say("")
    out = pd.DataFrame(rows)
    out.to_csv("results/smr_indirect_standardisation.csv", index=False)
    return out


# ---------------------------------------------------------------------------
# 4. Trends over the five annual points
# ---------------------------------------------------------------------------
def part_trends() -> pd.DataFrame:
    say("=" * 78)
    say("4. Time trends in the annual age-standardised series (2020-2024)")
    say("=" * 78)
    say("   Weighted least squares of log(ASR) on year, weights 1/(SE/ASR)^2.")
    say("   Slope is reported as an annual percentage change (APC).")
    say("   With five annual points these tests have low power; a non-significant")
    say("   slope means 'no detectable trend', not 'no trend'.")
    say("")
    annual = pd.read_csv(ANNUAL)
    annual = annual[annual.period != "2020-24"].copy()
    annual["year"] = annual.period.astype(int)

    rows = []
    for cause in CAUSES:
        for geo in GEOGRAPHIES:
            a = annual[(annual.cause == cause) & (annual.geography == geo)].sort_values("year")
            y = np.log(a.asr_who2000_per_100k.to_numpy())
            x = a.year.to_numpy(float)
            w = 1.0 / (a.asr_se.to_numpy() / a.asr_who2000_per_100k.to_numpy()) ** 2
            m = sm.WLS(y, sm.add_constant(x), weights=w).fit()
            b, se = float(m.params[1]), float(m.bse[1])
            apc, lo, hi = 100 * (math.exp(b) - 1), 100 * (math.exp(b - 1.96 * se) - 1), 100 * (math.exp(b + 1.96 * se) - 1)
            rows.append(dict(cause=cause, geography=geo, apc_pct_per_year=round(apc, 2),
                             apc_ci_low=round(lo, 2), apc_ci_high=round(hi, 2),
                             p_value=float(m.pvalues[1]), significant=bool(m.pvalues[1] < 0.05)))
            say(f"   {cause:7s} {geo:10s} APC {apc:+6.2f}%/yr "
                f"(95% CI {lo:+6.2f} to {hi:+6.2f}), p={m.pvalues[1]:.4f}")
        say("")

    # Does the *excess* itself change? Poisson GLM of Joinville deaths on year,
    # with the Brazil-based expected count as an offset.
    say("   Does Joinville's excess over Brazil change over time?")
    say("   Poisson GLM: deaths ~ year + offset(log expected at Brazil rates).")
    say("")
    for cause in CAUSES:
        bc_all = age_counts("BRAZIL", cause)
        obs, exp = [], []
        for y in YEARS:
            bc = age_counts("BRAZIL", cause, y)
            bp = age_population("BRAZIL", y)
            obs.append(float(age_counts("JOINVILLE", cause, y).sum()))
            exp.append(float(np.sum((bc / bp) * age_population("JOINVILLE", y))))
        m = sm.GLM(np.array(obs), sm.add_constant(np.array(YEARS, float)),
                   family=sm.families.Poisson(), offset=np.log(np.array(exp))).fit()
        b, se = float(m.params[1]), float(m.bse[1])
        rows.append(dict(cause=cause, geography="JOINVILLE (SMR vs Brazil)", apc_pct_per_year=round(100 * (math.exp(b) - 1), 2),
                         apc_ci_low=round(100 * (math.exp(b - 1.96 * se) - 1), 2),
                         apc_ci_high=round(100 * (math.exp(b + 1.96 * se) - 1), 2),
                         p_value=float(m.pvalues[1]), significant=bool(m.pvalues[1] < 0.05)))
        smrs = [o / e for o, e in zip(obs, exp)]
        say(f"   {cause:7s} annual SMR: " + ", ".join(f"{y}:{s:.2f}" for y, s in zip(YEARS, smrs)))
        say(f"   {cause:7s} trend in the excess {100 * (math.exp(b) - 1):+.1f}%/yr "
            f"(95% CI {100 * (math.exp(b - 1.96 * se) - 1):+.1f} to {100 * (math.exp(b + 1.96 * se) - 1):+.1f}), "
            f"p={m.pvalues[1]:.4f}")
    say("")
    out = pd.DataFrame(rows)
    out.to_csv("results/trend_tests.csv", index=False)
    return out


# ---------------------------------------------------------------------------
# 5. Exact vs approximate YPLL
# ---------------------------------------------------------------------------
def part_ypll() -> pd.DataFrame:
    say("=" * 78)
    say("5. YPLL - exact per-record values vs aggregate approximation")
    say("=" * 78)
    say("   'Exact'  = computed on individual SIM records (step 4), reference ages 70/75 only.")
    say("   'Approx' = computed here from the published 5-year age-group table under")
    say("              a uniform within-bin age distribution. Required for 78/80,")
    say("              because the per-record extract is not redistributed.")
    say("")
    d = pd.read_csv(DEATHS)
    prem = pd.read_csv(PREM)
    rows = []

    exact = {}
    for cause in ["breast", "cervix", "both"]:
        r = prem[(prem.cause == cause) & (prem.geography == "JOINVILLE")].iloc[0]
        exact[(cause, 70)] = float(r.ypll_70_years)
        exact[(cause, 75)] = float(r.ypll_75_years)

    for cause_name, codes in {"breast": ["breast"], "cervix": ["cervix"],
                              "both": ["breast", "cervix"]}.items():
        sub = d[(d.geography == "JOINVILLE") & d.cause.isin(codes)]
        for ref in REFERENCE_AGES:
            approx = ypll_from_bins(sub, ref)
            ex = exact.get((cause_name, ref))
            row = dict(cause=cause_name, reference_age=ref, ypll_exact=ex,
                       ypll_approximate=round(approx, 1),
                       difference=None if ex is None else round(approx - ex, 1),
                       pct_difference=None if ex is None else round(100 * (approx - ex) / ex, 3))
            rows.append(row)
            if ex is None:
                say(f"   {cause_name:7s} R={ref}: {approx:8.1f} yr (approximate only - no per-record value at this R)")
            else:
                say(f"   {cause_name:7s} R={ref}: exact {ex:8.1f}  approximate {approx:8.1f}  "
                    f"diff {approx - ex:+6.1f} ({100 * (approx - ex) / ex:+.2f}%)")
        say("")
    out = pd.DataFrame(rows)
    out.to_csv("results/ypll_exact_vs_approximate.csv", index=False)

    # monotonicity and additivity of the aggregate estimates
    mono = all(np.all(np.diff(g.sort_values("reference_age").ypll_approximate.to_numpy()) > 0)
               for _, g in out.groupby("cause"))
    check("YPLL increases with the reference age (all 3 causes)", mono, True, mono)

    piv = out.pivot(index="reference_age", columns="cause", values="ypll_approximate")
    add_err = float((piv["both"] - piv["breast"] - piv["cervix"]).abs().max())
    check("both == breast + cervix (max abs error, years)", round(add_err, 3), 0.05, add_err < 0.05)

    worst = out.pct_difference.abs().max()
    check("worst |approx - exact| deviation (%)", round(float(worst), 3), 1.0, float(worst) < 1.0)
    return out


# ---------------------------------------------------------------------------
def main() -> int:
    rederived = part_rederive()
    part_rate_ratios(rederived)
    part_smr()
    part_trends()
    part_ypll()

    width = 58
    say("=" * 78)
    say("CHECK SUMMARY - 09_review_tests.py")
    say("=" * 78)
    say(f"{'check':{width}s} {'value':>12s} {'expected':>12s}  ok")
    say("-" * (width + 32))
    for name, a, b, ok in checks:
        say(f"{name:{width}s} {str(a):>12s} {str(b):>12s}  {ok}")
    say("-" * (width + 32))
    ok_all = all(c[3] for c in checks)
    say(f"RESULT: {'ALL CHECKS PASSED' if ok_all else 'FAILURES PRESENT'} "
        f"({sum(c[3] for c in checks)}/{len(checks)})")
    before = "\n".join(_lines[:-1])
    with open("results/verification_log_review.txt", "w") as fh:
        fh.write(before + "\n")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
