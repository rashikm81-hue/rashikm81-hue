"""E-commerce catalogue annotation QA utility (v3 review candidate). Python 3.10+, standard library only.
Run: python3 catalog_label_qa_v3_review.py --self-test
     python3 catalog_label_qa_v3_review.py --export sample_catalog.csv
Local processing only. Supply only authorized catalogue data.
"""
import argparse
import csv
import json
from collections import Counter

CATEGORIES = {"clothing", "electronics", "home", "beauty", "other"}
STATUSES = {"approved", "review"}
SAMPLES = [
    ("SKU-001", "Cotton shirt", "clothing", "clothing", "approved"),
    ("SKU-002", "USB cable", "electronics", "electronics", "approved"),
    ("SKU-003", "Glass mug", "home", "home", "approved"),
    ("SKU-004", "Face cleanser", "beauty", "beauty", "approved"),
    ("SKU-005", "Desk mat", "home", "electronics", "review"),
    ("SKU-006", "Wireless mouse", "electronics", "electronics", "approved"),
    ("SKU-007", "Canvas tote", "clothing", "other", "review"),
    ("SKU-008", "Pillow cover", "home", "home", "approved"),
    ("SKU-009", "Hand cream", "beauty", "beauty", "approved"),
    ("SKU-010", "Gift card", "other", "other", "approved"),
    ("SKU-011", "Phone stand", "electronics", "home", "review"),
    ("SKU-012", "Denim jacket", "clothing", "clothing", "approved"),
]
HEADER = ("sku", "title", "label_a", "label_b", "status")

def audit(rows):
    seen, errors = set(), []
    agreed, review = 0, 0
    for sku, title, a, b, status in rows:
        if not sku or sku in seen:
            errors.append(f"{sku}: empty or duplicate SKU")
        seen.add(sku)
        if not title.strip():
            errors.append(f"{sku}: missing title")
        if a not in CATEGORIES or b not in CATEGORIES:
            errors.append(f"{sku}: invalid category")
        if status not in STATUSES:
            errors.append(f"{sku}: invalid status")
        if a != b and status != "review":
            errors.append(f"{sku}: disagreement requires review")
        agreed += a == b
        review += status == "review"
    return {"records": len(rows), "agreements": agreed,
            "agreement_percent": round(100 * agreed / len(rows), 2) if rows else None,
            "review_queue": review, "validation_errors": errors,
            "label_a_counts": dict(sorted(Counter(r[2] for r in rows).items()))}

def self_test():
    result = audit(SAMPLES)
    assert result["records"] == 12
    assert result["agreements"] == 9
    assert result["agreement_percent"] == 75.0
    assert result["review_queue"] == 3
    assert not result["validation_errors"]
    assert audit([("D", "Item", "invalid", "other", "approved")])["validation_errors"]
    assert audit([SAMPLES[0], SAMPLES[0]])["validation_errors"]
    assert audit([])["agreement_percent"] is None
    print("PASS: 8 assertions (synthetic fixtures only)")


from pathlib import Path
from tempfile import TemporaryDirectory

def read_catalog(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(HEADER).issubset(reader.fieldnames):
            raise ValueError("CSV must contain unique headers: " + ", ".join(HEADER))
        rows = []
        for line, row in enumerate(reader, 2):
            if None in row or any(row[k] is None for k in HEADER):
                raise ValueError(f"Malformed CSV record at line {line}")
            rows.append(tuple(row[k].strip() if k in ("sku", "title") else row[k].strip().lower() for k in HEADER))
        return rows

def review_rows(rows):
    counts = Counter(r[0] for r in rows)
    flagged = []
    for i, (sku, title, a, b, status) in enumerate(rows, 2):
        reasons = []
        if not sku or counts[sku] > 1:
            reasons.append("missing_or_duplicate_sku")
        if not title:
            reasons.append("missing_title")
        if a not in CATEGORIES or b not in CATEGORIES:
            reasons.append("invalid_category")
        if status not in STATUSES:
            reasons.append("invalid_status")
        if a != b:
            reasons.append("label_disagreement")
        if status == "review":
            reasons.append("manual_review")
        if reasons:
            flagged.append((i, sku, title, a, b, status, ";".join(reasons)))
    return flagged

def safe_cell(value):
    s = str(value)
    return "'" + s if s.lstrip().startswith(("=", "+", "-", "@")) or s.startswith(("\t", "\r", "\n")) else s

def write_csv(path, header, rows):
    with open(path, "x", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(tuple(safe_cell(x) for x in r) for r in rows)

def run_report(rows, directory):
    dest = Path(directory)
    dest.mkdir(parents=True, exist_ok=False)
    result = audit(rows)
    flagged = review_rows(rows)
    result["flagged_records"] = len(flagged)
    result["scope"] = "Rule-based QA; category correctness requires human review."
    (dest / "summary.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    write_csv(dest / "review_queue.csv", ("row",) + HEADER + ("reasons",), flagged)
    return result

def extended_test():
    self_test()
    assert len(review_rows(SAMPLES)) == 3
    assert len(review_rows([SAMPLES[0], SAMPLES[0]])) == 2
    assert safe_cell("=1+1") == "'=1+1"
    assert safe_cell("plain") == "plain"
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        sample = root / "sample.csv"
        write_csv(sample, HEADER, SAMPLES)
        assert read_catalog(sample) == SAMPLES
        result = run_report(read_catalog(sample), root / "report")
        assert result["flagged_records"] == 3
        assert len((root / "report" / "review_queue.csv").read_text().splitlines()) == 4
        bad = root / "bad.csv"
        bad.write_text("sku,title\n1,Item\n", encoding="utf-8")
        try:
            read_catalog(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("Malformed headers accepted")
    print("PASS: 8 additional checks (CSV and report workflow)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--export", metavar="PATH", help="Create a synthetic sample CSV")
    parser.add_argument("--input", metavar="CSV", help="Read an authorized catalogue CSV")
    parser.add_argument("--report-dir", metavar="NEW_DIR", help="Create a new report folder")
    args = parser.parse_args()
    try:
        if args.self_test:
            extended_test()
        if args.export:
            write_csv(args.export, HEADER, SAMPLES)
        rows = read_catalog(args.input) if args.input else SAMPLES
        result = run_report(rows, args.report_dir) if args.report_dir else audit(rows)
        print(json.dumps(result, indent=2))
        # Nonzero exit for empty or structurally invalid input; report is retained.
        if not rows or result["validation_errors"]:
            parser.exit(2, "Quality gate failed: empty input or validation errors.\n")
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")
