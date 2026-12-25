"""Build the whole Niagara Succession Signal data layer from the committed inputs.

Run from anywhere:  python src/build_data_layer.py

Order: crosswalks -> NEI -> CBC -> Business Dynamics -> Census -> succession
benchmarks -> core table. Stops at the first failing step.
No script in the build uses randomness; seeds are fixed anyway so that any
future use stays reproducible.
"""
import os
import platform
import random
import subprocess
import sys
import time
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
LAYER = ROOT / "data" / "processed" / "layer"
SEED = 42

STEPS = [
    ("Sector crosswalk", "build_sector_crosswalk.py"),
    ("Size-band crosswalk", "build_size_crosswalk.py"),
    ("NEI aggregates", "build_nei_aggregate.py"),
    ("Canadian Business Counts aggregate", "build_cbc_aggregate.py"),
    ("Business Dynamics benchmark", "build_dynamics_benchmark.py"),
    ("Census context", "build_census_context.py"),
    ("Succession benchmarks", "build_succession_benchmarks.py"),
    ("Core municipality x sector table", "build_core_table.py"),
]


def print_versions() -> None:
    print("=" * 70)
    print("Environment")
    print(f"  python   {platform.python_version()} ({platform.system()})")
    for pkg in ("pandas", "numpy", "pytest"):
        try:
            print(f"  {pkg:<8} {metadata.version(pkg)}")
        except metadata.PackageNotFoundError:
            print(f"  {pkg:<8} not installed")
    print(f"  seed     {SEED} (PYTHONHASHSEED and random.seed)")
    print("=" * 70)


def normalise_line_endings() -> int:
    """Write every layer CSV with LF endings so checksums match on any OS."""
    changed = 0
    for path in sorted(LAYER.glob("*.csv")):
        raw = path.read_bytes()
        fixed = raw.replace(b"\r\n", b"\n")
        if fixed != raw:
            path.write_bytes(fixed)
            changed += 1
    return changed


def main() -> None:
    random.seed(SEED)
    env = dict(os.environ, PYTHONHASHSEED=str(SEED))
    print_versions()
    start = time.time()
    for i, (label, script) in enumerate(STEPS, 1):
        print(f"\n[{i}/{len(STEPS)}] {label}  ({script})")
        t0 = time.time()
        result = subprocess.run([sys.executable, str(SRC / script)], cwd=ROOT, env=env)
        if result.returncode != 0:
            sys.exit(f"\nBUILD FAILED at step {i}: {script} (exit code {result.returncode})")
        print(f"    done in {time.time() - t0:.1f}s")
    n = normalise_line_endings()
    print(f"\nLine endings normalised to LF in {n} file(s).")
    print(f"BUILD COMPLETE: {len(STEPS)} steps in {time.time() - start:.1f}s")


if __name__ == "__main__":
    main()