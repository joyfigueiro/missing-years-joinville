"""Step 1 - Download SIM mortality microdata and extract female C50 / C53 / C55 deaths.

Requires network access to DATASUS (via PySUS) the first time it runs.
Raw microdata is NOT redistributed; only the aggregate extract is written.
"""
import os
import numpy as np
import pandas as pd
from pysus.online_data.SIM import download as sim_download

from common import ALL_UFS, YEARS, TARGET_UF, JOINVILLE_CODE, sim_age_to_years

OUT = os.path.join("data", "derived", "_female_gynae_cancer_deaths.parquet")


def find_parquet(uf: str, year: int):
    from pysus.online_data.SIM import download as dl
    return dl(uf, year)


def main() -> None:
    os.makedirs(os.path.join("data", "derived"), exist_ok=True)
    frames = []
    for uf in ALL_UFS:
        for year in YEARS:
            path = find_parquet(uf, year)
            df = pd.read_parquet(path)
            for col in ["CODMUNRES", "CAUSABAS", "SEXO", "IDADE", "RACACOR", "ESC", "DTOBITO"]:
                df[col] = df[col].astype(str).str.strip()
            cause = df["CAUSABAS"].str.upper()
            keep = df[(df["SEXO"] == "2") & cause.str.match(r"^C5(0|3|5)")]
            if keep.empty:
                continue
            keep = keep.copy()
            keep["uf"] = uf
            keep["year"] = year
            keep["age"] = sim_age_to_years(keep["IDADE"])
            keep["cgroup"] = np.select(
                [keep["CAUSABAS"].str.upper().str.startswith("C50"),
                 keep["CAUSABAS"].str.upper().str.startswith("C53")],
                ["breast", "cervix"], default="uterus_nos")
            frames.append(keep[["uf", "year", "cgroup", "age", "RACACOR", "ESC",
                                "CODMUNRES", "DTOBITO", "CAUSABAS"]])
            print(f"  {uf} {year}: {len(keep)} eligible female deaths")
    out = pd.concat(frames, ignore_index=True)
    # A compact analytical extract only - no names, no addresses, no DOB, no CNS.
    out.to_parquet(OUT, index=False)
    print(f"\nWrote {OUT}: {out.shape}")
    print(out["cgroup"].value_counts().to_string())


if __name__ == "__main__":
    main()
