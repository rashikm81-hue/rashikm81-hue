# Which items belong in the disagreement queue?

A seller reviewing two catalogue labels needs a list of conflicts. A supervisor may also want items selected for manual inspection even when the labels agree. Sending both people the same list mixes two different tasks.

## A reproducible example

The V3 fixture contains 12 fictional products. All three conflicts already have review status. For each product, keep both labels and generate one approved copy and one review copy. Give each copy a unique SKU suffix so duplicate detection cannot affect the comparison. The 24 rows represent 12 paired examples. Three approved conflicts intentionally violate the validation rule. A nonzero CLI validation exit would be correct.

| Selection rule | Conflicts found | Other rows included | Missed conflicts | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Review status alone | 3 | 9 | 3 | 25% | 50% |
| Whole V3 review queue | 6 | 9 | 0 | 40% | 100% |
| Exact label_disagreement reason | 6 | 0 | 0 | 100% | 100% |

The target is unequal labels. The nine additional rows in the whole queue are legitimate manual reviews. Keep that queue intact. For a reviewer assigned only conflicts, select rows containing the exact reason token after splitting the reasons on semicolons.

For example, the two desk-mat rows disagree about home versus electronics. Both need label review, including the one marked approved. The cotton shirt labelled clothing twice and marked review stays in the supervisor queue only.

## Check the arithmetic

From the repository root, use Python 3.10 or later. No package install or network required.

```sh
python3 -I projects/review_scope.py
```

The [runner](review_scope.py) checks the SHA-256 of [V3](catalog_label_qa_v3.py) before loading its sample and functions. It stops on a source or count mismatch. It does not test the CSV parser. The [original analysis](catalogue-agreement-audit.md) covers agreement and sensitivity.

The reason rule computes the target by definition. This says nothing about whether a label is true, how often errors occur in commerce or how much time anyone saves. AI-assisted development example, 14 December 2026.

## One external review protocol

1. Record the exact commit, source digest and target before seeing independent cases. A reviewer who did not create the example should prepare separate fictional data privately, with approved conflicts, reviewed agreements, blank fields and repeat SKUs. Separate invalid inputs from the valid-pair denominator. Do not submit customer material.
2. Freeze the reviewer's expected conflict IDs and validation outcomes privately before running V3. Keep paired variations in one group. Record both the full queue and the reason-filtered IDs. Report every missing or extra ID and unexpected exit. If there are no positive cases, mark recall undefined.
3. Publish only the version, counts, steps, findings, limitations and conflict disclosure with the reviewer's consent. A mismatch is a useful result. This protocol has no independent sign-off yet.
