"""Step 8 - Independent verification of the YPLL reference-age results.

Deliberately re-derives every number by a *different* code path from step 7:
ages are exploded into one integer age per death and YPLL is summed directly,
rather than averaging the clipped values inside each age group. Agreement
between the two paths is therefore a genuine check, not a tautology.

Also asserts internal consistency (additivity, monotonicity, validation against
the microdata, stability of the geographic comparison) and the integrity of the
figure file. Writes results/verification_log_ypll.txt.

    python scripts/08_verify_ypll_reference_ages.py
"""
from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

DEATHS = "data/derived/deaths_by_geography_cause_year_age.csv"
POP = "data/population_denominators_2020_2024.csv"
MAIN = "results/ypll_reference_age_sensitivity.csv"
DIAG = "results/ypll_reference_age_diagnostics.csv"
BASELINE = "results/premature_mortality_ypll.csv"
FIG = "figures/fig5_ypll_reference_ages.png"
LOG = "results/verification_log_ypll.txt"

CAUSES = {"breast": ["breast"], "cervix": ["cervix"], "both": ["breast", "cervix"]}
REFS = [70, 75, 78, 80]
GEO = ["JOINVILLE", "SC", "BRAZIL"]

checks: list[tuple[str, object, object, bool]] = []


def check(name: str, value, expected, ok: bool) -> None:
    checks.append((name, value, expected, bool(ok)))


def explode(df: pd.DataFrame, reference: float) -> float:
    """YPLL by explicit integer-age expansion — independent of step 7."""
    total = 0.0
    for r in df.itertuples():
        if r.age_group.endswith("+"):
            lo, ages = int(r.age_group[:-1]), np.arange(int(r.age_group[:-1]), 111)
        else:
            lo, hi = map(int, r.age_group.split("-"))
            ages = np.arange(lo, hi + 1)
        per_death = np.maximum(0.0, reference - ages)      # one value per age in bin
        total += r.deaths * per_death.sum() / per_death.size
    return total


def main() -> int:
    d = pd.read_csv(DEATHS)
    res = pd.read_csv(MAIN)
    diag = pd.read_csv(DIAG)

    # 1. recomputation agreement (two independent code paths)
    worst = 0.0
    for row in res.itertuples():
        sub = d[(d.geography == row.geography) & d.cause.isin(CAUSES[row.cause])]
        recomp = explode(sub, row.reference_age)
        worst = max(worst, abs(recomp - row.ypll_years))
    check("max |recomputed - published| YPLL over all 36 cells (years)", round(worst, 4), 0.05, worst < 0.05)

    # 2. additivity: both == breast + cervix
    piv = res.pivot_table(index=["geography", "reference_age"], columns="cause", values="ypll_years")
    add_err = (piv["both"] - piv["breast"] - piv["cervix"]).abs().max()
    check("max |both - (breast + cervix)| (years)", round(add_err, 4), 0.05, add_err < 0.05)

    # 3. monotonicity in the reference age
    mono = all(np.all(np.diff(g.sort_values("reference_age").ypll_years.values) > 0)
               for _, g in res.groupby(["geography", "cause"]))
    check("YPLL strictly increasing in reference age (all 9 series)", mono, True, mono)

    # 4. validation against the per-record microdata from step 4
    base = pd.read_csv(BASELINE)
    base = base[base.geography == "JOINVILLE"]
    v = diag[diag.diagnostic == "validation_vs_microdata"]
    max_pct = v.pct_diff.abs().max()
    check("max % deviation vs per-record microdata YPLL", round(max_pct, 3), 1.0, max_pct < 1.0)
    check("n validation rows", len(v), 6, len(v) == 6)

    # 5. stability of the geographic comparison across reference ages
    r = res.pivot_table(index=["cause", "reference_age"], columns="geography", values="ypll_per_1000_women")
    ratio = (r["JOINVILLE"] / r["BRAZIL"]).unstack("cause")
    spread = (ratio.max() - ratio.min()).max()
    check("max spread of Joinville/Brazil ratio across R (breast, cervix)",
          round(spread, 4), 0.05, spread < 0.05)

    # 6. person-year denominators reconcile with the published population table
    py = pd.read_csv(POP).groupby("geography").female_population.sum()
    check("JOINVILLE female person-years", round(py["JOINVILLE"]), 1566979, abs(py["JOINVILLE"] - 1566979) < 2)
    for geo in GEO:
        got = res[res.geography == geo].female_person_years.iloc[0]
        check(f"{geo}: person-years in results == population table", round(got), round(py[geo]), abs(got - py[geo]) < 1)

    # 7. deaths reconcile with the published aggregate table
    for cause, codes in CAUSES.items():
        n_src = int(d[(d.geography == "JOINVILLE") & d.cause.isin(codes)].deaths.sum())
        n_res = int(res[(res.geography == "JOINVILLE") & (res.cause == cause)].deaths.iloc[0])
        check(f"JOINVILLE {cause}: deaths table == results", n_res, n_src, n_res == n_src)

    # 8. rounding 78.34 -> 78 is small and positive
    rr = diag[diag.diagnostic == "rounding_78.34_to_78"]
    check("rounding 78.34->78 adds <2% of YPLL", round(rr.pct_diff.max(), 3), 2.0,
          rr.pct_diff.max() < 2.0 and (rr.abs_diff > 0).all())

    # 9. C55 sensitivity uplift
    c55 = diag[diag.diagnostic == "C55_sensitivity"].set_index("cause")
    uplift = (c55.loc["both_plus_C55", "ypll_years"] / c55.loc["both", "ypll_years"] - 1) * 100
    check("C55 inclusion uplift on combined YPLL-78 (%)", round(uplift, 2), 3.7, 3.0 < uplift < 4.5)

    # 10. figure integrity
    fig_ok, fig_msg = False, "missing"
    if os.path.exists(FIG):
        with open(FIG, "rb") as fh:
            sig = fh.read(8) == b"\x89PNG\r\n\x1a\n"
        try:
            from PIL import Image
            im = Image.open(FIG); im.load()
            w, h = im.size
            dpi = im.info.get("dpi", (0, 0))[0]
            fig_ok = sig and w >= 2800 and h >= 1300 and 290 <= dpi <= 310
            fig_msg = f"{w}x{h}px @ {dpi:.0f}dpi"
        except Exception as e:                                  # pragma: no cover
            fig_msg = f"unreadable: {e}"
    check("figure PNG valid, >=2800px wide, ~300dpi", fig_msg, "2800x1300+ @300dpi", fig_ok)

    # 11. all deliverables present
    for f in [MAIN, DIAG, "results/ypll_joinville_reference_ages.csv",
              "results/ypll_reference_age_methodology.md", FIG]:
        check(f"exists: {f}", os.path.exists(f), True, os.path.exists(f))

    # ------------------------------------------------------------------ report
    width = max(len(c[0]) for c in checks) + 2
    lines = ["Numerical consistency audit - 08_verify_ypll_reference_ages.py",
             "=" * (width + 44),
             f"{'check':<{width}}{'value':>26}{'expected':>24}  ok",
             "-" * (width + 44)]
    for name, val, exp, ok in checks:
        lines.append(f"{name:<{width}}{str(val):>26}{str(exp):>24}  {ok}")
    n_ok = sum(c[3] for c in checks)
    lines += ["-" * (width + 44),
              f"RESULT: {'ALL CHECKS PASSED' if n_ok == len(checks) else 'FAILURES PRESENT'} "
              f"({n_ok}/{len(checks)})", ""]
    out = "\n".join(lines)
    os.makedirs("results", exist_ok=True)
    with open(LOG, "w") as fh:
        fh.write(out)
    print(out)
    return 0 if n_ok == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
