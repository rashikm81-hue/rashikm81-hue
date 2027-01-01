# Rashik Rubab Mosaddek

[<img src="https://rashik-mosaddek-portfolio.brawnyporpoise6.chatgpt.site/rashik-profile.webp" alt="Rashik Rubab Mosaddek" width="180">](https://rashik-mosaddek-portfolio.brawnyporpoise6.chatgpt.site/)

**Director, The Little Gym Bangladesh · Youth Entrepreneur**

I am Rashik Rubab Mosaddek, also known as Rashik Mosaddek, based in Dhaka, Bangladesh. I describe my professional role as Director of The Little Gym Bangladesh and focus on business operations, venture development, catalogue data quality and practical digital tools for small businesses. I am pursuing a BBA in HRM at Sonargaon University. The director role is self-reported; formal appointment and equity records have not been independently verified here.

**[Rashik Mosaddek — Professional Portfolio](https://rashik-mosaddek-portfolio.brawnyporpoise6.chatgpt.site/)** · [AMI 16 seller guide](https://rashik-mosaddek-portfolio.brawnyporpoise6.chatgpt.site/ami-16/) · [GitHub project evidence](#applied-ai-and-data-quality--working-demonstrations)

I build offline learning tools in Bangla and English and use small, reproducible examples to show how I would check a catalogue, prioritize a review queue and explain a business decision. My student status and work experience are self-reported. These public examples use fictional records.

## [RM Legacy · হাতবদল](legacy/)

[<img src="legacy/dhaka.jpg" alt="হাতবদল · Two friends exchanging a book in Dhaka" width="560">](legacy/)

**স্কুলের মেলায় ২৪টি বই এসেছে। ৬৮০ টাকা থাকলে কতগুলো রাখা যাবে?** বাজেটের পাশাপাশি বইয়ের মালিক কী বলেছেন, সেটাও হিসাবের অংশ।

[বাংলায় খেলো / Try the book swap](legacy/) · [Print a worksheet in Bangla or English](legacy/Pass-it-on.pdf) · [Download the offline collection](https://github.com/rashikm81-hue/rashikm81-hue/raw/refs/heads/main/legacy/RM-Legacy.zip)

## RM Youth Lab · তুমি হলে কী করতে?

**২০টি চাবির রিংয়ের প্রতিটিতে ২০ টাকা ছাড় দিলে মোট লাভ কত কমবে?** আগে আন্দাজ করো, তারপর দাম বদলে দেখো। বন্ধুর সঙ্গে আরও দুটো সিদ্ধান্ত নাও। কোন পণ্যের তথ্য আবার যাচাই করবে? কেউ অনুমতি ফিরিয়ে নিলে এআই কীভাবে উত্তর দেবে?

[শিক্ষার্থীর অনুশীলন ও শিক্ষকের উত্তরপত্র · PDF](youth-lab/RM-Lab.pdf) · [অফলাইন অনুশীলন ডাউনলোড](https://github.com/rashikm81-hue/rashikm81-hue/raw/refs/heads/main/youth-lab/RM-Lab.html) · [Source](youth-lab/RM-Lab.html)

A 15-minute activity in Bangla for pairs. Print page 1 for students and keep page 2 for discussion. Or open the downloaded HTML in a browser to try different prices. No sign-in or student data required.

## Open Math · খোলা খাতা

**[খোলা খাতা · Open Math](open-math/)** — Practise arithmetic in Bangla or English, including everyday change in taka. The offline tool needs no account. [Open the 96-question printable booklet and answer keys](open-math/Math-Book.pdf).

## International catalogue pilot · AMI 16

**US$49 for a five-listing review.** For small e-commerce retailers, I review the information buyers rely on: product titles, category labels, option names, measurements, variant consistency and missing or conflicting specifications.

- Deliverable: a spreadsheet of original fields, proposed corrections, reasons and facts requiring seller confirmation.
- No store administrator access is required; public product URLs or a seller-authorized sample CSV are sufficient for scoping.
- Scope, payment method and delivery date are agreed before paid work begins. This is a service offer, not an income or conversion guarantee.

[View my professional portfolio and AMI 16 seller guide](https://rashik-mosaddek-portfolio.brawnyporpoise6.chatgpt.site/ami-16/) · [Check the reproducible QA code](projects/catalog_label_qa_v3.py) · [Review its synthetic test evidence](projects/catalog_label_qa_v3_evidence.md).

## Catalogue review demo

**[Download the interactive demo · English / বাংলা](https://github.com/rashikm81-hue/rashikm81-hue/raw/refs/heads/main/Portfolio.html)** · [View the HTML source](Portfolio.html)

Open the downloaded file in a browser. Select **05A** and switch from **Status only** to **Conflicts only**. The desk mat is marked approved even though its two labels disagree. All 24 rows are synthetic. The demo runs offline.

| Question | Work sample | What you can check |
|---|---|---|
| Which listings need a label decision? | [Review queue walkthrough](projects/review-scope.md) | Trace six conflicting rows through two queues and reproduce the counts. |
| Can an average hide a loss? | [Stock and payment decisions](projects/synthetic-decisions.md) | Change the demand mix or cost of a wrong match. |
| Can a workflow flag give away the answer? | [Agreement audit](projects/catalogue-agreement-audit.md) | Compare raw agreement and chance-adjusted agreement on 12 items. |

**For a catalogue pilot**, a useful starting point is a fictional CSV showing your column layout and a written rule for exceptions. Please keep customer information, credentials and private files out of public issues.

## Applied AI and data quality — working demonstrations

**[When a better average hides a worse decision](projects/synthetic-decisions.md)** · 12 December 2026
Two simulated business cases explore how a change in demand mix or error costs can reverse a decision. Includes summary data and reproducible calculations.

**[Why review status can give away the answer](projects/catalogue-agreement-audit.md)** · 12 December 2026
A reproducible analysis of 12 synthetic items finds 75% label agreement (κ = 0.6842). All three disagreements already carry a review flag. The note includes a runnable calculation and a proposal for a blinded test.

- [Catalogue Label Quality Assurance](projects/catalog_label_qa.py): rule-based Python example for detecting annotation disagreement, invalid categories and duplicate SKUs in a fictional e-commerce catalogue. The built-in test reports 8 assertions. The 12 synthetic records include 3 intentional disagreements for human review.
- [Version 2 CSV audit](projects/catalog_label_qa_v2.py): imports a catalogue CSV and produces a JSON summary and CSV review queue. The self-test reports 8 original assertions plus 8 additional CSV/report checks. These are overlapping test sets, not 24 independent observations. No client work or trained classifier is claimed.
- [Version 3 public review candidate](projects/catalog_label_qa_v3.py) — published 11 December 2026. The AI-assisted revision adds strict CSV parsing and a nonzero exit for empty input or reported validation errors. [Release evidence](projects/catalog_label_qa_v3_evidence.md) records 16 built-in checks and 19 synthetic CLI regression cases; [public regression runner](projects/catalog_label_qa_v3_tests.py) permits reproducibility. These are development tests, not independent validation, label accuracy, certification, or client outcomes.

```bash
python3 -I projects/review_scope.py
python3 projects/catalog_label_qa.py --self-test
python3 projects/catalog_label_qa_v2.py --self-test
python3 projects/catalog_label_qa_v3.py --self-test
python3 projects/catalog_label_qa_v3_tests.py
```

Required CSV columns: `sku`, `title`, `label_a`, `label_b`, `status`. Use only authorized input; report directories must not already exist. A successful process exit is not sufficient proof that a catalogue is valid: inspect validation errors and review flags. V3 rejects empty inputs and reported validation errors with a nonzero exit. SKU case sensitivity and Unicode identity semantics remain subject to review.

**What the workflow covers.** The [manual workflow](.github/workflows/qa-verify.yml) calls the original and V2 self-tests plus a supplementary V2 fixture script. It does not invoke V3 or its regression runner. Check [Actions history](https://github.com/rashikm81-hue/rashikm81-hue/actions) against the exact commit before citing a result. V3 evidence here comes from the linked local release checks. Hosted test runs alone cannot establish independent review.

## Open review — NEXUS বাংলা

- [Independent reviewer call](https://github.com/rashikm81-hue/rashikm81-hue/issues/1): three distinct reviewer roles sought; 100 AI-authored development fixtures are not the proposed independently authored held-out set.
- [Public source registry nominations](https://github.com/rashikm81-hue/rashikm81-hue/issues/2): link-only nominations are subject to provenance and rights review before reuse.

Review status on 14 December 2026 — no comments were visible on either issue. The linked examples have no documented independent sign-off in these threads.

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

## Evidence boundaries

The original historical records remain private. This index does not authenticate their issuers. The external APEX portfolio link remains on hold pending a public claim review.

**AI assistance disclosure:** OpenAI ChatGPT assisted the portfolio wording and software-development work. Human authorship, independent review, credential verification and commercial acceptance must be documented separately.
