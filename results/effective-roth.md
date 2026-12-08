+++
title = "Effective Roth over ℚ"
depends = []
reference = "Lean statements (EffectiveRoth.lean, ExplicitBounds.RothTheorem)"
url = "https://alpo.ge/statements_only.tar.gz"
+++

Let $f\in\mathbb Z[T]$ be irreducible over $\mathbb Q$ of degree $d\geq2$, and let $\alpha$ be a real root. For $n\geq0$, put
$$
T(d,n)=2^{2^{64}(n+1)^6(\lfloor\log_2(d(n+1))\rfloor+2)^5}.
$$
The announced statement gives $|\alpha-p/q|>q^{-2-1/(n+1)}$ for integers $p,q$ with $q>0$ and $\log q\geq T(d,n)(1+\log\|f\|_1)$, where $\|f\|_1$ is the sum of the absolute values of its coefficients.
