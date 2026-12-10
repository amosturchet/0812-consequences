+++
title = "Largest prime factor of n! + 1 (Erdős #977)"
depends = ["abc-rationals"]
reference = "Murty and Wong, The ABC conjecture and prime divisors of the Lucas and Lehmer sequences (2002)"
url = "https://www.erdosproblems.com/977"
+++

The largest prime factor $P(n!+1)$ satisfies $P(n!+1)/n\to\infty$; Murty and Wong show more, $P(n!+1)>(1+o(1))\,n\log n$. This settles the factorial question in Erdős Problem 977.

Every prime factor of $n!(n!+1)$ is at most $\max(n,P(n!+1))$, so the radical is at most $4^{n+P(n!+1)}$, and $abc$ applied to $n!+1=n!+1$ gives $n!\leq C_\varepsilon 4^{(1+\varepsilon)(n+P(n!+1))}$. A Lean proof from the formal-conjectures statement of $abc$ is registered as [PALOMAR-2026-12-09-000033](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000033).
