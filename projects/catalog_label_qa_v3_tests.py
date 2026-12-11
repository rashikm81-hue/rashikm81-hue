"""Public synthetic regression runner for Catalogue QA V3.
AI-assisted fixtures; not independent validation. Python standard library only.
Run: python3 catalog_label_qa_v3_tests.py
"""
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

TARGET = Path(__file__).resolve().with_name("catalog_label_qa_v3.py")
HEADER = "sku,title,label_a,label_b,status\n"
CASES = [
    ("valid", HEADER + "X,Item,home,home,approved\n", 0, 0),
    ("empty", HEADER, 2, 0),
    ("invalid_category", HEADER + "X,Item,wrong,home,approved\n", 2, 1),
    ("duplicate", HEADER + "X,Item,home,home,approved\n" * 2, 2, 2),
    ("label_disagreement_review", HEADER + "X,Item,home,other,review\n", 0, 1),
    ("unreviewed_disagreement", HEADER + "X,Item,home,other,approved\n", 2, 1),
    ("valid_bangla", HEADER + "BD01,বাংলা পণ্য,home,home,approved\n", 0, 0),
    ("utf8_bom", "\ufeff" + HEADER + "A,Item,home,home,approved\n", 0, 0),
    ("normalize_label", HEADER + "A,Item, HOME , home , APPROVED \n", 0, 0),
    ("blank_title", HEADER + "A, ,home,home,approved\n", 2, 1),
    ("trimmed_duplicate", HEADER + "A,One,home,home,approved\n A ,Two,home,home,approved\n", 2, 2),
    ("missing_header", "sku,title\nA,Item\n", 2, None),
    ("duplicate_header", "sku,title,label_a,label_b,status,status\nA,Item,home,home,approved,approved\n", 2, None),
    ("extra_column", HEADER + "A,Item,home,home,approved,extra\n", 2, None),
    ("missing_value", HEADER + "A,Item,home,home\n", 2, None),
    ("quoted_comma", HEADER + 'A,"Item, large",home,home,approved\n', 0, 0),
    ("unclosed_quote", HEADER + 'A,Item,home,home,"approved', 2, None),
    ("invalid_quote_suffix", HEADER + 'A,"Item"junk,home,home,approved\n', 2, None),
    ("review_formula_cell", HEADER + "A,=1+1,home,other,review\n", 0, 1),
]


def main():
    results = []
    for name, data, expected_exit, expected_flags in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, report = root / "input.csv", root / "report"
            source.write_bytes(data.encode("utf-8"))
            run = subprocess.run([sys.executable, str(TARGET), "--input", str(source), "--report-dir", str(report)], capture_output=True, text=True, timeout=10)
            summary = report / "summary.json"
            flags = json.loads(summary.read_text(encoding="utf-8"))["flagged_records"] if summary.exists() else None
            ok = run.returncode == expected_exit and flags == expected_flags
            if name == "review_formula_cell":
                queue = report / "review_queue.csv"
                if queue.exists():
                    with queue.open(encoding="utf-8", newline="") as f:
                        row = next(csv.DictReader(f), {})
                    ok = ok and row.get("title") == "'=1+1"
                else:
                    ok = False
            results.append(dict(case=name, expected_exit=expected_exit, observed_exit=run.returncode, expected_flags=expected_flags, observed_flags=flags, passed=ok))
    print(json.dumps({"cases": results, "passed": sum(x["passed"] for x in results), "total": len(results)}, ensure_ascii=False, indent=2))
    return 0 if all(x["passed"] for x in results) else 1


if __name__ == "__main__":
    sys.exit(main())
