+++
title = "Vojta’s inequality"
depends = []
reference = "Lean statements (VojtaConjecture.lean)"
url = "https://alpo.ge/statements_only.tar.gz"
+++

Let $X$ be smooth and projective over a number field $k$, with a reduced normal crossings divisor $D$ and a big divisor $A$. For each degree bound $r$, real $\varepsilon>0$ and finite set of places $S$, the bounded-degree part of the announced inequality gives, for $P\in X(F)$ with $[F:k]\leq r$ outside a proper closed subset,
$$
h_{K_X}(P)+h_D(P)\leq N^{(1)}_{D,S}(P)+\varepsilon h_A(P)
+\frac{\log|\operatorname{disc}(F)|}{[F:\mathbb Q]}+O(1).
$$
Here $N^{(1)}_{D,S}$ counts each prime outside $S$ where $P$ meets $D$ at most once, with its normalized logarithmic weight. The error constant is independent of $P$ and $F$ for the fixed degree bound. Taking $F=k$ makes the discriminant term constant.
