"""Step 2 - Fetch official IBGE population figures from the SIDRA API.

Tables used
  * 9514 - Censo 2022: resident population by sex and age (municipality / state / country)
  * 202  - Censo 2010: resident population (for intercensal growth)
No API key is required.
"""
import json
import os
import time
import urllib.request

import pandas as pd

SIDRA = "https://apisidra.ibge.gov.br/values"
GEO = {"JOINVILLE": "n6/4209102", "SC": "n3/42", "BRAZIL": "n1/1"}


def _get(url: str, tries: int = 4) -> pd.DataFrame:
    for k in range(tries):
        try:
            raw = urllib.request.urlopen(url, timeout=120).read().decode("utf-8")
            return pd.DataFrame(json.loads(raw)[1:])
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3)


def female_population_by_age(level: str) -> pd.DataFrame:
    """Censo 2022, females, 5-year age groups."""
    url = f"{SIDRA}/t/9514/{level}/v/93/p/2022/c2/5/c287/allxt"
    d = _get(url)
    age_col = [c for c in d.columns
               if c.startswith("D") and c[1].isdigit() and c.endswith("N")
               and "100 anos ou mais" in set(d[c].astype(str))][0]
    out = d[["V", age_col]].rename(columns={age_col: "age", "V": "pop"})
    out = out[out["age"].str.match(r"^\d+ a \d+ anos$|^100 anos ou mais$")].copy()
    out["pop"] = pd.to_numeric(out["pop"])
    return out.reset_index(drop=True)


def main() -> None:
    os.makedirs("data", exist_ok=True)
    parts = {}
    for name, level in GEO.items():
        df = female_population_by_age(level)
        df["age"] = (df["age"].str.replace(" anos", "", regex=False)
                            .str.replace(" a ", "-", regex=False))
        df.loc[df["age"] == "100 ou mais", "age"] = "100+"
        # collapse 85-89 / 90-94 / 95-99 / 100+ into the open-ended 85+
        tail = ["85-89", "90-94", "95-99", "100+"]
        keep = df[~df["age"].isin(tail)]
        plus = df[df["age"].isin(tail)]["pop"].sum()
        df = pd.concat([keep, pd.DataFrame({"age": ["85+"], "pop": [plus]})], ignore_index=True)
        parts[name] = df.set_index("age")["pop"]

    tab = pd.DataFrame(parts)
    tab = tab.reindex(["0-4","5-9","10-14","15-19","20-24","25-29","30-34","35-39","40-44",
                       "45-49","50-54","55-59","60-64","65-69","70-74","75-79","80-84","85+"])
    tab.index.name = "age_group"
    tab.columns = ["joinville_female", "santa_catarina_female", "brazil_female"]
    tab.to_csv("data/census_2022_female_population_by_age.csv")
    print(tab.to_string())
    print("\nTotals:", tab.sum().to_dict())

    tot = {}
    for name, level in GEO.items():
        d = _get(f"{SIDRA}/t/202/{level}/v/93/p/2010")
        tot[name] = int(d["V"].iloc[0])
    pd.Series(tot, name="population_2010").to_csv("data/census_2010_population.csv")
    print("\nCenso 2010 totals:", tot)


if __name__ == "__main__":
    main()
