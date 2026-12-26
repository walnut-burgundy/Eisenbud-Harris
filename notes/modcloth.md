# Should the shop show both pairs of shoes?

A shopper sees a cocktail dress beside black shoes. Should the shop fill the empty slot with gold shoes? Suppose somebody answers *yes* after fitting a pair interaction, and *no* after fitting a triple. Both can have made exactly the same prediction for every display the shop ever tried.

[Regression on Complexes III: Modcloth](https://isomorphismes.wordpress.com/2013/03/03/regression-on-complexes-iii-modcloth/) asks what happens to sales of one item when we change the others, including the possibility of leaving space empty. It compares combinations of objects to faces of a complex and ends by mentioning Markov bases. Here is one way to make that last connection precise. **The experiment and numbers below are invented.**

[Continue the experiment](modcloth-pooled.md) with an overall sales rate and pair summaries, or see the [research record](modcloth-research.md) for the question about powers.

## The comparison the coefficients stand for

Hold the dress, prices and slot positions fixed. In a proposed experiment, randomly assign each eligible visitor once. Record the assigned display and whether the visitor buys the dress during that visit. Keep visits without a purchase. Let a, b, c indicate a gold pair, a black pair and a purse in their respective slots. Zero leaves the slot blank. Assignment, successful loading and the first item noticed are three different observations.

Let m₁₁₀ be expected dress purchases per 100 visitors assigned both pairs without the purse. The shop wants **m₁₁₀ − m₀₁₀**. Suppose we knew the other seven means exactly.

| Assigned display | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Available means | 10 | 10 | 10 | 10 | 9 | 9 | ? | 11 |
| f = 10 − a + 2ab | 10 | 10 | 10 | 10 | 9 | 9 | **11** | 11 |
| g = 10 − a + 2abc | 10 | 10 | 10 | 10 | 9 | 9 | **9** | 11 |

The two answers are +1 and −1 purchase per 100. More visits to those seven displays cannot decide between them.

Start with **all** the terms 1, a, b, c, ab, ac, bc, abc. In this 0/1 coding on the response scale above, the change due to adding gold when black is present and the purse absent is $\beta_a$ + $\beta_{ab}$. To read the two interaction coefficients, first compare the effect of adding gold with and without black.

- With the purse absent, that difference is (m₁₁₀ − m₀₁₀) − (m₁₀₀ − m₀₀₀) = $\beta_{ab}$.
- With the purse present, it is (m₁₁₁ − m₀₁₁) − (m₁₀₁ − m₀₀₁) = $\beta_{ab}$ + $\beta_{abc}$ = 2.

The other two pairs, ac and bc, can already be evaluated on the faces b = 0 and a = 0 respectively. Neither requires 110. Dropping abc says the two differences are equal. Dropping ab says the first difference is zero. Keeping both leaves only their sum determined. A rule that admits every subterm of abc still leaves this problem. Admitting a term also leaves its coefficient free to be zero.

The shop can ask a narrower question than which terms to retain. The observed change from 011 to 111 is +1. Removing the purse changes that comparison by $-\beta_{abc}$, so

$$
m_{110}-m_{010} = 1 - \beta_{abc}.
$$

An independently justified upper bound on $\beta_{abc}$ below one purchase per 100 would favour adding gold. A lower bound above one would favour leaving the slot blank. Equality gives a tie. The seven means supply neither bound. A useful report can tell the shop precisely which claim about the purse would justify the choice, and leave it open when nobody can defend that claim.

## The design ideal

Write D for the seven recorded codes. The difference f − g is twice the indicator h = ab(1 − c) of the missing display. In the polynomial ring ℚ[a,b,c],

- the ideal of the full cube is B = (a² − a, b² − b, c² − c),
- the ideal of D is I(D) = B + (h).

To see that these are all the relations, reduce powers using B. This leaves at most eight independent monomials. For each corner, multiply one factor per bit, taking the variable for a one and its complement for a zero. These eight polynomials pick out the eight corners separately. They form a basis, and restriction to D kills just the direction h. In particular, ℚ[a,b,c]/I(D) is the algebra of rational-valued tables on D, with pointwise operations.

Every monomial order puts abc above its proper divisor ab. Reduction by abc − ab therefore keeps **ab**. The reduced polynomial f is a convenient representative even if g generated the observations. Its recommendation for 110 came from extending that representative off D. Evaluation at 110 is **not well defined on this quotient**.

The seven points are distinct and reduced. The loss of a coefficient here occurs without a singular point on the design. For these indicators even positive fractional powers add no columns. For a quantity such as price, a power can change the column. The finite design calculation alone gives no reason to favour a power, infer a cusp or identify a response curve between measured prices.

Run the [Macaulay2 calculation](modcloth.m2) with `M2 --script notes/modcloth.m2` from the repository root. It intersects the point ideals, checks both presentations, reduces the interaction terms and evaluates both decisions.

## What does c record?

Write F for the codes allowed by the measurement rules. Since D ⊆ F, we have I(F) ⊆ I(D). The distinction between the two ideals comes from work done before the regression.

| Definition | What the missing code means |
| --- | --- |
| c records a purse in an independently assignable slot | h vanishes on D and equals 1 at a feasible display. Assigning 110 separates the predictions. |
| c records **at least two accessories** anywhere on the page | Both pairs already count as two. The page can contain additional items such as a bag and scarf, so 001 is possible. Now h vanishes on all of F. To ask about the purse we have to record it separately. |

The second definition changes which pages share a code. Only the pattern of available codes is held fixed in this comparison.

Even a complete cube can miss the question. In the first design, reveal gold before black for half the 111 visits and black before gold for the rest. If the log keeps only the final display, rates of 14 and 8 in the two orders give the same pooled 11 as rates of 8 and 14. The preferred order reverses. Every function of those three bits takes the same value for both orders, even if we allow arbitrary powers and interactions. Recording the assigned sequence would permit an order comparison. Establishing which item a person actually noticed first would require another measurement.

The same problem occurs if a transcript records “C+” and the column is named “speaker believes the language is called C+”. A corrected slip and a sustained usage may produce the same token. In the other direction, learning that engineers used PHP to serve a simple report to old browsers can reverse a listener’s opinion. To estimate a **sign change in a PHP effect** one would still need to specify the alternative implementation and compare it with PHP in each setting. The anecdote supplies a change of interpretation.

## The Markov basis question

Suppose a future batch must keep every two-way assignment table fixed. Can it cover 110 as well? This is an extra commercial constraint for this example. It concerns counts of assigned visits, independently of any response model.

| Display | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Proposed counts | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 2 |
| Change v | +1 | −1 | −1 | +1 | −1 | +1 | +1 | −1 |
| Revised counts | 3 | 1 | 1 | 3 | 1 | 3 | 1 | 1 |

Fix any pair of bits. The two remaining counts must change by opposite amounts. Walking along the edges of the cube forces every change to be an integer multiple of v. All integer steps between any two feasible tables keep the entries nonnegative. Thus v and its reverse connect every table with those margins. This proves the Markov basis assertion here by hand.

The same v annihilates the seven columns through degree two and has dot product −1 with abc. **Changing the batch by v changes its expected total purchases by −$\beta_{abc}$ / 100**, assuming a stable mean per assignment and no spillovers. This batch comparison differs from changing only 010 to 110. It gives zero for f and −0.02 for g. If 110 is forbidden, every permitted change with these margins is zero.

[Try the schedule in Econometrician](https://github.com/bl4ckb4ll/econometrician/tree/e2add265a39bb134c03e6770561998256cdf85ad/notes/three-factor-displays). Change the proposed count for 111 from two to one. The same 110 still distinguishes the two forecasts, but filling it now empties 111 if we preserve the margins. To cover all eight the shop must relax a constraint or plan a different batch.

For the hierarchical model with facets ab, ac, bc, the margins are the three pair tables. Choosing those constraints on assignments imposes no restriction on the three-way term in the dress response. The store must supply a reason to keep them. The mathematics can then tell us exactly which experiment remains possible.

[Sources and a measured industrial example](../SOURCES.md#regression-on-complexes) · [Gröbner bases](../books/eisenbud-commutative-algebra/notes/03-grobner-bases-and-differentials.md) · [Econometrician, issue 70](https://github.com/bl4ckb4ll/econometrician/issues/70)
