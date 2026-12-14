"""One synthetic check. Run with python3 -I projects/review_scope.py at the repository root."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import runpy

source = Path(__file__).with_name("catalog_label_qa_v3.py")
want = "f3203e4708c13dbf6c90ed3ba2c6ec7d8c3a8cf8723e30c86bb525fd36908090"
if hashlib.sha256(source.read_bytes()).hexdigest() != want:
    raise SystemExit("V3 source changed. Review the source and freeze a new version before comparison.")
v3 = runpy.run_path(str(source))
rows = [(sku + "-" + status, title, a, b, status)
        for sku, title, a, b, _ in v3["SAMPLES"] for status in ("approved", "review")]
if len(rows) != 24 or len({r[0] for r in rows}) != 24:
    raise SystemExit("Expected 12 distinct pairs, each under both statuses.")
flags = {r[1]: r[-1].split(";") for r in v3["review_rows"](rows)}
errors = v3["audit"](rows)["validation_errors"]
expected = [r[0]+": disagreement requires review" for r in rows if r[2]!=r[3] and r[4]=="approved"]
if errors != expected or len(errors)!=3:
    raise SystemExit("Unexpected validation result")
result = {}
for name, check, expected in [
    ("status_only", lambda r: r[4]=="review", [3,9,3,9]),
    ("whole_queue", lambda r: r[0] in flags, [6,9,0,9]),
    ("disagreement_reason", lambda r: "label_disagreement" in flags.get(r[0],[]), [6,0,0,18])
]:
    counts = Counter((check(r),r[2]!=r[3]) for r in rows)
    actual = [counts[p] for p in [(True,True),(True,False),(False,True),(False,False)]]
    if actual != expected:
        raise SystemExit(f"{name} changed: {actual}")
    tp,fp,fn,tn = actual
    result[name] = dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=tp/(tp+fp),recall=tp/(tp+fn))
print(json.dumps(dict(synthetic_rows=len(rows), intentional_validation_errors=len(errors),
                      target="label inequality only",results=result), indent=2))
