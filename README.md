# Rashik Rubab Mosaddek

I’m a BBA student at Sonargaon University in Dhaka, Bangladesh. I’m open to business operations, project coordination and process documentation roles.

[Visit my APEX business portfolio](https://rashik-mosaddek-apex-rashikm81-9272.vercel.app)

## Selected work

- **ARISTA · Site Manager, 2021–2024.** I coordinated construction-site teams, monitored quality and kept stakeholders informed about progress.
- **Global Citizen / GlobalEd · Campaign planning.** I outlined a Pohela Boishakh IELTS and study-abroad campaign using QR enquiries and branch-level lead tracking.
- **RM SellerDesk · In development.** I documented a workflow for writing product listings in Bangla and English. It starts with one Facebook seller checking the price, measurements and options that buyers repeatedly ask about.

## Communication and community

I completed a basic news production workshop in 2013 and attended follow-up radio and television production training in Dhaka. In 2015, I earned runner-up recognition in a school debate competition and participated in a scout cycle hike.

[View my achievement portfolio and four certificates (PDF)](https://github.com/rashikm81-hue/rashikm81-hue/blob/main/Rashik_Master_Achievement_Portfolio.pdf)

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
