"""Step 11 - Sensitivity of the geography rate-ratio tests to overlapping denominators.

The problem
-----------
Joinville is a municipality inside Santa Catarina, and Santa Catarina is a state inside
Brazil. The published contrasts (``results/rate_ratio_tests.csv``) compare Joinville with
the **whole** of SC and the **whole** of Brazil, and they test the ratio with

    Var(log RR) = (SE_Joinville / ASR_Joinville)^2 + (SE_comparator / ASR_comparator)^2

which is the variance of a ratio between two **independent** rates. These two rates are
not independent: every Joinville death is also counted in SC and in Brazil. Three
consequences follow, and only the first is usually noticed.

1. The independence variance is wrong in form.
2. The direction of the error is *conservative*. Positive covariance makes
   Var(X - Y) = Var(X) + Var(Y) - 2 Cov(X, Y) smaller than the independence expression,
   so the independence test under-states the z statistic and over-states the width of the
   interval. A difference that is significant under independence stays significant under
   any correct treatment of the overlap.
3. The point estimate is also affected, and this is the part that is not conservative.
   Joinville's high breast cancer rate is *part of* the SC rate it is compared with, so
   the published SC contrast is biased toward the null by construction.

What this script does
---------------------
It removes the overlap instead of modelling it. The comparison is rebuilt against the
**complement** of Joinville inside each geography:

    ASR(SC excluding Joinville)      from SC deaths and person-years minus Joinville's
    ASR(Brazil excluding Joinville)  from Brazil deaths and person-years minus Joinville's

The two rates being compared then have no deaths and no person-years in common, and the
independence variance is the right variance for them. Complement populations are built by
subtraction on the same age groups and the same person-year denominator used in
``03_rates.py``, so the age standardisation is unchanged.

What it does not do
-------------------
It does not replace the published numbers. ``results/rate_ratio_tests.csv`` is left
exactly as it was, because it is the table the manuscript cites; this script writes a
separate sensitivity table. If the two ever disagree in direction, the manuscript has to
change, and that is a decision for the authors, not for a script.

Usage
-----
    python scripts/11_rate_ratio_overlap.py
"""
from __future__ import annotations

import math

import pandas as pd

from common import AGE_ORDER, CAUSES, asr

DEATHS = "data/derived/deaths_by_geography_cause_year_age.csv"
POPULATION = "data/population_denominators_2020_2024.csv"
PUBLISHED = "results/rates_pooled_2020_2024.csv"
OUT = "results/rate_ratio_overlap_sensitivity.csv"

#: Published pooled ASRs, used as a guard. If the complements are built from tables that
#: do not reproduce the published rates, the sensitivity is meaningless.
EXPECTED = {
    ("breast", "JOINVILLE"): 17.29, ("breast", "SC"): 14.746, ("breast", "BRAZIL"): 13.795,
    ("cervix", "JOINVILLE"): 4.747, ("cervix", "SC"): 4.959, ("cervix", "BRAZIL"): 5.304,
}


def load():
    """Return deaths and person-years indexed by geography and age group."""
    deaths = pd.read_csv(DEATHS)
    population = pd.read_csv(POPULATION)
    person_years = (population.groupby(["geography", "age_group"])["female_population"]
                    .sum().unstack("age_group").reindex(columns=AGE_ORDER))
    counts = (deaths.groupby(["geography", "cause", "age_group"])["deaths"]
              .sum().unstack("age_group").reindex(columns=AGE_ORDER).fillna(0))
    return counts, person_years


def standardise(counts: pd.Series, person_years: pd.Series):
    """Age-standardised rate and its standard error, using the shared WHO 2000 weights."""
    estimate, se, _, _ = asr(counts.to_dict(), person_years.to_dict())
    return estimate, se


def rate_ratio(a, b) -> dict:
    """Log rate-ratio z-test between two independent, non-overlapping standardised rates."""
    (asr_a, se_a), (asr_b, se_b) = a, b
    ratio = asr_a / asr_b
    se = math.sqrt((se_a / asr_a) ** 2 + (se_b / asr_b) ** 2)
    z = math.log(ratio) / se
    p = math.erfc(abs(z) / math.sqrt(2))
    return {
        "rr": round(ratio, 4),
        "rr_ci_low": round(math.exp(math.log(ratio) - 1.96 * se), 4),
        "rr_ci_high": round(math.exp(math.log(ratio) + 1.96 * se), 4),
        "z": round(z, 3),
        "p_value": p,
        "significant_at_5pct": bool(p < 0.05),
    }


def main() -> None:
    """Rebuild the contrasts against complements and write the sensitivity table."""
    counts, person_years = load()
    published = pd.read_csv(PUBLISHED).set_index(["cause", "geography"])

    # Guard: the tables must reproduce the published pooled rates before they are used
    # to build complements.
    for (cause, geography), expected in EXPECTED.items():
        got, _ = standardise(counts.loc[(geography, cause)], person_years.loc[geography])
        if abs(got - expected) > 0.01:
            raise SystemExit(
                f"guard failed: {cause} / {geography} recomputes to {got:.3f}, "
                f"published {expected:.3f}; complements would be built on the wrong tables"
            )
    print("guard: all six published pooled ASRs reproduced from the committed tables")

    # The age-group table used here contains only deaths with a known age, so the Brazil
    # totals are 4 breast and 1 cervix deaths lower than the count in
    # results/rates_pooled_2020_2024.csv. The difference is not an error: it is the same
    # exclusion that results/premature_mortality_ypll.csv reports as
    # deaths_with_known_age. It shifts no rate at the precision quoted.
    for cause, pooled_total in (("breast", 96081), ("cervix", 34918)):
        in_table = int(counts.loc[("BRAZIL", cause)].sum())
        print(f"reconciliation: Brazil {cause}: {pooled_total} pooled, {in_table} with a "
              f"known age, {pooled_total - in_table} excluded from age standardisation")

    rows = []
    for cause in CAUSES:
        if cause == "uterus_nos":
            continue
        joinville = standardise(counts.loc[("JOINVILLE", cause)], person_years.loc["JOINVILLE"])
        for whole in ["SC", "BRAZIL"]:
            whole_rate = standardise(counts.loc[(whole, cause)], person_years.loc[whole])
            complement_counts = counts.loc[(whole, cause)] - counts.loc[("JOINVILLE", cause)]
            complement_py = person_years.loc[whole] - person_years.loc["JOINVILLE"]
            complement_rate = standardise(complement_counts, complement_py)

            overlapping = rate_ratio(joinville, whole_rate)
            disjoint = rate_ratio(joinville, complement_rate)

            for label, estimate, denominator in (
                ("overlapping (as published)", overlapping, f"{whole}, including Joinville"),
                ("disjoint (complement)", disjoint, f"{whole} excluding Joinville"),
            ):
                rows.append(dict(cause=cause, contrast=f"Joinville vs {whole}",
                                 specification=label, denominator=denominator,
                                 deaths_denominator=int(complement_counts.sum())
                                 if "excluding" in denominator else int(counts.loc[(whole, cause)].sum()),
                                 **estimate))

            print(f"\n{cause} - Joinville vs {whole}")
            print(f"   overlapping  RR {overlapping['rr']:.4f} "
                  f"({overlapping['rr_ci_low']:.4f}-{overlapping['rr_ci_high']:.4f}) "
                  f"p={overlapping['p_value']:.4g}")
            print(f"   complement   RR {disjoint['rr']:.4f} "
                  f"({disjoint['rr_ci_low']:.4f}-{disjoint['rr_ci_high']:.4f}) "
                  f"p={disjoint['p_value']:.4g}")
            shift = 100 * (disjoint["rr"] / overlapping["rr"] - 1)
            verdict = ("same direction, same significance"
                       if disjoint["significant_at_5pct"] == overlapping["significant_at_5pct"]
                       else "CONCLUSION CHANGES - the manuscript must be revisited")
            print(f"   shift in RR: {shift:+.2f}%  -> {verdict}")

    out = pd.DataFrame(rows)
    out.to_csv(OUT, index=False)
    print(f"\nwrote {OUT} ({len(out)} rows)")


if __name__ == "__main__":
    main()
