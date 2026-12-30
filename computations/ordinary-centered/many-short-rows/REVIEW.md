# Internal review record

The [proof](Proof.md) is an AI-assisted research draft. Mathematical review by an independent human and formal verification are pending. The comparison is for the ordinary multiplicities in characteristic zero. No assertion about the canonical Foulkes–Howe map is needed.

Two separate internal readings covered the numerical reduction, the coefficient adjoint, the first-order separation, the derivative chain and the final weight estimate. Neither identified a gap in the strict range $T>S+c$, conditional on the earlier results cited. We added details of the two-alphabet projection and the order of the row identification in Section 4. The orthogonal projection to centered polynomials and its commutation with site permutations are also stated there.

The following points matter for the proof.

* The two-full-column theorem permits the reduction to $\lambda_a=1$. Only after this reduction is the lower bound on $e$ inferred from the row count.
* At the large site, the ordinary polynomial must first be shifted to highest form. Identifying the extra row with $x$ comes after that operation. Testing only the slice with $y_0=0$ would not by itself justify the adjoint.
* After removing the determinant and the common product of first-letter coordinates, all terms except the two selected at the sum-zero specialization have order at least two. At even $j$ it is the first-order term that rules out cancellation.
* In the projection test the chosen monomial of higher active symbols is fixed first. The remaining determinant supplies all $j$ selected letters. This is what forces separation of the marker from the active symbols of minimum size.
* Equality in the last weight estimate is outside this statement. Section 8 uses nonexplicit thresholds at fixed distance. It does not give a uniform bound for arbitrary $S$.

The four [checks](README.md) are internal cross-checks. They use exact integers, rational numbers or modular ranks as specified in the proof. The unrestricted conjecture remains open here.
