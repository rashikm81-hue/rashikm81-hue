# When review status gives away the answer

**Catalogue QA V3 · Reproducibility note · 12 December 2026**

Three of twelve synthetic catalogue items have conflicting labels. All three already carry the review flag. A system that simply copies that flag would find every disagreement in this sample without comparing a single label.

## What the sample measures

| Label pair | Approved | Marked for review | Total |
|---|---:|---:|---:|
| Same | 9 | 0 | 9 |
| Different | 0 | 3 | 3 |
| Total | 9 | 3 | 12 |

Observed agreement is 9/12 (75%). Crossing every first label with every second label yields 30 matching pairs out of 144. Using this marginal baseline, Cohen’s κ = (0.75 − 30/144) / (1 − 30/144) = **0.6842**. Removing one row at a time gives κ from 0.6452 to 0.7732. This range describes sensitivity to individual examples. It is not a confidence interval.

The two columns are scripted. No independent annotators or verified correct labels were supplied. Agreement cannot establish accuracy. These findings concern the embedded sample only. The separate regression suite exercises additional cases.

## Reproduce the calculation

From a local clone of [the repository](https://github.com/rashikm81-hue/rashikm81-hue), run the following with Git and Node.js. The calculation reads the [pinned sample](https://github.com/rashikm81-hue/rashikm81-hue/blob/db7f524472207c7364532eba745998da25b25208/projects/catalog_label_qa_v3.py) as text. It does not execute the Python utility.

```sh
git show db7f524472207c7364532eba745998da25b25208:projects/catalog_label_qa_v3.py > sample-source.txt
node <<'JS'
const source = require('fs').readFileSync('sample-source.txt','utf8')
const rows = [...source.matchAll(/\("SKU-\d+", "[^"]+", "(\w+)", "(\w+)", "(\w+)"\)/g)].map(m=>m.slice(1))
if(rows.length!==12) throw Error("Sample changed")
function score(data){
  const n=data.length
  const agree=data.filter(([a,b])=>a===b).length
  const pairs=data.flatMap(([a])=>data.filter(([,b])=>a===b)).length
  const pe=pairs/(n*n)
  return {n,agree,pairs,pe,kappa:(agree/n-pe)/(1-pe)}
}
const out=rows.map((_,i)=>score(rows.filter((_,j)=>i!==j)).kappa)
console.log(score(rows),Math.min(...out),Math.max(...out),rows.filter(([a,b,s])=>(a!==b)!==(s==="review")).length)
JS
```

The final output value should be zero. It counts rows where disagreement and review status diverge.

## A stronger test

Freeze a separate set before revising the rules. Include approved disagreements and matching labels that require review for other reasons. Have a reviewer assign reasons without seeing the existing status. Compare a status-only baseline with the label rule on the same rows and report false alarms and missed disagreements separately.

AI-assisted technical note. The calculation was run on the pinned source. No human study, independent review or journal acceptance is claimed.
