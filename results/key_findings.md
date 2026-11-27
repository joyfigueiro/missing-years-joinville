# Key findings — one page

**Scope.** Female deaths from breast (C50) and cervical (C53) cancer, residents
of Joinville (SC), 2020–2024. Rates per 100,000 women, age-standardised to the
WHO 2000 standard. YPLL reference age 70.

## The numbers

| | Joinville | Santa Catarina | Brazil |
|---|---:|---:|---:|
| Breast deaths (5 y) | 342 | 3,755 | 96,081 |
| Breast ASR | **17.29** (15.45–19.13) | 14.75 (14.27–15.22) | 13.80 (13.71–13.88) |
| Cervical deaths (5 y) | 92 | 1,209 | 34,918 |
| Cervical ASR | 4.75 (3.78–5.72) | 4.96 (4.68–5.24) | 5.30 (5.25–5.36) |
| Combined ASR | **22.04** (19.96–24.12) | — | 19.10 (18.99–19.20) |
| YPLL-70, both causes | **5,431 y** | 59,733 y | 1,575,524 y |
| YPLL-70 per 1,000 women | **3.47** | 3.09 | 3.01 |

## Five messages

1. **Joinville's breast cancer mortality is 25% above Brazil and 17% above
   Santa Catarina**, with non-overlapping confidence intervals. At national
   age-specific rates Joinville would have recorded ~271 breast deaths; it
   recorded 342 — about **71 excess deaths in five years**.

2. **The cervical cancer picture is the opposite.** Joinville is ~10% *below*
   the national rate (92 observed vs 102 expected). A municipality that
   screens well can be simultaneously over-represented in breast mortality
   (incidence-driven) and under-represented in cervical mortality
   (screening-driven). The two cancers tell different stories and should never
   be lumped into a single "women's cancer" indicator.

3. **5,431 years of potential life are lost before age 70 in five years** —
   roughly **1,086 years per year**. Breast cancer contributes 72% of the
   volume; cervical cancer contributes 28%.

4. **Cervical cancer deaths are far more premature.** 82.6% occur before age 70
   and 37.0% before age 50, against 67.3% and 23.1% for breast cancer. Each
   cervical death costs 16.5 YPLL versus 11.4 for breast. Cervical cancer is
   only 21% of the deaths but punches far above its weight in lost years.

5. **Black and Brown/Mixed women die 2.5–3 years younger** than White women
   (median 57.0 / 56.5 vs 59.0 in Joinville; 57.0 vs 61.0 across Santa
   Catarina). The Brown/Mixed group also shows a cervical-to-breast mortality
   ratio 2.3× that of White women — a late-diagnosis signal on small numbers.

## The trap that is not a finding

Education appears to show a strong *inverse* gradient — 91.5% of deaths among
women with 12+ years of schooling occur before age 70, versus 33.3% among women
with no schooling. This is **birth-cohort confounding**: mean year of birth
rises from 1943.6 to 1970.3 across education levels, tracking the massive
expansion of Brazilian schooling. It must not be reported as socioeconomic
inequality. Any education-based inequality analysis on SIM needs cohort
adjustment first.

## What this cannot tell us

Whether Joinville's breast cancer excess is driven by higher **incidence** or
lower **survival** — that requires a population-based cancer registry, not
mortality data. This is the decisive next step for the Missing Years project.

---

# Addendum A — YPLL reference-age sensitivity (70 / 75 / 78 / 80)

Everything above is unchanged. This addendum recomputes YPLL for four reference
ages and tests whether the conclusions survive. Full note:
`results/ypll_reference_age_methodology.md`.

## Joinville, 2020–2024

| $R$ | Breast | Cervical | **Combined** | Per 1,000 women | Per death | % breast $<R$ | % cervical $<R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 70 | 3,925 | 1,528 | **5,453** | 3.48 | 12.56 | 67.3 | 82.6 |
| 75 | 5,183 | 1,926 | **7,109** | 4.54 | 16.38 | 77.8 | 89.1 |
| **78** | 6,010 | 2,178 | **8,188** | 5.23 | 18.87 | 82.0 | 92.4 |
| 80 | 6,585 | 2,351 | **8,936** | 5.70 | 20.59 | 84.8 | 94.6 |

$R = 78$ is the locally contextualised reference, from the Atlas of Human
Development in Brazil estimate of life expectancy at birth for Joinville in 2010
(78.34 years).

## Three messages

1. **The earlier result reproduces.** Recomputing YPLL-70 from the published
   age-group aggregates gives 5,453 years against the 5,431 reported from the
   microdata — a +0.41 % difference. The published numbers are re-derivable from
   what is committed here.

2. **The reference age moves the level, not the story.** Going from 70 to 78
   raises the combined total by **+50 %** (breast +53 %, cervical +43 %). But the
   Joinville/Brazil ratio barely moves across the whole 70–80 range — breast
   1.261 → 1.240, cervical 0.939 → 0.934, a spread under 2 %. Joinville's breast
   excess and cervical deficit are in the data, not in the metric.

3. **78 is defensible for communication, not for the primary analysis.** It is a
   *both-sex* life expectancy applied to *female* deaths, anchored to *2010* but
   applied to *2020–2024*, and — most importantly — it is life expectancy **at
   birth**, a quantity dominated by infant mortality and the wrong benchmark for
   a woman dying of breast cancer at 58. The correct benchmark is remaining life
   expectancy at the age of death, which is higher; using 78 therefore
   **understates** the years actually lost. Recommended: YPLL-70 as primary,
   YPLL-78 as the Missing Years headline, SEYLL as the next step.
