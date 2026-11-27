"""Step 7 - YPLL sensitivity to the choice of reference age (70 / 75 / 78 / 80).

Background
----------
Steps 3-5 used a fixed reference age of 70. This step recomputes years of
potential life lost (YPLL) for four reference ages, adding 78 years as a
*locally contextualised* reference derived from the Atlas of Human Development
in Brazil estimate of life expectancy at birth for Joinville in 2010
(78.34 years).

Method
------
YPLL is a linear functional of age at death below the reference age:

    YPLL_R = sum_i max(0, R - a_i)

Because this repository only publishes *aggregated* deaths (age group x year x
cause) and never the SIM microdata, YPLL here is estimated from the age-group
table by assuming a **uniform distribution of ages within each 5-year age
group**:

    E[YPLL_R | bin b] = n_b * mean_{a in b}[ max(0, R - a) ]

which is exact for any bin lying entirely below R and gives the correct
expectation under the uniform-within-bin assumption for bins that straddle R
(only the 75-79 bin straddles R = 78). When a bin lies entirely above R its
contribution is zero, so the open-ended 85+ bin never contributes for R <= 80.

Validation
----------
The approximation is validated against the exact per-record YPLL computed on
the SIM microdata in step 4 (results/premature_mortality_ypll.csv). At R = 70
and R = 75 the two agree to within 0.2-0.7%, with a small positive bias
(the uniform assumption places deaths at the bin midpoint, whereas observed
within-bin ages are concentrated slightly older).

Outputs
-------
results/ypll_reference_age_sensitivity.csv   long: all geographies x causes x ages
results/ypll_joinville_reference_ages.csv    Joinville focus, wide format
results/ypll_reference_age_diagnostics.csv   share below R, truncation, C55 sensitivity
figures/fig5_ypll_reference_ages.png

Run
---
    python scripts/07_ypll_reference_ages.py
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DEATHS = "data/derived/deaths_by_geography_cause_year_age.csv"
POP = "data/population_denominators_2020_2024.csv"
BASELINE_YPLL = "results/premature_mortality_ypll.csv"

REFERENCE_AGES = [70, 75, 78, 80]
LOCAL_LE_2010 = 78.34          # Atlas do Desenvolvimento Humano, Joinville, 2010
PERIOD_YEARS = 5               # 2020-2024

CAUSES = {"breast": ["breast"], "cervix": ["cervix"], "both": ["breast", "cervix"]}
GEOGRAPHIES = ["JOINVILLE", "SC", "BRAZIL"]
GEO_LABEL = {"JOINVILLE": "Joinville", "SC": "Santa Catarina", "BRAZIL": "Brazil"}

# Missing Years visual identity: pink / plum / teal
PINK, PLUM, TEAL = "#D8618A", "#593153", "#2A9A8C"
LIGHT_PINK, GREY = "#F2C7D6", "#6E6E6E"


def bin_ages(label: str) -> np.ndarray:
    """Integer completed ages represented by a 5-year age-group label."""
    if label.endswith("+"):
        return np.arange(int(label[:-1]), 111)      # open-ended top bin
    lo, hi = map(int, label.split("-"))
    return np.arange(lo, hi + 1)


def ypll_from_bins(df: pd.DataFrame, reference: float) -> float:
    """Expected YPLL under a uniform within-age-group distribution of ages."""
    return float(sum(r.deaths * np.clip(reference - bin_ages(r.age_group), 0, None).mean()
                     for r in df.itertuples()))


def share_below(df: pd.DataFrame, reference: float) -> float:
    """Expected share (%) of deaths occurring before the reference age."""
    if df.deaths.sum() == 0:
        return np.nan
    n = sum(r.deaths * np.clip(reference - bin_ages(r.age_group), 0, 1).mean()
            for r in df.itertuples())
    return float(n / df.deaths.sum() * 100)


def main() -> None:
    d = pd.read_csv(DEATHS)
    pop = pd.read_csv(POP)
    person_years = pop.groupby("geography").female_population.sum()

    # ------------------------------------------------------------------ main table
    rows = []
    for cause, codes in CAUSES.items():
        for geo in GEOGRAPHIES:
            sub = d[(d.geography == geo) & d.cause.isin(codes)]
            deaths = int(sub.deaths.sum())
            for ref in REFERENCE_AGES:
                y = ypll_from_bins(sub, ref)
                rows.append(dict(
                    cause=cause, geography=geo, reference_age=ref, deaths=deaths,
                    ypll_years=round(y, 1),
                    ypll_per_death=y / deaths,
                    ypll_per_1000_women=y / person_years[geo] * 1000,
                    ypll_per_1000_women_per_year=y / person_years[geo] * 1000 / PERIOD_YEARS,
                    pct_deaths_before_reference=share_below(sub, ref),
                    female_person_years=person_years[geo],
                ))
    res = pd.DataFrame(rows).round(4)
    res.to_csv("results/ypll_reference_age_sensitivity.csv", index=False)

    # ------------------------------------------------------------------ Joinville focus
    jv = res[res.geography == "JOINVILLE"]
    wide = jv.pivot_table(index="reference_age", columns="cause",
                          values=["ypll_years", "ypll_per_1000_women",
                                  "ypll_per_death", "pct_deaths_before_reference"])
    wide.columns = [f"{m}_{c}" for m, c in wide.columns]
    wide = wide.reindex(columns=[
        "ypll_years_breast", "ypll_years_cervix", "ypll_years_both",
        "ypll_per_1000_women_breast", "ypll_per_1000_women_cervix", "ypll_per_1000_women_both",
        "ypll_per_death_breast", "ypll_per_death_cervix", "ypll_per_death_both",
        "pct_deaths_before_reference_breast", "pct_deaths_before_reference_cervix",
        "pct_deaths_before_reference_both"]).reset_index()
    wide.round(2).to_csv("results/ypll_joinville_reference_ages.csv", index=False)

    # ------------------------------------------------------------------ diagnostics
    diag = []

    # (a) validation against the exact per-record YPLL computed in step 4
    base = pd.read_csv(BASELINE_YPLL)
    for _, r in base[base.geography == "JOINVILLE"].iterrows():
        sub = d[(d.geography == "JOINVILLE") & d.cause.isin(CAUSES[r.cause])]
        for ref, col in [(70, "ypll_70_years"), (75, "ypll_75_years")]:
            approx, exact = ypll_from_bins(sub, ref), float(r[col])
            diag.append(dict(diagnostic="validation_vs_microdata", cause=r.cause,
                             geography="JOINVILLE", parameter=ref,
                             ypll_years=round(approx, 1), deaths=int(r.deaths),
                             reference_ypll=round(exact, 1),
                             abs_diff=round(approx - exact, 1),
                             pct_diff=round((approx - exact) / exact * 100, 3)))

    # (b) effect of rounding the local reference 78.34 -> 78
    for cause, codes in CAUSES.items():
        sub = d[(d.geography == "JOINVILLE") & d.cause.isin(codes)]
        a, b = ypll_from_bins(sub, LOCAL_LE_2010), ypll_from_bins(sub, 78)
        diag.append(dict(diagnostic="rounding_78.34_to_78", cause=cause,
                         geography="JOINVILLE", parameter=LOCAL_LE_2010,
                         ypll_years=round(a, 1), deaths=int(sub.deaths.sum()),
                         reference_ypll=round(b, 1), abs_diff=round(a - b, 1),
                         pct_diff=round((a - b) / b * 100, 3)))

    # (c) sensitivity to including ICD-10 C55 (uterus, part unspecified)
    for lbl, codes in {"breast": ["breast"], "breast_plus_C55": ["breast", "uterus_nos"],
                       "cervix": ["cervix"], "cervix_plus_C55": ["cervix", "uterus_nos"],
                       "both": ["breast", "cervix"],
                       "both_plus_C55": ["breast", "cervix", "uterus_nos"]}.items():
        sub = d[(d.geography == "JOINVILLE") & d.cause.isin(codes)]
        diag.append(dict(diagnostic="C55_sensitivity", cause=lbl, geography="JOINVILLE",
                         parameter=78, ypll_years=round(ypll_from_bins(sub, 78), 1),
                         deaths=int(sub.deaths.sum()), reference_ypll=np.nan,
                         abs_diff=np.nan, pct_diff=np.nan))

    pd.DataFrame(diag).to_csv("results/ypll_reference_age_diagnostics.csv", index=False)

    # ------------------------------------------------------------------ figure
    plt.rcParams.update({
        "font.size": 9, "font.family": "DejaVu Sans",
        "axes.spines.top": False, "axes.spines.right": False,
        "figure.dpi": 300, "savefig.dpi": 300, "savefig.bbox": "tight",
        "axes.grid": True, "grid.alpha": .22, "grid.linewidth": .6,
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.0),
                                   gridspec_kw={"width_ratios": [1.05, 1]})

    # --- Panel A: absolute YPLL, stacked breast + cervix -------------------
    x = np.arange(len(REFERENCE_AGES))
    jj = res[(res.geography == "JOINVILLE") & (res.cause != "both")]
    breast = [jj[(jj.cause == "breast") & (jj.reference_age == r)].ypll_years.iloc[0]
              for r in REFERENCE_AGES]
    cervix = [jj[(jj.cause == "cervix") & (jj.reference_age == r)].ypll_years.iloc[0]
              for r in REFERENCE_AGES]
    ax1.bar(x, breast, .58, color=PINK, label="Breast (C50)", zorder=3)
    ax1.bar(x, cervix, .58, bottom=breast, color=PLUM, label="Cervical (C53)", zorder=3)
    for xi, (b, c) in enumerate(zip(breast, cervix)):
        ax1.text(xi, b + c + 120, f"{b + c:,.0f}", ha="center", va="bottom",
                 fontsize=8.5, fontweight="bold", color=PLUM)
        ax1.text(xi, b / 2, f"{b:,.0f}", ha="center", va="center", fontsize=7.5,
                 color="white", fontweight="bold")
        ax1.text(xi, b + c / 2, f"{c:,.0f}", ha="center", va="center", fontsize=7.5,
                 color="white", fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{r}" + (" *" if r == 78 else "") for r in REFERENCE_AGES])
    ax1.set_xlabel("YPLL reference age (years)")
    ax1.set_ylabel("Years of potential life lost, 2020–2024")
    ax1.set_title("A. Total years lost, Joinville", loc="left", fontsize=10,
                  fontweight="bold", color=PLUM)
    ax1.set_ylim(0, max(np.array(breast) + np.array(cervix)) * 1.18)
    ax1.legend(frameon=False, fontsize=8, loc="upper left")
    ax1.text(.985, .02, "* 78 y = local life expectancy at birth (2010)",
             transform=ax1.transAxes, ha="right", va="bottom", fontsize=6.8, color=GREY)

    # --- Panel B: is the geographic comparison robust to the reference age? ---
    piv = res.pivot_table(index=["cause", "reference_age"], columns="geography",
                          values="ypll_per_1000_women")
    for cause, col in [("breast", PINK), ("cervix", PLUM)]:
        for geo, ls, lab in [("JOINVILLE", "-", "Joinville"), ("SC", "--", "Santa Catarina")]:
            y = [piv.loc[(cause, r), geo] / piv.loc[(cause, r), "BRAZIL"] for r in REFERENCE_AGES]
            ax2.plot(REFERENCE_AGES, y, ls, color=col, marker="o", ms=4.5, lw=1.9,
                     mfc="white" if ls == "--" else col, mew=1.4,
                     label=f"{lab} — {cause}")
    ax2.axhline(1.0, color=TEAL, lw=1.3, ls=":", zorder=1)
    ax2.text(80.2, 1.005, "Brazil = 1.0", fontsize=7, color=TEAL, va="bottom", ha="right")
    ax2.set_xlabel("YPLL reference age (years)")
    ax2.set_ylabel("Rate ratio vs Brazil\n(YPLL per 1,000 women)")
    ax2.set_title("B. Is the excess an artefact of the reference age?", loc="left",
                  fontsize=10, fontweight="bold", color=PLUM)
    ax2.set_xticks(REFERENCE_AGES)
    ax2.set_xlim(69, 81)
    ax2.set_ylim(0.80, 1.35)
    ax2.legend(frameon=False, fontsize=7.2, loc="lower left", ncol=2, handlelength=2.4)

    fig.suptitle("Years of potential life lost before age R — sensitivity to the reference age, "
                 "Joinville, Santa Catarina and Brazil, 2020–2024",
                 fontsize=9.6, y=1.035, color="#222222")
    fig.text(.01, -.075,
             "Sources: SIM/DATASUS (ICD-10 C50, C53; female deaths 2020–2024); IBGE Censo 2022 age structure "
             "projected with census-anchored growth (female denominators).\n"
             "Method: YPLL$_R$ = $\\sum_i \\max(0, R - a_i)$, estimated from 5-year age groups under a "
             "uniform within-group distribution of ages (validated against per-record microdata to <0.7%). "
             "No discounting, no age weighting.",
             fontsize=6.4, color=GREY, ha="left")
    fig.tight_layout()
    fig.savefig("figures/fig5_ypll_reference_ages.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------ console
    print("YPLL (years) — Joinville, 2020-2024")
    print(wide[["reference_age", "ypll_years_breast", "ypll_years_cervix",
                "ypll_years_both", "ypll_per_1000_women_both"]].to_string(index=False))
    print("\nRate ratios vs Brazil (YPLL per 1,000 women)")
    rr = (piv["JOINVILLE"] / piv["BRAZIL"]).round(3).unstack("geography") \
        if "geography" in piv.index.names else None
    print(res.pivot_table(index=["cause", "reference_age"], columns="geography",
                          values="ypll_per_1000_women")
             .assign(JOINVILLE_vs_BRAZIL=lambda t: t["JOINVILLE"] / t["BRAZIL"],
                     SC_vs_BRAZIL=lambda t: t["SC"] / t["BRAZIL"])
             [["JOINVILLE_vs_BRAZIL", "SC_vs_BRAZIL"]].round(3).to_string())
    print("\nDiagnostics written to results/ypll_reference_age_diagnostics.csv")


if __name__ == "__main__":
    main()
