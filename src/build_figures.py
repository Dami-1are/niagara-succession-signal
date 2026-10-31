"""Build every figure for Deliverables 4.3 and 4.4 with one command.

Usage:
    python src/build_figures.py              build all figures
    python src/build_figures.py --only IG01  build one figure (ID or ID prefix)

Each script in visuals/scripts/ is named fig_<ID>_<slug>.py and defines build().
Running this twice gives identical files.
"""
import argparse
import importlib.util
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
REPO_ROOT = SRC_DIR.parent
SCRIPTS_DIR = REPO_ROOT / "visuals" / "scripts"

sys.path.insert(0, str(SRC_DIR))  # lets figure scripts do: from visual_style import ...


def figure_id(path):
    """fig_IG01_niagara_at_a_glance.py -> IG01"""
    return path.stem.split("_")[1]


def load_script(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "build"):
        raise AttributeError(f"{path.name} has no build() function")
    return module


def main():
    parser = argparse.ArgumentParser(description="Build Niagara Succession Signal figures")
    parser.add_argument("--only", help="figure ID to build, for example IG01 or G03")
    args = parser.parse_args()

    scripts = sorted(SCRIPTS_DIR.glob("fig_*.py"))
    if args.only:
        scripts = [s for s in scripts if figure_id(s) == args.only]
        if not scripts:
            sys.exit(f"No script found for figure ID {args.only!r} in {SCRIPTS_DIR}")
    if not scripts:
        sys.exit(f"No figure scripts found in {SCRIPTS_DIR}")

    failures = []
    for path in scripts:
        print(f"[{figure_id(path)}] {path.name}")
        try:
            load_script(path).build()
        except Exception as exc:  # report and carry on so one bad figure does not hide the rest
            print(f"  FAILED: {exc}")
            failures.append(path.name)

    print(f"\nBuilt {len(scripts) - len(failures)} of {len(scripts)} figure scripts.")
    if failures:
        sys.exit("Failed: " + ", ".join(failures))


if __name__ == "__main__":
    main()
