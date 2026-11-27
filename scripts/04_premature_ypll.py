"""Step 4 - Premature mortality, age at death and years of potential life lost (YPLL).

Primary metric: YPLL-70 = sum over deaths of max(0, 70 - age_at_death).
Sensitivity:   YPLL-75.

Also produces the sociodemographic descriptives. NOTE: education in SIM is
strongly confounded by birth cohort (educational expansion), so the apparent
education gradient in age at death must NOT be read as a socioeconomic
gradient - see results/inequality_descriptives.csv and the README.
"""
import numpy as np
import pandas as pd

from common import (AGE_ORDER, CENSUS_2022, CENSUS_2022_FEMALE, GROWTH,
                    JOINVILLE_CODE, TARGET_UF, YEARS, ypll)

EXTRACT = "data/derived/_female_gynae_cancer_deaths.parquet"

RACE = {"1": "White", "2": "Black", "3": "Asian", "4": "Brown/Mixed",
        "5": "Indigenous", "9": "Ignored", "": "Ignored"}
EDU = {"1": "0 yr", "2": "1-3 yr", "3": "4-7 yr", "4": "8-11 yr", "5": "12+ yr",
       "9": "Ignored", "": "Ignored"}

GEOMASK = {
    "JOINVILLE": lambda d: (d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE),
    "SC": lambda d: d["uf"] == TARGET_UF,
    "BRAZIL": lambda d: pd.Series(True, index=d.index),
}


def female_person_years(geo: str) -> float:
    share = CENSUS_2022_FEMALE[geo] / CENSUS_2022[geo]
    return sum(CENSUS_2022[geo] * (1 + GROWTH[geo]) ** (y - 2022) * share for y in YEARS)


def main() -> None:
    d = pd.read_parquet(EXTRACT)

    rows = []
    for cause in ["breast", "cervix", "both"]:
        for geo, maskf in GEOMASK.items():
            m = maskf(d)
            s = d[m & d["cgroup"].isin(["breast", "cervix"])] if cause == "both" \
                else d[m & (d["cgroup"] == cause)]
            a = s["age"].dropna()
            rows.append(dict(
                cause=cause, geography=geo, deaths=len(s), deaths_with_known_age=len(a),
                mean_age_at_death=a.mean(), median_age_at_death=a.median(),
                age_p25=a.quantile(.25), age_p75=a.quantile(.75),
                pct_deaths_lt50=(a < 50).mean() * 100,
                pct_deaths_lt60=(a < 60).mean() * 100,
                pct_deaths_lt70=(a < 70).mean() * 100,
                ypll_70_years=ypll(a, 70), ypll_75_years=ypll(a, 75)))
    out = pd.DataFrame(rows)
    out["ypll70_per_1000_women"] = out.apply(
        lambda r: r["ypll_70_years"] / female_person_years(r["geography"]) * 1000, axis=1)
    out["ypll70_per_death"] = out["ypll_70_years"] / out["deaths"]
    out.round(3).to_csv("results/premature_mortality_ypll.csv", index=False)
    print(out[["cause", "geography", "deaths", "median_age_at_death", "pct_deaths_lt70",
               "ypll_70_years", "ypll70_per_1000_women"]].round(2).to_string(index=False))

    # ---------------- sociodemographic descriptives (Joinville) ----------------
    s = d[GEOMASK["JOINVILLE"](d) & d["cgroup"].isin(["breast", "cervix"])].copy()
    s["race"] = s["RACACOR"].map(RACE).fillna("Ignored")
    s["education"] = s["ESC"].map(EDU).fillna("Ignored")
    s["birth_year"] = s["year"] - s["age"]
    s["premature_70"] = s["age"] < 70

    desc = (s.groupby("race")
              .agg(deaths=("age", "size"), median_age=("age", "median"),
                   pct_lt70=("premature_70", lambda x: x.mean() * 100))
              .reset_index().assign(dimension="race"))
    desc2 = (s.groupby("education")
               .agg(deaths=("age", "size"), median_age=("age", "median"),
                    pct_lt70=("premature_70", lambda x: x.mean() * 100),
                    mean_birth_year=("birth_year", "mean"))
               .reset_index().assign(dimension="education"))
    desc2 = desc2.rename(columns={"education": "race"})
    pd.concat([desc, desc2], ignore_index=True).round(1) \
      .to_csv("results/inequality_descriptives_joinville.csv", index=False)
    print("\nJoinville race/education descriptives:")
    print(pd.concat([desc, desc2], ignore_index=True).round(1).to_string(index=False))
    print("\nNOTE: mean_birth_year rises steeply with education -> cohort artefact.")


if __name__ == "__main__":
    main()
