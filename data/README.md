# Data — provenance, dictionary and licences

**Nothing identifiable is stored here.** Only aggregate counts and official
population figures are committed. The raw death records are downloaded at run
time by `scripts/01_fetch_sim.py` and are excluded from version control.

## 1. Sources

### 1.1 SIM — Sistema de Informação sobre Mortalidade

| Field | Value |
|---|---|
| Publisher | Ministério da Saúde / DATASUS (Brazil) |
| Access route | `pysus` (PySUS) — `pysus.online_data.SIM.download(uf, year)` |
| Coverage used | 27 federal units × 2020–2024 |
| Unit of observation | One record per death (declaração de óbito) |
| Licence | Open government data (Ministry of Health open data policy) |
| Retrieved | November 2026 |
| Note | `scripts/01_fetch_sim.py` uses the PySUS `pysus.online_data.SIM.download` interface (PySUS <= 0.2.x), while `requirements.txt` pins `pysus>=1.0`. If the download fails on a fresh install, pin PySUS to the matching version or adapt the import to the current `pysus.api` interface. This affects only the download step; every analytical step downstream is unaffected. |

Variables used:

| SIM field | Meaning | Use in this study |
|---|---|---|
| `CAUSABAS` | ICD-10 underlying cause of death | C50 (breast), C53 (cervix), C55 (sensitivity) |
| `SEXO` | Sex (1 = male, 2 = female) | restricted to `2` |
| `IDADE` | Age, fixed-width: unit digit (1=hours, 2=days, 3=months, 4=years, 5=100+ years) + 2-digit value | converted to completed years; basis of all YPLL and age-standardisation |
| `CODMUNRES` | Municipality of residence (6-digit IBGE) | Joinville = `420910`; allocation by residence |
| `DTOBITO` | Date of death (DDMMYYYY) | year assignment |
| `RACACOR` | Race/skin colour (1 White, 2 Black, 3 Asian, 4 Brown/Mixed, 5 Indigenous, 9 Ignored) | descriptive only |
| `ESC` | Years of schooling (1 none, 2 = 1–3, 3 = 4–7, 4 = 8–11, 5 = 12+, 9 Ignored) | descriptive only — **cohort-confounded, see README §2.4** |

### 1.2 IBGE — Censo 2022 (SIDRA table 9514)

Female resident population by 5-year age group for Joinville (`n6/4209102`),
Santa Catarina (`n3/42`) and Brazil (`n1/1`). Retrieved from
`https://apisidra.ibge.gov.br` in November 2026. Open data, no key required.

### 1.3 IBGE — Censo 2010 (SIDRA table 202)

Total resident population, used only to compute the intercensal geometric growth
rate applied to the denominators. Open data.

## 2. Files in this directory

| File | Rows | Description |
|---|---:|---|
| `census_2022_female_population_by_age.csv` | 18 | Censo 2022 female population by 5-year age group, three geographies |
| `census_2010_population.csv` | 3 | Censo 2010 total population, three geographies |
| `population_denominators_2020_2024.csv` | 270 | Final denominators actually used (geography × year × age group) |
| `derived/deaths_by_geography_cause_year_age.csv` | 542 | Aggregate death counts: geography × cause × year × age group |

## 3. Important caveat on population data

SIDRA table **6579** (the annual municipal population *estimate* series) is
**not used**, because it mixes pre-census projections with the census count and
then resumes the old projection trajectory: Brazil reads 211,755,692 (2020),
213,317,639 (2021), 203,080,756 (Censo 2022) and 212,583,750 (2024) — a 4.7%
jump against a country growing ~0.5%/year. Using it would create a spurious
discontinuity in every rate series. Denominators here are census-anchored
instead; see README §4.1.

## 4. Verification without the microdata

Steps 7-10 of the pipeline (`scripts/07_ypll_reference_ages.py` through
`scripts/10_fig6_headline.py`) run entirely on the files in this directory and in
`results/`, with no microdata and no download. A reviewer can therefore verify every
statistical and YPLL claim in the repository immediately after cloning:

```bash
python scripts/09_review_tests.py
```

That script re-derives all six pooled age-standardised rates from
`derived/deaths_by_geography_cause_year_age.csv` plus
`population_denominators_2020_2024.csv`, and reconciles the aggregate YPLL values against the
exact per-record ones in `results/premature_mortality_ypll.csv`.

## 5. What is deliberately not here

- Raw SIM microdata (downloaded at run time, `.gitignore`d).
- Any name, date of birth, address, CNS number, or health-facility identifier.
- Municipality-level counts for Joinville small enough to be re-identifying
  (the smallest published cell in the derived tables is an age group × year ×
  cause cell for the whole municipality).
