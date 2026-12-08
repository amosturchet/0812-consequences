+++
title = "Computing all rational points on a curve"
depends = ["effective-mordell"]
reference = "Poonen, Computational aspects of curves of genus at least 2, §7"
url = "https://klein.mit.edu/~poonen/papers/ants2.pdf#page=9"
+++

Given a smooth projective geometrically integral curve $C/K$ of genus at least two over a specified number field, one can compute the full set $C(K)$ and decide whether it is empty.

Choose a birational affine plane model over $K$. The announced height bound and effective enumeration of elements of $K$ of bounded height give a finite search on the plane chart. Transport the points across the common open subset and compute the finitely many omitted points separately. This route uses a height bound for the individual curve and field.
