# Rashik Rubab Mosaddek

I’m a BBA student at Sonargaon University in Dhaka, Bangladesh. My professional interests are business operations, project coordination, e-commerce data quality and process documentation.

This profile is an evidence-limited index. Historical records, self-reported experience, software demonstrations and independent outcomes are distinguished below. Original records are retained privately; this index does not authenticate their issuers. External APEX portfolio link is omitted pending public claim-parity review. Current enrollment and work experience are self-reported unless separately authenticated.

## Documented selections, milestones & participation

### International delegate selections — selection only

- **Istanbul International Model United Nations — selected delegate, 25 November 2022.** Organizer-issued Letter of Affirmation and registration confirmation for the planned February 2023 conference in Istanbul.
- **Best Diplomats Türkiye — selected delegate, 24 November 2022.** Organizer-issued Letter of Acceptance for the planned February 2023 simulation conference, subject to fee-based confirmation.

Selection is documented; attendance, awards and official diplomatic or United Nations affiliation are not claimed.

### Google Local Guides — dated historical metrics

| Snapshot date | Metric type | Historical result |
| --- | --- | --- |
| Dhaka, 2020 | Rank / contributions | Top 15% of local contributors by points earned; 76 contributions that year |
| January 2022 annual report | Level / points | Level 5 · 703 points |
| September 2023 | Photo views | 908,166 across 18 photos |
| September 2023 | Place views | 500,000 views of an added place (Moonlight Kitchen) |
| September 2023 | Review count / views | 35 reviews · 3,100 review views |
| July 2024 | Individual review views | Exceeded 1,000 |
| November 2026 | Individual photo views | Exceeded 10,000 |

Source: dated Google Local Guides milestone and annual-report emails, reported in this portfolio. These are historical snapshots and separate metrics, not unique people reached, business revenue or current totals. Underlying email exhibits have not been independently reviewed in this audit.

### Training, participation and school award (2013–2015)

- **[Training] Basic News Production (2013):** workshop completion; certificate bears CTFB and UNICEF marks. These marks do not establish endorsement.
- **[Training] National Institute of Mass Communication (2013):** participation in radio and television programme production training.
- **[Participation] Tamaddun Majlish (2014):** participation in the essay competition commemorating the 115th birth anniversary of National Poet Kazi Nazrul Islam.
- **[School award] Trinity School & College (2015):** runner-up in the school debate competition.
- **[Participation] Sebabratee Mukta Scout Group (2015):** participation in the group's 40th-anniversary cycle hike.

Source-supported summaries; original letters and certificate photographs are retained privately for review. Issuer authentication is not claimed.

## Selected work and project stages

- **[Self-reported role] ARISTA · Site Manager, 2021–2024.** I coordinated construction-site teams, monitored quality and kept stakeholders informed about progress.
- **[Campaign plan] Global Citizen / GlobalEd.** I outlined a Pohela Boishakh IELTS and study-abroad campaign using QR enquiries and branch-level lead tracking. Date and executed conversion metrics not established in this audit.
- **[Pre-commercial] RM SellerDesk.** I documented a workflow for writing product listings in Bangla and English. It starts with one Facebook seller checking the price, measurements and options that buyers repeatedly ask about. Date and paid adoption not established in this audit.

## Current learning

I’m learning Git, GitHub and Linux to document project decisions and track how my work changes over time.

## Applied AI and data quality — working demonstrations

**[When a better average hides a worse decision](projects/synthetic-decisions.md)** · 12 December 2026  
Two simulated business cases explore how a change in demand mix or error costs can reverse a decision. Includes summary data and reproducible calculations.

**[Why review status can give away the answer](projects/catalogue-agreement-audit.md)** · 12 December 2026  
A reproducible analysis of 12 synthetic items finds 75% label agreement (κ = 0.6842). All three disagreements already carry a review flag. The note includes a runnable calculation and a proposal for a blinded test.

- [Catalogue Label Quality Assurance](projects/catalog_label_qa.py): rule-based Python example for detecting annotation disagreement, invalid categories and duplicate SKUs in a fictional e-commerce catalogue. The built-in test reports 8 assertions. The 12 synthetic records include 3 intentional disagreements for human review.
- [Version 2 CSV audit](projects/catalog_label_qa_v2.py): imports a catalogue CSV and produces a JSON summary and CSV review queue. The self-test reports 8 original assertions plus 8 additional CSV/report checks. These are overlapping test sets, not 24 independent observations. No client work or trained classifier is claimed.
- [Version 3 public review candidate](projects/catalog_label_qa_v3.py) — published 11 December 2026. The AI-assisted revision adds strict CSV parsing and a nonzero exit for empty input or reported validation errors. [Release evidence](projects/catalog_label_qa_v3_evidence.md) records 16 built-in checks and 19 synthetic CLI regression cases; [public regression runner](projects/catalog_label_qa_v3_tests.py) permits reproducibility. These are development tests, not independent validation, label accuracy, certification, or client outcomes.

```bash
python3 projects/catalog_label_qa.py --self-test
python3 projects/catalog_label_qa_v2.py --self-test
python3 projects/catalog_label_qa_v3.py --self-test
python3 projects/catalog_label_qa_v3_tests.py
```

Required CSV columns: `sku`, `title`, `label_a`, `label_b`, `status`. Use only authorized input; report directories must not already exist. A successful process exit is not sufficient proof that a catalogue is valid: inspect validation errors and review flags. V3 rejects empty inputs and reported validation errors with a nonzero exit. SKU case sensitivity and Unicode identity semantics remain subject to review. Public CI evidence is pending until an actual successful run is linked.

## Open review — NEXUS বাংলা

- [Independent reviewer call](https://github.com/rashikm81-hue/rashikm81-hue/issues/1): three distinct reviewer roles sought; 100 AI-authored development fixtures are not the proposed independently authored held-out set.
- [Public source registry nominations](https://github.com/rashikm81-hue/rashikm81-hue/issues/2): link-only nominations are subject to provenance and rights review before reuse.

As of 10 December 2026, no independent signed-off reviews or nomination comments were found in these two threads. This is an independent student-led initiative, not an official OpenAI programme or partnership.

**AI assistance disclosure:** OpenAI ChatGPT assisted the portfolio wording and software-development work. Human authorship, independent review, credential verification and commercial acceptance must be documented separately.
