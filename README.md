# Missing Years — Premature mortality from breast and cervical cancer in Joinville, Brazil (2020–2024)

Preliminary evidence package for the **Missing Years** project (Cities Deliver).

This repository quantifies how many years of life women in Joinville lose to two
largely screen-detectable cancers, how that burden compares with Santa Catarina
and with Brazil, and where the losses are concentrated by age.

> **Addendum A** (§11) extends the premature-mortality analysis to four YPLL
> reference ages — 70, 75, **78** and 80 — and discusses the methodological
> suitability of a locally contextualised 78-year reference. No earlier result
> was altered.

---

## 1. Objectives

1. Estimate annual and pooled (2020–2024) female mortality rates for breast
   cancer (ICD-10 **C50**) and cervical cancer (ICD-10 **C53**) in Joinville.
2. Compare those rates with Santa Catarina and Brazil using **one identical
   methodology** (same case definition, same denominator construction, same
   age standard).
3. Quantify **premature mortality** — age at death, share of deaths before
   age 70, and **years of potential life lost (YPLL)**.
4. Describe **sociodemographic patterns** of the deaths and state clearly
   which patterns are interpretable and which are artefacts.
5. Produce four publication-quality figures and a fully reproducible pipeline.

---

## 2. Key findings (verified numbers)

All rates are **per 100,000 women**, directly age-standardised to the
**WHO 2000 world standard population**, with 95% confidence intervals.

### 2.1 Pooled 2020–2024

| Cause | Geography | Deaths | Crude rate | Age-standardised rate (95% CI) | Ratio vs Brazil |
|---|---|---:|---:|---|---:|
| Breast (C50) | **Joinville** | 342 | 21.82 | **17.29** (15.45–19.13) | **1.25** |
| Breast (C50) | Santa Catarina | 3,755 | 19.45 | 14.75 (14.27–15.22) | 1.07 |
| Breast (C50) | Brazil | 96,081 | 18.38 | 13.80 (13.71–13.88) | 1.00 |
| Cervical (C53) | **Joinville** | 92 | 5.87 | **4.75** (3.78–5.72) | 0.90 |
| Cervical (C53) | Santa Catarina | 1,209 | 6.26 | 4.96 (4.68–5.24) | 0.94 |
| Cervical (C53) | Brazil | 34,918 | 6.68 | 5.30 (5.25–5.36) | 1.00 |

**Joinville's breast cancer mortality is 25% above the national rate** and 17%
above the state rate; the confidence interval does not overlap the state or
national intervals. Applying Brazil's age-specific breast cancer rates to
Joinville's population would have produced **271 expected deaths**; Joinville
recorded **342**, i.e. roughly **71 excess deaths** over five years (+26%).

For cervical cancer the pattern **reverses**: Joinville sits ~10% *below* the
national rate (92 observed vs 102 expected), consistent with better screening
coverage in a high-income southern municipality.

### 2.2 Time trends (age-standardised, annual)

Breast cancer mortality is **rising** in all three geographies. Joinville:
16.85 → 17.44 → 20.47 → 16.04 → 15.70 (2020→2024). Santa Catarina rose from
13.64 to 16.01 and Brazil from 12.98 to 14.79. Joinville's 2022 peak is based
on 80 deaths and should be read as noise around a flat-to-declining recent
trend rather than a genuine spike.

Cervical cancer mortality rose in Santa Catarina (4.41 → 5.36) and Brazil
(5.07 → 5.62). Joinville's series (2.63, 5.18, 5.18, 4.12, 6.52) is based on
10–26 deaths per year and is **too unstable to support a trend claim**.

### 2.3 Premature mortality and YPLL

**Method — stated explicitly.** YPLL is computed on individual records as

$$\mathrm{YPLL}_{70} = \sum_{i} \max(0,\; 70 - a_i)$$

where $a_i$ is the **completed age at death in years**, taken from the SIM
`IDADE` field (unit digit 4 = years, 5 = 100+). The **reference age is 70 years**
(unmatched YPLL, no discounting, no age weighting). YPLL-75 is reported as a
sensitivity analysis in `results/premature_mortality_ypll.csv`. This is the
classic fixed-reference-age YPLL and is *not* the same as YLL computed against
a period life table — see Limitations.

| Cause | Geography | Deaths | Median age at death | % deaths <70 y | YPLL-70 (years) | YPLL-70 per 1,000 women |
|---|---|---:|---:|---:|---:|---:|
| Breast | **Joinville** | 342 | 60.0 | 67.3% | **3,914** | 2.50 |
| Breast | Santa Catarina | 3,755 | 62.0 | 66.6% | 40,313 | 2.09 |
| Breast | Brazil | 96,081 | 62.0 | 66.1% | 1,033,666 | 1.98 |
| Cervical | **Joinville** | 92 | 54.0 | **82.6%** | **1,517** | 0.97 |
| Cervical | Santa Catarina | 1,209 | 55.0 | 79.1% | 19,420 | 1.01 |
| Cervical | Brazil | 34,918 | 56.0 | 76.9% | 541,858 | 1.04 |
| **Both** | **Joinville** | **434** | **58.0** | **70.5%** | **5,431** | **3.47** |

Headline: **Joinville lost 5,431 years of potential life before age 70** to
these two cancers in five years — about **1,086 years per year**, or
**3.47 years per 1,000 women per year**. Breast cancer contributes 72% of the
total and cervical cancer the remaining 28%.

Cervical cancer carries a **disproportionate premature burden**: it accounts
for only 21% of the 434 deaths but for 82.6% of its deaths occurring before
age 70, and 37.0% before age 50. Each cervical cancer death costs on average
**16.5 YPLL** against **11.4** for breast cancer.

### 2.4 Sociodemographic patterns — with an explicit caution

Among Joinville's 434 deaths: 90.6% White, 5.1% Brown/Mixed, 3.9% Black.
Black and Brown/Mixed women died **~2.5–3 years younger** than White women
(median 57.0 and 56.5 vs 59.0 years); the same gap appears across Santa
Catarina (57.0 vs 61.0). The Brown/Mixed group also shows a much higher
cervical-to-breast mortality ratio (8 cervical vs 14 breast, a ratio of 0.57)
than the White group (78 vs 315, ratio 0.25) — a signal consistent with later
diagnosis, but based on very small numbers.

> **Do not read the education gradient as socioeconomic inequality.**
> In Joinville the median age at death *falls* monotonically as education rises
> (0 years: 81.5 y; 1–3 y: 70.5 y; 8–11 y: 51.0 y; 12+ y: 51.0 y), and 91.5% of
> deaths with 12+ years of schooling occur before age 70. This is a **birth-cohort
> artefact**, not an SES effect: mean year of birth rises from 1943.6 (0 years of
> schooling) to 1970.3 (12+ years) — a 27-year span. Brazilian educational
> attainment expanded enormously across those cohorts, so older women dying of
> these cancers were educated in an era of near-universal low schooling.
> Any education-based inequality analysis on SIM requires cohort adjustment.
> See `results/inequality_descriptives_joinville.csv`.

---

## 3. Data sources

| Source | Content | Access | Licence |
|---|---|---|---|
| **SIM** — Sistema de Informação sobre Mortalidade (DATASUS / Ministério da Saúde) | Individual death records, ICD-10 underlying cause (`CAUSABAS`), age (`IDADE`), sex, municipality of residence (`CODMUNRES`), race, education | `pysus` (PySUS) per UF × year, free | Open data (Ministry of Health) |
| **IBGE — Censo 2022**, SIDRA table 9514 | Female population by 5-year age group, municipality / state / country | SIDRA API, no key | Open data |
| **IBGE — Censo 2010**, SIDRA table 202 | Total population, for intercensal growth | SIDRA API, no key | Open data |

**Case definition.** Underlying cause (`CAUSABAS`) in C50* (breast) and C53*
(cervix uteri). Residents only — deaths are allocated by `CODMUNRES`
(municipality of residence, not of occurrence), so referrals to Joinville's
hospitals do not inflate the numerator. Restricted to `SEXO == 2` (female).
C55 (uterus, part unspecified) is analysed **only** as a sensitivity check.

**Analytic extract.** 140,264 female C50/C53/C55 death records across 27
federal units × 2020–2024, reduced to a compact de-identified table
(no name, no date of birth, no CNS, no address) that is **not redistributed**;
only aggregates are committed.

---

## 4. Methodology and assumptions

### 4.1 Denominators — the most important decision here

The denominator is **not** taken from the annual IBGE population-estimate series,
because that series is internally inconsistent across the period: SIDRA table
6579 carries *pre-census* projections (2020: 211,755,692; 2021: 213,317,639),
then the 2022 Census count (203,080,756), then resumes at 212,583,750 in 2024 —
about 4.7% above the census for a country growing ~0.5%/yr. Plugging that into
a 2020–2024 series would manufacture a spurious ~5% drop in rates between 2022
and 2023. (This also means the widely-circulated municipal 2024 estimates —
Joinville 654,888; SC 8,058,441 — are not census-consistent.)

Denominators are therefore built as:

$$P_{g,a}(t) = P_{g,a}(2022) \times (1 + r_g)^{\,t-2022}$$

where $P_{g,a}(2022)$ is the Censo 2022 female population in age group $a$,
and $r_g$ is the geometric intercensal growth rate from Censo 2010 to Censo
2022 for geography $g$:

| Geography | 2010 | 2022 | Intercensal growth |
|---|---:|---:|---:|
| Joinville | 515,288 | 616,317 | **1.503%/yr** |
| Santa Catarina | 6,248,436 | 7,610,361 | 1.657%/yr |
| Brazil | 190,755,799 | 203,080,756 | 0.523%/yr |

This holds the **2022 age×sex structure fixed** and scales it. Assumption:
the age composition within each geography changed little over five years.
Because the same rule is applied to Joinville, Santa Catarina and Brazil, the
**comparison between them is unaffected** by this assumption; only the level of
each annual rate could shift slightly.

Denominator check: the 18 age groups sum exactly to the published female totals
(Joinville 313,326; Santa Catarina 3,859,258; Brazil 104,548,325).

### 4.2 Age standardisation

Direct standardisation to the WHO 2000 world standard population (Ahmad et al.),
5-year age groups 0–4 … 85+, with the 85+ group open-ended. Weights are
normalised to sum to 1, so the published ASR is independent of the arbitrary
scale of the standard. 95% CIs use the Fay-style Poisson variance

$$\operatorname{Var}(\mathrm{ASR}) = \frac{\sum_i w_i^2 \, d_i / p_i^2}{\left(\sum_i w_i\right)^2}$$

### 4.3 Premature mortality

Reference age **70 years**, unmatched, undiscounted, unweighted (see §2.3).
YPLL-75 as sensitivity. Deaths with unknown age (5 of 130,999 in the breast and
cervical series, 0.004%) are excluded from age-based statistics but retained in
death counts and in the ASR via the age-group assignment.

### 4.4 Documented assumptions

1. C50/C53 as underlying cause reliably identifies these cancers; no
   multiple-cause (`LINHAII`) reassignment was attempted.
2. C55 is not folded into C53. Its mortality is low and declining in all three
   geographies (Joinville ASR 1.01, SC 1.08, Brazil 1.32), so reclassifying it
   would not change any conclusion.
3. Fixed 2022 age structure with intercensal growth (§4.1).
4. SIM 2024 records are treated as final. Preliminary-vintage records may still
   be revised upward; if so, 2024 rates are slightly understated uniformly across
   geographies.
5. Deaths are assigned by residence, not occurrence.
6. No small-number suppression is applied — Joinville's cervical series is small
   and is reported with CIs throughout.

---

## 5. Results files

```
results/
├── rates_annual_long.csv            # annual + pooled, crude + ASR + CI, all geographies
├── rates_pooled_2020_2024.csv       # pooled headline table with rate ratios
├── premature_mortality_ypll.csv     # age at death, %<70, YPLL-70 and YPLL-75
├── inequality_descriptives_joinville.csv  # race / education descriptives (+ cohort caveat)
├── verification_log.txt             # output of the consistency audit
│                                    # ── Addendum A (step 7-8) ──
├── ypll_reference_age_sensitivity.csv    # YPLL for R = 70/75/78/80, all geographies × causes
├── ypll_joinville_reference_ages.csv     # Joinville focus, wide format
├── ypll_reference_age_diagnostics.csv    # validation vs microdata, 78.34→78 rounding, C55 sensitivity
├── ypll_reference_age_methodology.md     # why 78 is and is not a suitable reference age
└── verification_log_ypll.txt             # output of the Addendum A consistency audit
```

Figures (`figures/`, 300 dpi PNG):

| File | Content |
|---|---|
| `fig1_asr_trends.png` | Annual age-standardised rates with 95% CI bands, breast + cervical, three geographies |
| `fig2_age_specific.png` | Age-specific mortality by 5-year age group (log scale), Joinville vs Brazil |
| `fig3_age_at_death.png` | Age-at-death distribution and % premature (<70) |
| `fig4_ypll.png` | YPLL-70 per 1,000 women by geography, and Joinville's YPLL by age band |
| `fig5_ypll_reference_ages.png` | **Addendum A** — Joinville's YPLL at R = 70/75/78/80 (stacked by cause) and the stability of the Joinville/Brazil ratio across reference ages |

---

## 6. Reproducing the analysis

```bash
git clone https://github.com/joyfigueiro/missing-years-joinville.git
cd missing-years-joinville
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python scripts/run_all.py          # full pipeline (downloads SIM, ~130 files)
# or, if you already have the extract:
python scripts/run_all.py --no-fetch
```

Individual steps:

| Script | Purpose |
|---|---|
| `scripts/01_fetch_sim.py` | Download SIM 27 UF × 2020–2024, extract female C50/C53/C55 |
| `scripts/02_fetch_population.py` | IBGE Censo 2022 (age×sex) + Censo 2010 totals from SIDRA |
| `scripts/03_rates.py` | Denominators, crude + age-standardised rates, CIs |
| `scripts/04_premature_ypll.py` | Age at death, YPLL, sociodemographic descriptives |
| `scripts/05_figures.py` | The four figures |
| `scripts/06_verify.py` | Consistency audit (exits non-zero on failure) |
| `scripts/07_ypll_reference_ages.py` | **Addendum A** — YPLL at R = 70/75/78/80 + `fig5` (needs no microdata) |
| `scripts/08_verify_ypll_reference_ages.py` | **Addendum A** audit: independent re-derivation + file integrity |

Requires Python ≥ 3.10. `06_verify.py` re-derives every headline number from
the primary extract and is run automatically at the end of `run_all.py`.

---

## 7. Limitations

1. **Ecological design.** Municipality-level inference; no individual-level
   exposure, screening history, stage at diagnosis or treatment data.
2. **No staging or screening data.** The excess breast cancer mortality in
   Joinville cannot be decomposed into incidence vs. survival without a cancer
   registry. Joinville's higher rate plausibly reflects both higher incidence
   (affluent, ageing, high-HDI southern city) and, possibly, detection patterns.
   This is the single most important open question for the full Missing Years study.
3. **Small numbers.** 92 cervical deaths across five years in Joinville; annual
   cervical estimates carry very wide CIs and no trend should be claimed.
4. **YPLL ≠ YLL.** The fixed 70-year reference age is not a life-table
   expectation of life. Because life expectancy at birth for women in Santa
   Catarina is around 82–83 years, YPLL-70 *understates* the true years of life
   lost; the ranking between causes and geographies is unaffected.
   The magnitude of this effect and the behaviour of the metric across
   reference ages 70–80 are quantified in **Addendum A** (§11).
5. **Race-specific rates were not computed.** Race-specific denominators
   (Censo 2022 by age × race) could not be retrieved reliably; race findings are
   therefore descriptive composition and age at death, not rates. Race in SIM is
   also subject to misclassification.
6. **Education is unusable without cohort adjustment** (§2.4). This is a
   substantive methodological finding, not merely a caveat.
7. **Cause-of-death quality.** Ill-defined or unassigned gynaecological causes
   are not redistributed; garbage-coding differs between municipalities.
8. **Population structure held constant.** See §4.1.

---

## 8. Ethics and data protection

No identifiable, confidential or restricted data is included. Only aggregate
counts and derived rates are committed. The raw SIM microdata is downloaded at
run time by the user and excluded via `.gitignore`. SIM is public open data
published by the Brazilian Ministry of Health; the extract used here contains no
names, dates of birth, addresses, CNS numbers or facility identifiers.

---

## 9. How to cite

> Braga, J. (2026). *Missing Years — Premature mortality from breast and cervical
> cancer in Joinville, Brazil, 2020–2024.* GitHub repository,
> `missing-years-joinville`. Prepared as preliminary evidence for the Missing
> Years project (Cities Deliver).

---

## 10. Repository layout

```
missing-years-joinville/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md                                  # provenance, licences, dictionary
│   ├── census_2022_female_population_by_age.csv
│   ├── census_2010_population.csv
│   ├── population_denominators_2020_2024.csv
│   └── derived/
│       └── deaths_by_geography_cause_year_age.csv # aggregate counts only
├── scripts/
│   ├── common.py
│   ├── 01_fetch_sim.py … 08_verify_ypll_reference_ages.py
│   └── run_all.py
├── results/
└── figures/
```

---

## 11. Addendum A — YPLL reference-age sensitivity (70 / 75 / 78 / 80)

*Added as an extension. Every result in §2 and `results/premature_mortality_ypll.csv`
is preserved unchanged.*

### 11.1 What was done

The premature-mortality analysis in §2.3 uses a single reference age of 70.
This addendum recomputes YPLL for four reference ages — **70, 75, 78 and
80** — and adds **78 years** as a *locally contextualised* reference, derived
from the **Atlas of Human Development in Brazil** estimate of life expectancy at
birth for Joinville in 2010 (**78.34 years**).

$$\mathrm{YPLL}_R = \sum_{i} \max\left(0,\; R - a_i\right)$$

Because the repository publishes only aggregated deaths, YPLL is estimated from
the 5-year age-group table under a **uniform within-age-group distribution of
ages** (exact for bins entirely below $R$; the only bin that straddles $R = 78$
is 75–79). No discounting, no age weighting. The approximation is **validated
against the per-record microdata** from step 4: it reproduces YPLL-70 and
YPLL-75 to within **0.2–0.7 %**, with a small systematic positive bias:

| Cause | $R$ | Age-group estimate | Per-record (microdata) | Difference |
|---|---:|---:|---:|---:|
| Breast | 70 | 3,925 | 3,914 | +11 (+0.28 %) |
| Breast | 75 | 5,183 | 5,173 | +10 (+0.19 %) |
| Cervical | 70 | 1,528 | 1,517 | +11 (+0.73 %) |
| Cervical | 75 | 1,926 | 1,914 | +12 (+0.63 %) |
| Both | 70 | 5,453 | 5,431 | +22 (+0.41 %) |
| Both | 75 | 7,109 | 7,087 | +22 (+0.31 %) |

The **previously reported YPLL-70 of 5,431 years is therefore reproduced**
(5,453 from aggregates, +0.41 %), confirming that the published results are
internally consistent and re-derivable from what is committed to this repository.

### 11.2 Results — Joinville, 2020–2024

| $R$ | Breast YPLL | Cervical YPLL | **Combined YPLL** | Combined per 1,000 women | Combined per death | % breast deaths $<R$ | % cervical deaths $<R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **70** | 3,925 | 1,528 | **5,453** | 3.48 | 12.56 | 67.3 | 82.6 |
| 75 | 5,183 | 1,926 | **7,109** | 4.54 | 16.38 | 77.8 | 89.1 |
| **78** | 6,010 | 2,178 | **8,188** | 5.23 | 18.87 | 82.0 | 92.4 |
| 80 | 6,585 | 2,351 | **8,936** | 5.70 | 20.59 | 84.8 | 94.6 |

Annualised, the combined burden ranges from **1,091 years per year** at $R=70$
to **1,638 years per year** at $R=78$. Per death, cervical cancer always costs
more life than breast cancer (16.6 vs 11.5 years at $R=70$; 23.7 vs 17.6 at
$R=78$) — the cervical burden is smaller in volume but more premature in every
specification.

### 11.3 What the reference age does and does not change

**It changes the level.** Moving from 70 to 78 adds **+50 %** to the combined
total — +53 % for breast, +43 % for cervical, because breast deaths cluster in
the 55–74 ages that a higher reference sweeps in.

**It does not change the geographic comparison.** YPLL per 1,000 women, ratio
against Brazil:

| Cause / comparison | $R=70$ | $R=75$ | $R=78$ | $R=80$ |
|---|---:|---:|---:|---:|
| Breast — Joinville / Brazil | **1.261** | 1.249 | 1.244 | 1.240 |
| Cervical — Joinville / Brazil | **0.939** | 0.937 | 0.935 | 0.934 |
| Breast — Santa Catarina / Brazil | 1.055 | 1.057 | 1.058 | 1.059 |
| Cervical — Santa Catarina / Brazil | 0.974 | 0.972 | 0.971 | 0.970 |

The ratios move by **less than 2 %** across a ten-year span of reference ages.
Joinville's breast cancer excess (~24–26 %) and cervical cancer deficit (~6 %)
are properties of the mortality data, not artefacts of the metric. Note that the
YPLL-based cervical ratio (0.934) is closer to parity than the age-standardised
rate ratio (0.895), because Joinville's cervical deaths occur at younger ages
than the national average — fewer deaths, each one costlier.

### 11.4 Is 78 a suitable local reference? — summary

The full argument is in **`results/ypll_reference_age_methodology.md`**. Short
version:

*In favour.* A reference tied to the life expectancy a Joinville resident could
actually expect reframes the metric correctly — *how many years of an ordinary
local life did this death remove* — and it is communicable in a way that
"YPLL-70 per 100,000" is not. That is a real advantage for the Missing Years
narrative.

*Against, and why it is not the primary metric.*

1. **Both-sex benchmark on female deaths.** 78.34 is life expectancy at birth
   for both sexes; female life expectancy is several years higher. Using it
   **understates** female premature mortality.
2. **Stale anchor.** 78.34 refers to 2010 and is applied to 2020–2024 deaths.
   Secular gains over the decade make it **conservative**.
3. **Life expectancy at birth is the wrong quantity for adult cancer.** It is
   dominated by infant mortality. The correct benchmark is remaining life
   expectancy at the age of death ($e_x$): a 60-year-old woman in Santa Catarina
   faces roughly 24 further years, i.e. an expected death age near 84, not 78.
   This is the most serious objection, and the reason WHO/GBD use life-table
   YLL rather than fixed-reference YPLL for cause-specific burden.
4. **The municipal figure is derived, not locally estimated.** Atlas Brasil
   combines census information with IBGE state-level life tables; 78.34 is a
   municipality-level estimate, not Joinville's own life table, and carries no
   published confidence interval.
5. **Comparability.** A fixed-reference YPLL is only comparable to another
   YPLL with the same reference age; 78 must never be silently compared with
   literature using 70, 75 or life-table YLL.
6. **Rounding.** 78.34 → 78 discards 0.34 years per death below the reference:
   +97 years for breast (+1.6 %), +29 for cervical (+1.3 %). Declared, not
   corrected — the figures here are computed at exactly 78.

**Recommendation.** Report **YPLL-70 as the primary metric** (comparability,
continuity with §2) and **YPLL-78 as the Missing Years headline** (local
contextualisation, always quoted with its reference age). The next methodological
step is **SEYLL** based on remaining life expectancy from a Santa Catarina
period life table, or GBD YLL for international comparison.

### 11.5 Deliverables of this addendum

| File | Content |
|---|---|
| `figures/fig5_ypll_reference_ages.png` | Panel A: Joinville's YPLL at R = 70/75/78/80, stacked by cause. Panel B: stability of the Joinville/Brazil ratio across reference ages |
| `results/ypll_reference_age_sensitivity.csv` | All 36 cells: geography × cause × reference age |
| `results/ypll_joinville_reference_ages.csv` | Joinville focus, wide format |
| `results/ypll_reference_age_diagnostics.csv` | Validation, 78.34→78 rounding, C55 sensitivity |
| `results/ypll_reference_age_methodology.md` | Full methodological note |
| `results/verification_log_ypll.txt` | 21-check audit — all passed |

C55 (uterus, part unspecified) remains excluded, consistent with §4.4.
Including it would raise Joinville from 434 to 454 deaths and the combined
YPLL-78 from 8,188 to 8,489 years (+3.7 %).
