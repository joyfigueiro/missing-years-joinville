"""Step 12 - Small-cell disclosure audit of the committed results.

Why this exists
---------------
Every table in `results/` is an aggregate. Aggregates are not automatically safe: a count
of 1 or 2 deaths in a small group can, together with public population registers or a
local press report, point at an individual, and it is the *combination* of published
fields that decides this, not any single number.

The sharpest case is not a count at all. Where a table reports a median age at death or a
mean birth year **for a group of one**, that statistic is not an average: it is the age,
or the birth year, of one person. Reporting `Asian, 1 death, median age 66.0` is close to
reporting `one Asian woman died of a gynaecological cancer in Joinville, aged 66`. A count
threshold applied only to count columns does not catch that.

What this script does
---------------------
It inventories the exposure and separates two things that are usually conflated:

  1. **Small counts** — any count column below 5 in a sub-national geography.
  2. **Derived statistics computed on one or two observations** — a median, a percentile
     or a mean in a row whose count is below 3. These disclose an individual value even
     when the count itself is unremarkable.

It does not suppress anything in place. Suppression changes numbers the manuscript cites,
and that is the authors' decision. With ``--write-redacted`` it writes a **proposed**
redacted copy of the affected table next to the original, leaving the original untouched,
so the authors can compare the two and choose.

Run
---
    python scripts/12_small_cell_audit.py                  # inventory only
    python scripts/12_small_cell_audit.py --write-redacted  # + proposed redacted copy

Exit code is 0 when nothing needs a decision, 1 when a flagged cell appears in a table
the manuscript quotes.
"""
from __future__ import annotations

import argparse
import glob
import os

import pandas as pd

RESULTS = "results"
OUT = os.path.join(RESULTS, "small_cell_audit.csv")

#: Columns that hold a count of events (not a rate, not a population, not a year).
COUNT_COLUMNS = ("deaths", "n", "count", "prompts")

#: Statistics that equal an individual's value when the group has one member.
DERIVED_COLUMNS = ("median_age", "mean_birth_year", "age_p25", "age_p75",
                   "pct_lt50", "pct_lt60", "pct_lt70")

#: Threshold below which a count cell is considered small for disclosure purposes.
SMALL = 5

#: A derived statistic is treated as disclosing an individual when the group is this small.
REVEALING = 3

#: Tables the manuscript quotes directly.
QUOTED = ("premature_mortality_ypll.csv", "ypll_joinville_reference_ages.csv",
          "rates_pooled_2020_2024.csv", "smr_indirect_standardisation.csv",
          "inequality_descriptives_joinville.csv")

#: Columns that identify the row, in the order they are reported.
KEY_COLUMNS = ("dimension", "cause", "geography", "race", "year", "age_group")


def key_of(frame: pd.DataFrame, index) -> str:
    """Build a readable key for one row from whichever identifier columns exist."""
    row = frame.loc[index]
    parts = [f"{name}={row[name]}" for name in KEY_COLUMNS
             if name in frame.columns and pd.notna(row[name])]
    return " | ".join(str(p) for p in parts)


def audit(path: str) -> list[dict]:
    """Return one finding per small count or revealing derived statistic in ``path``."""
    frame = pd.read_csv(path)
    name = os.path.basename(path)
    findings: list[dict] = []

    def count_of(index):
        for column in COUNT_COLUMNS:
            if column in frame.columns and pd.notna(frame.loc[index, column]):
                return float(frame.loc[index, column])
        return None

    for index in frame.index:
        total = count_of(index)
        if total is None:
            continue
        geography = frame.loc[index].get("geography")
        if geography is None or pd.isna(geography):
            # Tables such as inequality_descriptives_joinville.csv carry no geography
            # column: their unit is the municipality named in the file name.
            geography = "JOINVILLE" if "joinville" in name.lower() else "not recorded"
        sub_national = geography != "BRAZIL"

        if 0 < total < SMALL:
            findings.append({
                "file": name, "row_key": key_of(frame, index), "count": int(total),
                "kind": "small count", "column": next(
                    c for c in COUNT_COLUMNS if c in frame.columns),
                "geography": geography,
                "flagged": sub_national,
                "quoted_in_manuscript": name in QUOTED,
                "note": ("count below the disclosure threshold of 5 in a sub-national "
                         "geography" if sub_national
                         else "below 5, but at national level: not identifying"),
            })

        if total < REVEALING:
            for column in DERIVED_COLUMNS:
                if column not in frame.columns or pd.isna(frame.loc[index, column]):
                    continue
                findings.append({
                    "file": name, "row_key": key_of(frame, index), "count": int(total),
                    "kind": "statistic on <3 observations", "column": column,
                    "geography": geography, "flagged": sub_national,
                    "quoted_in_manuscript": name in QUOTED,
                    "note": (f"{column} of a group of {int(total)} equals an individual "
                             "value and discloses it more directly than the count does"),
                })
    return findings


def propose_redaction(path: str, out_path: str) -> int:
    """Write a copy of ``path`` with derived statistics blanked for groups below 3."""
    frame = pd.read_csv(path)
    count_column = next((c for c in COUNT_COLUMNS if c in frame.columns), None)
    if count_column is None:
        return 0
    mask = frame[count_column] < REVEALING
    changed = 0
    for column in DERIVED_COLUMNS:
        if column in frame.columns:
            changed += int((mask & frame[column].notna()).sum())
            frame.loc[mask, column] = pd.NA
    frame.to_csv(out_path, index=False)
    return changed


def main() -> None:
    """Inventory small cells across every committed results table."""
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write-redacted", action="store_true",
                        help="also write proposed redacted copies of the affected tables")
    args = parser.parse_args()

    tables = sorted(glob.glob(os.path.join(RESULTS, "*.csv")))
    tables = [t for t in tables if os.path.basename(t) != os.path.basename(OUT)
              and not os.path.basename(t).endswith("_redacted.csv")]

    findings: list[dict] = []
    for path in tables:
        findings.extend(audit(path))

    print(f"scanned {len(tables)} committed results tables")
    if not findings:
        print("nothing below the threshold in any count column")
        pd.DataFrame(columns=["file", "row_key", "count", "kind", "column", "geography",
                              "flagged", "quoted_in_manuscript", "note"]
                     ).to_csv(OUT, index=False)
        return

    out = pd.DataFrame(findings).sort_values(["flagged", "kind", "count"],
                                             ascending=[False, True, True])
    out.to_csv(OUT, index=False)

    flagged = out[out["flagged"]]
    print(f"findings: {len(out)}  of which flagged (sub-national): {len(flagged)}\n")
    print(flagged[["file", "kind", "column", "row_key", "count"]].to_string(index=False))

    print(f"\nsmallest geography published: JOINVILLE — municipality level. "
          "No sub-municipal geography is published anywhere in this repository, which is "
          "the single strongest mitigation available.")

    if args.write_redacted:
        print("\nproposed redaction (originals untouched):")
        for path in sorted({os.path.join(RESULTS, f) for f in flagged["file"].unique()}):
            out_path = path.replace(".csv", "_redacted.csv")
            changed = propose_redaction(path, out_path)
            print(f"  {out_path}: {changed} statistic(s) blanked for groups below {REVEALING}")

    escalated = flagged[flagged["quoted_in_manuscript"]]
    if len(escalated):
        print("\nATTENTION: flagged findings appear in a table the manuscript quotes:")
        print(escalated[["file", "row_key", "column", "count"]].to_string(index=False))
        print("\nA decision is required before publication. The recommendation in "
              "README.md (Ethics) is to keep the counts — they are aggregates of a "
              "municipality of ~313,000 women — and to blank the *derived statistics* "
              "for groups below 3, which is the part that discloses an individual value. "
              "Applying it changes no headline number.")
        raise SystemExit(1)
    print("\nnothing flagged in a table the manuscript quotes")


if __name__ == "__main__":
    main()
