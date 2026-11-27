"""Run the full pipeline end to end.

    python scripts/run_all.py            # full run (downloads SIM if needed)
    python scripts/run_all.py --no-fetch # reuse an existing local extract
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS_FULL = ["01_fetch_sim.py", "02_fetch_population.py", "03_rates.py",
              "04_premature_ypll.py", "05_figures.py", "06_verify.py",
              # YPLL reference-age sensitivity (steps 7-8 run on the published
              # age-group aggregates only, so they need no microdata)
              "07_ypll_reference_ages.py", "08_verify_ypll_reference_ages.py"]
STEPS_CACHED = ["03_rates.py", "04_premature_ypll.py", "05_figures.py", "06_verify.py",
                "07_ypll_reference_ages.py", "08_verify_ypll_reference_ages.py"]


def main() -> int:
    steps = STEPS_FULL if "--no-fetch" not in sys.argv else STEPS_CACHED
    for s in steps:
        print(f"\n{'='*70}\n>>> {s}\n{'='*70}")
        r = subprocess.run([sys.executable, os.path.join(HERE, s)], cwd=os.path.dirname(HERE))
        if r.returncode != 0:
            print(f"FAILED at {s}")
            return r.returncode
    print("\nPipeline complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
