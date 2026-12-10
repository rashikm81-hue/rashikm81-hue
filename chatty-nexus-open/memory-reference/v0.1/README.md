# NEXUS Open Memory Reference v0.1
**CN-TECH-001 | 10 December 2026 | Educational research prototype**

Initiated by Rashik Mosaddek, Bangladesh. Implemented with AI assistance from OpenAI ChatGPT. Independent project; no OpenAI endorsement or institutional approval is implied.

## Purpose
Demonstrate a deterministic reference policy for resolving confirmed memory records, respecting withdrawal and handling contradictory or malformed records. Intended for students, developers and researchers using fictional data. No API key, network connection or third-party Python package is required.

## Reproduce
Download [nexus_memory.py](nexus_memory.py) and execute:
```sh
python nexus_memory.py
```

Example in a Python session opened in the source directory:
```python
from nexus_memory import resolve, record
rows = [record(value="English"), record(2, value="Bangla")]
assert resolve(rows, "fictional-1", "color") == "Bangla"
rows.append(record(3, "withdrawn", None))
assert resolve(rows, "fictional-1", "color") is None
```
The field name in the example is arbitrary; all records are fictional.

## Technical test report
Local run: Python 3.13.5, 18 unittest test methods, 18 passed, no failures, no external dependencies. Published source verified against the locally tested Git blob: 9820f50ed10c119fd9326b0d3df879cae37a867d. SHA-256: 69bbf7dea7c57689fb0df5b0141b69d9be994f53a98fb7534702e8a2c0a6024e.

The suite covers:
- Late inference, explicit reconsent, equal-revision withdrawal, conflicting confirmations, missing trusted records.
- Missing and mixed-type revisions, blank values, unrelated fields, unrelated subjects.
- Order independence, Boolean revision rejection, withdrawal-only records, duplicate confirmations, unknown record kinds and Bangla text.

The earlier internal research dossier documented 5 failures in 10 exploratory stress cases. This new stand-alone reference addresses those failure categories using a newly authored test suite. Its 18 passing tests are not a rerun of the original 4,800 evaluations, an independently validated comparison, a security audit or evidence of production performance. No real user records or language-model API calls were used. The same AI assistant helped author the implementation and tests; independent held-out tests remain necessary.

## Security and scope
The caller must authenticate the user and authorize access independently; the resolver itself is not an authentication or authorization mechanism. The caller must provide data from a trusted source and enforce the integrity of revision numbers and confirmation events. An invalid record anywhere in the input causes abstention, which is conservative but can harm availability. A withdrawal suppresses retrieval under this policy; it does not erase stored data. Storage security, retention, deletion, concurrency, resource limits, authenticated provenance, purpose-specific consent and adversarial evaluation are outside this prototype. Do not deploy it as the sole privacy or security control in a real system.

## Next research step
Freeze the reference version, recruit independent technical reviewers, and have them create at least 100 held-out fictional cases, including equivalent Bangla/English scenarios. Report correct retrieval, unauthorized disclosure, unnecessary abstention, malformed-input behavior and failures separately. No human-subject data collection is authorized by this release.

## License
The original source is offered under MIT terms as included in the file, to the extent applicable rights exist. Original documentation is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party rights are excluded. Credit CHATTY NEXUS OPEN and identify changes. Contributions should include fictional test cases, reproducible steps and documented limitations. Do not post personal data or secrets.

Related public resources: [Open educational toolkit](../../v0.1/README.md) and [Zero New Spend practice note](../../publications/003-zero-new-spend.md).
