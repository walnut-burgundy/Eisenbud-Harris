# Can the shop rule out a regression term?

In the [first experiment](modcloth.md), nobody had shown the gold shoes and black shoes together without a purse. Seven known dress purchase rates allowed a pair interaction and a triple interaction as competing explanations. They fitted equally well and recommended opposite things.

Suppose the shop has since tried more combinations. It lost the link between display and purchase but kept some totals. **The totals can force the three-way interaction to be positive while leaving the action undecided.** A fact about how many settings the randomizer used can settle the action.

The [2013 ModCloth post](https://isomorphismes.wordpress.com/2013/03/03/regression-on-complexes-iii-modcloth/) supplies the comparison. The experiment and population quantities here are invented. Assume stable means in the same eligible population, random assignment independent of potential purchases, fixed prices and positions, no effects across visitors and the same purchase window in both batches. The shop wants to maximize dress purchases. A display is the assignment, regardless of what a visitor noticed.

## What the report says

A, B and C record gold shoes, black shoes and a purse in three named slots. The proposed change fills the first slot on 010. Call the gain d in dress purchases per 100 visitors.

| Display | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Old mean | 10 | 10 | 10 | 10 | 9 | 9 | 10 + d unknown | 11 |

In the next batch the overall mean was **10**. Each slot was filled 40% of the time. Each specified pair was filled together 25% of the time, including visits showing all three. The full report for each pair in order 00, 01, 10, 11 is (45%, 15%, 15%, 25%).

Extend the seven rates with the pair rule 10 − A + 2AB. It predicts **10 − 0.40 + 2 × 0.25 = 10.10** for the batch, whatever the unrecorded triples were. Dropping ABC on this response scale would force precisely that rule. The discrepancy of 0.10 has only one place to go. If h is the new share assigned 110, its mean has to fall short of the pair rule's 11 by 0.10/h.

$$
h(1-d)=0.10,\qquad d=1-0.10/h.
$$

The complete multilinear response is 10 − A + (1 + d)AB + (1 − d)ABC. The other coefficients vanish by the seven old means. So **the coefficient of ABC is 0.10/h**. This conclusion is specific to the identity link, the named 0/1 measurements and the stated stability assumptions. A change in the other seven rates could explain the discrepancy instead.

## Two possible experiments

From the pair reports each specified double has mass h, the triple has mass 0.25 − h, each singleton has mass 0.15 − h and the empty display has mass 0.30 + h. Subtract the triple from each pair, then the doubles and triple from each single-slot total. This forces the whole table without assuming symmetry.

| Assignment law | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 | Gain d |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Pool two settings | 37.8% | 7.2% | 7.2% | 7.8% | 7.2% | 7.8% | 7.8% | 17.2% | −11/39 |
| Another symmetric law | 43% | 2% | 2% | 13% | 2% | 13% | 13% | 12% | +3/13 |

All eight displays occur in both. In each row use its implied missing mean 10 + d. All twelve pair entries and the overall sales rate match exactly. The rows differ by 0.052 times the [previous Markov move](modcloth.md#the-markov-basis-question).

The masses allow 0 ≤ h ≤ 0.15. The discrepancy excludes zero and nonnegative sales require h ≥ 1/110. Conversely every h from 1/110 to 0.15 gives a valid table and a possible response. The sharp range of d is **[−10, 1/3]**.

## Which fact about the software would settle it?

Suppose the code first picks a setting. Within a setting the slots use independent draws. A setting specifies three probabilities, possibly different and possibly zero or one. Count distinct probability triples, including changes behind the same page name.

Start with the special case in which all three probabilities in a setting are equal to P. Half the traffic at P = 0.1 and half at P = 0.7 gives the first row above. More generally, m = E[P] = 0.4, s = E[P²] = 0.25 and h = E[P²(1 − P)]. Cauchy–Schwarz gives

$$
\frac{(m-s)^2}{1-m} \le h \le s-\frac{s^2}{m},
\qquad \frac{3}{80} \le h \le \frac{3}{32}.
$$

For the first bound, weight the squared deviation of P from a constant by 1 − P and minimize the average over the constant. For the second use weight P. These are the two [moment determinants in Leonetti's theorem](modcloth-sources.md#leonetti-theorem-3). The lower endpoint mixes 1/4 and 1 with weights 4/5 and 1/5. The upper endpoint mixes 0 and 5/8 with weights 9/25 and 16/25. Mixing the endpoint laws fills the interval.

### Allow each slot its own probability

Now give up equal probabilities. Suppose an engineer can verify **at most three settings**. For each slot, split the assignment table into the two faces with this slot off and on. In each face take the product of the diagonal entries minus that of the off-diagonal entries.

[Seigal and Montúfar, Corollary 1.3](https://people.math.harvard.edu/~aseigal/seigal2018mixtures.pdf#page=4) give an exact test for three binary variables. For at least one choice of splitting slot, both determinants must be nonnegative or both nonpositive. This is also sufficient. In this particular report every split gives the same two determinants,

$$
(0.30+h)h-(0.15-h)^2=0.60(h-3/80),
$$

$$
(0.15-h)(0.25-h)-h^2=0.40(3/32-h).
$$

They agree in sign, allowing zeros, exactly on the same interval as before. **Every such generator gives a loss between 1/15 and 5/3 purchases per 100.** The two assumptions happen to give the same bounds for this report.

Four settings suffice for the second row. Choose the first two bits with their reported pair probabilities. In each of those four settings fix both bits and use the conditional purse probability from the row. The draws are independent inside the setting since two are constant. The determinants exclude three settings. Thus four is the minimum for that row.

### How close is the boundary?

Keep all pair inclusion rates at 1/4, keep the gold and purse rates at 2/5, and vary the black rate b from 2/5 to 9/20. The two determinants for the split on black vanish at

$$
h_{\rm off}=\frac{(3/20)^2}{1-b},
\qquad h_{\rm on}=1/4-\frac{1}{16b}.
$$

The other two splits have upper endpoint 3/32. Throughout this range the black split permits the largest h. Its upper endpoint is attainable by using one setting on the B = 1 face, where the determinant vanishes, and two on B = 0, conditioning on A. At **b = 5/12** the largest possible gain is zero. At **42%** a gain of 1/85 is possible. A rule requiring agreement for every split would wrongly discard that possibility.

Even with the original exact assignment margins the sales rate matters. A pooled rate of 10.00625 permits a tie at h = 3/32. At 10.01 the gain there is +0.04. A printed 10.0 can hide both. Sampling variability and rounding are separate problems. The formula for an exact report cannot by itself turn a small sample discrepancy into a reliable interaction.

Under the three-setting bound, the same narrow tolerance applies to drift. Let the current seven known-cell rates differ from the old ones by at most e purchases per 100. Define d relative to the **current** 010 rate. Let the true pooled rate differ from 10 by at most r. The seven errors enter as a weighted average, since the 010 error also applies to the baseline part of 110. The largest possible d near the boundary is therefore

$$
1-\frac{0.10-e-r}{3/32}.
$$

This expression applies when e + r ≤ 0.10. Shift every reference rate down by e and the pooled rate up by r to attain it. Thus a strict loss is guaranteed only while the combined allowance is below **1/160 of a purchase per hundred**. This is a sensitivity statement for fixed assignment margins.

## What to keep next time

If possible, keep the assignment and outcome together. Under the constraints of this example one additional aggregate suffices. Count visits with at least two of the three named slots filled. Its share J is 3h + (0.25 − h) = 0.25 + 2h. With the original exact report, **add gold above 45%, leave the slot blank below 45%, tie at 45%**. Using this count *in place of* the purse bit lost the distinction in the first experiment. Here it is an additional measurement.

## Trying other reports

Load [modcloth-settings.m2](modcloth-settings.m2) in Macaulay2 from this directory. Supply the probabilities of A, B, C, AB, AC, BC, the rates per hundred in binary order skipping 110, the pooled rate and whether to impose at most three independent-draw settings. Use exact fractions.

```m2
load "modcloth-settings.m2"
pairShares = {2/5,2/5,2/5,1/4,1/4,1/4}
oldMeans = {10,10,10,10,9,9,11}
modclothBounds(pairShares,oldMeans,10,false)
modclothBounds(pairShares,oldMeans,10,true)
```

The answers are {−10, 1/3} and {−5/3, −1/15}. An empty list means no compatible experiment. If h = 0 is possible, any missing mean from 0 to 100 is possible, so the interval spans that whole range minus the known 010 mean.

### Why there is one sharp interval even with unequal reports

Fix the pair tables. Increasing h adds the same amount to every even cell and subtracts it from every odd cell. Nonnegativity cuts out an interval for h. On each axis, the two determinants are affine in h because the two quadratic terms cancel. Their slopes are the off-face mass and the negative of the on-face mass. Thus the same-sign condition picks out the interval between the two roots. An empty face puts no restriction on the other face.

Why can we take the outermost endpoints over the three axes? If the initial interval has positive length, the product of the four even cells rises strictly from zero and the product of the four odd cells falls strictly to zero. They coincide at one interior table. At that table, for **each** splitting slot, the two faces have the same odds ratio. Cross-multiplying that equality gives exactly the equality of the two products. So all three intervals contain this table. Their union has no gap. A singleton feasible set can be checked directly.

Finally, subtract the known seven contributions from the pooled rate. The amount left for cell 110 is affine in h and has to lie between 0 and 100h. This clips the union by another interval. For positive h the missing rate is a constant plus a constant divided by h, hence monotone or constant. The extreme gains occur at the endpoints. The mixture criterion gives actual assignments throughout the interval and a binary purchase can realize each admissible mean.

The [tests](modcloth-pooled.m2) include shares (14, 11, 8, 5, 6, 2)/22. One split supplies the smallest admissible h of 3/22 and a different split supplies the largest of 5/22. With the original rates the answer is [9/5, 7/3]. Keeping just the widest split would lose possible decisions in general.

[Why this tally is optimal under a stated error criterion, and which powers could replace it](modcloth-powers.md) · [Research record and next question](modcloth-research.md)
