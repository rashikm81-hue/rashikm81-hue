# When a better average hides a worse decision

**Two synthetic business experiments · Calculation note · 12 December 2026**

These examples use simulated inputs from an AI-generated business benchmark (seed 20261211). The figures below let readers check the arithmetic from summary data. They do not establish savings for a real business. The underlying experiments have not been independently replicated.

## 1. Stock allocation

Each demand regime has 60 simulated shops. Negative changes mean lower modeled loss.

| Regime | Point mean (BDT) | Uncertainty rule (BDT) | Change (BDT) |
|---|---:|---:|---:|
| Stable | 9,400.37 | 8,613.79 | −786.58 |
| Sparse records | 8,761.65 | 8,007.40 | −754.25 |
| Surge | 22,874.84 | 23,529.88 | +655.04 |
| Demand-dependent missingness | 8,088.76 | 8,135.30 | +46.54 |

The reported overall mean falls from 12,281.40 to 12,071.59 BDT, a 1.71% drop. Averaging the displayed regime figures can differ by one paisa due to rounding. Only 118 of 240 shops improve (49.17%). The other 122 do worse.

**Sensitivity to demand mix.** Keep equal weights within the first two regimes and within the last two. The first pair saves 770.415 BDT on average. The last pair adds 350.79 BDT. The expected advantage disappears when the last pair accounts for 770.415 / (770.415 + 350.79), about 68.7% of shops. This is a reweighting exercise with fixed group means, not an estimate of market composition.

## 2. Matching invoice payments

| Rule | Correct automatic | Wrong automatic | Manual review | Precision |
|---|---:|---:|---:|---:|
| Amount and date | 1,221 | 692 | 847 | 63.83% |
| Exact reference | 1,015 | 74 | 1,671 | 93.20% |
| Evidence gate | 1,257 | 143 | 1,360 | 89.79% |

Each row covers the same 2,760 observations. Precision divides correct automatic matches by all automatic matches.

**What is one wrong match worth?** Compared with exact reference, the evidence gate saves 311 reviews but adds 69 wrong matches. If one review costs one unit and each wrong match costs r units, the cost difference is 69r − 311. The gate costs less below r = 311/69 ≈ 4.51. At r = 5 it costs 34 extra units. At r = 20 it costs 1,069 extra units. This comparison assumes constant costs and ignores differences in payment value. It applies only to the displayed run.

## Recalculate

Run in a JavaScript console. Every input appears above.

```js
const a = (786.58 + 754.25) / 2
const b = (655.04 + 46.54) / 2
console.log(a / (a + b), 118 / 240, 1 - 12071.59 / 12281.40)
const policies = [[1221,692,847],[1015,74,1671],[1257,143,1360]]
for (const [correct, wrong, review] of policies) {
  console.log(correct + wrong + review, correct / (correct + wrong),
              review + 5 * wrong, review + 20 * wrong)
}
console.log((1671 - 1360) / (143 - 74))
```

AI assistance covered design, simulation, analysis and writing. This is an exploratory calculation note with no claim of journal review or institutional endorsement.
