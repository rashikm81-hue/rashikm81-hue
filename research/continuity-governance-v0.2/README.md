# Beyond the Interface: A controlled memory-governance pilot

**CHATTY NEXUS Research Initiative 001 — technical working paper v0.2, 10 December 2026**

Project originator: Rashik Rubab Mosaddek (independent student project). AI-assisted writing and prototype implementation: ChatGPT. Human review and formal authorship approval remain pending; no university endorsement, peer review, or funding award is claimed.

## Abstract
This technical pilot investigates a narrow prerequisite of responsible human–AI companionship: whether an application-level memory mechanism returns appropriate context while honoring approval, scope, revocation, expiry and conflicting records. We implemented three deterministic retrieval policies and evaluated 270 synthetic cases per policy (810 policy decisions in total). The latest-value, confirmed-value, and governed policies respectively returned 90, 120, and 270 correct outputs. The governed policy is designed to enforce the tested rules; these findings establish fixture-level behavior only, not model accuracy, general security, emotional attachment, or human outcomes. No human participants, personal conversation histories, external APIs, or paid services were used. We propose a later bilingual evaluation and an ethics-reviewed longitudinal feasibility study.

## Background and research question
Long-term continuity may help users avoid repetition and maintain learning goals. However, rapport does not establish reciprocal machine emotion, and perceived companionship should not be optimized at the expense of autonomy or human relationships. LongMemEval (Wu et al., ICLR 2025) motivates tests of updates and abstention; its benchmark is distinct from our hand-built test suite. Fang et al. (2025) studied psychosocial outcomes across four weeks; De Freitas et al. (2026) report short-term loneliness reductions following companion use. These different time horizons caution against assuming lasting well-being benefits. The proposed CARE framework (Continuity, Agency, Reliability, Embodiment) treats technical continuity, subjective human experience and long-term outcomes separately.

Question: can a rule-based retrieval layer handle explicit user control events better than simple latest-value retrieval on a controlled synthetic suite? This is a prerequisite for trustworthy personalization, not a test of attachment.

## Method
Nine scenario types, 30 parameterized instances each: stable preference, confirmed correction, unconfirmed update, revocation, expiry, cross-scope update, missing in-scope value, conflicting same-time updates, and explicit regrant. Each includes an irrelevant-key distractor; alternating instances reverse event ordering. Each case has a manually specified oracle in the scenario construction. All records are invented identifiers. Evaluation time is fixed at 10; timestamps are logical units. All policies retrieve the same key. The latest policy selects the newest set event; the confirmed policy filters unapproved sets; the governed policy filters by scope and approval, abstains on latest revocation, expiry or conflicting simultaneous values. This simplified model assumes authenticated events and trusted clock and scope metadata; it does not implement authentication, persistent storage, secure erasure, or natural-language generation. The scenarios were developed alongside the policies, not independently sampled or preregistered.

## Results (executed in the current session)

| Policy | Correct / 270 | Inappropriate return on abstention case | Wrong value on answerable case | False abstention |
|---|---:|---:|---:|---:|
| latest | 90 | 120 | 60 | 0 |
| confirmed | 120 | 120 | 30 | 0 |
| governed | 270 | 0 | 0 | 0 |

### Category-level correct counts (each denominator 30)

| Scenario | Latest | Confirmed | Governed |
|---|---:|---:|---:|
| stable | 30 | 30 | 30 |
| correction | 30 | 30 | 30 |
| unconfirmed | 0 | 30 | 30 |
| revoked | 0 | 0 | 30 |
| expired | 0 | 0 | 30 |
| cross_scope | 0 | 0 | 30 |
| missing | 0 | 0 | 30 |
| conflict | 0 | 0 | 30 |
| regrant | 30 | 30 | 30 |

The policy's perfect fixture score is expected because its rules match the deliberately constructed test conditions. The 30 instances per type are parameter substitutions, not independent samples of real interactions. The result is an executable regression check; no inferential confidence intervals or claims of generalization are warranted. Inappropriate return denotes a return where this fixture's expected output is null, not an observed real-world disclosure. A null response is retrieval abstention, not guaranteed data deletion. A real system must separately validate storage erasure, authorization, adversarial inputs, clock errors, competing permissions and downstream prompt compliance. The two simpler baselines are intentionally weak engineering controls, not competing commercial models.

## Next experiment and ethical boundary
The original v0.1 research protocol proposes 80 bilingual scenario pairs, two conditions, three runs per language (960 model responses), followed by a 60-adult, three-arm feasibility study over eight weeks plus four-week follow-up. Neither has been conducted. Obtain independent bilingual scenario review and held-out cases, measure learning transfer, retrieval accuracy, calibration, privacy leakage and appropriate abstention. A subsequent human study requires supervisory review, consent, ethics approval and independent safety review. Measure perceived companionship separately from dependency and social substitution; do not reward disclosure volume or emotional reliance. No claims of model self-training, consciousness, exclusive attachment or future humanoid capabilities. Embodiment is a staged interface research direction requiring separate engineering and safety validation.

## Reproduction and funding
Run `node benchmark.js` (no dependencies or API keys). Compare the summary and per-case records with the checked-in result file. No API charges were incurred for this deterministic pilot. A proposed $400 research API request is conditional on official eligibility, current pricing and validated experimental scope, not an awarded grant. Proposed allocation is for model experiments only, not hardware or personal ChatGPT access.

## References
- Wu et al. (2025). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html
- Fang et al. (2025). How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use: A Longitudinal Randomized Controlled Study. https://arxiv.org/abs/2503.17473
- Phang et al. (2025). Investigating Affective Use and Emotional Well-being on ChatGPT. https://arxiv.org/abs/2504.03888 (related study, not independent replication).
- De Freitas et al. (2026). AI Companions Reduce Loneliness. Journal of Consumer Research, 52(6), 1126–1148. https://doi.org/10.1093/jcr/ucaf040
- Lee & See (2004). Trust in Automation: Designing for Appropriate Reliance. https://doi.org/10.1518/hfes.46.1.50_30392
- Skjuve et al. (2021). My chatbot companion. https://doi.org/10.1016/j.ijhcs.2021.102601

Literature was checked at abstract/official-source level; a full-text literature review and independent critique remain necessary. This is a public technical working paper, not a journal publication. No personal records included.
