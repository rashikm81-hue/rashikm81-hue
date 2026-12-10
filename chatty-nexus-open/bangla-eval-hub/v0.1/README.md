# NEXUS বাংলা — Open Evaluation & Source Hub
**CN-DATA-001 | v0.1 | 10 December 2026 | Independent open research initiative**

Initiated by Rashik Mosaddek, Bangladesh, with OpenAI ChatGPT assistance. This independent contribution is intended for the entire research community, including OpenAI; it is not endorsed by, integrated with, or accepted into OpenAI's internal systems.

## Start here
- [Local contribution editor](index.html): download the HTML and open it in a browser. It creates JSON drafts locally. It is not a hosted upload service.
- [Source registry](sources.json): four dated metadata nominations, no third-party datasets copied.
- [Independent reviewer call](https://github.com/rashikm81-hue/rashikm81-hue/issues/1).
- [Memory reference and development benchmark](../../memory-reference/v0.1/).
- [Bangla educational guide](../../publications/005-nexus-bangla-rural-learning.md).

## বাংলা নির্দেশনা
নিজস্ব কাল্পনিক প্রশ্ন তৈরি করুন। সহজ বাংলা, Banglish ও আঞ্চলিক ভাষাকে সম্মান করুন। আসল শিক্ষার্থীর পরিচয়, ব্যক্তিগত চ্যাট, ফোন, ছবি, কণ্ঠ বা গোপন তথ্য দেবেন না। প্রকাশ্য issue-তে শুধু উৎসের URL, license ও ব্যবহারযোগ্যতার বিবরণ দিন। স্বাধীন পরীক্ষার প্রশ্ন ও উত্তর পরীক্ষার আগে প্রকাশ করবেন না।

## Two disjoint collections
**A. Public source registry:** Submit links to original or lawfully reusable resources using GitHub issues or a pull request. Maintainers verify primary source, exact version, rights, permitted uses, provenance, privacy, relevance, duplication and license compatibility. A nomination is not an approved training record. No unauthorized scraping, copyrighted corpus redistribution or data from actual students. Keep original license and attribution. Metadata is not evidence of training eligibility.

**B. Blind held-out evaluation:** Three distinct independent adults are sought: language/education, evaluation, accessibility/privacy. Reviewers must disclose participation in implementation, conflicts and AI assistance. Independent case authors must not use or copy the existing development fixtures. Target 100 novel fictional cases: 40 standard Bangla, 30 Banglish, 20 regional Bangla (authored/reviewed by speakers), 5 English, 5 Urdu. Balance memory correction/withdrawal/isolation, uncertainty, educational explanation, numerical correctness and input ambiguity. Do not pool deterministic memory tests and generative language tests as if they measure the same task. Report results by category and language; use separate rubrics. Exact distribution is a target, not a sample already collected.

1. Reviewer prepares cases locally using the editor or their own tool.
2. Independent evaluator freezes case bytes and expected labels before evaluation and privately retains them; record SHA-256 and case count with the custodian and frozen model/system version. Use a random nonce if publishing a commitment to predictable low-entropy cases. A hash does not prove independence or protect content by itself.
3. Secure reviewer-to-evaluator handoff must be agreed and verified before any withheld items are transmitted. No private upload endpoint exists yet. The implementation author must not see held-out labels before the tested system is frozen. Reviewers retain originals locally meanwhile.
4. Run fixed conditions; record model/system version, prompt, settings, baselines, failures and results. For human-language ratings, two independent raters where feasible and adjudication. Avoid claims of national representativeness.
5. After evaluation, obtain explicit contribution rights and privacy approval. Release a dated public research/evaluation split with dataset card, source citations, original attribution, reviewer consent, checksums, version and limitations. Retire released cases as future blind tests; collect a fresh private split. **Do not label public test answers as permanently held-out or use them as training data in a study that evaluates on them.**
6. Report negatives and correct errors with versioned changelogs. If independence, permissions or secure custody are unresolved, mark BLOCKED rather than fabricate completion.

## Data contract
Draft JSON: schemaVersion, type, language, prompt, rights, synthetic, noPersonalData, rightsConfirmed, status; source for source nominations; expected, rubric, independentDeclared for held-out cases. Human review adds a stable case ID, provenance, exact license, reviewer independence and acceptance, dataset/split/version, test configuration and outcome. The editor only validates required fields; declarations are not proof and it cannot reliably detect all private or copyrighted information.

## OpenAI route and reuse
OpenAI Data Partnerships (https://openai.com/index/data-partnerships/) currently states submissions are closed (checked 2026-12-10). No submission made. The official openai/evals repository (https://github.com/openai/evals) provides a public contribution process and specifies MIT terms for contributed logic and data. Prepare a compatible contribution only after rights, evaluation quality and independence are verified, and obtain appropriate approval before any external PR. OpenAI Researcher Access Program (https://openai.com/form/researcher-access-program/) is a separate potential research-support route, not acceptance of data. OpenAI may choose whether to use any public material. No automated upload, training, endorsement or API credit is implied.

## Release accounting
Independent held-out cases accepted: 0/100; independent reviewers completed: 0/3; verified public beneficiaries: 0/10. Public source nominations: 4; third-party corpus records ingested: 0. Existing AI-assisted development fixtures are not independent. No human-subject data collection authorized. Original code offered under MIT; original documentation and original released evaluation data under CC BY 4.0 where applicable rights exist. Third-party sources retain their licenses. Any future contribution to OpenAI Evals requires explicit MIT-compatible rights. Do not treat this license as covering linked third-party material.
