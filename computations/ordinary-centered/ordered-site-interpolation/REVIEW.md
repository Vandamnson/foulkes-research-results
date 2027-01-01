# Review record

The [two-site estimate](Pairs.md) and [main proof](Proof.md) were reread internally and checked by a separate AI reviewer. Independent review and formal verification remain pending.

* The signed torus weight is one half of the difference between the two signed degrees. The unsigned degree of the receiver equals a constant plus the difference of the two spin components. In particular the off-diagonal matrix elements between consecutive spins matter. Their relative signs follow from the symmetric-power splitting in bases with positive raising coefficients.
* The small-spin projection estimate uses the partial trace of a spin projector and the spacing of the unsigned degree on the zero-weight subspace. The diagonal perturbation uses the full vector identity for the difference of Casimirs. The argument includes half-integral separate spins.
* The records keep the two outputs orthogonal. The second isometry has exactly the original derivative and multiplication on compression. The error in each has squared norm equal to the prescribed shift, allowing the one-site errors to be summed.
* The boundary projection retains whole negative types after finding a good component. This preserves the highest condition after deleting one letter. The reviewer caught a counting issue when $\kappa<\eta$. The logarithm of the number of possible types now allows the term $a^{\kappa/2+2.5\eta}$ from the square-root error, which still fits the final bound.
* The interpolation argument uses the full-rank incidence orbit, where harmonic highest vectors are detected. The selectors may depend on the point and the input vector. Joint injectivity is sufficient because the full finite family of basis multipliers is recorded.

See the [reproduction instructions](README.md#reproduction) for the finite tests.
