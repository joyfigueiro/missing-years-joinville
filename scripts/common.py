"""Shared constants and helpers for the Missing Years / Joinville analysis.

All analyses use only public, aggregate or de-identified official data:
  * SIM  - Mortality Information System (DATASUS / Ministry of Health)
  * IBGE - Censo 2010, Censo 2022 and intercensal growth rates
"""
from __future__ import annotations
import numpy as np
import pandas as pd

# ----------------------------------------------------------------------------
# Geography
# ----------------------------------------------------------------------------
JOINVILLE_CODE = "420910"           # IBGE 6-digit municipality code in SIM (CODMUNRES)
TARGET_UF = "SC"
ALL_UFS = ["AC","AL","AM","AP","BA","CE","DF","ES","GO","MA","MG","MS","MT","PA","PB",
           "PE","PI","PR","RJ","RN","RO","RR","RS","SC","SE","SP","TO"]
YEARS = [2020, 2021, 2022, 2023, 2024]

# ----------------------------------------------------------------------------
# Cause of death (ICD-10, underlying cause = CAUSABAS)
# ----------------------------------------------------------------------------
CAUSES = {
    "breast":     ("C50",),   # malignant neoplasm of breast
    "cervix":     ("C53",),   # malignant neoplasm of cervix uteri
    "uterus_nos": ("C55",),   # uterus, part unspecified (sensitivity analysis only)
}

# ----------------------------------------------------------------------------
# Population (IBGE)
# ----------------------------------------------------------------------------
CENSUS_2022 = {"JOINVILLE": 616317, "SC": 7610361, "BRAZIL": 203080756}
CENSUS_2010 = {"JOINVILLE": 515288, "SC": 6248436, "BRAZIL": 190755799}
CENSUS_2022_FEMALE = {"JOINVILLE": 313326, "SC": 3859258, "BRAZIL": 104548325}

# Census-anchored geometric annual growth 2010->2022 (see README, Methods)
GROWTH = {g: (CENSUS_2022[g] / CENSUS_2010[g]) ** (1 / 12) - 1 for g in CENSUS_2022}

AGE_ORDER = ["0-4","5-9","10-14","15-19","20-24","25-29","30-34","35-39","40-44",
             "45-49","50-54","55-59","60-64","65-69","70-74","75-79","80-84","85+"]

# WHO 2000 world standard population (Ahmad et al.). Weights are normalised
# internally, so the ASR is invariant to the arbitrary total (100,000 scale).
WHO_2000 = {"0-4":8860,"5-9":8690,"10-14":8600,"15-19":8470,"20-24":8220,"25-29":7930,
            "30-34":7610,"35-39":7150,"40-44":6590,"45-49":6040,"50-54":5370,
            "55-59":4550,"60-64":3720,"65-69":2960,"70-74":2210,"75-79":1520,
            "80-84":910,"85+":635}

# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def sim_age_to_years(s: pd.Series) -> pd.Series:
    """Convert the SIM fixed-width IDADE code to completed years.

    SIM IDADE = <unit digit><2-digit value>, unit 1=hours, 2=days, 3=months,
    4=years, 5=100+ years. Sub-year ages are mapped to 0.
    """
    s = s.astype(str).str.zfill(3)
    unit, val = s.str[0], pd.to_numeric(s.str[1:3], errors="coerce")
    out = pd.Series(np.nan, index=s.index)
    out[unit.isin(["1", "2", "3"])] = 0
    out[unit == "4"] = val[unit == "4"]
    out[unit == "5"] = 100 + val[unit == "5"]
    return out


def age_group(age):
    """Map a completed age to a 5-year age group label (85+ is open-ended)."""
    if pd.isna(age):
        return None
    a = int(age)
    return "85+" if a >= 85 else f"{(a // 5) * 5}-{(a // 5) * 5 + 4}"


def female_population(age_pop_2022: dict, geography: str, year: int) -> dict:
    """Female population by age group for a given year.

    The Censo 2022 age/sex structure is held fixed and scaled by census-anchored
    geometric growth, so the denominator never mixes census and pre-census
    projection vintages (see README, Methods > Denominators).
    """
    f = (1 + GROWTH[geography]) ** (year - 2022)
    return {a: age_pop_2022[a] * f for a in AGE_ORDER}


def asr(d: dict, pop: dict) -> tuple[float, float, float, float]:
    """Directly age-standardised rate (per 100,000) with a 95% CI.

    Returns (asr, se, lower, upper). Variance follows the standard
    Fay-style Poisson approximation Var(ASR) = sum(w_i^2 * d_i / p_i^2) / (sum w_i)^2.
    """
    w = np.array([WHO_2000[a] for a in AGE_ORDER], dtype=float)
    ws = w.sum()
    d = np.array([d.get(a, 0) for a in AGE_ORDER], dtype=float)
    p = np.array([pop[a] for a in AGE_ORDER], dtype=float)
    r = d / p
    est = (w * r).sum() / ws * 1e5
    var = ((w ** 2) * (d / p ** 2)).sum() / ws ** 2 * 1e10
    se = np.sqrt(var)
    return est, se, est - 1.96 * se, est + 1.96 * se


def ypll(ages, reference: int = 70) -> float:
    """Years of potential life lost: sum of max(0, reference_age - age_at_death)."""
    a = np.asarray(pd.Series(ages).dropna(), dtype=float)
    return float(np.clip(reference - a, 0, None).sum())
