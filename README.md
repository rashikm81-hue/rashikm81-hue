# Rashik Rubab Mosaddek

I’m a BBA student at Sonargaon University in Dhaka, Bangladesh. I’m open to business operations, project coordination and process documentation roles.

[Visit my APEX business portfolio](https://rashik-mosaddek-apex-rashikm81-9272.vercel.app)

## Selected achievements

### International delegate selections

- **Istanbul International Model United Nations — selected delegate, 25 November 2022.** Organizer-issued Letter of Affirmation and registration confirmation for the planned February 2023 conference in Istanbul.
- **Best Diplomats Türkiye — selected delegate, 24 November 2022.** Organizer-issued Letter of Acceptance for the planned February 2023 simulation conference, subject to fee-based confirmation.

Selection is documented; attendance, awards and official diplomatic or United Nations affiliation are not claimed.

### Google Local Guides — community contribution

| Historical milestone | Result |
| --- | --- |
| Dhaka, 2020 | Top 15% of local contributors by points earned; 76 contributions that year |
| January 2022 annual report | Level 5 · 703 points |
| September 2023 | 908,166 photo views across 18 photos |
| September 2023 | 500,000 views of an added place (Moonlight Kitchen) |
| September 2023 | 35 reviews · 3,100 review views |
| July 2024 | Individual review exceeded 1,000 views |
| November 2026 | Individual photo exceeded 10,000 views |

Source: dated Google Local Guides milestone and annual-report emails. These are historical snapshots and separate metrics, not unique people reached, business revenue or current totals.

### Cultural heritage, communication and community

- **Tamaddun Majlish (2014):** participation in the essay competition commemorating the 115th birth anniversary of National Poet Kazi Nazrul Islam.
- **Basic News Production (2013):** workshop completion; certificate bears CTFB and UNICEF marks.
- **National Institute of Mass Communication (2013):** participation in radio and television programme production training.
- **Trinity School & College (2015):** runner-up in the school debate competition.
- **Sebabratee Mukta Scout Group (2015):** participation in the group's 40th-anniversary cycle hike.

Source-supported summaries; original letters and certificate photographs are retained privately for review. Issuer authentication is not claimed.

## Selected work

- **ARISTA · Site Manager, 2021–2024.** I coordinated construction-site teams, monitored quality and kept stakeholders informed about progress.
- **Global Citizen / GlobalEd · Campaign planning.** I outlined a Pohela Boishakh IELTS and study-abroad campaign using QR enquiries and branch-level lead tracking.
- **RM SellerDesk · In development.** I documented a workflow for writing product listings in Bangla and English. It starts with one Facebook seller checking the price, measurements and options that buyers repeatedly ask about.

## Current learning

I’m learning Git, GitHub and Linux to document project decisions and track how my work changes over time.

## Applied AI and data quality — working demonstration

- [Catalogue Label Quality Assurance](projects/catalog_label_qa.py): a dependency-free Python example for detecting annotation disagreement, invalid categories and duplicate SKUs in a fictional e-commerce catalogue. Includes CSV export and self-tests.
- Tested on a Linux workstation: 8 assertions passed. The 12 synthetic records include 3 intentional disagreements for human review. This is a demonstration, not client work or a production accuracy claim.

Run locally with `python3 projects/catalog_label_qa.py --self-test --export sample_catalog.csv`.

### Version 2: CSV audit and report generation

[Source code](projects/catalog_label_qa_v2.py) — imports a catalogue CSV, identifies records needing human review, and produces a JSON summary and review queue CSV. Local processing; no API keys or dependencies beyond Python. Tested on Linux: 16 self-test checks passed using synthetic inputs. Rule-based quality checks, not a trained classifier.

```bash
python3 projects/catalog_label_qa_v2.py --export sample_catalog.csv
python3 projects/catalog_label_qa_v2.py --self-test --input sample_catalog.csv --report-dir qa_report
```

Required CSV columns: `sku`, `title`, `label_a`, `label_b`, `status`. Use only authorized input; report directories must not already exist.
