# Missing Years

### Premature mortality from breast and cervical cancer in Joinville, Brazil — 2020–2024

**Preliminary evidence package for the *Missing Years* project, submitted to Cities Deliver.**

[![Status](https://img.shields.io/badge/status-preliminary%20evidence-593153)](#limitations)
[![Data](https://img.shields.io/badge/data-public%20%2F%20aggregate%20only-2A9A8C)](#ethics-and-data-protection)
[![Reproduce](https://img.shields.io/badge/pipeline-runs%20from%20scratch-D8618A)](#reproducing-the-analysis)

---

## Executive summary

**The question.** When a woman dies of breast or cervical cancer in Joinville, Brazil, how many
years of life are removed — and is Joinville losing more of them than it should?

**The headline.** Between 2020 and 2024, **434 women** in Joinville died of these two cancers.
Because most of them died young, those deaths cost **5,431 years of potential life lost before
age 70** — roughly **1,086 years in every single year** — the equivalent of more than one woman's entire lifetime
every month. Just over 70% of these women died before turning 70.

![Missing Years headline](figures/fig6_headline_ypll.png)

**The finding that matters.** Joinville's **breast cancer** mortality is **25% above the Brazilian
rate** (age-standardised 17.29 vs 13.80 per 100,000 women; rate ratio 1.25, 95% CI 1.13–1.39,
p < 0.0001) and **17% above the state of Santa Catarina** (rate ratio 1.17, 95% CI 1.05–1.31,
p = 0.005). At Brazil's age-specific rates Joinville would have recorded 271 breast cancer deaths;
it recorded 342 — **about 71 excess deaths in five years**.

**The finding that does not hold up, and we say so.** For **cervical cancer**, Joinville's rate is
about 10% *below* the national rate (SMR 0.90), but with 92 deaths over five years that difference
is **not statistically distinguishable from zero** (95% CI 0.73–1.11, p = 0.29). It is a point
estimate, not a result. Any story about screening performance in Joinville would need screening
data, which this analysis does not have.

**What this is.** An AI-orchestrated epidemiological investigation — the analytical work was
requested in natural language, executed by generated code, and verified by an independent
consistency audit. It is a demonstration of a workflow, not a validation of AI performance and not
evidence of clinical effectiveness. See [What EpidBot did](#what-epidbot-did-in-this-investigation).

---

## What changed in this revision

This repository was revised in November 2026 following an internal scientific and editorial review.
Every previously published number was re-derived from the committed data and **all four headline
results carried into the grant application were confirmed unchanged**:

| Grant application statement | Status | Verified value |
|---|---|---|
| YPLL reference age 70 | ✅ unchanged | 70 years |
| 5,431 years of potential life lost, 2020–2024 | ✅ **confirmed** | 5,431 (exact, per-record) |
| More than 70% of deaths before age 70 | ✅ **confirmed** for the two cancers **combined** | 70.5% (breast alone: 67.3%) |
| Breast mortality ~25% above Brazil | ✅ **confirmed** | +25.3% (RR 1.25) |
| Breast mortality ~17% above Santa Catarina | ✅ **confirmed** | +17.2% (RR 1.17, p = 0.005) |

Five interpretive errors were corrected, and they are documented in full — with the original
wording, the reason it was wrong, and what replaced it — in **[`REVIEW_2026-11.md`](REVIEW_2026-11.md)**.
In brief:

1. **Statistical significance was inferred from overlap of confidence intervals.** Replaced with
   formal rate-ratio tests and indirect standardisation. This *confirmed* the breast cancer finding
   and *overturned* the cervical cancer one.
2. **A rising breast cancer trend was attributed to all three geographies.** Joinville's series is
   flat (APC −2.2%/yr, p = 0.61); only Santa Catarina and Brazil rise.
3. **A cervical cancer deficit was interpreted as evidence of better screening.** The difference is
   not statistically significant; the screening reading is now labelled a hypothesis.
4. **A YPLL rate was mislabelled by a factor of five** ("3.47 years per 1,000 women per year"
   should be 0.69 per 1,000 women per year, or 3.47 per 1,000 women over the five years).
5. **Exact and approximate YPLL calculations were presented in tables that looked interchangeable.**
   They are now explicitly separated and reconciled.

No analysis, result file or figure from earlier versions was deleted, overwritten or recomputed.

---

## Why years of potential life lost

Counting deaths treats a woman who dies at 44 and a woman who dies at 89 as one event each. They
are not. **Years of potential life lost (YPLL)** counts the years a death removed, and it is the
metric that makes prevention of *premature* death visible:

$$\mathrm{YPLL}_{R} = \sum_{i=1}^{N} \max\left(0,\; R - a_i\right)$$

where $a_i$ is the completed age at death and $R$ is a reference age (here **70 years**).

Three reasons this matters for Missing Years:

- Cancer is the leading cause of premature death among Brazilian women, and both breast and
  cervical cancer are **screen-detectable**. A death at 48 from either is, in principle, an
  avoidable one.
- YPLL makes the two cancers comparable on the same scale. Cervical cancer is only 21% of the
  deaths here but 28% of the lost years, because it kills younger — and it is the cancer with the
  clearer prevention pathway.
- It translates directly into the lived experience of a city: 5,431 years is not a rate, it is
  thousands of individual women, each missing decades.

The reference age of 70 is the conventional fixed-reference choice. Because it is a choice, the
sensitivity of every conclusion to that choice was tested at 70, 75, 78 and 80 — see
[Addendum A](#addendum-a--ypll-reference-age-sensitivity-70--75--78--80).

---

## Why Joinville

Joinville is a large industrial municipality in Santa Catarina, southern Brazil — **616,317
residents at the 2022 Census, of whom 313,326 are women** — and the most populous city in the state.

It was selected for four reasons:

1. **It is big enough to measure.** 342 breast and 92 cervical cancer deaths over five years
   supports age-standardised rates with usable precision, which is not true of most Brazilian
   municipalities.
2. **It is a hard test case for the "it's just poverty" explanation.** Joinville has among the
   highest life expectancy in Brazil (78.3 years in 2010, Atlas of Human Development). If a
   high-income southern city still loses this many years to two screen-detectable cancers, the
   problem is not simply deprivation — which is precisely the argument Missing Years needs to make
   to a global audience.
3. **It is comparable.** The same pipeline runs on Santa Catarina and Brazil with an identical case
   definition, identical denominators and an identical age standard, so Joinville's number can be
   placed in context rather than quoted in isolation.
4. **It is reproducible elsewhere.** Nothing in the code is Joinville-specific except one
   municipality code. Any Brazilian municipality with SIM data can be substituted.

---

## Key findings

All rates are **per 100,000 women**, directly age-standardised to the **WHO 2000 world standard
population**, with 95% confidence intervals, pooled over 2020–2024 unless stated.

### 1. Breast cancer: a real and sizeable excess

| Geography | Deaths | Crude rate | Age-standardised rate (95% CI) | vs Brazil |
|---|---:|---:|---|---:|
| **Joinville** | 342 | 21.82 | **17.29** (15.45–19.13) | **1.25** |
| Santa Catarina | 3,755 | 19.45 | 14.75 (14.27–15.22) | 1.07 |
| Brazil | 96,081 | 18.38 | 13.80 (13.71–13.88) | 1.00 |

**Formal tests** (log rate-ratio $z$-tests, not interval overlap):

| Contrast | Rate ratio (95% CI) | p |
|---|---|---:|
| Joinville vs Santa Catarina | 1.17 (1.05–1.31) | 0.005 |
| Joinville vs Brazil | 1.25 (1.13–1.39) | < 0.0001 |

**Indirect standardisation** against Brazil's age-specific rates: Joinville recorded **342 deaths
where 271 were expected** — an SMR of 1.26 (95% CI 1.13–1.40), about **71 excess deaths**. Santa
Catarina is also elevated (SMR 1.07, 95% CI 1.04–1.11), so part of Joinville's excess is regional
rather than municipal; about two-thirds of it is not.

> **A note on how this is tested.** An earlier version of this README supported the claim by
> noting that the confidence intervals "do not overlap". That reasoning is invalid: comparing two
> intervals is not a hypothesis test, and the correct variance is that of the *ratio*, not of each
> estimate. (For the record, the pooled intervals do not in fact overlap — Joinville's lower bound
> of 15.45 sits 0.23 per 100,000 above Santa Catarina's upper bound of 15.22 — but that margin is
> fragile and the argument was wrong regardless.) The table above replaces it. The breast cancer
> conclusion survives the stricter test.

### 2. Cervical cancer: a point estimate, not a finding

| Geography | Deaths | Crude rate | Age-standardised rate (95% CI) | vs Brazil |
|---|---:|---:|---|---:|
| Joinville | 92 | 5.87 | 4.75 (3.78–5.72) | 0.90 |
| Santa Catarina | 1,209 | 6.26 | 4.96 (4.68–5.24) | 0.94 |
| Brazil | 34,918 | 6.68 | 5.30 (5.25–5.36) | 1.00 |

Joinville recorded **92 cervical cancer deaths where 102 were expected** at Brazil's age-specific
rates — an SMR of 0.90, nominally 10% below the national rate.

| Contrast | Rate ratio (95% CI) | p |
|---|---|---:|
| Joinville vs Santa Catarina | 0.96 (0.77–1.18) | 0.69 |
| Joinville vs Brazil | 0.89 (0.73–1.10) | 0.29 |

**This is not a statistically detectable difference.** With 92 deaths the confidence interval
comfortably includes parity. Santa Catarina, on far larger numbers, *does* sit modestly below Brazil
(SMR 0.94, 95% CI 0.88–0.99).

> **Observed:** Joinville's cervical cancer mortality point estimate is below the state and
> national rates, but cannot be distinguished from them.
> **Hypothesis (untested here):** this would be consistent with comparatively good cervical
> screening coverage in a high-income southern municipality. Testing it requires screening
> coverage, stage-at-diagnosis and HPV vaccination data, none of which are in this repository.
> We do not claim it.

### 3. Premature mortality and YPLL — 5,431 years

**Method, stated explicitly.** Computed on individual SIM death records, not on aggregated age
groups:

$$\mathrm{YPLL}_{70} = \sum_{i} \max(0,\; 70 - a_i)$$

Unmatched, undiscounted, unweighted, no age weighting, no upper cut-off beyond the reference age.
Completed age at death from the SIM `IDADE` field. This is the classic fixed-reference YPLL — it is
**not** YLL computed against a period life table (see [Limitations](#limitations)).

| Cause | Deaths | Median age at death | % before 70 | YPLL-70 (years) | YPLL-70 per 1,000 women (5 years) |
|---|---:|---:|---:|---:|---:|
| Breast | 342 | 60.0 | 67.3% | **3,914** | 2.50 |
| Cervical | 92 | 54.0 | **82.6%** | **1,517** | 0.97 |
| **Both** | **434** | **58.0** | **70.5%** | **5,431** | **3.47** |

- **5,431 years**, or **1,086 years per year**, or **0.69 years per 1,000 women per year**.
- Breast cancer contributes **72%** of the lost years, cervical cancer **28%**.
- **Cervical cancer is more premature at every specification.** 82.6% of cervical deaths occur
  before age 70 and 37.0% before age 50, against 67.3% and 23.1% for breast cancer. Each cervical
  death costs **16.5 years** on average against **11.4** for breast cancer.
- The ">70% before age 70" statement in the grant application is correct **for the two cancers
  combined** (70.5%). It is not true of breast cancer alone (67.3%). Please use the combined
  wording.

**Exact versus approximate.** The 5,431 figure is exact — computed record by record. Because the
per-record extract is not redistributed, reference ages of 78 and 80 can only be computed from the
published 5-year age-group table, under a uniform-within-bin assumption. That approximation is
validated against the exact values at the two reference ages where both exist: it is **+0.19% to
+0.73%** high. The two are never mixed in the same table without a label. See
[`results/ypll_exact_vs_approximate.csv`](results/ypll_exact_vs_approximate.csv).

### 4. Trends: Joinville is flat, while Brazil rises

Age-standardised rate, annual percentage change (APC) from a weighted log-linear fit:

| Cause | Joinville | Santa Catarina | Brazil |
|---|---|---|---|
| Breast | **−2.2%/yr** (−9.4 to +5.5), **p = 0.61** | +4.9%/yr (+3.1 to +6.7), p = 0.013 | +3.6%/yr (+2.8 to +4.5), p = 0.003 |
| Cervical | +14.5%/yr (−2.5 to +34.5), p = 0.20 | +5.3%/yr (+3.5 to +7.2), p = 0.010 | +2.9%/yr (+2.0 to +3.7), p = 0.007 |

**Joinville's breast cancer mortality shows no detectable trend over 2020–2024**; the earlier
statement that mortality was "rising in all three geographies" was wrong for Joinville. Santa
Catarina and Brazil are genuinely rising on these data.

Annual Joinville breast ASR: 16.85, 17.44, 20.47, 16.04, 15.70. The 2022 point (80 deaths) is a
local peak and should be read as noise.

**Joinville's cervical series cannot support a trend claim** at all: 2.63, 5.18, 5.18, 4.12, 6.52,
built on 10–26 deaths per year. The +14.5%/yr point estimate is driven almost entirely by the
10-death year of 2020 and should not be quoted.

**Has the breast cancer excess persisted?** It is present across the whole period but may be
narrowing: the annual SMR against Brazil runs 1.31, 1.32, 1.48, 1.13, 1.08, a trend of −5.2% per
year (95% CI −12.1 to +2.1, p = 0.16). **No statistically detectable change.** With five annual
points and 65–80 deaths per year, this series cannot distinguish a real convergence from noise —
which is an argument for revisiting the question with a longer period, not for a conclusion now.

### 5. Sociodemographic patterns — descriptive only, and weaker than they look

Among Joinville's 434 deaths, 90.6% were recorded as White, 5.1% Brown/Mixed and 3.9% Black.
Median age at death was 59.0 (White), 56.5 (Brown/Mixed) and 57.0 (Black) — a gap of **2.0–2.5
years**, not the 2.5–3 years stated earlier.

> **What this is and is not.** This is a description of the deaths, not a rate. Race-specific
> denominators (Censo 2022 by age × race) were not retrieved, so **no race-specific mortality rate
> is computed anywhere in this repository** and no racial inequality in risk can be inferred from
> these numbers. The counts are also small — 17 Black and 22 Brown/Mixed deaths across five years
> — and race in SIM is subject to misclassification. Age at death among people who died of a cancer
> is not the same quantity as cancer risk.

The education gradient, by contrast, is a genuine methodological trap rather than a finding:

> **Do not read the education gradient as socioeconomic inequality.** In Joinville median age at
> death *falls* as schooling rises (0 years: 81.5 y; 1–3 y: 70.5 y; 8–11 y: 51.0 y; 12+ y: 51.0 y),
> and 91.5% of deaths among women with 12+ years of schooling occur before 70. This is **birth-cohort
> confounding**: mean year of birth rises from 1943.6 (0 years) to 1970.3 (12+ years) — a 27-year
> span across which Brazilian educational attainment expanded enormously. Any education-based
> inequality analysis on SIM requires cohort adjustment first.

---

## Brazilian context: the institutions and systems behind these numbers

For reviewers outside Brazil.

| Term | What it is |
|---|---|
| **SUS** — *Sistema Único de Saúde* | Brazil's unified public health system, created by the 1988 Constitution and free at the point of use. Municipalities — including Joinville — are responsible for organising primary care, which is where cervical screening (Pap smears) and mammography referral begin. |
| **DATASUS** | The Ministry of Health's informatics department. It publishes the national health information systems as open data, free of charge, with no registration. |
| **SIM** — *Sistema de Informação sobre Mortalidade* | The national mortality information system. One record per death certificate, coded to ICD-10 underlying cause. **This is the numerator of every rate in this repository.** Public and open. |
| **IBGE** — *Instituto Brasileiro de Geografia e Estatística* | The national statistics office. Runs the decennial census; **this is the denominator** (Censo 2022, SIDRA tables 9514 and 202). |
| **SIDRA** | IBGE's public API for census tabulations. No key required. |
| **Censo 2022** | The most recent Brazilian census, whose municipal counts were published from 2023. It replaced a decade of projections and is the anchor for all population figures used here. |
| **CID-10 C50 / C53** | ICD-10 codes for malignant neoplasm of breast / of the cervix uteri. |
| **ICD-10 C55** | Malignant neoplasm of uterus, part unspecified. Analysed **only** as a sensitivity check, never folded into C53. |

A single feature of the Brazilian data landscape drives the methodology here: SIM is reliable and
open, but there is **no national population-based cancer registry** linked to it. Brazil therefore
knows how many women die of breast cancer and at what age, but not — in the general case — how many
were diagnosed, when, or at what stage. That is the boundary of what this analysis can say.

---

## What EpidBot did in this investigation

Missing Years is built on EpidBot, a natural-language platform for epidemiological analysis. This
repository is one of its worked examples. It is important to be precise about which parts of the
workflow the platform performed and which parts are proposed for the future.

### Capabilities demonstrated in this investigation

| Capability | Where it appears |
|---|---|
| **Natural-language epidemiological requests** | The entire specification was given in prose: study period, geographies, diseases, reference ages, comparisons. No SQL or modelling code was written by hand at the request level. |
| **Automated data retrieval and integration** | SIM mortality records pulled per federal unit and year; IBGE census tables pulled from SIDRA; the two sources joined on IBGE geography codes and ICD-10 causes. |
| **AI-generated analytical code** | Rate construction, direct and indirect age standardisation, YPLL, statistical tests and figures are all generated and version-controlled as ordinary readable Python. |
| **Statistical and epidemiological calculations** | Age-standardised rates with Fay-style variance, rate-ratio tests, SMRs with exact Poisson limits, trend models, YPLL at four reference ages. |
| **Scientific visualisation** | Six 300 dpi figures. |
| **Documentation and computational consistency checks** | Two verification suites that re-derive every headline number by independent code paths and exit non-zero on failure; the results are committed as logs. |

### Capabilities proposed for development — **not implemented, not validated**

Missing Years, as a project, aims to extend this into individual-level work. None of the following
exists in this repository, and none should be described as demonstrated:

- Reconstruction of individual healthcare trajectories across primary care, screening and
  treatment.
- Comparison of trajectories between women with different outcomes.
- Detailed territorial vulnerability assessment at sub-municipal level.
- Identification of potential care gaps among women who are still alive.
- Supervised municipal outreach and intervention workflows.
- Evaluation of service improvements and their economic impact.

What this repository supports is narrower and more defensible: **an aggregate mortality baseline
with a reproducible, auditable pipeline** — the "before" picture against which any future
trajectory work would be measured.

---

## Relation to Generalized Epidemic Intelligence (GEI)

Missing Years sits inside **Generalized Epidemic Intelligence (GEI)**, the framework EpidBot
implements: epidemic intelligence treated not as a single surveillance feed, but as a general
capacity to turn heterogeneous public data into decision-relevant, reproducible evidence — with
software agents orchestrating retrieval, analysis, verification and documentation.

The framework is described in:

> **EpidBot: A Natural Language Platform for Generalized Epidemic Intelligence**
> https://doi.org/10.64898/2026.06.18.26355985

A technological demonstration of EpidBot is available at:
**https://www.youtube.com/watch?v=iZ3AnjEzSRg**

This repository is the *applied* companion to that manuscript: a complete, bounded epidemiological
investigation, from natural-language request to published evidence, executed end to end and audited.

> **What this repository does not show.** It is a demonstration of an AI-orchestrated
> epidemiological investigation. It is **not** an independent validation of overall AI performance,
> not a benchmark against human analysts, and **not** evidence of clinical or programmatic
> effectiveness. The comparison that would support such claims — the same question put to
> independent expert analysts and to the platform, scored blind — has not been run.

---

## Data sources

| Source | Content | Access | Licence |
|---|---|---|---|
| **SIM** — DATASUS / Ministério da Saúde | Individual death records: ICD-10 underlying cause (`CAUSABAS`), age (`IDADE`), sex, municipality of residence (`CODMUNRES`), race (`RACACOR`), schooling (`ESC`) | `pysus` (PySUS), per UF × year | Open government data |
| **IBGE Censo 2022**, SIDRA table 9514 | Female resident population by 5-year age group, municipality / state / country | SIDRA API, no key | Open data |
| **IBGE Censo 2010**, SIDRA table 202 | Total resident population, for intercensal growth | SIDRA API, no key | Open data |
| **Atlas do Desenvolvimento Humano no Brasil** | Life expectancy at birth, Joinville, 2010 (78.34 years) — used only in Addendum A | Published indicator | Open data |

**Case definition.** Underlying cause (`CAUSABAS`) in **C50\*** (breast) or **C53\*** (cervix uteri);
`SEXO == 2` (female); allocated to the municipality of **residence** (`CODMUNRES`), not of
occurrence, so referrals to Joinville's hospitals do not inflate the numerator. Joinville =
`420910`.

**Analytic extract.** 140,264 female C50/C53/C55 death records across 27 federal units × 2020–2024,
reduced to a compact de-identified table (no name, no date of birth, no CNS number, no address).
That extract is **not redistributed**; only aggregates are committed. See
[`data/README.md`](data/README.md).

---

## Methodology and assumptions

### Denominators — the most consequential decision here

The denominator is **not** taken from the annual IBGE population-estimate series (SIDRA table
6579), because that series is internally inconsistent across this period. Brazil reads
211,755,692 (2020), 213,317,639 (2021), then the 2022 Census count of 203,080,756, then resumes the
old projection trajectory at 212,583,750 (2024) — a 4.7% jump for a country growing about 0.5% per
year. Using it would manufacture a spurious ~5% discontinuity in every rate series between 2022 and
2023.

Denominators are instead census-anchored:

$$P_{g,a}(t) = P_{g,a}(2022) \times (1 + r_g)^{\,t-2022}$$

with $r_g$ the geometric intercensal growth rate 2010→2022:

| Geography | 2010 | 2022 | Growth |
|---|---:|---:|---:|
| Joinville | 515,288 | 616,317 | **1.503%/yr** |
| Santa Catarina | 6,248,436 | 7,610,361 | 1.657%/yr |
| Brazil | 190,755,799 | 203,080,756 | 0.523%/yr |

**What this assumption can and cannot affect.** The 2022 age × sex structure is held fixed and
scaled. If Joinville's age structure actually aged faster than Santa Catarina's over 2020–2024 —
plausible, given differential growth — then Joinville's age-standardised rate is slightly
*understated* and its excess over Brazil slightly *conservative*. Because **the identical rule is
applied to all three geographies**, the comparison between them is internally consistent; only the
absolute level of each annual rate could shift. A denominator error common to all three would not
change the rate ratios at all. The one thing this construction cannot absorb is a municipality-specific
population shock (a boundary change, an industrial boom), and no such shock was identified here.

Denominator check: the 18 age groups sum exactly to the published female totals (Joinville
313,326; Santa Catarina 3,859,258; Brazil 104,548,325).

### Age standardisation

Direct standardisation to the WHO 2000 world standard population (Ahmad et al.), 5-year groups
0–4 … 85+ open-ended, weights normalised to sum to 1. Confidence intervals use the Fay-style
Poisson variance

$$\operatorname{Var}(\mathrm{ASR}) = \frac{\sum_i w_i^2 \, d_i / p_i^2}{\left(\sum_i w_i\right)^2}$$

### Inference

Geography contrasts use log rate-ratio $z$-tests,
$\operatorname{Var}(\log RR) = (SE_1/ASR_1)^2 + (SE_2/ASR_2)^2$, and indirect standardisation with
exact Poisson limits on the observed count. **Confidence-interval overlap is not used as a test
anywhere in this repository.**

**Overlapping geographies.** Joinville is inside Santa Catarina, which is inside Brazil, so the two
rates in every contrast share deaths and person-years. That variance expression is the one for
independent rates, and its use needs to be justified rather than assumed. `scripts/11_rate_ratio_overlap.py`
does two things. It states the direction of the error: positive covariance makes the true variance
*smaller* than the independence expression, so the published tests are **conservative** — a
significant difference stays significant. And it removes the overlap instead of modelling it, by
rebuilding each contrast against the **complement** of Joinville (`SC excluding Joinville`,
`Brazil excluding Joinville`), so the two rates compared have nothing in common. Result
(`results/rate_ratio_overlap_sensitivity.csv`):

| Contrast | As published (overlapping) | Against the complement | Shift | Conclusion |
|---|---|---|---|---|
| Breast, vs SC | 1.1725 (1.0492–1.3103), p = 0.0050 | 1.1902 (1.0645–1.3307), p = 0.0022 | +1.5 % | unchanged |
| Breast, vs Brazil | 1.2533 (1.1267–1.3943), p = 3.3 × 10⁻⁵ | 1.2542 (1.1275–1.3953), p = 3.1 × 10⁻⁵ | +0.07 % | unchanged |
| Cervix, vs SC | 0.9573 (0.7739–1.1840), p = 0.687 | 0.9539 (0.7707–1.1807), p = 0.665 | −0.4 % | unchanged |
| Cervix, vs Brazil | 0.8951 (0.7290–1.0989), p = 0.290 | 0.8948 (0.7288–1.0986), p = 0.288 | −0.03 % | unchanged |

The published table is left exactly as it was, because it is the table the manuscript cites. The
sensitivity shows the approximation moves no point estimate by more than 1.5 % and flips no
conclusion; the vs-SC breast contrast is the one that moves most, and it moves *away* from the null
because Joinville's own high rate is part of the SC comparator.

### Documented assumptions

1. C50/C53 as underlying cause reliably identifies these cancers; no multiple-cause (`LINHAII`)
   reassignment was attempted.
2. C55 is not folded into C53. Its mortality is low and declining in all three geographies
   (Joinville ASR 1.01, SC 1.08, Brazil 1.32) and reclassifying it changes no conclusion
   (+301 years on the YPLL-78 total, +3.7%).
3. Fixed 2022 age structure with intercensal growth (above).
4. SIM 2024 records are treated as final. If they are still revised upward, 2024 rates are slightly
   understated — uniformly across geographies.
5. Deaths are assigned by residence, not occurrence.
6. No small-number suppression is applied. Joinville's cervical series is small and is reported
   with confidence intervals throughout.
7. All rates are female-only; no both-sex denominators enter any calculation.

---

## Results files

```
results/
├── rates_annual_long.csv                    # annual + pooled, crude + ASR + CI, all geographies
├── rates_pooled_2020_2024.csv               # pooled headline table with rate ratios
├── premature_mortality_ypll.csv             # age at death, %<70, EXACT YPLL-70 / YPLL-75
├── inequality_descriptives_joinville.csv    # race / education descriptives (+ cohort caveat)
├── verification_log.txt                     # output of the step-6 audit (needs microdata)
│
├── rate_ratio_tests.csv                     # NEW  log rate-ratio z-tests, geography contrasts
├── smr_indirect_standardisation.csv         # NEW  observed vs expected deaths, SMR + exact CI
├── trend_tests.csv                          # NEW  annual percentage change, ASR and SMR
├── ypll_exact_vs_approximate.csv            # NEW  exact per-record vs aggregate YPLL, reconciled
├── verification_log_review.txt              # NEW  output of the review audit (runs on aggregates)
│
├── key_findings.md                          # one-page summary
├── ── Addendum A (steps 7-8) ──
├── ypll_reference_age_sensitivity.csv       # YPLL for R = 70/75/78/80, all geographies × causes
├── ypll_joinville_reference_ages.csv        # Joinville focus, wide format
├── ypll_reference_age_diagnostics.csv       # validation vs microdata, 78.34→78 rounding, C55
├── ypll_reference_age_methodology.md        # why 78 is and is not a suitable reference age
└── verification_log_ypll.txt                # output of the Addendum A audit
```

## Figures

All 300 dpi PNG, English labels, source attribution in the figure or caption.

| File | Content |
|---|---|
| `fig1_asr_trends.png` | Annual age-standardised rates with 95% CI bands, breast + cervical, three geographies |
| `fig2_age_specific.png` | Age-specific mortality by 5-year age group (log scale), Joinville vs Brazil |
| `fig3_age_at_death.png` | Age-at-death distribution and % premature (<70) |
| `fig4_ypll.png` | YPLL-70 per 1,000 women by geography; Joinville's YPLL by age band |
| `fig5_ypll_reference_ages.png` | Addendum A — YPLL at R = 70/75/78/80 and the stability of the Joinville/Brazil ratio |
| **`fig6_headline_ypll.png`** | **NEW** — the 5,431-year headline, Missing Years visual identity (pink / plum / teal) |

> **Palette note.** `fig6` uses the Missing Years brand palette. `fig1`–`fig5` retain an earlier
> red/orange/blue palette that is distinguishable under the common forms of colour-vision
> deficiency. Harmonising them across the set is a recommended follow-up; `fig2`–`fig4` require the
> SIM microdata to regenerate, which is why it was not done in this revision.

---

## Reproducing the analysis

```bash
git clone https://github.com/joyfigueiro/missing-years-joinville.git
cd missing-years-joinville
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python scripts/run_all.py          # full pipeline (downloads SIM, ~135 UF-year files)
```

Steps 7–10 run entirely on the committed aggregate tables and need **no** microdata, so a reviewer
can verify the statistical and YPLL claims immediately after cloning:

```bash
python scripts/07_ypll_reference_ages.py
python scripts/08_verify_ypll_reference_ages.py
python scripts/09_review_tests.py        # rate ratios, SMRs, trends, exact-vs-approx YPLL
python scripts/10_fig6_headline.py
python scripts/11_rate_ratio_overlap.py  # overlap-aware sensitivity of the rate-ratio tests
python scripts/12_small_cell_audit.py    # disclosure audit; exits 1 while a decision is open
```

| Script | Purpose |
|---|---|
| `01_fetch_sim.py` | Download SIM, 27 UF × 2020–2024; extract female C50/C53/C55 |
| `02_fetch_population.py` | IBGE Censo 2022 (age × sex) + Censo 2010 totals from SIDRA |
| `03_rates.py` | Denominators, crude + age-standardised rates, CIs |
| `04_premature_ypll.py` | Age at death, **exact** YPLL, sociodemographic descriptives |
| `05_figures.py` | Figures 1–4 |
| `06_verify.py` | Consistency audit on the microdata (exits non-zero on failure) |
| `07_ypll_reference_ages.py` | YPLL at R = 70/75/78/80 from aggregates; figure 5 |
| `08_verify_ypll_reference_ages.py` | Independent re-derivation of Addendum A |
| **`09_review_tests.py`** | **NEW** — rate-ratio tests, SMRs, trend tests, exact-vs-approximate YPLL, verification log |
| **`10_fig6_headline.py`** | **NEW** — the presentation headline figure |
| **`11_rate_ratio_overlap.py`** | **NEW** — rebuilds the geography contrasts against the complement of Joinville, removing the shared deaths and person-years (Methods > Inference) |
| **`12_small_cell_audit.py`** | **NEW** — small-cell disclosure audit; `--write-redacted` proposes a redacted copy without touching the original (Ethics) |

**Environment.** Python ≥ 3.10. Dependencies are pinned in `requirements.txt`. No random seeds are
needed: every calculation is deterministic and closed-form. No Monte Carlo, bootstrap or
simulation is used anywhere in this repository.

> **PySUS pin (resolved).** `01_fetch_sim.py` calls `pysus.online_data.SIM.download(uf, year)`,
> which is the PySUS 0.x interface and returns a local file path. `requirements.txt` used to declare
> `pysus>=1.0`, which contradicted the code; it now declares `pysus>=0.2,<1.0`, matching the
> interface the script is written against. If that version will not install on your Python, the
> script raises `PYSUS_HELP` with both options instead of an `ImportError`, and porting the single
> function `find_parquet()` to the PySUS 1.x API is the only change needed. This affects only the
> data-download step: the aggregate extract is committed, and steps 03 to 12 do not use PySUS.

### Verification

Two audits run automatically and write their logs to `results/`:

- **`06_verify.py`** — 16 checks on the microdata: pooled counts reconcile with annual sums,
  the extract reconciles with the published tables, YPLL recomputes exactly, census age groups sum
  to published totals. *Requires the microdata extract.*
- **`08_verify_ypll_reference_ages.py`** — independent re-derivation of the YPLL reference-age
  table by a different code path, plus additivity, monotonicity and figure integrity.
- **`09_review_tests.py`** — 15 checks, runnable on committed aggregates alone: every pooled ASR
  re-derived from the age-group table, unknown-age records reconciled, YPLL monotonic in the
  reference age, additivity of the two causes, and the approximation bounded against the exact
  values.

All three exit non-zero on failure. Current status: **16/16, all pass**, and **15/15, all pass**.

---

## Limitations

1. **Ecological design.** Municipality-level inference. No individual-level exposure, screening
   history, stage at diagnosis, treatment or survival data.
2. **No staging and no incidence.** The excess breast cancer mortality in Joinville **cannot be
   decomposed into higher incidence versus lower survival** without a population-based cancer
   registry. This is the single most important open question, and it is not answerable from
   mortality data at any level of statistical sophistication. Higher incidence (an affluent, ageing
   southern city) and worse survival are both compatible with these numbers.
3. **Small numbers.** 92 cervical deaths over five years in Joinville; 65–80 breast deaths per
   year. Annual cervical estimates carry very wide intervals and support no trend claim. Several
   geographic contrasts that look large are not statistically distinguishable from parity.
4. **Five annual points.** Trend tests over 2020–2024 have low power. A non-significant slope means
   "no detectable trend", not "no trend". A six-month reporting delay or a single recoded year
   could move the Joinville breast slope substantially.
5. **YPLL is not YLL.** The fixed 70-year reference is not a life-table expectation of life. Female
   life expectancy in Santa Catarina is around 82–83 years, so YPLL-70 **understates** the true
   years of life lost; the ranking between causes and geographies is unaffected. The correct
   comparator is SEYLL or GBD YLL. Addendum A quantifies the sensitivity across reference ages
   70–80.
6. **Exact versus approximate YPLL.** The 5,431 headline is exact. The 78- and 80-year reference
   values are approximations from aggregated age groups (+0.2% to +0.7% high). They are labelled
   as such wherever they appear.
7. **No race-specific rates.** Race findings are descriptive composition and age at death, not
   rates, and rest on 17–22 deaths per group. No racial inequality in risk is inferred.
8. **Education is unusable without cohort adjustment** (see Key findings §5). This is a substantive
   methodological finding, not a caveat.
9. **Cause-of-death quality.** Ill-defined or unassigned gynaecological causes are not
   redistributed; garbage-coding differs between municipalities and may differ between Joinville
   and the national pool.
10. **No global comparison.** This release compares Joinville only with Santa Catarina and Brazil.
    WHO, IARC (GLOBOCAN) and GBD estimates use different case definitions, age standards and
    denominator vintages, and are **not** directly comparable to these figures. Adding them
    requires an explicit crosswalk, and was deliberately left out of scope rather than done badly.

---

## Ethics and data protection

- **No identifiable, confidential or restricted data is published.** Only aggregate counts and
  derived rates are committed.
- The raw SIM microdata is downloaded at run time by the user and excluded via `.gitignore`.
  SIM is public open data published by the Brazilian Ministry of Health; the working extract
  contains no names, dates of birth, addresses, CNS numbers or facility identifiers, and is not
  redistributed.
- **Re-identification risk — audited, not assumed.** `scripts/12_small_cell_audit.py` scans every
  committed table and writes `results/small_cell_audit.csv`. Two things came out of it, and the
  second is the one that mattered:

  1. Two count cells hold a single death: race `Asian` (1) and race `Ignored` (1), in
     `results/inequality_descriptives_joinville.csv`. Both are municipality-level aggregates over
     five years in a city of ~313,000 women.
  2. **The counts are not the disclosure.** The same rows report `median_age` and `pct_lt70` for a
     group of one — and a median over one observation is not a median, it is that person's age at
     death. `Asian, 1 death, median age 66.0` is very close to publishing *one Asian woman died of a
     gynaecological cancer in Joinville, aged 66*, which is a much stronger identifier than the
     count ever was.

  The strongest mitigation in place is structural: **no sub-municipal geography is published
  anywhere**, and no published field combination reaches below the municipality.
  `scripts/12_small_cell_audit.py --write-redacted` writes a **proposed** redacted copy
  (`results/inequality_descriptives_joinville_redacted.csv`) that blanks the derived statistics for
  groups below 3 and leaves every count in place. It changes no headline number. The original file
  is untouched, and the choice between the two belongs to the authors.
- **Licensing.** The documentation, the aggregate tables in `data/` and `results/` and the figures
  are licensed **CC BY 4.0** (`LICENSE`); the Python code is licensed **MIT** (`LICENSE-CODE`).
  Neither licence covers the underlying source data: SIM records remain under the Ministry of
  Health's own open-data terms and are not redistributed here. Attribution to SIM/DATASUS and to
  IBGE is required when the aggregates are reused.
  This licence choice was made when consolidating the repository and is recorded as an item for
  the authors to confirm (`REVIEW_2026-11.md`, open items).

---

## How to cite

> Braga, J. (2026). *Missing Years — Premature mortality from breast and cervical cancer in
> Joinville, Brazil, 2020–2024.* GitHub repository, `missing-years-joinville`. Preliminary
> evidence for the Missing Years project (Cities Deliver).

**Which state of the repository a paper is citing.** Papers that cite this analysis should
cite a commit, not "the repository". The state cited by the Generalized Epidemic
Intelligence manuscript — with the file-to-claim map and a note on everything added since —
is recorded in [`EVIDENCE_COMMIT.md`](EVIDENCE_COMMIT.md) (commit `fca6c929`).

---

## Repository layout

```
missing-years-joinville/
├── README.md
├── PRESENTATION.md                              # 5-minute demo script and captions
├── REVIEW_2026-11.md                            # scientific review: issues, corrections, audit trail
├── EVIDENCE_COMMIT.md                           # which commit a paper cites, and what changed since
├── LICENSE                                      # CC BY 4.0 - documentation, aggregates, figures
├── LICENSE-CODE                                 # MIT - every .py file
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md                                # provenance, licences, data dictionary
│   ├── census_2022_female_population_by_age.csv
│   ├── census_2010_population.csv
│   ├── population_denominators_2020_2024.csv
│   └── derived/
│       └── deaths_by_geography_cause_year_age.csv   # aggregate counts only
├── scripts/
│   ├── common.py
│   ├── 01_fetch_sim.py … 06_verify.py
│   ├── 07_ypll_reference_ages.py, 08_verify_ypll_reference_ages.py
│   ├── 09_review_tests.py                       # NEW
│   ├── 10_fig6_headline.py                      # NEW
│   ├── 11_rate_ratio_overlap.py                 # NEW - overlap-aware sensitivity
│   ├── 12_small_cell_audit.py                   # NEW - disclosure audit
│   └── run_all.py
├── results/                                     # incl. small_cell_audit.csv,
│                                                #      rate_ratio_overlap_sensitivity.csv
└── figures/
```

---

## Addendum A — YPLL reference-age sensitivity (70 / 75 / 78 / 80)

*Added as an earlier extension. Every result in the main analysis is preserved unchanged.*

### A.1 What was done

The primary analysis uses a single reference age of 70. This addendum recomputes YPLL for four
reference ages — **70, 75, 78 and 80** — adding **78 years** as a *locally contextualised*
reference, from the Atlas of Human Development in Brazil estimate of life expectancy at birth for
Joinville in 2010 (**78.34 years**).

$$\mathrm{YPLL}_R = \sum_{i} \max\left(0,\; R - a_i\right)$$

**Approximation, and why.** Because the repository publishes only aggregated deaths, these values
are estimated from the 5-year age-group table under a **uniform within-group distribution of ages**
— exact for bins entirely below $R$; only the 75–79 bin straddles $R = 78$. Validated against the
per-record microdata, which reproduces YPLL-70 and YPLL-75 to within **0.2–0.7%**, with a small
systematic positive bias:

| Cause | $R$ | Age-group estimate | Per-record (exact) | Difference |
|---|---:|---:|---:|---:|
| Breast | 70 | 3,925 | 3,914 | +11 (+0.28%) |
| Breast | 75 | 5,183 | 5,173 | +10 (+0.19%) |
| Cervical | 70 | 1,528 | 1,517 | +11 (+0.73%) |
| Cervical | 75 | 1,926 | 1,914 | +12 (+0.63%) |
| Both | 70 | 5,453 | 5,431 | +22 (+0.41%) |
| Both | 75 | 7,109 | 7,087 | +22 (+0.31%) |

The **previously reported YPLL-70 of 5,431 years is therefore reproduced** (5,453 from aggregates,
+0.41%). The published results are internally consistent and re-derivable from what is committed.

### A.2 Results — Joinville, 2020–2024 (approximate, from age groups)

| $R$ | Breast | Cervical | **Combined** | Per 1,000 women (5 y) | Per death | % breast $<R$ | % cervical $<R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **70** | 3,925 | 1,528 | **5,453** | 3.48 | 12.56 | 67.3 | 82.6 |
| 75 | 5,183 | 1,926 | **7,109** | 4.54 | 16.38 | 77.8 | 89.1 |
| **78** | 6,010 | 2,178 | **8,188** | 5.23 | 18.87 | 82.0 | 92.4 |
| 80 | 6,585 | 2,351 | **8,936** | 5.70 | 20.59 | 84.8 | 94.6 |

Annualised, the combined burden runs from **1,091 years per year** at $R = 70$ to **1,638 years per
year** at $R = 78$. Per death, cervical cancer always costs more life than breast cancer
(16.6 vs 11.5 years at $R = 70$; 23.7 vs 17.6 at $R = 78$).

### A.3 What the reference age does and does not change

**It changes the level.** Moving from 70 to 78 adds **+50%** to the combined total — +53% for
breast, +43% for cervical, because breast deaths cluster in the 55–74 range that a higher reference
sweeps in.

**It does not change the geographic comparison.** YPLL per 1,000 women, ratio against Brazil:

| Cause / comparison | $R=70$ | $R=75$ | $R=78$ | $R=80$ |
|---|---:|---:|---:|---:|
| Breast — Joinville / Brazil | **1.261** | 1.249 | 1.244 | 1.240 |
| Cervical — Joinville / Brazil | **0.939** | 0.937 | 0.935 | 0.934 |
| Breast — Santa Catarina / Brazil | 1.055 | 1.057 | 1.058 | 1.059 |
| Cervical — Santa Catarina / Brazil | 0.974 | 0.972 | 0.971 | 0.970 |

The ratios move by **less than 2%** across a ten-year span of reference ages. Joinville's breast
excess is a property of the mortality data, not of the metric.

### A.4 Is 78 a suitable local reference?

Full argument in [`results/ypll_reference_age_methodology.md`](results/ypll_reference_age_methodology.md).

*In favour.* A reference tied to the life expectancy a Joinville resident could actually expect
reframes the metric correctly — *how many years of an ordinary local life did this death remove* —
and is far more communicable than "YPLL-70 per 100,000". That is a real advantage for the Missing
Years narrative.

*Against, and why it is not the primary metric.*

1. **Both-sex benchmark applied to female deaths.** 78.34 is life expectancy at birth for both
   sexes; female life expectancy is several years higher. Using it **understates** female premature
   mortality.
2. **Stale anchor.** 78.34 refers to 2010 and is applied to 2020–2024 deaths; secular gains make it
   **conservative**.
3. **Life expectancy at birth is the wrong quantity for adult cancer.** It is dominated by infant
   mortality. The correct benchmark is remaining life expectancy at the age of death ($e_x$): a
   60-year-old woman in Santa Catarina faces roughly 24 further years, an expected death age near
   84. This is the most serious objection, and the reason WHO and GBD use life-table YLL rather than
   fixed-reference YPLL for cause-specific burden.
4. **The municipal figure is derived, not locally estimated.** Atlas Brasil combines census
   information with IBGE state-level life tables; 78.34 is a municipality-level estimate, not
   Joinville's own life table, and carries no published confidence interval.
5. **Comparability.** A fixed-reference YPLL is comparable only to another with the same reference
   age. 78 must never be silently compared with literature using 70, 75 or life-table YLL.
6. **Rounding.** 78.34 → 78 discards 0.34 years per death below the reference: +97 years for breast
   (+1.6%), +29 for cervical (+1.3%). Declared, not corrected.

**Recommendation.** Report **YPLL-70 as the primary metric** (comparability, continuity with the
main analysis) and **YPLL-78 as the Missing Years headline** (local contextualisation, always
quoted with its reference age). The next methodological step is **SEYLL** based on remaining life
expectancy from a Santa Catarina period life table, or GBD YLL for international comparison.

---

*Prepared for the Cities Deliver Seed grant application. Comments and corrections welcome —
please open an issue.*
