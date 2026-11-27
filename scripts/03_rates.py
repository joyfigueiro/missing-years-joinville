"""Step 3 - Annual and pooled mortality rates for Joinville, Santa Catarina and Brazil.

Outputs
  results/rates_annual_long.csv
  results/rates_pooled_2020_2024.csv
"""
import numpy as np
import pandas as pd

from common import (AGE_ORDER, JOINVILLE_CODE, TARGET_UF, YEARS, CENSUS_2022,
                    CENSUS_2022_FEMALE, GROWTH, age_group, asr, female_population)

EXTRACT = "data/derived/_female_gynae_cancer_deaths.parquet"
CENSUS_TAB = "data/census_2022_female_population_by_age.csv"

GEOMASK = {
    "JOINVILLE": lambda d: (d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE),
    "SC": lambda d: d["uf"] == TARGET_UF,
    "BRAZIL": lambda d: pd.Series(True, index=d.index),
}


def load() -> pd.DataFrame:
    d = pd.read_parquet(EXTRACT)
    d["age_group"] = d["age"].apply(age_group)
    return d


def base_age_pop() -> dict:
    tab = pd.read_csv(CENSUS_TAB, index_col=0)
    return {
        "JOINVILLE": tab["joinville_female"].to_dict(),
        "SC": tab["santa_catarina_female"].to_dict(),
        "BRAZIL": tab["brazil_female"].to_dict(),
    }


def main() -> None:
    d = load()
    base = base_age_pop()
    rows = []

    for cause in ["breast", "cervix"]:
        for geo, maskf in GEOMASK.items():
            s = d[maskf(d) & (d["cgroup"] == cause)]

            for year in YEARS:
                sy = s[s["year"] == year]
                pop = female_population(base[geo], geo, year)
                counts = sy.groupby("age_group").size().reindex(AGE_ORDER).fillna(0).to_dict()
                est, se, lo, hi = asr(counts, pop)
                rows.append(dict(cause=cause, geography=geo, period=str(year),
                                 deaths=int(len(sy)),
                                 female_population=round(sum(pop.values())),
                                 crude_rate_per_100k=len(sy) / sum(pop.values()) * 1e5,
                                 asr_who2000_per_100k=est, asr_se=se,
                                 asr_ci_low=lo, asr_ci_high=hi))

            counts = s.groupby("age_group").size().reindex(AGE_ORDER).fillna(0).to_dict()
            person_years = {a: sum(female_population(base[geo], geo, y)[a] for y in YEARS)
                            for a in AGE_ORDER}
            est, se, lo, hi = asr(counts, person_years)
            rows.append(dict(cause=cause, geography=geo, period="2020-24",
                             deaths=int(len(s)),
                             female_population=round(sum(person_years.values())),
                             crude_rate_per_100k=len(s) / sum(person_years.values()) * 1e5,
                             asr_who2000_per_100k=est, asr_se=se,
                             asr_ci_low=lo, asr_ci_high=hi))

    out = pd.DataFrame(rows).round(3)
    out.to_csv("results/rates_annual_long.csv", index=False)

    pooled = out[out["period"] == "2020-24"].copy()
    pooled["rate_ratio_vs_brazil"] = pooled["asr_who2000_per_100k"] / (
        pooled.groupby("cause")["asr_who2000_per_100k"]
              .transform(lambda s: s[pooled.loc[s.index, "geography"] == "BRAZIL"].iloc[0]))
    pooled.round(3).to_csv("results/rates_pooled_2020_2024.csv", index=False)

    print(pooled[["cause", "geography", "deaths", "crude_rate_per_100k",
                  "asr_who2000_per_100k", "asr_ci_low", "asr_ci_high",
                  "rate_ratio_vs_brazil"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
