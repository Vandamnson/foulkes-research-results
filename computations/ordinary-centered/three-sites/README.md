# Crossing the third-row boundary in ordinary Foulkes multiplicities

Local draft for independent review, 16 December 2026, developed with OpenAI Codex. Byline blank. Independent mathematical review and formal verification are pending. No claim of priority. The unrestricted conjecture remains open in this investigation.

Read [the seven-page paper](output/pdf/Three-sites.pdf) or [the editable proof](Boundary.md). The comparison is for ordinary characteristic-zero multiplicities. For $b\ge a\ge10^{14}$ the proposed sufficient conditions are $\lambda_2\le1.01a$ and $\lambda_4\le0.01a$. There is no separate height bound. The region $\lambda_2>a$ and $\lambda_3\ge0.95a$ is proved directly. For smaller third rows the only dependency beyond the usual representation theory is [the previous paper](../distributed-shear/Comparison.md), included in the archive.

## What to check first

* Centering on one site and a shear at a second site give the upper bound (3). At fixed input grade the bidegree left on the other sites determines the two extracted exponents. No per-site cap is imposed on this upper space.
* The denominator of a corrected minor is a single determinant even when several columns change. In (7) take the highest power of the scale on the surviving triples. The truncation is by binary degree at each free site. Recovery on a centered triple is necessary.
* In Sections 4 and 5 look for two different original lists with the same record and the same final counts. The unused congruence class handles both the high replacements and the new labels in disjoint ranges. Only one record is used. The resulting vectors need only be weight vectors until the binary representation is decomposed.
* The two pure factors at the end are distinguished by their scalar degrees. Check both endpoints of the Clebsch–Gordan interval. Only the finite example in Section 3 needs addition over different binary shapes.
* The strictness clause in Section 6 applies to the large third-row range with positive projected cost, distinct outer degrees and length at most $a$. Section 7 supplies nonzero examples up to full source height.

## Reproduction

Extract the entire archive and run this in ordinary-centered/three-sites using Python 3.10 or later with assertions enabled.

~~~sh
python3 -B reproduce.py --previous
~~~

Without the option the program verifies all files in the manifest and replays the four local records. The option also runs the tests in the three earlier directories. Tests use only the standard library. To rebuild the reading copy run reading_copy.py with ReportLab and TeX Live, then package.py to refresh the manifest and archive.

| Check | Scope |
|---|---|
| [Recovery](recovery.txt) | 120 tests in truncated polynomial rings with two radial variables. All 12,960 terms using an incorrect distinguished set vanish. The recovered polynomial is nonzero in 103 tests. Another 341 evaluations compare larger minors with rational substitution and test raising operations. |
| [Reversible labels](labels.txt) | 6,789 inverse checks including profiles from 1,063 distinct pairs with a common record. The smaller simulated parameters exercise the map. The large integer checks treat cutoffs separately. |
| [Finite dimensions](finite.txt) | 2,268 individual upper comparisons, 2,205 cap bounds and 14,840 lower comparisons against exact centered dimensions. The final family uses even powers. A missing target is printed as None, with the certified lower difference in the preceding column. |
| [Finite application](witness.txt) | Direct enumeration using Newton's identity and Weyl alternation for three neighboring adjacent pairs. At $(27,28)$ the sum over 30 binary shapes proves a positive difference of at least 310. At $(25,26)$ the same certificate falls short by ten and the exact difference is still positive. |

The numerical tests concern specific identities and examples. They cannot establish the uniform asymptotic inequalities.
