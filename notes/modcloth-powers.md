# Which powers could the measurements force?

In the [display problem](modcloth-pooled.md), a square root can be compulsory, useless or interchangeable with a cube. It depends on what is being raised to a power and which information the shop kept.

## When a square root is compulsory

Suppose **one** setting fills the three slots independently with unknown, strictly interior probabilities p, q, r. The shop retained only the three pair inclusion probabilities u = pq, v = pr and w = qr. Let t be the probability of showing all three items.

Two pair probabilities alone leave room to change t. For example (p, q, r) = (1/2, 1/2, 1/2) and (1/3, 3/4, 3/4) give the same u and v. The third pair closes the triangle. Multiplying all three reports gives

$$
t^2=uvw,\qquad t=\sqrt{uvw},\qquad P(110)=u-t.
$$

The [elimination calculation](modcloth-pooled.m2) removes p, q, r and obtains just the indicated quadratic relation for t. Probabilities select the positive root. Check feasibility as well. The implied p, q, r are t/w, t/v, t/u, each of which must be less than one under the stated hypothesis.

There is no rational function of the three generic reports giving t. In a square of a rational function the exponent of the irreducible factor u is even, whereas in uvw it is one. The feasible reports contain an open set, so an identity there would be a polynomial identity after clearing denominators. If the shop also records p, then t = pw. Changing what the shop records changes the answer to the power question.

### What does this say about a regression?

A fixed table of eight display means, averaged under those independent draws as the setting varies, produces a multilinear polynomial in p, q, r. To see it, weight the mean for each corner by the product of the three factors giving its probability. Equivalently expand the table in 1, A, B, C, AB, AC, BC, ABC and take expectations term by term. Every table has a unique expansion, as the [corner indicators](modcloth.md#the-design-ideal) show.

Substitute p = t/w, q = t/v, r = t/u. With coefficients taken from that expansion, the whole class in the reported variables is

$$
\beta_0+\beta_{AB}u+\beta_{AC}v+\beta_{BC}w
+\sqrt{uvw}\left(\beta_{ABC}+\frac{\beta_A}{w}+\frac{\beta_B}{v}+\frac{\beta_C}{u}\right).
$$

Thus for freely varying settings the mean is rational in the three reports **exactly when all four odd-order coefficients vanish**. The functions in parentheses are linearly independent after multiplying through by uvw. This class follows from independent assignment and stable display means. A single report cannot estimate it. If a setting affects purchases directly, the means can themselves change with the setting.

The square root fails after pooling. In the first row of the [two-setting example](modcloth-pooled.md#two-possible-experiments) all three pair probabilities are 1/4. Applying the single-setting formula would give 1/8 for the triple. The actual triple is (0.1³ + 0.7³)/2 = 0.172. Even knowing that each slot was filled 40% of the time would expose the false assumption of one independent setting, since 0.4² ≠ 0.25.

### Which other pair reports would do?

Connect two named slots whenever their product is retained, still assuming one independently randomized setting with strictly interior probabilities. Consider a target product of the slot probabilities with nonnegative integer exponents. Check each connected component separately.

- If it can be split into two sides with all edges going across, sum the target exponents on each side. Unequal sums leave the target unidentified. Equal sums give a rational expression.
- If it has an odd cycle, an even total exponent gives a rational expression. An odd total requires a square root generically.

To prove this, call one slot probability x. Following a path expresses each probability as a known product or quotient of edge reports times x or 1/x according to parity. In a two-sided component x can move slightly either way, since all probabilities are interior. The target contains the difference of the two sums as the exponent of x. An isolated vertex has an empty opposite side.

An odd cycle instead determines x². The remaining exponent of x has the parity of the total. For necessity, formally negate every variable in that component. This fixes all reports and reverses an odd target, impossible for a rational expression in the reports. This formal polynomial argument uses the open set of settings. It never treats a negative probability as a feasible assignment. Across components one unidentified factor suffices for nonidentification. Otherwise the product of all needed positive square roots is one square root.

See the [edge subring and matrix completion sources](modcloth-sources.md). This argument adds a target-specific question to recovery of all the slots.

## When a whole continuum of powers carries the same information

Return to arbitrary assignments and **complete** two-way tables. The shop can retain one more average. Let N be the number of occupied slots. Should it record the average of N, N², N³, √N, or some other power?

As h = P(110) increases by one unit formally, the table moves by the alternating signs (+, −, −, +, −, +, +, −). An extra tally g distinguishes the compatible assignments exactly when its dot product with this direction is nonzero, provided there is more than one possible table. For the average of N raised to a positive power p the slope is

$$
-3 + 3\,2^p - 3^p.
$$

It vanishes at 1 and 2. There can be no other zeros. Divide by 2 raised to p to get 3 − 3·2⁻ᵖ − (3/2)ᵖ, a strictly concave function. So **every positive power except 1 and 2** recovers the same missing coordinate with exact reporting. Close to either exceptional power, small reporting errors get amplified. Raising each original bit separately to a positive power always leaves that bit unchanged.

### A unique choice under a precision constraint

Normalize the tally to 0 on the empty display and 1 on the full one. Require it never to decrease when any named slot is filled, and suppose every candidate average has the same absolute rounding error bound. The three singleton scores and three double scores may distinguish the named accessories.

The slope is the sum of the double scores minus the sum of the singleton scores minus 1. Match each singleton to a distinct double containing it. Each matched increase lies in [0, 1]. Thus the slope lies in [−1, 2], and absolute slope 2 occurs **only** when every singleton scores zero and every double scores one. The unique most sensitive tally is the indicator of **at least two occupied slots**. With other reports exact, converting an additive error in this average back to h divides that error by two.

Dropping monotonicity changes the answer. Scoring one on all odd cells and zero on all even cells gives absolute slope four. With exact totals from the same sample, every informative tally reconstructs the same empirical h, so this precision argument alone gives no sampling-variance advantage.
