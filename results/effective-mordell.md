+++
title = "Effective Mordell for plane models"
depends = []
reference = "Lean statements (EffectiveMordell.lean, Arithmetic.CurveHeights.Plane)"
url = "https://alpo.ge/statements_only.tar.gz"
+++

Let $K$ be a number field of degree $d$ and discriminant $D_K$, and let $G\in K[X,Y]$ be geometrically irreducible of total degree at most $\delta$. Assume its smooth projective model has genus at least two. Let $H$ bound the absolute logarithmic heights of the coefficients of $G$. For each $(x,y)\in K^2$ satisfying $G(x,y)=0$, the announced plane-model bound is
$$
\begin{aligned}
\max\{h(x),h(y)\}\leq {}&
(15\delta d)^{2\cdot10^9d}(1+H+\log|D_K|) \\
&+(15\delta d)^{4\cdot10^{16}d}.
\end{aligned}
$$
In the Lean statement the geometric genus hypothesis is expressed by `HasLargeHeight`. Effectivity here is a bound on the height of each point, depending on the equation and field.
