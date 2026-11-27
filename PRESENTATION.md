# PRESENTATION.md

**Five-minute demonstration script — Missing Years / Cities Deliver Seed application**

Everything below is drawn from verified results in this repository. No number appears here that is
not reproducible by `scripts/run_all.py` or by `scripts/09_review_tests.py` on the committed
aggregates.

---

## The five key findings

### 1. A city loses 5,431 years

Between 2020 and 2024, **434 women** in Joinville died of breast or cervical cancer. Because most
died young, those deaths cost **5,431 years of potential life lost before age 70** — about
**1,086 years in every year** — about 14 whole lifetimes annually, or more than one every month.

### 2. Breast cancer mortality is genuinely elevated — by a quarter

Joinville's age-standardised breast cancer mortality is **17.29 per 100,000 women**, against
**13.80** nationally and **14.75** in Santa Catarina. That is **+25% versus Brazil** (rate ratio
1.25, 95% CI 1.13–1.39, p < 0.0001) and **+17% versus the state** (rate ratio 1.17, 95% CI
1.05–1.31, p = 0.005). At Brazil's age-specific rates, Joinville would have recorded 271 breast
cancer deaths. It recorded 342 — **about 71 excess deaths in five years**.

### 3. Cervical cancer kills younger — but its geographic deficit does not hold up

**82.6%** of Joinville's cervical cancer deaths occur before age 70, against 67.3% for breast
cancer; each cervical death costs **16.5 years** on average against **11.4**. Cervical cancer is
21% of the deaths but 28% of the lost years.

But the apparent 10% *deficit* in Joinville's cervical rate **is not statistically distinguishable
from zero** (SMR 0.90, 95% CI 0.73–1.11, p = 0.29). We report it as a point estimate, not a result.

### 4. Joinville's breast mortality is flat while Brazil's rises

Annual percentage change 2020–2024: Joinville **−2.2%/yr** (p = 0.61, no detectable trend);
Santa Catarina **+4.9%/yr** (p = 0.013); Brazil **+3.6%/yr** (p = 0.003). Joinville's annual excess
over Brazil may be narrowing (SMR 1.31 → 1.08, trend −5.2%/yr) but with five years of data that
**cannot be distinguished from noise** (p = 0.16).

### 5. The choice of reference age does not rescue or destroy the finding

Moving the YPLL reference age from 70 to 78 raises the total by **50%** (5,431 → 8,188). But the
Joinville-to-Brazil ratio moves by **less than 2%** across the entire 70–80 range (1.261 → 1.240).
**The excess is in the mortality data, not in the metric.**

---

## Recommended figures and captions

| Order | File | Use |
|---|---|---|
| 1 | `figures/fig6_headline_ypll.png` | Opening slide. The number. |
| 2 | `figures/fig1_asr_trends.png` | Geographic comparison and the trend story. |
| 3 | `figures/fig4_ypll.png` | Where the years are lost, by geography and age band. |
| 4 | `figures/fig3_age_at_death.png` | Why cervical cancer is the more premature death. |
| 5 | `figures/fig5_ypll_reference_ages.png` | Optional — robustness to the reference age. |

### Captions (verbatim, scientifically accurate)

**fig6 — headline**
> 5,431 years of potential life lost before age 70 to breast and cervical cancer among women in
> Joinville, Brazil, 2020–2024. 434 deaths; median age at death 58; 70.5% of these women died
> before 70. Exact per-record calculation, reference age 70, no discounting. Source: SIM/DATASUS;
> IBGE Censo 2022.

**fig1 — trends**
> Age-standardised female mortality (WHO 2000 standard, 95% CI), breast and cervical cancer,
> Joinville, Santa Catarina and Brazil, 2020–2024. Joinville's breast cancer rate is above both
> comparators throughout but shows no detectable trend (APC −2.2%/yr, p = 0.61); the state and
> national rates rise. Joinville's cervical series rests on 10–26 deaths per year and supports no
> trend claim.

**fig4 — YPLL**
> Left: years of potential life lost before age 70 per 1,000 women, by cause and geography.
> Right: Joinville's YPLL-70 decomposed by age band at death — the 50–59 band contributes the most
> lost years for both cancers.

**fig3 — age at death**
> Distribution of age at death and the premature fraction. 67.3% of breast cancer deaths and 82.6%
> of cervical cancer deaths occurred before age 70. Median age at death: 60 (breast), 54 (cervical).

**fig5 — reference age**
> Joinville YPLL at reference ages 70/75/78/80 (left) and the stability of the Joinville-to-Brazil
> ratio across those reference ages (right). The level changes substantially; the geographic
> comparison does not.

---

## Suggested talking points — what EpidBot demonstrated

Keep this section factual. The temptation is to overclaim; resist it.

**What to say:**

- *"The entire investigation was specified in natural language. Study period, geographies, ICD-10
  codes, reference ages, comparison groups — all given in prose. No statistical code was written by
  hand at the request level."*
- *"The platform retrieved SIM mortality records for 27 federal units across five years, pulled
  census denominators from the IBGE SIDRA API, joined them on IBGE geography codes and ICD-10
  causes, and built age-standardised rates, indirect standardisation and YPLL."*
- *"It ran before-and-after checks on its own numbers. When the denominators from the annual IBGE
  estimate series turned out to be internally inconsistent — a 4.7% jump between the census and the
  resumption of projections — the pipeline replaced them with census-anchored denominators rather
  than publishing a spurious 5% discontinuity."*
- *"It caught a methodological trap. An education gradient in age at death looked like a strong
  socioeconomic finding until the birth years were checked: women with 12+ years of schooling were
  born on average 27 years later. It's a cohort artefact, and the pipeline says so."*
- *"And it overturned one of its own conclusions. The first version of this analysis read a
  confidence-interval comparison as significance and interpreted a cervical cancer deficit as
  evidence of better screening. A stricter test showed that difference is not distinguishable from
  zero. We now report it as a point estimate."*
- *"Every headline number is re-derived by an independent code path. Three verification suites,
  52 checks, and they exit non-zero on failure. The logs are committed."*

**The one-line framing:**

> *"This is what a generalisable epidemic-intelligence workflow looks like when you point it at a
> question nobody has asked before — and it tells you when the answer isn't there."*

---

## Limitations that must be communicated on camera or in the deck

Do not let these be discovered by a reviewer.

1. **This is a demonstration, not a validation.** It shows an AI-orchestrated investigation
   end-to-end. It is **not** a benchmark of AI performance against human analysts, and **not**
   evidence of clinical or programmatic effectiveness. The blind comparison that would support such
   a claim has not been run.
2. **No incidence, no staging, no survival.** Joinville's breast cancer excess **cannot** be
   decomposed into "more cases" versus "worse outcomes" without a population-based cancer registry.
   Both are compatible with these numbers. Say this plainly — it is the most obvious question a
   reviewer will ask.
3. **Small numbers.** 92 cervical deaths over five years; 65–80 breast deaths per year. The cervical
   comparison is underpowered and we say so.
4. **Five years only.** All trend statements are underpowered. "No detectable trend" is not "no
   trend".
5. **YPLL is not YLL.** A fixed 70-year reference understates true years of life lost, because
   female life expectancy in Santa Catarina is around 82–83 years. The correct comparator is SEYLL
   or GBD YLL.
6. **No race-specific rates.** The race figures are descriptions of who died, not rates, and rest
   on 17–22 deaths per group. No claim about racial inequality in risk is made.
7. **No global benchmark yet.** WHO, IARC-GLOBOCAN and GBD use different case definitions, age
   standards and denominator vintages. Comparing them to these figures without a crosswalk would be
   wrong, so it was left out.
8. **Not peer-reviewed.** This is preliminary evidence, prepared for a grant application.

---

## Current technology versus future development

State this distinction explicitly if there is any question about what has been built.

| Demonstrated in this investigation | Proposed for Missing Years — **not built, not validated** |
|---|---|
| Natural-language epidemiological requests | Reconstruction of individual healthcare trajectories |
| Automated retrieval and integration of SIM + IBGE data | Comparing trajectories between women with different outcomes |
| AI-generated analytical code, version-controlled and auditable | Sub-municipal territorial vulnerability assessment |
| Age standardisation, SMRs, rate-ratio and trend tests, YPLL | Identifying potential care gaps among women still alive |
| Six publication-quality figures | Supervised municipal outreach and intervention workflows |
| Three verification suites with committed logs | Evaluating service improvements and their economic impact |

**The honest summary:** what exists today is an **aggregate mortality baseline with a reproducible,
auditable pipeline**. What Missing Years proposes is **individual-level trajectory work** that
would sit on top of it. The baseline is the "before" picture; the trajectories are the project.

---

## Five-minute timing

| Time | Content | Figure |
|---|---|---|
| 0:00–0:45 | The number. 5,431 years; 434 women; one lifetime every four months. | `fig6` |
| 0:45–1:45 | The excess. +25% vs Brazil, +17% vs the state, 71 excess deaths, formally tested. | `fig1` |
| 1:45–2:30 | The asymmetry. Cervical kills younger — and our cervical deficit did not survive testing. | `fig3`, `fig4` |
| 2:30–3:15 | Trend. Joinville flat, Brazil rising; the excess may be narrowing but we can't tell. | `fig1` |
| 3:15–4:00 | Robustness. Reference age moves the level 50%, moves the ratio under 2%. | `fig5` |
| 4:00–4:45 | What EpidBot did — including catching its own error. | — |
| 4:45–5:00 | What this is not, and what comes next. | — |

---

*Sources for every figure are stated in the figure itself and in the README. All values are
reproducible from `scripts/run_all.py`; the statistical claims alone are reproducible from the
committed aggregates via `scripts/09_review_tests.py`.*
