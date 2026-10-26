import re
from pathlib import Path
import pandas as pd

layer = sorted(p for p in Path("data/processed").rglob("*") if p.suffix in {".csv", ".parquet"})
dic = Path("docs/LAYER_DATA_DICTIONARY.md").read_text(encoding="utf-8")

def word(s, text):
    return re.search(rf"(?<![A-Za-z0-9_]){re.escape(s)}(?![A-Za-z0-9_])", text) is not None

ident = re.compile(r"(business_?name|legal_?name|^name$|address|street|postal|zip|website|url|phone|email|nei_?id)", re.I)
print(f"Layer files found: {len(layer)}\n")
all_missing = set()
for p in layer:
    df = pd.read_csv(p) if p.suffix == ".csv" else pd.read_parquet(p)
    missing = [c for c in df.columns if not word(c, dic)]
    all_missing.update(missing)
    print(f"{p.name}: {len(df)} rows, {len(df.columns)} cols | table named in dictionary: {word(p.stem, dic)} | cols not in dictionary: {len(missing)}")
    if missing: print("   ", missing)
    hits = [c for c in df.columns if ident.search(c)]
    if hits: print("    IDENTIFYING-LOOKING COLUMNS:", hits)
    if "evidence_type" in df.columns:
        print("    evidence_type values:", sorted(df["evidence_type"].dropna().unique()))
print("\nUnique column names not mentioned anywhere in the dictionary:", len(all_missing))