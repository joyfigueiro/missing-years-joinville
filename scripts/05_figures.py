"""Step 5 - Publication-quality figures (300 dpi PNG).

Reads the CSVs written by steps 3 and 4 plus the analytical extract, and
writes figures/fig1..fig4.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import AGE_ORDER, CENSUS_2010, CENSUS_2022, GROWTH, JOINVILLE_CODE, TARGET_UF, YEARS

plt.rcParams.update({
    "font.size": 9, "font.family": "DejaVu Sans",
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.dpi": 300, "savefig.dpi": 300, "savefig.bbox": "tight",
    "axes.grid": True, "grid.alpha": .25, "grid.linewidth": .6,
})

COL = {"JOINVILLE": "#B2182B", "SC": "#EF8A62", "BRAZIL": "#2166AC"}
LBL = {"JOINVILLE": "Joinville", "SC": "Santa Catarina", "BRAZIL": "Brazil"}
EXTRACT = "data/derived/_female_gynae_cancer_deaths.parquet"
CENSUS_TAB = "data/census_2022_female_population_by_age.csv"


def fig1():
    r = pd.read_csv("results/rates_annual_long.csv")
    r = r[r["period"] != "2020-24"]
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.6))
    for ax, cause, ttl in zip(axes, ["breast", "cervix"],
            ["A. Breast cancer (ICD-10 C50)", "B. Cervical cancer (ICD-10 C53)"]):
        for geo in ["JOINVILLE", "SC", "BRAZIL"]:
            a = r[(r.cause == cause) & (r.geography == geo)].sort_values("period")
            x = a["period"].astype(int).values
            ax.plot(x, a["asr_who2000_per_100k"], "-o", color=COL[geo], lw=1.8, ms=4.5, label=LBL[geo])
            ax.fill_between(x, a["asr_ci_low"], a["asr_ci_high"], color=COL[geo], alpha=.15, lw=0)
        ax.set_title(ttl, fontsize=9.5, loc="left", fontweight="bold")
        ax.set_xticks(YEARS); ax.set_xlabel("Year of death")
        ax.set_ylabel("Age-standardised rate\n(per 100,000 women)" if cause == "breast" else "")
    axes[0].legend(frameon=False, fontsize=8.5, loc="lower right")
    fig.suptitle("Age-standardised female mortality (WHO-2000 standard, 95% CI) — "
                 "Joinville, Santa Catarina, Brazil, 2020–2024", fontsize=9, y=1.04)
    fig.tight_layout(); fig.savefig("figures/fig1_asr_trends.png"); plt.close(fig)


def fig2():
    d = pd.read_parquet(EXTRACT)
    edges = list(range(0, 90, 5)) + [120]   # 19 edges -> 18 bins, matching AGE_ORDER
    d["age_group"] = pd.cut(d["age"], bins=edges, right=False,
                            labels=AGE_ORDER).astype(object)
    base = pd.read_csv(CENSUS_TAB, index_col=0)
    masks = {"JOINVILLE": (d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE),
             "BRAZIL": pd.Series(True, index=d.index)}
    cols = {"JOINVILLE": "joinville_female", "BRAZIL": "brazil_female"}
    rates = {}
    for geo in ["JOINVILLE", "BRAZIL"]:
        py = {a: sum(base.loc[a, cols[geo]] * (1 + GROWTH[geo]) ** (y - 2022) for y in YEARS)
              for a in AGE_ORDER}
        for cause in ["breast", "cervix"]:
            s = d[masks[geo] & (d["cgroup"] == cause)]
            c = s.groupby("age_group", observed=False).size().reindex(AGE_ORDER).fillna(0)
            rates[(geo, cause)] = pd.Series({a: c[a] / py[a] * 1e5 for a in AGE_ORDER})

    labs = [a for a in AGE_ORDER if int(str(a).replace("+", "-").split("-")[0]) >= 25]
    x = np.arange(len(labs))
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.6))
    for ax, cause, ttl in zip(axes, ["breast", "cervix"],
            ["A. Breast cancer (C50)", "B. Cervical cancer (C53)"]):
        jv = [max(rates[("JOINVILLE", cause)][a], 0.05) for a in labs]
        br = [max(rates[("BRAZIL", cause)][a], 0.05) for a in labs]
        ax.bar(x - .19, jv, .38, color="#B2182B", label="Joinville")
        ax.bar(x + .19, br, .38, color="#2166AC", label="Brazil")
        ax.set_yscale("log"); ax.set_xticks(x)
        ax.set_xticklabels(labs, rotation=45, ha="right", fontsize=7.5)
        ax.set_title(ttl, fontsize=9.5, loc="left", fontweight="bold")
        ax.set_xlabel("Age group (years)")
        ax.set_ylabel("Deaths per 100,000 women (log)" if cause == "breast" else "")
        ax.grid(axis="x", visible=False)
    axes[0].legend(frameon=False, fontsize=8.5, loc="upper left")
    fig.suptitle("Age-specific female mortality, pooled 2020–2024 (log scale; "
                 "rates below 0.05 plotted at floor)", fontsize=9, y=1.04)
    fig.tight_layout(); fig.savefig("figures/fig2_age_specific.png"); plt.close(fig)


def fig3():
    d = pd.read_parquet(EXTRACT)
    jv = d[(d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE)
           & d["cgroup"].isin(["breast", "cervix"])]
    b = jv[jv.cgroup == "breast"]["age"].dropna().values
    c = jv[jv.cgroup == "cervix"]["age"].dropna().values
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.6), gridspec_kw={"width_ratios": [1.35, 1]})
    ax = axes[0]
    bins = np.arange(20, 101, 5)
    ax.hist(b, bins=bins, color="#B2182B", alpha=.62, label=f"Breast (n={len(b)})", edgecolor="white", lw=.6)
    ax.hist(c, bins=bins, color="#2166AC", alpha=.62, label=f"Cervix (n={len(c)})", edgecolor="white", lw=.6)
    ax.axvline(70, color="#333333", ls="--", lw=1.2)
    ax.text(70.8, ax.get_ylim()[1] * .94, "YPLL-70\nthreshold", fontsize=7.5, va="top")
    ax.axvline(np.median(b), color="#B2182B", ls=":", lw=1.6)
    ax.axvline(np.median(c), color="#2166AC", ls=":", lw=1.6)
    ax.set_xlabel("Age at death (years)"); ax.set_ylabel("Number of deaths")
    ax.set_title("A. Age at death, Joinville 2020–2024", fontsize=9.5, loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")

    ax = axes[1]
    prem = [(b < 70).mean() * 100, (c < 70).mean() * 100]
    x = np.arange(2)
    ax.bar(x, prem, .55, color=["#B2182B", "#2166AC"])
    for xi, v in zip(x, prem):
        ax.text(xi, v + 1.5, f"{v:.1f}%", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(["Breast", "Cervical"]); ax.set_ylim(0, 105)
    ax.set_ylabel("% of deaths before age 70")
    ax.set_title("B. Premature fraction (<70 y)", fontsize=9.5, loc="left", fontweight="bold")
    ax.grid(axis="x", visible=False)
    fig.suptitle("Distribution and prematurity of female breast and cervical cancer deaths — "
                 "Joinville, 2020–2024", fontsize=9, y=1.04)
    fig.tight_layout(); fig.savefig("figures/fig3_age_at_death.png"); plt.close(fig)


def fig4():
    y = pd.read_csv("results/premature_mortality_ypll.csv")
    d = pd.read_parquet(EXTRACT)
    jv = d[(d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE)
           & d["cgroup"].isin(["breast", "cervix"])].copy()
    jv["loss"] = np.clip(70 - jv["age"], 0, None)

    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.6), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axes[0]
    causes = ["breast", "cervix"]; x = np.arange(2)
    for i, geo in enumerate(["JOINVILLE", "SC", "BRAZIL"]):
        vals = [y[(y.cause == c) & (y.geography == geo)]["ypll70_per_1000_women"].iloc[0] for c in causes]
        ax.bar(x + (i - 1) * .26, vals, .26, color=COL[geo], label=LBL[geo])
    ax.set_xticks(x); ax.set_xticklabels(["Breast", "Cervical"])
    ax.set_ylabel("YPLL-70 per 1,000 women")
    ax.set_title("A. Years of potential life lost (<70 y)", fontsize=9.5, loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=8); ax.grid(axis="x", visible=False)

    ax = axes[1]
    bands = [(0, 39, "<40"), (40, 49, "40-49"), (50, 59, "50-59"), (60, 69, "60-69")]
    cols = ["#67000D", "#CB181D", "#FB6A4A", "#FCBBA1"]
    bot = np.zeros(2)
    for (lo, hi, lab), col in zip(bands, cols):
        vals = np.array([jv[(jv.cgroup == c) & (jv.age >= lo) & (jv.age <= hi)]["loss"].sum() for c in causes])
        ax.bar(["Breast", "Cervical"], vals, bottom=bot, color=col, label=lab, edgecolor="white", lw=.6)
        bot += vals
    for i, c in enumerate(causes):
        ax.text(i, bot[i] + 45, f"{jv[jv.cgroup == c]['loss'].sum():,.0f} yr", ha="center",
                fontsize=9, fontweight="bold")
    ax.set_ylabel("YPLL-70 (years)"); ax.set_ylim(0, max(bot) * 1.18)
    ax.set_title("B. Joinville YPLL-70 by age band", fontsize=9.5, loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=8, title="Age band", title_fontsize=8)
    ax.grid(axis="x", visible=False)
    fig.suptitle("Premature mortality burden, reference age 70, 2020–2024", fontsize=9, y=1.04)
    fig.tight_layout(); fig.savefig("figures/fig4_ypll.png"); plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs("figures", exist_ok=True)
    fig1(); print("fig1 ok"); fig2(); print("fig2 ok")
    fig3(); print("fig3 ok"); fig4(); print("fig4 ok")
