# Reading the pair reports

The [three sources](../SOURCES.md#what-a-pair-summary-determines) make different assumptions about where a reported product comes from.

## Gitler, Reyes and Villarreal, §3

Attach one variable to each vertex of a graph and retain the product at the ends of each edge. The polynomials in those products form the **edge subring**. The dimension formula at the beginning of §3 distinguishes connected bipartite graphs from connected graphs with an odd cycle. The authors study equations between the retained products.

For our application, a vertex will stand for an independently set slot probability. Ask also about a quantity **outside** the list of products, such as the frequency of showing both pairs without a purse. Even full dimension need not give a rational expression for that quantity.

## Ma, Olshevsky, Szepesvári and Saligrama, JMLR 21(133)

In the authors' model a pair of workers supplies a correlation that factors into two skills. Their recovery result points to connected components without a bipartition. The measurement claim that permits the factorization comes from their model of worker responses. A store has to justify its own factorization from the layout generator.

For the positive probabilities considered here, moving along an edge with known product converts one unknown into its reciprocal times a known number. Walking around an odd cycle therefore fixes a square. This gives a direct way to ask which particular target survives even if the remaining unknowns cannot be recovered.

## Leonetti, Theorem 3

Take a permutation-symmetric law on three yes/no observations. Write m for the chance of a yes, s for two specified yeses and t for three. Reversing the order of the polynomial basis where necessary, the two positive semidefinite matrices in the theorem are

$$
\begin{pmatrix}m&s\\ s&t\end{pmatrix}
\qquad
\begin{pmatrix}1-m&m-s\\ m-s&s-t\end{pmatrix}.
$$

To see the necessity, suppose a probability P is drawn and the three observations are independent with that same probability conditional on P. The first matrix evaluates the average of P times the square of a linear polynomial in P. The second does so with weight 1 − P. Both averages are nonnegative. The theorem supplies sufficiency. For three slots we can also realize both endpoint laws directly.

There is a substantive choice here. Randomly permuting a fixed display can give a symmetric law. Drawing the three slots with a shared random probability places additional restrictions on the report. Allowing a signed mixing measure would lose the inequalities we need.

## Seigal and Montúfar, Theorem 1.1 and Corollary 1.3

An assignment distribution with three binary slots has eight cells. One setting with independent slots gives a product distribution. Allow the shop to pick a setting first and use a different probability for each slot in each setting. The smallest number of settings needed is the nonnegative tensor rank.

For each slot, split the cells according to whether the slot is empty or filled. Look at the determinant of each resulting two-by-two table. The authors' Corollary 1.3 says that a mixture of at most three product laws exists exactly when **some** split has its two determinants both nonnegative or both nonpositive. Zeros count either way. The quantifier matters when the margins differ. This statement for mixtures holds even on the boundary of the probability simplex.

Applying the criterion to assignment tables leaves the response means completely unrestricted. Restricting a tensor of purchases instead would describe a different experiment.

## Eisenbud examples already in this repository

In the [cusp example](../books/eisenbud-commutative-algebra/notes/05-worked-examples.md), retaining both the square and the cube of a parameter lets us recover the parameter by division away from zero. Adjoining it in the normalization leaves the field of fractions unchanged. If only its square is measured, that square already generates a polynomial ring in one variable. Recovering the parameter generically enlarges the field. The positive real branch supplies information a polynomial equation cannot encode.

The [Gröbner basis notes](../books/eisenbud-commutative-algebra/notes/03-grobner-bases-and-differentials.md) motivate eliminating the hidden variables. In the [script](modcloth-pooled.m2) the path, triangle and pooled report are separate ideals. A zero elimination ideal means absence of a polynomial identity in the retained quantities. Restrictions such as a probability being at most one can still matter.
