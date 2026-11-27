"""Step 10 - Presentation figure: the Missing Years headline number.

Produces figures/fig6_headline_ypll.png, a single presentation-ready panel
built for the Cities Deliver demonstration video. It shows only values already
published in results/premature_mortality_ypll.csv - nothing is recomputed here
beyond a percentage.

Visual identity: pink / plum / teal.

    python scripts/10_fig6_headline.py
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch

PINK, PLUM, TEAL = "#D8618A", "#593153", "#2A9A8C"
LIGHT_PINK, CREAM, INK, GREY = "#F7DCE5", "#FBF7F4", "#2B2B2B", "#6E6E6E"

PREM = "results/premature_mortality_ypll.csv"
OUT = "figures/fig6_headline_ypll.png"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.dpi": 300, "savefig.dpi": 300, "savefig.bbox": "tight",
})


def tile(ax, x, y, w, h, value, label, colour):
    """Draw one rounded KPI tile."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.03",
                                facecolor="white", edgecolor=colour, linewidth=1.6,
                                transform=ax.transAxes, clip_on=False))
    ax.text(x + w / 2, y + h * 0.60, value, ha="center", va="center", fontsize=26,
            fontweight="bold", color=colour, transform=ax.transAxes)
    ax.text(x + w / 2, y + h * 0.22, label, ha="center", va="center", fontsize=9.5,
            color=GREY, transform=ax.transAxes, linespacing=1.4)


def main() -> None:
    y = pd.read_csv(PREM)
    jv = y[y.geography == "JOINVILLE"].set_index("cause")

    breast = float(jv.loc["breast", "ypll_70_years"])
    cervix = float(jv.loc["cervix", "ypll_70_years"])
    both = float(jv.loc["both", "ypll_70_years"])
    deaths = int(jv.loc["both", "deaths"])
    med_age = float(jv.loc["both", "median_age_at_death"])
    pct_lt70 = float(jv.loc["both", "pct_deaths_lt70"])
    per_year = both / 5

    # The two components must add up to the headline before anything is drawn.
    assert abs(breast + cervix - both) < 0.5, "component YPLL does not sum to the total"
    assert abs(both - 5431) < 0.5, f"headline YPLL changed: {both}"

    fig = plt.figure(figsize=(11.0, 6.0))
    fig.patch.set_facecolor(CREAM)

    # ---------------- left: the number itself ----------------
    ax = fig.add_axes([0.045, 0.22, 0.50, 0.66])
    ax.set_axis_off()
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)

    ax.text(0.0, 0.90, "M I S S I N G   Y E A R S", fontsize=11, color=TEAL,
            fontweight="bold")
    ax.text(0.0, 0.60, f"{both:,.0f}", fontsize=96, color=PLUM,
            fontweight="bold", va="center", linespacing=0.9)
    ax.text(0.0, 0.31, "years of potential life lost", fontsize=19, color=INK, va="center")
    ax.text(0.0, 0.18, "before age 70  \u00b7  Joinville, Brazil  \u00b7  2020\u20132024",
            fontsize=11.5, color=GREY, va="center")

    # stacked bar: breast + cervical
    bx, by, bw, bh = 0.0, 0.045, 1.0, 0.075
    fb = breast / both
    ax.add_patch(plt.Rectangle((bx, by), bw * fb, bh, color=PINK, lw=0))
    ax.add_patch(plt.Rectangle((bx + bw * fb, by), bw * (1 - fb), bh, color=PLUM, lw=0))
    ax.text(bx + bw * fb / 2, by + bh / 2, f"Breast  {breast:,.0f}",
            ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
    ax.text(bx + bw * fb + bw * (1 - fb) / 2, by + bh / 2, f"Cervical  {cervix:,.0f}",
            ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
    ax.text(bx, by - 0.055, f"{fb*100:.0f}% breast cancer", fontsize=9, color=PINK, fontweight="bold")
    ax.text(bx + bw, by - 0.055, f"{100 - fb*100:.0f}% cervical cancer",
            fontsize=9, color=PLUM, fontweight="bold", ha="right")

    # ---------------- right: four supporting figures ----------------
    ax2 = fig.add_axes([0.60, 0.22, 0.36, 0.66])
    ax2.set_axis_off()
    ax2.set_xlim(0, 1); ax2.set_ylim(0, 1)

    w, h, gx, gy = 0.455, 0.40, 0.09, 0.11
    tile(ax2, 0.00, 0.55, w, h, f"{deaths:,}", "women died of these\ntwo cancers", PINK)
    tile(ax2, w + gx, 0.55, w, h, f"{per_year:,.0f}", "years lost on average\nin every single year", TEAL)
    tile(ax2, 0.00, 0.02, w, h, f"{med_age:.0f}", "median age\nat death (years)", PLUM)
    tile(ax2, w + gx, 0.02, w, h, f"{pct_lt70:.1f}%", "of these women died\nbefore age 70", PLUM)

    # ---------------- footer ----------------
    fig.text(0.045, 0.075,
             "Source: SIM / DATASUS (Ministry of Health, Brazil), female residents of Joinville, "
             "ICD-10 C50 and C53, 2020\u20132024; IBGE Censo 2022 denominators.",
             fontsize=7.5, color=GREY)
    fig.text(0.045, 0.042,
             "Exact per-record calculation on individual death records. Unmatched YPLL, "
             "reference age 70 years, no discounting, no age weighting. "
             "Counts are rounded to whole years.",
             fontsize=7.5, color=GREY)

    fig.savefig(OUT, facecolor=CREAM)
    plt.close(fig)
    print(f"wrote {OUT}: {both:,.0f} years = {breast:,.0f} breast + {cervix:,.0f} cervical")


if __name__ == "__main__":
    main()
