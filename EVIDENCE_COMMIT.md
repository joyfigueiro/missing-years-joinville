# Evidence commit — what the GEI manuscript cites

The Generalized Epidemic Intelligence manuscript cites this repository as the second
real-world case, at evidence level E2. A citation has to point at a *state* of the
repository, not at "the repository", or nobody — including the authors — can tell later
what the numbers in the paper referred to. This file names that state.

## The commit

| | |
| --- | --- |
| Repository | https://github.com/joyfigueiro/missing-years-joinville |
| Commit | `fca6c929df9e0e0e31237194ea0c600864bd3d4a` |
| Commit message | Scientific and editorial review: correct inference, restructure README, add audit trail |
| Commit date | 2026-11-27 |
| Evidence level | E2 — data, code, figures and verification logs archived and re-runnable; **no interaction trace** (no request, no plan, no tool-call record) is archived, for the same reason as everywhere else in the companion repository |

Cite it as:

> Figueiro Braga J, Codeco Coelho F, Laiate B. *Missing Years — premature mortality from
> breast and cervical cancer in Joinville, Brazil, 2020–2024*. GitHub repository, commit
> `fca6c929`. https://github.com/joyfigueiro/missing-years-joinville

## What the manuscript takes from here

| Claim in the manuscript | File at that commit |
| --- | --- |
| 434 deaths (342 breast + 92 cervix); 70.5 % before age 70; 5,431 YPLL before age 70 | `results/premature_mortality_ypll.csv` |
| Age-standardised rates 17.29 and 4.75 per 100,000 women (WHO 2000) | `results/rates_pooled_2020_2024.csv` |
| Breast rate ratio 1.25 (1.13–1.39) versus Brazil; cervical 0.90 (0.73–1.11), not significant | `results/rate_ratio_tests.csv` |
| SMR 1.26 (1.13–1.40), about 71 excess breast deaths | `results/smr_indirect_standardisation.csv` |
| No detectable breast trend in Joinville; Santa Catarina and Brazil rise | `results/trend_tests.csv` |
| Exact versus age-group YPLL reconciliation | `results/ypll_exact_vs_approximate.csv` |

Nothing else in this repository is cited by the manuscript. In particular the manuscript
does **not** cite the 78-year reference-age addendum, the race or education descriptives,
or any figure; those are published here as complementary material.

## What changed after that commit, and why it changes nothing

This revision touches no number the manuscript cites. Every file in `results/` that
existed at `fca6c929` is byte-identical, and the six standardised rates were re-derived
from the committed tables as a guard (`scripts/11_rate_ratio_overlap.py` refuses to run
if they do not reproduce to within 0.01 per 100,000).

Three files are **new**, and none replaces an old one:

| New file | What it is |
| --- | --- |
| `results/rate_ratio_overlap_sensitivity.csv` | the same four contrasts rebuilt against the complement of Joinville, so the two rates share no deaths and no person-years. Largests change in a point estimate: 1.5 %; no conclusion changes |
| `results/small_cell_audit.csv` | inventory of every cell below 5 and of every derived statistic computed on fewer than 3 observations |
| `results/inequality_descriptives_joinville_redacted.csv` | a **proposed** redacted copy of the inequality table, produced with `--write-redacted`. The original is untouched and this one is not cited anywhere |

## How to verify that this is true

```bash
git clone https://github.com/joyfigueiro/missing-years-joinville.git
cd missing-years-joinville
git checkout fca6c929
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/09_review_tests.py          # re-derives every headline number
python scripts/11_rate_ratio_overlap.py    # guard: the six ASRs must reproduce
```

`scripts/09_review_tests.py` re-derives the pooled rates, the rate ratios, the SMRs, the
trend tests and the exact-versus-approximate YPLL, and exits non-zero on any mismatch.
`scripts/11_rate_ratio_overlap.py` additionally refuses to run if the six published
standardised rates cannot be reproduced from the committed tables.

## Open items at this commit

These are recorded so that a reader does not mistake an open question for a settled one:

1. **Licence confirmation.** `LICENSE` (CC BY 4.0) and `LICENSE-CODE` (MIT) were added in
   this revision; the authors should confirm the choice before the release is cited.
2. **Small-cell decision.** Two single-death cells and the median ages computed on them
   are published as they were. A proposed redaction exists but was deliberately not
   applied, because applying it would change a table the manuscript quotes.
3. **PySUS.** `requirements.txt` now declares `pysus>=0.2,<1.0`, matching the interface
   `scripts/01_fetch_sim.py` calls. That version may not install on Python 3.12; porting
   `find_parquet()` to the PySUS 1.x API is the only change needed, and it affects no
   analytical step.
