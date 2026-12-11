# Catalogue QA V3 — release verification
**11 December 2026 | Owner-approved public review candidate**

Source: [V3](catalog_label_qa_v3.py); [preserved V2](catalog_label_qa_v2.py).
V3 code commit: db7f524472207c7364532eba745998da25b25208.
V3 Git blob: `49e7931df741f9757f994b28933f9676a755c569`.
V3 SHA-256: `f3203e4708c13dbf6c90ed3ba2c6ec7d8c3a8cf8723e30c86bb525fd36908090`.
V2 Git blob: `9d689330db40147517cc5e535f9cb5eccc105ad2`.

## Measured verification
Local Python 3.13.5; all 12 release-package manifest entries matched. The exact V3 bytes passed the built-in 16 checks and the following 19 CLI regression checks during this release verification. V2 passed 2/6 of the first set; the earlier V3 candidate passed 11/13 of the second set. No API calls or incremental paid services.

| Case | Expected exit | Final V3 observed exit |
|---|---:|---:|
| valid | 0 | 0 |
| empty | 2 | 2 |
| invalid_category | 2 | 2 |
| duplicate | 2 | 2 |
| label_disagreement_review | 0 | 0 |
| unreviewed_disagreement | 2 | 2 |

All six produced diagnostic reports as tested.

| Case | Expected exit | Observed exit | Expected and observed flagged rows |
|---|---:|---:|---:|
| valid_bangla | 0 | 0 | 0 |
| utf8_bom | 0 | 0 | 0 |
| normalize_label | 0 | 0 | 0 |
| blank_title | 2 | 2 | 1 |
| trimmed_duplicate | 2 | 2 | 2 |
| missing_header | 2 | 2 | no report |
| duplicate_header | 2 | 2 | no report |
| extra_column | 2 | 2 | no report |
| missing_value | 2 | 2 | no report |
| quoted_comma | 0 | 0 | 0 |
| unclosed_quote | 2 | 2 | no report |
| invalid_quote_suffix | 2 | 2 | no report |
| review_formula_cell | 0 | 0 | 1 |

The formula-cell case also checked the apostrophe prefix in the exported review queue. The built-in synthetic sample has 12 records, 9 label agreements and 3 intentional disagreements. Agreement is not label accuracy.

## Run
From the repository root:
```sh
python3 projects/catalog_label_qa_v3.py --self-test
python3 projects/catalog_label_qa_v3.py --export sample_catalog.csv
python3 projects/catalog_label_qa_v3.py --input sample_catalog.csv --report-dir new_report
```
The docstring retains the original tested review-candidate filename; use the published path above. Use new output paths; existing output files are not overwritten. Exit 2 indicates empty input, validation errors or a handled parsing/I/O failure. A valid manual review queue can coexist with exit 0.

## Scope and disclosure
OpenAI ChatGPT assisted source modification, synthetic fixture design, test execution and documentation. The repository owner authorized this exact candidate release. These 35 checks are overlapping development checks, not 35 independent observations. No independent human review, client acceptance, semantic classification accuracy, production/security certification or commercial revenue is established. SKU case sensitivity and Unicode identity semantics still require buyer-specific review. Only authorized data should be processed. No private data was included in this release. V2 is preserved; no license change or CI enablement is included.
