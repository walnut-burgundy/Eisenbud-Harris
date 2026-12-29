# Which regression terms follow from how we made the measurements?

[Original ModCloth question](https://isomorphismes.wordpress.com/2013/03/03/regression-on-complexes-iii-modcloth/) · [Eisenbud–Harris issue 1](https://github.com/walnut-burgundy/Eisenbud-Harris/issues/1) · [Econometrician issue 71](https://github.com/bl4ckb4ll/econometrician/issues/71)

**Should the shop add gold shoes to the display with black shoes and no purse?** The best test of a proposed explanation so far is whether it can distinguish two experiments that retained exactly the same totals and would make opposite decisions.

### What has changed the answer

| What survived measurement | What follows | Where to check |
| --- | --- | --- |
| Seven display means | The AB and ABC columns coincide. Reducing ABC to AB still leaves the missing prediction undetermined. | [Design ideal](modcloth.md#the-design-ideal) |
| All assignment pair tables and an overall purchase rate in a second batch | With the stated stable means the three-way coefficient must be positive. The gain from adding gold may have either sign. | [Opposite experiments](modcloth-pooled.md#two-possible-experiments) |
| The assignment program used at most three settings with independent draws inside each | For the specified report every compatible gain is negative. Four settings admit the positive example. | [Determinants and bounds](modcloth-pooled.md#allow-each-slot-its-own-probability) |
| One extra count of displays with at least two occupied slots | With the stated exact report, 45% is the break-even share. The generator can be unknown. | [Uniqueness and precision](modcloth-powers.md#a-unique-choice-under-a-precision-constraint) |
| Only pair inclusion probabilities from a single independent setting, varying across experiments | The response family has an explicit square-root part. Independent draws within unrecorded settings do not justify applying the same formula to their mixture. | [Power classification](modcloth-powers.md#when-a-square-root-is-compulsory) |

All numbers in the examples are synthetic population quantities. Pair reports describe assignments. An impression log, a record of actual attention and a regression on purchasers alone each change the problem.

### A result to carry beyond this example

Take n binary slots, a stable response known at all but one corner, and a new batch retaining the overall response and every table obtained by dropping one slot. There is exactly one multilinear extension of the known means with the full n-way coefficient set to zero. Indeed, changing the missing mean by one adds its corner indicator, with top coefficient +1 or −1. Call that extension f.

Every term of f omits at least one slot, so the retained tables determine its batch average. Subtract that prediction from the actual average. The result is exactly

> share of the missing display × (its actual mean − its value under f).

A nonzero discrepancy rules out zero top interaction under those assumptions. A zero discrepancy only does the converse if the missing display occurred. This argument uses no smoothness assumption, term ordering, or numerical fit. The determinant test for three binary slots has **not** been generalized here to larger tables.

### Failed inferences worth retaining

- Interpreting the shortest polynomial as a forecast picked a value for an unseen cell without evidence.
- Taking the positive square root after pooling gave 12.5% triples where the two-setting generator gave 17.2%.
- Imposing identical probabilities across the slots happened to give the right bounds for the first symmetric report. It excludes the unequal-margin example outright.
- Exact agreement of a polynomial equation alone does not enforce nonnegative probabilities or the number of generator settings. The [source notes](modcloth-sources.md) separate these steps. No singularity or intersection multiplicity was needed in this calculation.

### Reproduction

[modcloth.m2](modcloth.m2) checks the old design. [modcloth-pooled.m2](modcloth-pooled.m2) performs elimination, exercises [the interval calculator](modcloth-settings.m2) and emits four numerical cases. The [workflow](../.github/workflows/modcloth.yml) pins a [Flexible Pipes recipe](https://github.com/isomorphisms/flexible-pipes/blob/5f4f4c4dba34b993040af6f233bf4a5e04f7199e/docs/modcloth-pooled.md) and an [independent Ithon calculation](https://github.com/bl4ckb4ll/econometrician/blob/08b880af179782f95649be0fc6705cb8e8c2bb05/notes/three-factor-displays/check_pooled.pi). The latter counts outcomes from explicit generators, enumerates the 4,000-unit probability grid and compares all four rows. The proofs cover non-grid probabilities. This exploratory pipeline verifies the examples. It cannot decide whether an actual store used the assumed assignment code.

### Next investigation

Suppose the old data omit both 110 and 111. Two later campaigns keep the same pair reports but use different randomization settings. Each releases only a pooled dress purchase rate. Can those releases settle the sign of the change 010 → 110?

The two missing means enter with weights (h₁, u₁ − h₁) and (h₂, u₂ − h₂), where u is the share with both shoe slots filled. With known weights the determinant is h₁u₂ − h₂u₁. With identical pair reports, different campaigns need not have different h. A full-rank matrix for one possible pair of assignments does not settle the question for the others.

Start with the two equal-margin campaigns and the finite-setting constraint. Derive sharp signs while the weights are hidden. Look for two feasible pairs of generators giving identical releases and opposite signs. Then determine whether releasing the extra count in just one campaign ever suffices. Keep examples with equal weights and zero mass. Record the hypotheses, proof or obstruction, and the new measurement that changes the decision here, with an executable case and an independent check. If the target changes to reveal order, start from [Fulton's permutation question](https://github.com/walnut-burgundy/fulton/issues/1). Final slot occupancy alone erases that information.

### The two-campaign result

The [two-campaign experiment](measurement-experiments/README.md) answers the equal-margin case for two hypothetical sales reports. Even the first campaign’s extra count can be identical in a world where adding gold raises purchases by 6 per hundred and one where it lowers them by 7½. Other values of that count do settle the sign. The note gives the exact ranges, two assignments, and checks. A second interactive paper treats ordered displays and rank summaries.
