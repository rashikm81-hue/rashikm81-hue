"""Synthetic e-commerce catalogue annotation QA demo. Python 3.10+, standard library only.
Run: python3 catalog_label_qa.py --self-test
     python3 catalog_label_qa.py --export sample_catalog.csv
No customer data, network access, or AI model calls.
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

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--export", metavar="PATH")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.export:
        with open(args.export, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)
            writer.writerows(SAMPLES)
    print(json.dumps(audit(SAMPLES), indent=2))
