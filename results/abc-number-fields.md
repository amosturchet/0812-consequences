+++
title = "Effective abc over number fields"
depends = []
reference = "Lean statements (AbcInequalityFields.lean)"
url = "https://alpo.ge/statements_only.tar.gz"
+++

The applications here use the following fixed-field form of the announced inequality. For every number field $K$ and every $\varepsilon>0$, there is an effectively computable $C_{K,\varepsilon}$ such that
$$
h(a:b:c)\leq (1+\varepsilon)\operatorname{rad}_K(a:b:c)+C_{K,\varepsilon}
$$
for $a,b,c\in K^\times$ with $a+b=c$. Here $h$ is the logarithmic projective height and $\operatorname{rad}_K$ is the sum of $\log N\mathfrak p/[K:\mathbb Q]$ over primes $\mathfrak p$ where the three valuations are not all equal.

In \`AbcStatement.SharpInequalityAt\` the discriminant term can be absorbed into the constant for fixed $K$. With $x=a/c$, replacing $h(x)$ by $h(x:1-x:1)$ costs at most $\log 2$.
