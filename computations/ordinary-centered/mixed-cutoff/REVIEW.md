# Internal review of the mixed comparison

31 December 2026. Codex performed three separate mathematical readings, one focused on the appendices and two on the complete proof. Independent mathematical review and formal verification are pending.

## Mathematical checks

* The readers checked the index order in the commutator, the sign in the cochain Laplacian, both boundaries of the truncated module and the four joint eigenvalue cases. The subset Casimir bound and the convexity estimate apply on each fixed multidegree. The two cutoff errors in the application are $o(a)$ uniformly over all high profiles. This is needed to discard profiles safely.
* The two-sided flag estimate uses Jensen with a signed exponent. Its application, including the column count and rank comparison, was checked against the [random flag proof](../centered-flags/main.tex). The review also checked the running intervals in [Profiles §2](Profiles.md) and the count with both kinds of payments. The argument relies on earlier results, including insertion and small-excess comparisons. The review did not reconstruct all prior results independently.
* The two transpositions in §5 give even parity at every pair $(j,m)$. The determinant twist accounts for the omitted letters. Interlacing in the low source and the translated skew diagrams in §6 preserve the other alphabet's multiplicities. The one-row Cauchy choice in §7 is taken only on the binary factor. Keeping the other two alphabets together within the symmetric power is important for repeated marks.
* Both readers of the main argument requested an explicit polynomial-character hypothesis in (15). This restriction has been added. The identity can fail for rational characters. All applications were polynomial. The distinct source lists remain distinct either by the recorded summands before branching or by the separate summands on branching.

No unresolved defect was identified in the stated comparison.

## Finite evidence

[Reproduction instructions](README.md) cover 97184 formal local matrix entries, 909000 local scalar comparisons and 1862 rational moment bounds. The orthogonal calculation agrees in 16825 tests. The final branching calculation agrees in 30097 tests, including 2438 nonzero cases where the tail size exceeds the available symmetric power. The output also records failures when sufficient hypotheses are dropped. A separate reader reproduced all three transcripts.
