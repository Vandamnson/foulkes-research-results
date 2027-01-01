# Internal review

Research draft developed with OpenAI Codex. Outside mathematical review and formal verification remain pending. The proofs concern first differences within each orientation of plethysm and do not settle the unrestricted Foulkes comparison.

## Main points checked

1. At $m<n$ no highest vector in the starting space is divisible by the degree-one generator. In the target, divisibility of the evaluated highest vector implies divisibility of the whole binary contraction after translation. For the exact kernel description the reverse implication uses primitivity of the binary form.
2. The middle-column perturbation is performed after subtracting a multiple of the *varying* form. Omitting that term changes the exceptional pair at order four. The coefficient identity at that pair is verified by polarization of a cubic, also for repeated indices.
3. The Pfaffian construction is symmetric in the sites and homogeneous of the same degree at each. Evaluation at the root of one linear factor tests the possible common divisors. Primitivity is checked before extracting highest vectors.
4. The [double-root](Paired.md) and [variation](Variation.md) arguments use different covariants. In the first, keeping the repeated-root scheme requires the derivative conditions as well as the values. In the second, the rank at zero allows the normalized solution to be tested one order at a time with a minor invertible at zero. Either argument suffices for the odd boundary.
5. The small-gap matching bound only needs real-rootedness and the exact second moment. Its degree range includes $m<n$. The [Hahn proof](Hahn.md) uses the separate assumption $m\ge n$ in estimating the entries of the tridiagonal matrix. Its finite-check file also verifies the coefficient recurrence for both parities of $n$.

## Evidence

* [Binary matrices](binary.txt) checks all 286 polarized coefficients in the order-four identity and the exceptional augmented rank, the two small augmented ranks in the variation proof and the short list in §3. Those are finite steps in the proofs. A rank witnessed by a nonzero minor modulo a prime is a rational lower bound. The separate grid of 941 quotient matrices and later values on the pencil are consistency checks.
* [Paired roots](replacement.txt) reproduces the normalized expansions at 198 values and the rank comparisons at odd degrees 7 through 33. These tests supplement the formulas valid at arbitrary degree.
* [Hahn recurrence](hahn.txt) verifies the endpoint constants with rational arithmetic and samples 825 complete coefficient identities and 2,310 positive pairings.
* [Ordinary characters](characters.txt) checks 6,705 inequalities without a correction and 108 instances of the bound with a possible correction. The four drops are the two binary examples in both orientations. The grid uses positive starting multiplicities only.

See [reproduction instructions](README.md#reproduction).
