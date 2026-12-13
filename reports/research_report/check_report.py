#!/usr/bin/env python3
"""Lint the research report sections (Deliverable 4.2).

Run from the repository root:
    python reports/research_report/check_report.py
    python reports/research_report/check_report.py --out reports/research_report/build/lint_report.txt

What it checks (rules come from REPORT_STANDARDS.md and the standing rules):
  FLAG  banned claims (for example "succession closure", "owners are aging", "will close because",
        "jobs at risk", a risk ranking, "employs" beside a number, the NEI and CBC totals added or averaged)
  FLAG  the fixed numbers (14,395; 9,759; 53.1%; 23.3%; 18.9%; 212,091) written differently from the standard
  FLAG  municipality names that do not match the layer (for example "St Catharines", "Niagara on the Lake")
  WARN  a table with no "Source:" line under it (the Number trace tables and source lists are exempt)
  WARN  NEI and CBC figures that look subtracted ("the difference is ...")

A banned phrase inside a sentence that denies it ("cannot show what Niagara owners plan", or a bullet under
"The evidence cannot support") is a limitation, not a claim. It is listed as REVIEWED, with the sentence, so a
person can see it, and it is not counted as a violation.

Exit code: 0 when there are no FLAGs, 1 when there is at least one. Warnings never fail the run.
The linter only reads files. It never changes a section.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
LAYER_FILE = REPO / "data" / "processed" / "layer" / "core_municipality_sector.csv"
FALLBACK_MUNICIPALITIES = ["Fort Erie", "Grimsby", "Lincoln", "Niagara Falls", "Niagara-on-the-Lake", "Pelham",
                           "Port Colborne", "St. Catharines", "Thorold", "Wainfleet", "Welland", "West Lincoln"]

# (label, regex). Case-insensitive.
BANNED = [
    ("succession closure", r"succession[- ]closures?"),
    ("owners are aging", r"owners?\s+(?:are|is)\s+(?:aging|ageing)"),
    ("Niagara owners plan", r"niagara\s+owners?\s+plans?"),
    ("will close because", r"will\s+close\s+because"),
    ("risk ranking or 'high risk'", r"\b(?:highest|higher|high)(?:\s+succession)?\s+risk\b"),
    ("jobs at risk", r"\bjobs?\s+(?:are\s+)?at\s+risk\b"),
    ("'employs' beside a number", r"\bemploys?\b[^.\n|]{0,40}\d"),
    ("'Niagara employs'", r"niagara\s+employs"),
    ("self-employed people are business owners", r"self-employed\s+(?:people|workers)\s+are\s+(?:business\s+)?owners"),
    ("NEI and CBC added (24,154)", r"\b24,154\b"),
    ("NEI and CBC averaged (12,077)", r"\b12,077\b"),
    ("NEI and CBC added in a sum", r"14,395\s*\+\s*9,759|9,759\s*\+\s*14,395"),
]
NEGATION = re.compile(r"\b(?:cannot|can\s+not|can't|not|no|never|without|nor|neither|unable|avoid|isn't|aren't|"
                      r"doesn't|don't|won't|must\s+not|should\s+not|prevents?|preclud(?:e|es|ed)|rules?\s+out|"
                      r"unsupported|insufficient)\b", re.I)
NEG_HEADING = re.compile(r"cannot|can not|does not|do not|not support|not say|not show|limits|limitations", re.I)

# Fixed numbers: (canonical text, regex that finds the number in any spelling)
SEP = r"[,. \u00a0\u202f]?"
FIXED = [
    ("14,395", r"(?<![\d,.])14" + SEP + r"395(?!\d)"),
    ("9,759", r"(?<![\d,.])9" + SEP + r"759(?!\d)"),
    ("212,091", r"(?<![\d,.])212" + SEP + r"091(?!\d)"),
    ("53.1%", r"(?<![\d.,])53[.,]1(?:0+)?\s*(?:%|percent|per cent)(?![\w])"),
    ("23.3%", r"(?<![\d.,])23[.,]3(?:0+)?\s*(?:%|percent|per cent)(?![\w])"),
    ("18.9%", r"(?<![\d.,])18[.,]9(?:0+)?\s*(?:%|percent|per cent)(?![\w])"),
]
# Municipality names: canonical name -> regex that finds the name in any plausible spelling
MUNI_PATTERNS = {
    "Fort Erie": r"\b(?:Fort|Ft\.?)[\s\-]*Erie\b",
    "Grimsby": r"\bGrimsb[yi]e?\b",
    "West Lincoln": r"\bW(?:est|\.)?[\s\-]*Lincoln\b",
    "Niagara Falls": r"\bNiagara[\s\-]*Falls?\b",
    "Niagara-on-the-Lake": r"\bNiagara[\s\-]*on[\s\-]*the[\s\-]*Lake\b",
    "Pelham": r"\bPelh[ae]m\b",
    "Port Colborne": r"\bPort[\s\-]*Colbo?u?r?ne\b",
    "St. Catharines": r"\b(?:St\.?|Saint)[\s\-]*Cath[ae]r[iy]nes?\b",
    "Thorold": r"\bTho?rr?old\b",
    "Wainfleet": r"\bWain[\s\-]*fl?e[ae]t\b",
    "Welland": r"\bWel+and\b",
}


def municipalities():
    if LAYER_FILE.exists():
        with open(LAYER_FILE, newline="", encoding="utf-8") as f:
            names = sorted({r["geography"] for r in csv.DictReader(f) if r["geography_level"] == "municipality"})
        if len(names) == 12:
            return names, "read from the layer"
    return FALLBACK_MUNICIPALITIES, "fallback list (layer file not found)"


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def sentence_around(text, start, end):
    left = max(text.rfind(s, 0, start) for s in ("\n", ". ", "? ", "! "))
    left = left + 1 if left >= 0 else 0
    cands = [i for i in (text.find(s, end) for s in ("\n", ". ", "? ", "! ")) if i != -1]
    right = min(cands) if cands else len(text)
    return re.sub(r"\s+", " ", text[left:right + 1]).strip()


def heading_above(text, pos):
    for line in reversed(text[:pos].split("\n")):
        if line.startswith("#"):
            return line.lstrip("# ").strip()
    return ""


def lint(path, canon_names):
    text = path.read_text(encoding="utf-8")
    flags, reviewed, warns = [], [], []
    for m in re.finditer("\ufeff", text):
        warns.append((line_of(text, m.start()), "invisible character U+FEFF (byte-order mark). The build removes it; "
                      "the author should save the file as UTF-8 without BOM"))

    for label, rx in BANNED:
        for m in re.finditer(rx, text, re.I):
            ln, sent = line_of(text, m.start()), sentence_around(text, m.start(), m.end())
            head = heading_above(text, m.start())
            if NEGATION.search(sent) or NEG_HEADING.search(head):
                reviewed.append((ln, label, sent))
            else:
                flags.append((ln, f"banned claim '{label}': {sent[:140]}"))

    for canon, rx in FIXED:
        for m in re.finditer(rx, text):
            if m.group(0) != canon:
                flags.append((line_of(text, m.start()), f"number written '{m.group(0)}', standard is '{canon}'"))
    for m in re.finditer(r"212,090(?!\.5)", text):
        flags.append((line_of(text, m.start()), "'212,090' found; the rounded midpoint is 212,091 (the layer value is 212,090.5)"))

    for canon, rx in MUNI_PATTERNS.items():
        for m in re.finditer(rx, text, re.I):
            if m.group(0) != canon:
                flags.append((line_of(text, m.start()), f"municipality written '{m.group(0)}', layer name is '{canon}'"))

    lines = text.split("\n")
    heading = ""
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("#"):
            heading = s.lstrip("# ").strip()
        if s.startswith("|"):
            start = i
            while i < len(lines) and lines[i].strip().startswith("|"):
                i += 1
            first = lines[start].strip().strip("|").split("|")[0].strip().lower()
            exempt = (("trace" in heading.lower()) or first in ("source", "number in text", "do not write")
                      or path.name in ("GLOSSARY.md", "REFERENCES.md"))
            if not exempt:
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                nxt = re.sub(r"^[\s*_>`]+", "", lines[j]).lower() if j < len(lines) else ""
                if not nxt.startswith("source"):
                    warns.append((start + 1, "table has no 'Source:' line under it"))
            continue
        i += 1

    for m in re.finditer(r"\bdifference\b[^.\n|]{0,30}[\u2212-]?\d[\d,]*", text, re.I):
        warns.append((line_of(text, m.start()), "check: NEI and CBC counts must not be subtracted; if this is the "
                      "layer 'difference' column, call it a gap between sources, not a count: "
                      + re.sub(r"\s+", " ", m.group(0))[:70]))
    return flags, reviewed, warns


def files_to_scan(explicit):
    if explicit:
        return [Path(p) for p in explicit]
    out = [p for p in sorted(ROOT.glob("*.md")) if re.match(r"^\d\d_.*\.md$", p.name)]
    out += [ROOT / n for n in ("GLOSSARY.md", "REFERENCES.md") if (ROOT / n).exists()]
    return out


def main():
    ap = argparse.ArgumentParser(description="Lint the research report sections")
    ap.add_argument("--out", help="also write the report to this file")
    ap.add_argument("files", nargs="*", help="files to check (default: the report sections)")
    args = ap.parse_args()

    names, how = municipalities()
    lines = ["Report lint (Deliverable 4.2)", f"Municipality names: {len(names)} {how}", ""]
    n_flag = n_rev = n_warn = 0
    for path in files_to_scan(args.files):
        flags, reviewed, warns = lint(path, names)
        n_flag, n_rev, n_warn = n_flag + len(flags), n_rev + len(reviewed), n_warn + len(warns)
        lines.append(f"{path.name}: {len(flags)} FLAG, {len(reviewed)} REVIEWED, {len(warns)} WARN")
        for ln, msg in sorted(flags):
            lines.append(f"  FLAG  line {ln}: {msg}")
        for ln, label, sent in sorted(reviewed):
            lines.append(f"  REVIEWED (denied, not a claim) line {ln} [{label}]: {sent[:130]}")
        for ln, msg in sorted(warns):
            lines.append(f"  WARN  line {ln}: {msg}")
    lines += ["", f"Total: {n_flag} FLAG, {n_rev} REVIEWED, {n_warn} WARN",
              "Result: " + ("PASS (no flags)" if n_flag == 0 else "FAIL (fix or send each FLAG to the section author)")]
    report = "\n".join(lines)
    print(report)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(report + "\n", encoding="utf-8")
    return 1 if n_flag else 0


if __name__ == "__main__":
    sys.exit(main())
