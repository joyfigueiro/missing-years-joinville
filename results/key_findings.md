# Key findings — one page

**Scope.** Female deaths from breast (ICD-10 C50) and cervical (ICD-10 C53) cancer, residents of
Joinville (SC), 2020–2024. Rates per 100,000 women, age-standardised to the WHO 2000 standard.
YPLL reference age 70.

> **Revision note (November 2026).** Five interpretive errors in the previous version of this page
> were corrected; no number carried into the grant application changed. In summary: significance is
> now established by formal rate-ratio tests rather than by interval overlap; Joinville's breast
> trend is described as flat rather than rising; the cervical deficit is reported as a point
> estimate that does not reach significance; the "2.5–3 year" race gap is corrected to 2.0–2.5
> years and framed as descriptive only; and a YPLL rate mislabelled per-year was corrected. Full
> audit trail in [`../REVIEW_2026-11.md`](../REVIEW_2026-11.md).

## The numbers

| | Joinville | Santa Catarina | Brazil |
|---|---:|---:|---:|
| Breast deaths (5 y) | 342 | 3,755 | 96,081 |
| Breast ASR | **17.29** (15.45–19.13) | 14.75 (14.27–15.22) | 13.80 (13.71–13.88) |
| Cervical deaths (5 y) | 92 | 1,209 | 34,918 |
| Cervical ASR | 4.75 (3.78–5.72) | 4.96 (4.68–5.24) | 5.30 (5.25–5.36) |
| Combined ASR | **22.04** (19.96–24.12) | — | 19.10 (18.99–19.20) |
| YPLL-70, both causes | **5,431 y** | 59,733 y | 1,575,524 y |
| YPLL-70 per 1,000 women (5 y) | **3.47** | 3.09 | 3.01 |

## Five messages

1. **Joinville's breast cancer mortality is 25% above Brazil and 17% above Santa Catarina.**
   Rate ratio 1.25 (95% CI 1.13–1.39, p < 0.0001) against Brazil and 1.17 (1.05–1.31, p = 0.005)
   against the state. At national age-specific rates Joinville would have recorded ~271 breast
   deaths; it recorded 342 — about **71 excess deaths in five years** (SMR 1.26, 95% CI 1.13–1.40).
   These are formal tests, not a reading of overlapping confidence intervals.

2. **For cervical cancer the evidence points the other way but does not reach significance.**
   Joinville's rate is nominally ~10% below Brazil (92 observed vs 102 expected, SMR 0.90), but
   with 92 deaths the confidence interval includes parity (0.73–1.11, p = 0.29). **Report this as a
   point estimate, not as evidence of good screening.** Testing the screening hypothesis needs
   coverage, stage and vaccination data that this analysis does not have.

3. **5,431 years of potential life are lost before age 70 in five years** — roughly **1,086 years
   per year**, or 0.69 years per 1,000 women per year. Breast cancer contributes 72% of the volume;
   cervical cancer 28%.

4. **Cervical cancer deaths are far more premature.** 82.6% occur before age 70 and 37.0% before
   age 50, against 67.3% and 23.1% for breast cancer. Each cervical death costs 16.5 YPLL versus
   11.4 for breast. Cervical cancer is only 21% of the deaths but punches far above its weight in
   lost years. Note that the grant application's ">70% before age 70" holds for the two cancers
   **combined** (70.5%), not for breast cancer alone (67.3%).

5. **Race differences are descriptive only.** Among the 434 deaths, 90.6% were recorded White, 5.1%
   Brown/Mixed, 3.9% Black. Median age at death was 59.0 (White), 56.5 (Brown/Mixed) and 57.0
   (Black) — a gap of **2.0–2.5 years**, on 17–22 deaths per group. No race-specific denominators
   were retrieved, so **no race-specific mortality rate is computed anywhere here**, and no claim
   about inequality in risk is made.

## Trends — read carefully

| Cause | Joinville | Santa Catarina | Brazil |
|---|---|---|---|
| Breast, APC (95% CI) | **−2.2%/yr** (−9.4 to +5.5), **p = 0.61** | +4.9%/yr (+3.1 to +6.7), p = 0.013 | +3.6%/yr (+2.8 to +4.5), p = 0.003 |
| Cervical, APC (95% CI) | +14.5%/yr (−2.5 to +34.5), p = 0.20 | +5.3%/yr (+3.5 to +7.2), p = 0.010 | +2.9%/yr (+2.0 to +3.7), p = 0.007 |

**Joinville's breast cancer mortality shows no detectable trend**, while the state and the country
rise — the earlier claim that mortality was "rising in all three geographies" was wrong for
Joinville. Joinville's cervical series (10–26 deaths per year) supports no trend claim at all; the
+14.5%/yr estimate is driven by the 10-death year of 2020 and should not be quoted.

Whether the breast cancer **excess** is narrowing: annual SMR 1.31, 1.32, 1.48, 1.13, 1.08, trend
−5.2%/yr (95% CI −12.1 to +2.1, p = 0.16). Possible, not detectable.

## The trap that is not a finding

Education appears to show a strong *inverse* gradient — 91.5% of deaths among women with 12+ years
of schooling occur before age 70, versus 33.3% among women with no schooling. This is **birth-cohort
confounding**: mean year of birth rises from 1943.6 to 1970.3 across education levels, tracking the
massive expansion of Brazilian schooling. It must not be reported as socioeconomic inequality. Any
education-based inequality analysis on SIM needs cohort adjustment first.

## What this cannot tell us

Whether Joinville's breast cancer excess is driven by higher **incidence** or lower **survival** —
that requires a population-based cancer registry, not mortality data. This is the decisive next
step for the Missing Years project. Neither explanation is excluded by anything in this repository.

---

# Addendum A — YPLL reference-age sensitivity (70 / 75 / 78 / 80)

Everything above is unchanged. This addendum recomputes YPLL for four reference ages and tests
whether the conclusions survive. Full note: `ypll_reference_age_methodology.md`.

## Joinville, 2020–2024 — approximate, from age groups

| $R$ | Breast | Cervical | **Combined** | Per 1,000 women (5 y) | Per death | % breast $<R$ | % cervical $<R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 70 | 3,925 | 1,528 | **5,453** | 3.48 | 12.56 | 67.3 | 82.6 |
| 75 | 5,183 | 1,926 | **7,109** | 4.54 | 16.38 | 77.8 | 89.1 |
| **78** | 6,010 | 2,178 | **8,188** | 5.23 | 18.87 | 82.0 | 92.4 |
| 80 | 6,585 | 2,351 | **8,936** | 5.70 | 20.59 | 84.8 | 94.6 |

$R = 78$ is the locally contextualised reference, from the Atlas of Human Development in Brazil
estimate of life expectancy at birth for Joinville in 2010 (78.34 years).

**These are approximations.** The headline YPLL-70 of 5,431 is the **exact** per-record value; the
5,453 above is the same quantity re-derived from aggregated age groups under a uniform within-bin
assumption (+0.41%), used here as a validation. The 78 and 80 values can only be computed this way
because the per-record extract is not redistributed. The approximation is +0.2% to +0.7% high.

## Three messages

1. **The earlier result reproduces.** Recomputing YPLL-70 from the published age-group aggregates
   gives 5,453 years against the 5,431 reported from the microdata — a +0.41% difference. The
   published numbers are re-derivable from what is committed here.

2. **The reference age moves the level, not the story.** Going from 70 to 78 raises the combined
   total by **+50%** (breast +53%, cervical +43%). But the Joinville/Brazil ratio barely moves
   across the whole 70–80 range — breast 1.261 → 1.240, cervical 0.939 → 0.934, a spread under 2%.
   Joinville's breast excess is in the data, not in the metric.

3. **78 is defensible for communication, not for the primary analysis.** It is a *both-sex* life
   expectancy applied to *female* deaths, anchored to *2010* but applied to *2020–2024*, and — most
   importantly — it is life expectancy **at birth**, a quantity dominated by infant mortality and
   the wrong benchmark for a woman dying of breast cancer at 58. The correct benchmark is remaining
   life expectancy at the age of death, which is higher; using 78 therefore **understates** the
   years actually lost. Recommended: YPLL-70 as primary, YPLL-78 as the Missing Years headline
   (always quoted with its reference age), SEYLL as the next step.
