"""Step 6 - Numerical consistency audit.

Every headline number reported in the README is re-derived here from the
primary extract. The script exits non-zero if any check fails.
"""
import sys

import numpy as np
import pandas as pd

from common import AGE_ORDER, CENSUS_2022_FEMALE, JOINVILLE_CODE, TARGET_UF, ypll

EXTRACT = "data/derived/_female_gynae_cancer_deaths.parquet"


def main() -> int:
    d = pd.read_parquet(EXTRACT)
    d["age_group"] = d["age"].apply(lambda a: None if pd.isna(a)
                                    else ("85+" if a >= 85 else f"{(int(a)//5)*5}-{(int(a)//5)*5+4}"))
    rates = pd.read_csv("results/rates_annual_long.csv")
    prem = pd.read_csv("results/premature_mortality_ypll.csv")
    cen = pd.read_csv("data/census_2022_female_population_by_age.csv", index_col=0)

    jv = (d["uf"] == TARGET_UF) & (d["CODMUNRES"] == JOINVILLE_CODE)
    checks = []

    # 1. pooled deaths equal the sum of annual deaths
    for cause in ["breast", "cervix"]:
        for geo in ["JOINVILLE", "SC", "BRAZIL"]:
            ann = rates[(rates.cause == cause) & (rates.geography == geo) & (rates.period != "2020-24")]["deaths"].sum()
            pool = rates[(rates.cause == cause) & (rates.geography == geo) & (rates.period == "2020-24")]["deaths"].iloc[0]
            checks.append((f"{cause}/{geo}: pooled == sum(annual)", ann, pool, ann == pool))

    # 2. rates table reproduces the extract
    for cause in ["breast", "cervix"]:
        n = int((d[jv & (d.cgroup == cause)]).shape[0])
        t = int(rates[(rates.cause == cause) & (rates.geography == "JOINVILLE")
                      & (rates.period == "2020-24")]["deaths"].iloc[0])
        checks.append((f"{cause}/JOINVILLE: extract == table", n, t, n == t))

    # 3. YPLL recomputed independently
    for cause in ["breast", "cervix"]:
        recomputed = ypll(d[jv & (d.cgroup == cause)]["age"], 70)
        declared = float(prem[(prem.cause == cause) & (prem.geography == "JOINVILLE")]["ypll_70_years"].iloc[0])
        checks.append((f"{cause}/JOINVILLE: YPLL-70 recompute", round(recomputed, 1), declared,
                       abs(recomputed - declared) < 1e-6))

    # 4. census age groups sum to the published female totals
    for geo, col, expected in [("JOINVILLE", "joinville_female", CENSUS_2022_FEMALE["JOINVILLE"]),
                               ("SC", "santa_catarina_female", CENSUS_2022_FEMALE["SC"]),
                               ("BRAZIL", "brazil_female", CENSUS_2022_FEMALE["BRAZIL"])]:
        got = int(cen[col].sum())
        checks.append((f"{geo}: age groups == published female total", got, expected, got == expected))

    # 5. national breast/cervical totals in a plausible range (INCA-scale sanity check)
    nat_b = int(rates[(rates.cause == "breast") & (rates.geography == "BRAZIL") & (rates.period == "2020-24")]["deaths"].iloc[0])
    nat_c = int(rates[(rates.cause == "cervix") & (rates.geography == "BRAZIL") & (rates.period == "2020-24")]["deaths"].iloc[0])
    checks.append(("Brazil breast deaths 2020-24 within 90k-105k", nat_b, "90k-105k", 90_000 <= nat_b <= 105_000))
    checks.append(("Brazil cervical deaths 2020-24 within 30k-40k", nat_c, "30k-40k", 30_000 <= nat_c <= 40_000))

    # 6. age at death within plausible bounds
    checks.append(("all ages 0-115", float(d["age"].min()), float(d["age"].max()),
                   d["age"].min() >= 0 and d["age"].max() <= 115))

    width = 52
    print(f"{'check':{width}s} {'value':>14s} {'expected':>14s}  ok")
    print("-" * (width + 36))
    for name, a, b, ok in checks:
        print(f"{name:{width}s} {str(a):>14s} {str(b):>14s}  {ok}")
    ok_all = all(c[3] for c in checks)
    print("-" * (width + 36))
    print(f"RESULT: {'ALL CHECKS PASSED' if ok_all else 'FAILURES PRESENT'} ({sum(c[3] for c in checks)}/{len(checks)})")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
