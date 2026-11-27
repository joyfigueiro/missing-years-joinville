"""Run the full pipeline end to end.

    python scripts/run_all.py              # full run (downloads SIM if needed)
    python scripts/run_all.py --no-fetch   # reuse an existing local SIM extract

Steps 01-06 require the SIM microdata extract. Steps 07-10 run entirely on the
committed aggregate tables and can be executed by any reviewer immediately
after cloning, with no download.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Steps that need the SIM microdata extract (produced by step 01).
STEPS_FULL = [
    "01_fetch_sim.py",
    "02_fetch_population.py",
    "03_rates.py",
    "04_premature_ypll.py",
    "05_figures.py",
    "06_verify.py",
    # YPLL reference-age sensitivity; runs on the published age-group aggregates.
    "07_ypll_reference_ages.py",
    "08_verify_ypll_reference_ages.py",
    # Review tests and presentation figure; aggregates only, no microdata.
    "09_review_tests.py",
    "10_fig6_headline.py",
]

# Steps that still need a locally cached extract, minus the download itself.
STEPS_CACHED = [s for s in STEPS_FULL if s not in ("01_fetch_sim.py", "02_fetch_population.py")]

# Everything a reviewer can run with nothing but the repository.
STEPS_AGGREGATE_ONLY = [
    "07_ypll_reference_ages.py",
    "08_verify_ypll_reference_ages.py",
    "09_review_tests.py",
    "10_fig6_headline.py",
]


def main() -> int:
    if "--aggregates-only" in sys.argv:
        steps = STEPS_AGGREGATE_ONLY
    elif "--no-fetch" in sys.argv:
        steps = STEPS_CACHED
    else:
        steps = STEPS_FULL

    for s in steps:
        print(f"\n{'=' * 70}\n>>> {s}\n{'=' * 70}")
        r = subprocess.run([sys.executable, os.path.join(HERE, s)],
                           cwd=os.path.dirname(HERE))
        if r.returncode != 0:
            print(f"FAILED at {s}")
            return r.returncode
    print("\nPipeline complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
