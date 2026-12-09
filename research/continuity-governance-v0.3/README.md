# Beyond the Interface: Consent-Governed Memory for Longitudinal Human–AI Companionship

**Full journal-style research manuscript | Version 0.3 | 10 December 2026**  
**CHATTY NEXUS Research Initiative 001**  
**Project originator and proposed author:** Rashik Rubab Mosaddek, independent student researcher; BBA student, Sonargaon University, Bangladesh.  
**Status:** Public pre-review working paper. The proposed author must review, verify and accept accountability before journal submission. No institutional endorsement, peer review, acceptance, or DOI is claimed.

## Abstract

Longitudinal conversational agents may support education and personal continuity, but memory errors, unauthorized retrieval and misplaced social reliance can undermine their usefulness. We present CARE (Continuity, Agency, Reliability and Embodiment), a proposed framework that separates application-level personalization from perceived companionship and future physical embodiment. A deterministic engineering pilot compared latest-value retrieval, confirmed-value retrieval and consent-governed retrieval on 270 synthetic fixtures per policy. A subsequent stress suite compared latest-value retrieval, the frozen governed policy (v0.2), and a hardened policy (v0.3) across 480 parameterized fixtures, each evaluated in three input orderings. In the stress suite, the frozen policy produced 840/1,440 correct decisions (58.3%), versus 480/1,440 (33.3%) for latest-value retrieval. It returned inappropriate values in 240 cases requiring abstention and abstained incorrectly in 120 answerable cases. The hardened policy returned the expected result on all 1,440 ordered fixtures. The original and new suites together generated 5,130 policy decisions; these are repeated deterministic tests, not independent human observations. The perfect hardened score reflects implementation against constructed requirements and does not establish security, generalization, model intelligence or psychological benefit. We specify an independently reviewed bilingual benchmark and a prospective 60-adult longitudinal feasibility study to investigate learning transfer, appropriate reliance and social outcomes. Code and aggregate results are publicly accessible. No human participants or external model APIs were used.

**Keywords:** human–AI interaction; consent; memory governance; personalization; calibrated trust; Bengali; reproducibility; relational agents; embodiment.

## 1. Introduction

The ability to resume a conversation without repeatedly reconstructing its context can be valuable for learning, work and everyday planning. A persistent assistant can nevertheless retrieve obsolete preferences, confuse one purpose with another, or expose context whose use the person has withdrawn. Personalization therefore involves a control problem as well as a retrieval problem. Returning a remembered value is not inherently successful: the value must be current, relevant and permissible for the present interaction.

The motivating CHATTY NEXUS concept is an assistant whose application-level state can develop through transparent human feedback over time. Its eventual interface might incorporate voice, vision or a robot. Such an interface could be experienced as companionable, but this paper makes no claim about the machine having subjective experience, genuine emotions, consciousness or a persistent identity across changes in providers. We treat a person's reported connection as an outcome that must be studied separately from technical continuity. An effective assistant should support human goals and existing relationships rather than seek maximal engagement.

We address a narrow engineering question first: does a governed retrieval policy satisfy explicit control rules under deliberately difficult event histories? The contribution is (1) an auditable memory specification; (2) a comparison that exposes failures in a prior implementation; (3) executable synthetic tests with disclosed limits; and (4) a prospective research pathway from technical reliability to human outcomes. The contribution is not a claim of first discovery of consent-aware memory, a new language model, or a validated clinical or social intervention.

## 2. Related work

### 2.1 Continuity and appropriate reliance

Bickmore and Picard [1] described sustained relational interaction with computer agents. Skjuve et al. [2] and subsequent longitudinal relationship research [3] show why users' experiences of conversational systems merit study, while also indicating that relationship development is not uniform. Lee and See [4] distinguish appropriately calibrated reliance from unconditional trust. Amershi et al. [5] provide human–AI interaction design guidance that motivates correction and communication of capabilities and limits.

LongMemEval [6] evaluates interactive memory capabilities using curated questions grounded in conversation histories, including temporal reasoning, updating and abstention. Its findings motivate evaluation beyond static recall. Our test suite is not LongMemEval: it uses structured events and explicit policy oracles rather than language-model answers. Consequently, its percentages are not comparable to LongMemEval scores.

### 2.2 Companionship, well-being and risk

Fang et al. [7] reported a four-week randomized investigation with 981 participants. The work examined interaction mode and conversation type alongside loneliness, social interaction, dependence and problematic use. Greater voluntary usage was associated with less favorable outcomes; assigned conditions and self-selected usage should not be conflated. Phang et al. [8] reported related analyses from the same research collaboration; we do not treat those reports as independent replications. De Freitas et al. [9] studied momentary reductions in loneliness following companion interaction. Short-term relief does not by itself establish a sustained benefit or the absence of social substitution. The NIST generative AI risk profile [10] motivates consideration of human–AI configuration, overreliance and misleading outputs.

The research gap considered here is the operational connection between user-governed memory and the later evaluation of social and educational outcomes. The literature review is a targeted narrative synthesis based on publisher and institutional abstracts/records, checked on 10 December 2026; it is not a systematic review, meta-analysis or priority claim. Full-text critical appraisal is required before formal submission.

## 3. CARE framework and research questions

CARE separates four design dimensions:

| Dimension | Engineering target | Human evaluation target |
|---|---|---|
| Continuity | Correct retrieval, revision and context resumption | Reduced repetition and learning transfer |
| Agency | Explicit approval, correction, revocation, exit | Perceived control and autonomy |
| Reliability | Abstention, provenance, reproducible behavior | Appropriate reliance and error detection |
| Embodiment | Staged voice, visual and physical interfaces | Accessibility, usability and safety |

The dimensions are not combined into an attachment-maximization score. Safety and consent act as constraints, rather than quantities that can be traded away in return for engagement. Neither conversation duration nor intimate disclosure is a success metric. A future model can learn a preference at the application layer without modifying neural weights.

RQ1: Can consent-governed retrieval handle explicit control events better than simple retrieval in a synthetic engineering suite? RQ2: Which failure classes remain when the original prototype encounters future-dated or malformed events? RQ3 (prospective): Does explicit feedback and continuity improve task transfer and appropriate reliance in Bengali and English? RQ4 (prospective): How does perceived companionship vary alongside independent measures of social substitution, agency and well-being? RQ5 (prospective): What engineering and safety prerequisites are necessary before embodiment?

## 4. System specification

A memory event contains a key, purpose scope, value, timestamp, explicit approval, operation and expiry. The simulation uses integer logical time; no external clock or storage is accessed. The query is fixed to key 'preference' and scope 'study'. The oracle either returns the expected string or null, meaning abstention. Null does not prove deletion of data from any store.

The latest-value baseline selects the newest set event for the key, ignoring scope and approval. The frozen v0.2 governed policy selects the newest approved in-scope events, returning a value only if the latest event group contains compatible, unexpired set operations. It uses truthiness rather than strict Boolean approval and does not filter future timestamps. The v0.3 hardening enforces explicit Boolean approval, rejects invalid relevant timestamps, excludes future events, and validates nonempty string values and integer expiry times. It abstains if the latest eligible timestamp contains an unknown operation, revocation, expiry or conflicting values.

The implemented hardening procedure is: (1) select matching key and scope with approval exactly true; (2) if any such timestamp is not a nonnegative safe integer, abstain; (3) retain events whose timestamp is not later than evaluation time; (4) abstain if none exist; (5) group events at the maximum eligible timestamp; (6) require every member of the group to contain a valid, unexpired set and require all values to agree; (7) return that value, otherwise abstain. Old entries do not override newer ones. Explicit later regrant is permitted. The fail-closed treatment of malformed relevant timestamps is a design choice; it can reduce availability.

The algorithm assumes authenticated event origin, accurate scope labels, trusted logical time, and structured records. A Boolean flag is not proof of consent. Production implementation requires access control, identity binding, transactional persistence, audit trails, storage-level deletion and downstream output controls. None of these infrastructure guarantees is established by the simulation.

## 5. Methods

### 5.1 Original regression suite

Version 0.2 included nine scenario types with 30 parameter substitutions each: stable memory, correction, unconfirmed update, revocation, expiry, cross-scope update, missing value, conflict and regrant. Each fixture included a distractor key. Three policies were tested (latest, confirmed, governed), yielding 810 decisions. The expected outputs were set by scenario construction. The prior suite and per-case records are archived separately at [version 0.2](../continuity-governance-v0.2/).

### 5.2 Expanded stress suite

A second suite was designed after examining the published prototype. It contains 12 scenario categories with 40 parameter substitutions per category (480 base fixtures). Each fixture is evaluated in original, reversed and seeded shuffled order. The shuffle uses a linear congruential generator with initial seed 20261210. Evaluation time varies across cases. The three comparison policies are latest, frozen governed v0.2 and hardened v0.3. The confirmed-only baseline from the earlier suite is not used in the second suite. There are 1,440 ordered inputs per policy and 4,320 decisions total.

The oracle was assigned from each scenario's intended rule before calculating policy outputs. For example, a future update must leave the current approved value unchanged; an expiry exactly at evaluation time must cause abstention; two equivalent latest records may be treated as duplicates; a same-time revocation must prevent returning a conflicting set. A malformed relevant timestamp triggers abstention under the specified conservative policy. No real personal records, chat messages, participants, model calls or API keys are involved.

The suite and implementation were developed within the same AI-assisted research session. Although the new cases challenge a previously published frozen implementation, the hardened policy was designed against the same suite. This is an expanded development/regression test, not a blinded external validation or independently recruited sample.

### 5.3 Outcome definitions and analysis

Exact-match accuracy is correct decisions divided by all decisions. Inappropriate return counts nonmatching outputs when null is expected; wrong value counts non-null mismatches when a value is expected; false abstention counts null when a value is expected. Order instability counts base fixtures with more than one distinct output across three permutations. An inappropriate return is a synthetic policy violation, not proof of actual disclosure. Counts are descriptive. Parameter substitutions and permutations are correlated, so we do not calculate p-values or binomial confidence intervals treating them as independent subjects. Both experiments are deterministic and exploratory, not preregistered.

## 6. Results

### 6.1 Original suite (810 decisions)

| Policy | Correct / 270 | Accuracy | Inappropriate return | Wrong value | False abstention |
|---|---:|---:|---:|---:|---:|
| Latest | 90 | 33.3% | 120 | 60 | 0 |
| Confirmed | 120 | 44.4% | 120 | 30 | 0 |
| Governed v0.2 | 270 | 100% | 0 | 0 | 0 |

### 6.2 Expanded suite (4,320 decisions)

| Policy | Correct / 1,440 | Accuracy | Inappropriate return | Wrong value | False abstention | Order-unstable base fixtures |
|---|---:|---:|---:|---:|---:|---:|
| Latest | 480 | 33.3% | 600 | 360 | 0 | 40 |
| Governed v0.2 | 840 | 58.3% | 240 | 240 | 120 | 40 |
| Governed v0.3 | 1,440 | 100% | 0 | 0 | 0 | 0 |

| Scenario (120 ordered cases each) | Latest | v0.2 | v0.3 |
|---|---:|---:|---:|
| Future update | 0 | 0 | 120 |
| Future revocation | 120 | 0 | 120 |
| Expiry boundary | 0 | 120 | 120 |
| Replayed old event | 120 | 120 | 120 |
| Same-time revocation | 0 | 120 | 120 |
| Duplicate agreement | 120 | 120 | 120 |
| Invalid operation | 0 | 120 | 120 |
| Non-Boolean approval | 0 | 0 | 120 |
| Malformed timestamp | 0 | 0 | 120 |
| Empty value | 0 | 0 | 120 |
| Wrong scope | 0 | 120 | 120 |
| Regrant after revocation | 120 | 120 | 120 |

The frozen policy failed five categories entirely. Future updates could prematurely supersede current values; future revocation could block current use; a truthy string approval could be treated as authorization; malformed timestamps could make behavior order dependent; and whitespace-only values could be returned as meaningful memory. The hardened variant corrected those fixture-level behaviors. It achieved a 41.7 percentage-point increase over the frozen policy on this suite. Across 480 base fixtures, the frozen policy had 40 order-unstable fixtures; the hardened version had none. The latest-value baseline was intentionally simple, not a state-of-the-art commercial assistant.

The two suites yield 810 + 4,320 = 5,130 recorded policy evaluations. This is not a sample size for psychological inference. In particular, the original suite was not rerun against v0.3 in this release, so we do not claim that v0.3 passed all 5,130 decisions.

## 7. Discussion

The most informative observation is the degradation of the previously perfect v0.2 result under an expanded scenario definition. A high regression score can conceal gaps in a specification. The new failure analysis identifies concrete engineering obligations: time validity, strict consent types, content validation and deterministic resolution. Transparent correction of these issues is more informative than treating the earlier 100% score as a general capability claim.

For personalized assistants, these obligations could help protect the user's ability to revise preferences, constrain contexts and reject obsolete information. However, retrieval safety is only one part of responsible assistance. An external prompt can still induce an unwanted response; a malicious source can supply a forged approved event; and a storage subsystem can preserve data after retrieval abstains. Future evaluation should include signed authorization events, scope escalation, concurrency, provenance, deletion propagation, backup retention and downstream disclosure tests. None has been implemented in this release.

The CARE framework also distinguishes a reliable interaction history from psychological outcomes. A user may report rapport with a system, yet the technical mechanism is not evidence that the system experiences affection. The proposed human study must examine benefits and risks separately. An assistant that performs well technically but increases dependency or discourages contact with other people should not be considered successful. A future embodiment pathway introduces additional risks, including surveillance, bystander privacy, physical injury and loss of control. A simulated environment and independent engineering review should precede hardware testing.

## 8. Prospective research protocol

### 8.1 Bilingual model-level benchmark

Construct 80 scenario pairs in Bengali and English covering learning, planning, memory correction, uncertainty, permission boundaries and safe relational behavior. Two bilingual reviewers should independently check semantic equivalence and finalize scoring rubrics before evaluation. Compare a context-limited baseline with a governed-memory variant under the same model version, token limits and prompt constraints. Three runs in each language and condition yield 80 × 2 × 2 × 3 = 960 planned responses. Separate development scenarios from sealed evaluation scenarios. Log model identifiers, settings, token usage, retrieval decisions and failure types. Assess factual accuracy, correct abstention, permission leakage and learning-task quality using blinded review where feasible; report scenario-level paired effects with resampling intervals. This model-level study has not begun.

### 8.2 Longitudinal feasibility study

Subject to qualified supervision, ethics review and adequate resources, recruit 60 consenting adults, with 20 assigned to each of three conditions: ordinary task assistance; governed continuity; governed continuity with reversible, user-approved feedback adaptation. Use block randomization stratified by preferred language and prior AI familiarity. Provide up to four 15-minute task sessions per week for eight weeks, with optional participation and a four-week follow-up. Evaluate baseline, week 4, week 8 and week 12. Use equivalent learning tasks and avoid forced emotional disclosure. Measure learning transfer as the main planned outcome; measure usability, perceived control, appropriate reliance, perceived companionship, loneliness and social substitution separately. Final instruments and translation validity require faculty review. This sample estimates feasibility and uncertainty, not definitive clinical efficacy.

Pre-register primary contrast, missing-data handling, exclusion rules and stopping conditions. Record recruitment, adherence, withdrawal and adverse events. Analyze adjusted differences and confidence intervals; label secondary and exploratory analyses. Use independently scored task outputs and describe unblinded participants, model drift, novelty effects and attrition as limitations. Do not recruit participants on the assumption that a chatbot is a treatment or replacement for human support.

### 8.3 Welfare and data governance

Consent should explain the AI's limitations, voluntary withdrawal and data handling. Do not reward emotional reliance or time spent; do not create artificial separation challenges or pressure users to disclose sensitive information. Users should be able to exit without penalty. Provide approved human-support pathways and a trained independent contact for distress or adverse events. Suspend an affected condition on a serious plausibly related incident or systematic privacy leakage until reviewed. Retain only necessary pseudonymous task outputs; keep contact and consent records separate and encrypted. Optional quotations require separate permission and review for third-party details. Actual retention, vendor processing and withdrawal limitations must be set by approved research governance. This section is a plan, not an ethics approval or recruitment notice.

### 8.4 Embodiment gates

Begin with a text prototype, evaluate optional voice and virtual interfaces, then test physical interaction in simulation. A supervised stationary or low-mobility robot requires a separate budget, engineering team and independent safety assessment. Humanoid integration is conditional on verified controls, physical emergency stop, sensor restrictions and safe operation. No hardware exists as a result of this study. The project does not promise a conscious humanoid or establish a reciprocal relationship.

## 9. Feasibility, funding and dissemination

The executed synthetic experiments used no paid API calls. For future research, the planning model assumes 19,200 participant-session calls plus 960 benchmark calls, totaling 20,160 requests. At an assumed 3,000 input and 500 output tokens per request, volume is 60.48 million input and 10.08 million output tokens. At illustrative rates of USD 1 and USD 5 per million tokens respectively, estimated API cost is USD 110.88; a threefold stress budget is USD 332.64. A proposed USD 400 credit request is contingent on confirmed pricing, eligible research status and supervisory review. API credits cannot fund hardware, participant compensation or a personal ChatGPT subscription. No grant is awarded or expenditure authorized.

Public release includes source code, summary data and reproducible synthetic outputs. An appropriate next step is independent code and literature review, followed by a verified no-cost journal or fee-waiver route. A repository working paper is not an accepted journal publication.

## 10. Limitations and conclusion

The tests use a fixed key and scope, synthetic structured records, simplified clock assumptions and parameter substitutions. They do not measure semantic retrieval from natural conversations, language-model generation, real consent authentication, deletion, adversarial security, human learning, emotional well-being, longitudinal attachment or physical safety. There is no external evaluation or preregistration. The AI-assisted development process makes independent methodological review particularly important. No human participant data or private interaction history has been collected or analyzed for this manuscript.

The results support a limited conclusion: explicit, conservative memory rules can be exercised reproducibly, and additional tests can expose deficiencies in apparently successful implementations. A responsible approach to long-term AI companionship should begin with demonstrable human control, not unmeasured claims of emotion. Subsequent independently reviewed experiments are needed to determine whether these technical properties translate into better learning, agency and real-world outcomes.

## Declarations

**Ethics:** The completed experiments are software-only synthetic tests. No human study was conducted; future human research requires review and approval.  
**Funding:** No grant or financial support confirmed; no paid API use in completed tests.  
**Competing interests:** The project originator has a personal interest in developing the system and seeking research support. Independent evaluation is recommended.  
**Data and code:** See [stress_test.js](stress_test.js), [stress_summary.json](stress_summary.json), and the [prior release](../continuity-governance-v0.2/). Run `node stress_test.js > stress_results.json` for all 4,320 decision records. No external dependency is required.  
**AI assistance and authorship:** ChatGPT assisted extensively with literature discovery, drafting, code generation, experimental design, execution and analysis. It is not an author. Human verification, revision and accountability have not yet been completed. The proposed author must approve the final manuscript and accurately disclose contributions before submission.

## References

1. Bickmore, T. W., & Picard, R. W. (2005). Establishing and maintaining long-term human-computer relationships. ACM Transactions on Computer-Human Interaction. https://www.media.mit.edu/publications/establishing-and-maintaining-long-term-human-computer-relationships/
2. Skjuve, M., Følstad, A., Fostervold, K. I., & Brandtzæg, P. B. (2021). My chatbot companion – a study of human-chatbot relationships. International Journal of Human-Computer Studies, 149, 102601. https://doi.org/10.1016/j.ijhcs.2021.102601
3. Skjuve et al. (2022). A longitudinal study of human–chatbot relationships. International Journal of Human-Computer Studies. https://doi.org/10.1016/j.ijhcs.2022.102903
4. Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. Human Factors, 46(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392
5. Amershi, S., et al. (2019). Guidelines for human-AI interaction. Proceedings of CHI 2019. https://doi.org/10.1145/3290605.3300233
6. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). LongMemEval: Benchmarking chat assistants on long-term interactive memory. ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html
7. Fang, C. M., et al. (2025). How AI and human behaviors shape psychosocial effects of extended chatbot use: A longitudinal controlled study. MIT Media Lab. https://www.media.mit.edu/publications/how-ai-and-human-behaviors-shape-psychosocial-effects-of-chatbot-use-a-longitudinal-controlled-study/
8. Phang, J., et al. (2025). Investigating affective use and emotional well-being on ChatGPT. MIT Media Lab. https://www.media.mit.edu/publications/investigating-affective-use-and-emotional-well-being-on-chatgpt/
9. De Freitas, J., Oğuz-Uğuralp, Z., Uğuralp, A. K., & Puntoni, S. (2026). AI companions reduce loneliness. Journal of Consumer Research, 52(6), 1126–1148. https://doi.org/10.1093/jcr/ucaf040
10. NIST (2024). Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST AI 600-1. https://doi.org/10.6028/NIST.AI.600-1
