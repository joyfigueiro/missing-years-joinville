# Choice of the YPLL reference age — methodological note

**Scope.** Female deaths from breast cancer (ICD-10 C50) and cervical cancer
(ICD-10 C53) among residents of Joinville (SC), 2020–2024. Companion to
`results/ypll_reference_age_sensitivity.csv`, `results/ypll_joinville_reference_ages.csv`
and `figures/fig5_ypll_reference_ages.png`.

---

## 1. What the metric is

Years of potential life lost against a fixed reference age $R$:

$$\mathrm{YPLL}_R = \sum_{i=1}^{N} \max\left(0,\; R - a_i\right)$$

where $a_i$ is the completed age at death of the $i$-th woman and $N$ is the
number of deaths from the cause in the period. No discounting, no age
weighting, no upper cut-off beyond $R$ itself. This is the classic
fixed-reference YPLL; it is **not** the same as YLL computed against a period
life table (see §4.3).

Because the repository publishes only aggregated deaths (age group × year ×
cause), YPLL is estimated from the 5-year age-group table under a **uniform
within-group distribution of ages**:

$$\mathbb{E}\left[\mathrm{YPLL}_R \mid b\right] = n_b \cdot \frac{1}{|b|}\sum_{a \in b} \max(0, R - a)$$

This is exact for any bin lying entirely below $R$ and is the correct
expectation for bins that straddle $R$ — in practice only the 75–79 bin
straddles $R = 78$. Bins entirely above $R$ contribute zero.

**Which numbers are exact and which are approximate.** The headline YPLL-70 of
**5,431 years** is the **exact** value, computed record by record in step 4 and
reported in `results/premature_mortality_ypll.csv`. Everything in §2 below is the
**approximate** age-group estimate, including its 5,453 representation of the same
quantity. The two are never mixed in one table without a label; the reconciliation
is in `results/ypll_exact_vs_approximate.csv`. Reference ages 78 and 80 exist **only**
as approximations, because the per-record extract is not redistributed.

**Validation against the individual-level data.** Step 4 computed YPLL on the
SIM microdata record by record. Recomputing it from the published age groups
reproduces those values to within **0.2–0.7 %**:

| Cause | $R$ | Age-group estimate | Per-record (microdata) | Difference |
|---|---:|---:|---:|---:|
| Breast | 70 | 3,925 | 3,914 | +11 (+0.28 %) |
| Breast | 75 | 5,183 | 5,173 | +10 (+0.19 %) |
| Cervical | 70 | 1,528 | 1,517 | +11 (+0.73 %) |
| Cervical | 75 | 1,926 | 1,914 | +12 (+0.63 %) |
| Both | 70 | 5,453 | 5,431 | +22 (+0.41 %) |
| Both | 75 | 7,109 | 7,087 | +22 (+0.31 %) |

The bias is small, **positive and systematic**: the uniform assumption places
deaths at the bin midpoint, whereas observed within-bin ages are concentrated
slightly older, so the approximation overstates the years lost. Direction and
magnitude are reported so the figures can be compared with per-record studies
without adjustments.

---

## 2. Results for the four reference ages — Joinville, 2020–2024

*All values in this section are the **approximate** age-group estimate. See §1.*

| $R$ | Breast YPLL | Cervical YPLL | Both YPLL | Both per 1,000 women | Both per death | % breast deaths $<R$ | % cervical deaths $<R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 70 | 3,925 | 1,528 | **5,453** | 3.48 | 12.56 | 67.3 | 82.6 |
| 75 | 5,183 | 1,926 | **7,109** | 4.54 | 16.38 | 77.8 | 89.1 |
| 78 | 6,010 | 2,178 | **8,188** | 5.23 | 18.87 | 82.0 | 92.4 |
| 80 | 6,585 | 2,351 | **8,936** | 5.70 | 20.59 | 84.8 | 94.6 |

Annualised, the combined burden runs from **1,091 years per year** (R = 70) to
**1,638 years per year** (R = 78).

Two things to read off this table:

- **The reference age changes the level a lot.** Going from 70 to 78 adds
  **+50 %** to the combined total, and breast cancer gains more in both
  absolute and relative terms (+53 %) than cervical cancer (+43 %), because
  breast deaths are older and cluster in the 55–74 range that the higher
  reference sweeps in.
- **It does not change the ranking of the two cancers.** Breast cancer
  contributes 2.6 to 2.8 times as many lost years as cervical cancer at every
  reference age — but per death, cervical cancer always loses more
  (16.6 vs 11.5 years at R = 70; 23.7 vs 17.6 at R = 78).

---

## 3. Why 78 years? The local-contextualisation argument

The Atlas of Human Development in Brazil (PNUD / IPEA / Fundação João Pinheiro,
built on the 2010 census) reports a **life expectancy at birth of 78.34 years
for Joinville in 2010**.

The attraction is conceptual. A reference age of 70 is an arbitrary round
number inherited from the injury-prevention literature of the 1970s. A
reference tied to the life expectancy a Joinville resident could actually
expect reframes the metric correctly: it asks *how many years of an ordinary
local life did this death remove*, which is precisely the "Missing Years"
narrative. It also makes the number legible to a non-specialist audience in a
way that "YPLL-70 per 100,000" never will.

That argument is sound as advocacy. It is **not sufficient as an analytical
choice**, for the reasons below.

---

## 4. Limitations of using 78 as the reference

### 4.1 It is a both-sex life expectancy applied to female deaths

78.34 years is the life expectancy **at birth for both sexes combined**.
Female life expectancy at birth exceeds male by roughly six to seven years in
Brazil in that period. Applying a both-sex benchmark to a female-only cause of
death therefore sets the bar **too low**, and systematically **understates**
premature mortality among women. The correct local benchmark would be the
female life expectancy at birth for Joinville, which sits several years above
78.

### 4.2 It is anchored to 2010 but applied to deaths in 2020–2024

Between the 2010 and 2022 censuses, life expectancy in Santa Catarina rose, then
fell during the COVID-19 pandemic (2020–2021) before recovering. Using a 2010
reference for 2020–2024 deaths uses a *stale* benchmark. Given the overall
secular increase over the decade, this too is **conservative** — it understates
the years lost.

### 4.3 Life expectancy at birth is the wrong quantity for adult cancer deaths

This is the most serious objection. Life expectancy at birth is dominated by
infant and child mortality, which is irrelevant to a woman dying of breast
cancer at 58. The conceptually correct benchmark is the **remaining life
expectancy at the age of death**, $e_x$, taken from a period life table.

A 60-year-old woman in Santa Catarina has roughly 24–25 further years of life
expectancy, i.e. an expected age at death near 84–85, not 78. Using a
life-expectancy-at-birth reference therefore **materially understates** the
years lost for the majority of these deaths. This is exactly why the Global
Burden of Disease study and WHO use life-table-based YLL rather than
fixed-reference YPLL for cause-specific burden work.

### 4.4 The municipal figure is derived, not locally estimated

The Atlas does not build a genuine municipal life table from Joinville's own
death and population data. Municipal life expectancy in the Atlas is obtained by
combining census-based information with the IBGE state-level life tables. The
78.34 figure is therefore best described as *"a municipality-level estimate
derived from state and national life tables"*, not "Joinville's life table".
No confidence interval is published with it, which matters at a population of
about 600,000.

### 4.5 Cross-study comparability is lost

A fixed-reference YPLL is only comparable to another YPLL that uses the same
reference age. Reporting 78 alongside literature that uses 70, 75 (the US
standard) or life-table YLL invites silent miscomparison. Any figure quoted at
R = 78 must state the reference age in the same sentence.

### 4.6 A minor arithmetic point

Rounding 78.34 to 78 discards 0.34 years per death occurring before the
reference, i.e. about **+97 years for breast cancer (+1.6 %)**, **+29 years for
cervical cancer (+1.3 %)** and **+126 years combined (+1.5 %)**. Trivial
relative to the other issues, but it should be declared, and the figures here
are computed at exactly 78.

---

## 5. Does the choice of reference age affect the geographic comparison?

No — and this is the reassuring result. Converting YPLL to a rate per 1,000
women and taking the ratio against Brazil:

| Cause | $R=70$ | $R=75$ | $R=78$ | $R=80$ |
|---|---:|---:|---:|---:|
| Breast, Joinville / Brazil | 1.261 | 1.249 | 1.244 | 1.240 |
| Cervical, Joinville / Brazil | 0.939 | 0.937 | 0.935 | 0.934 |
| Breast, Santa Catarina / Brazil | 1.055 | 1.057 | 1.058 | 1.059 |
| Cervical, Santa Catarina / Brazil | 0.974 | 0.972 | 0.971 | 0.970 |

The ratios move by less than 2 % across a ten-year span of reference ages.
**The reference age changes the level of the burden, not the conclusion about
where it is concentrated.** Joinville's breast cancer excess and cervical
cancer deficit are properties of the mortality data, not of the metric.

There is also a small, informative divergence from the age-standardised rate
ratios of step 3 (breast 1.253, cervical 0.895). The YPLL-based cervical ratio
(0.94) is closer to parity than the ASR ratio (0.895) because Joinville's
cervical deaths occur at younger ages than the national average — 16.6 years
lost per cervical death in Joinville versus 15.6 nationally. Fewer cervical
deaths, but each one costlier. The two metrics answer subtly different
questions and should be reported side by side, not merged.

---

## 6. Recommendation

| Use | Reference | Rationale |
|---|---|---|
| **Primary / comparability** | **YPLL-70** | Continuous with the previous release, comparable with the wider literature, conservative. |
| **Missing Years headline** | **YPLL-78** | Locally contextualised, communicable, always quoted with the reference age stated. |
| **Next methodological step** | **SEYLL** | Remaining life expectancy at age of death from an SC-specific period life table (IBGE), or GBD YLL for international comparison. |

Whatever is chosen, three declarations must accompany every published figure:
the reference age, the fact that no discounting or age weighting was applied,
and the fact that deaths from ICD-10 C55 (uterus, part unspecified) are
**excluded**. Including C55 raises Joinville's count from 434 to 454 deaths and
the combined YPLL-78 from 8,188 to 8,489 years (+3.7 %) — see
`results/ypll_reference_age_diagnostics.csv`.
