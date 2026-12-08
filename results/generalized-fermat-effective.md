+++
title = "Effective generalized Fermat for fixed signature"
depends = ["algorithmic-mordell"]
reference = "Darmon and Granville, On the equations zᵐ = F(x,y) and Axᵖ + Byᑫ = Czʳ, Theorem 2 and §3"
url = "https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=14"
+++

For fixed nonzero integers $A,B,C$ and exponents $p,q,r>1$ with $1/p+1/q+1/r<1$, one can list the primitive integer solutions of $Ax^p+By^q=Cz^r$.

Use the Darmon–Granville covering of signature $(p,q,r)$ and genus greater than one. Such a cover can be found by enumerating curves and maps over number fields and testing the prescribed ramification, with existence from Proposition 3.1. The lifts of nonzero solutions lie in extensions of bounded degree unramified outside an explicit finite set of primes. Enumerate these fields by effective Hermite–Minkowski, apply algorithmic Mordell over their compositum, and test the resulting ratios $Ax^p/(Cz^r)$ for primitive solutions. For a fixed ratio, the prime valuations of $x^p,y^q,z^r$ are recovered up to a common factor, which primitivity fixes. Zero-coordinate cases reduce to two-term equations.
