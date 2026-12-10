+++
title = "Powerful part of products of consecutive integers (Erdős #935, #367)"
depends = ["abc-rationals"]
reference = "Granville, ABC Allows Us to Count Squarefrees, Theorem 5 (Langevin)"
url = "https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf"
+++

Let $Q_2(m)$ be the powerful part of $m$, the product of the prime powers $p^k\,\|\,m$ with $k\geq2$. For every $\ell\geq1$ and $\varepsilon>0$, $Q_2(n(n+1)\cdots(n+\ell))<n^{2+\varepsilon}$ for all large $n$. This answers parts (i) and (iii) of Erdős Problem 935 and part (i) of Erdős Problem 367 for every $k$.

Langevin’s consequence of $abc$ gives $\operatorname{rad}(f(n))\gg n^{\ell-\varepsilon}$ for $f(x)=x(x+1)\cdots(x+\ell)$. Since $\operatorname{rad}(M)\leq M/Q_2(M)^{1/2}$, this gives $Q_2\ll n^{2+2\varepsilon}$. The same deduction appears in de Weger and van de Woestijne (1999, Prop. 3.3) and, for Problem 367, in S. Hughes’s forum post of June 2026. A proof from a single polynomial identity for each $\ell$, avoiding Belyi maps, with a Lean formalization, is in [Prizmic](https://doi.org/10.5281/zenodo.24973749).
