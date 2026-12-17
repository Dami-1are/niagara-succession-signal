#!/usr/bin/env bash
# One-command rebuild of the Niagara Succession Signal data layer, tests, checks and figures.
# Run from anywhere:   bash innovation/replication_package/run_all.sh [--skip-install] [--record]
#   --skip-install  do not create a virtual environment or install packages (use the current one)
#   --record        also write innovation/replication_package/CLEAN_RUN_RECORD.md (for the pull request)
# Nothing here edits data/raw/. The build fixes seed 42 (PYTHONHASHSEED and random.seed).
set -uo pipefail

SKIP_INSTALL=0; RECORD=0
for a in "$@"; do
  case "$a" in
    --skip-install) SKIP_INSTALL=1 ;;
    --record) RECORD=1 ;;
    *) echo "Unknown option: $a"; exit 2 ;;
  esac
done

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"          # innovation/replication_package -> repository root
cd "$ROOT" || exit 2
export PYTHONHASHSEED=42
EXPECTED_PY="3.12.10"
PYTHON="${PYTHON:-python3}"
command -v "$PYTHON" >/dev/null 2>&1 || PYTHON=python

# --- clean environment: create .venv unless told to use the current one
if [[ $SKIP_INSTALL -eq 0 && -z "${VIRTUAL_ENV:-}" ]]; then
  echo "Creating virtual environment in .venv ..."
  "$PYTHON" -m venv .venv || { echo "Could not create .venv"; exit 2; }
  if   [[ -f .venv/bin/activate ]];     then . .venv/bin/activate
  elif [[ -f .venv/Scripts/activate ]]; then . .venv/Scripts/activate
  fi
  PYTHON=python
fi

PYVER="$("$PYTHON" -c 'import platform;print(platform.python_version())')"
echo "Python $PYVER (the release was built and tested on $EXPECTED_PY)"
[[ "$PYVER" != "$EXPECTED_PY" ]] && echo "WARNING: Python version differs from $EXPECTED_PY. Report this in the run record."

NAMES=(); RESULTS=(); SECS=(); T_ALL=$(date +%s)

step() {   # step "name" command...
  local name="$1"; shift
  echo; echo "=== $name"; local t0; t0=$(date +%s)
  "$@"; local rc=$?
  local dt=$(( $(date +%s) - t0 ))
  NAMES+=("$name"); SECS+=("$dt")
  if [[ $rc -ne 0 ]]; then RESULTS+=("FAILED (exit $rc)"); summary; echo "STOPPED at: $name"; exit 1; fi
  RESULTS+=("passed")
}
skip() { NAMES+=("$1"); RESULTS+=("$2"); SECS+=("0"); echo; echo "=== $1: $2"; }

layer_unchanged() {   # the rebuilt layer must match the committed files
  command -v git >/dev/null 2>&1 && git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "git not available: not checked"; return 0; }
  local changed; changed="$(git status --porcelain -- data/processed/layer)"
  if [[ -n "$changed" ]]; then echo "Layer files differ from the committed ones:"; echo "$changed"; return 1; fi
  echo "No changes under data/processed/layer/"
}

summary() {
  echo; echo "---------------- summary ----------------"
  printf "%-42s %-18s %s\n" "Step" "Result" "Seconds"
  for i in "${!NAMES[@]}"; do printf "%-42s %-18s %s\n" "${NAMES[$i]}" "${RESULTS[$i]}" "${SECS[$i]}"; done
  echo "Total seconds: $(( $(date +%s) - T_ALL ))"
  if [[ $RECORD -eq 1 ]]; then
    {
      echo "# Clean-environment run record"; echo
      echo "- Date: $(date +%Y-%m-%d)"; echo "- Python: $PYVER (expected $EXPECTED_PY)"
      echo "- System: $(uname -s)"
      echo "- Packages: $("$PYTHON" -m pip freeze 2>/dev/null | grep -i -E '^(pandas|numpy|pytest|matplotlib|pillow)==' | tr '\n' ' ')"; echo
      echo "| Step | Result | Seconds |"; echo "|---|---|---|"
      for i in "${!NAMES[@]}"; do echo "| ${NAMES[$i]} | ${RESULTS[$i]} | ${SECS[$i]} |"; done
      echo; echo "Total seconds: $(( $(date +%s) - T_ALL ))"
    } > "$HERE/CLEAN_RUN_RECORD.md"
    echo "Wrote innovation/replication_package/CLEAN_RUN_RECORD.md"
  fi
}

# ------------------------------------------------------------------ steps
if [[ $SKIP_INSTALL -eq 0 ]]; then step "Install pinned packages" "$PYTHON" -m pip install -r requirements.txt
else skip "Install pinned packages" "skipped (--skip-install)"; fi
step "Rebuild data layer (8 steps)"       "$PYTHON" src/build_data_layer.py
step "Layer tests"                         "$PYTHON" -m pytest tests/test_data_layer.py -q
step "Consistency checks"                  "$PYTHON" src/check_consistency.py
step "Totals checks"                       "$PYTHON" src/check_totals.py
step "Spot checks"                         "$PYTHON" src/check_spot.py
step "Build figures"                       "$PYTHON" src/build_figures.py
if [[ -f tests/test_figures.py ]]; then step "Figure tests" "$PYTHON" -m pytest tests/test_figures.py -q
else skip "Figure tests" "not run (tests/test_figures.py not found)"; fi

# ---- MODEL STEPS: PLACEHOLDER. Fill in when the 4.5 steps are documented and released.
# Known so far (MODEL_SPEC.md section 11): notebooks/05_modelling/01_model_table.ipynb builds models/inputs/model_table.csv.
# Not yet documented: the fit/forecast and scenario steps that write models/outputs/*.csv.
skip "Model steps (4.5)" "PLACEHOLDER: not run"

step "Layer unchanged after rebuild"       layer_unchanged
summary
echo "ALL STEPS PASSED"
