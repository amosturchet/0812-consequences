+++
title = "Enumerating Roth approximants"
depends = ["effective-roth"]
reference = "Rubinstein, Alpöge’s 41 Lean files described, Effective Roth"
url = "https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/"
+++

For a specified real algebraic irrational $\alpha$ and positive rationals $B,\delta$, one can list every reduced $p/q$ with $q>0$ and $|\alpha-p/q|\leq Bq^{-2-\delta}$.

Choose $n$ with $r=1/(n+1)<\delta$. For $q$ at or beyond the announced threshold and with $q^{\delta-r}\geq B$, the Roth lower bound excludes the displayed inequality. The remaining denominators have an explicit upper bound, and for each of them algebraic comparison gives the finite list of numerators.
