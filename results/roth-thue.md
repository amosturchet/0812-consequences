+++
title = "Effective Thue inequalities"
depends = ["effective-roth"]
reference = "Vojta, Diophantine Approximation and Nevanlinna Theory, §3 (application of Roth to Thue equations)"
url = "https://math.berkeley.edu/~vojta/cime/cime.pdf#page=8"
+++

For a binary form $F\in\mathbb Z[X,Y]$ irreducible over $\mathbb Q$ of degree $d\geq3$, and an integer $M>0$, one can list all integer pairs satisfying $|F(x,y)|\leq M$ by the Thue–Roth reduction with an explicit search bound.

For large $|y|$, the inequality forces $x/y$ within $C|y|^{-d}$ of a real root of $F(T,1)$, with computable $C$ and a computable threshold from root separation. Use the announced bound with $1/(n+1)<d-2$ to bound $|y|$, then test the finitely many $x$ for each $y$. This is a route via Roth to an effectivity result also known from linear forms in logarithms.
