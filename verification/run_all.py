"""Run the numerical and exact finite-example checks."""
import os
import subprocess
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    environment = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    cases = [
        ["asymmetric_cycle_probe.py"],
        ["asymmetric_cycle_information.py"],
        ["robustness.py"],
        ["check_cycles.py"],
    ]
    for command in cases:
        print(f"Running {command[0]}", flush=True)
        subprocess.run([sys.executable, *command], cwd=here, env=environment, check=True)


if __name__ == "__main__":
    main()
