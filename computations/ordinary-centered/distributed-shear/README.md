# Ordinary Foulkes with a third row approaching the outer degree

Local draft for independent review, 16 December 2026, developed with OpenAI Codex. Blank byline. No claim of priority or formal verification. The full ordinary conjecture remains open in this investigation.

Read [the 15-page paper](output/pdf/Distributed-shear.pdf) or [the editable source](Comparison.md). It includes the proofs needed from [the scalar-site argument](../scalar-sites/Comparison.md) and [the two-site construction](../two-anchors/Comparison.md). Section 2 uses [Xuyang Peng's increment comparison](https://hexagonmath.org/pdf/2612.01518v1#page=5) and Appendix B presents the degree-one case of the translation cohomology argument in his proof of Lemma 2.2. The Casimir bound there works at every legal preceding first row. It replaces the weaker norm estimate used in the earlier local drafts.

## Result for review

For integers $b\ge a\ge2$ and $\lambda\vdash ab$ put $m=\lambda_2$, $w=\lambda_3$, $H=\lceil80\sqrt m\log a\rceil$. The argument gives the ordinary characteristic-zero comparison
\[
      [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
                    \qquad\text{if}\qquad w+64H+1\le a.
\]
For fixed $\delta>0$ this allows $w\le(1-\delta)a$ throughout $m=o(a^2/(\log a)^2)$ eventually, without an extra bound on the height. This extends the earlier asymptotic ranges. Their smaller explicit constants can still be useful for some individual inputs. The proof does not establish that a particular Foulkes map is injective.

For even $a\ge10^{14}$ take $b=a+1$, $m=2a$ and the largest even $w\le a-1-64H$. Let the tail after the second row be $(w^s)$, $1\le s\le a-6$, filling the first row by total size. Section 8 gives a positive source and an excess at least $(1-1/a)P_{a-1}(a)$ where $P_l(u)$ counts partitions of $u$ into parts from $2$ to $l$. Here $w/a\to1$. One may take $s=a-6$.

## Construction and review priorities

* The main new step is (8). The two translations used there both change by the same vector under a shear. Extracting one coefficient of their weighted average divides the denominator cost between the distinguished scalar and the pure scalar sites. Check the two bounds on the numbers of replacements **before** identifying the auxiliary variables with brackets.
* In (9) only the two correct ordered pairs survive the scalar truncation. Removing all monomials with a transverse singleton discards every term involving the second translation. The remaining multiplier is a nonzero binomial coefficient times a sign and a factor of two. The test with $F=[Y_1]$ explains why the singleton exclusion is essential. The construction is individual at each $d,f$. There is no assertion that the lower bounds can be added.
* In Section 4.3 the pure partition length drops from $e$ to $e-f$. When $e\ge H$ both lengths remain at least $H$. When $e<H$ use the unrestricted construction at $f=0$ and the larger factor of length $d$. In Section 4.4 many linear singletons can be repacked as pairs and at most one triple. The remaining positive transverse sites move up one scalar level to keep the data separate.
* Equations (11) and (12) require the low scalar grade alternative of (6) as well as its large support alternative. In the one-site restriction, eliminating a site by centering leaves all other nonempty sites occupied. For the free algebra the number of pure sites can exceed the finite budget. This is where the partition length comparison enters.
* The corrections in Section 3 increase the number of sites with zero scalar exponent. Check recovery at the least such number after multiplying the tensor factors. The proof of (14) treats the missing scalar partition of weight one. The large single row when $J=0$ needs the additional degree-two contribution in Section 6.
* The proof uses a convex combination at (13), (14) and (3). Independence is only needed within constructions whose dimensions are actually added.

## Exact tests and reproduction

Extract the full package, enter ordinary-centered/distributed-shear and run the following with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -B reproduce.py --previous
~~~

Without the option the replay verifies the manifest and compares the five records here byte for byte. The option includes the four tests from scalar-sites and the seven from two-anchors. The tests use only the standard library. To rebuild the reading copy use reading_copy.py with ReportLab and TeX Live. Run package.py after changing a record to rebuild the manifest and archive.

| Record | Check |
|---|---|
| [Shear](shear.txt) | 690 exact polynomial recoveries, including 285 nonzero inputs using both translations, 131 nonzero inputs using only free pivots and 357 nonzero inputs with two transverse rows. There are 57 direct permutation evaluations. Zero inputs are counted separately in the report through the nonzero subtotal. |
| [Counts](counts_check.txt) | 22,040 scalar coefficients from Pieri deletion and an independent weight calculation with a Weyl alternant. The test checks 7,836 groupings including 2,836 odd cases. It compares 11,166 individual lower bounds with exact centered gains. |
| [Lifting](lift.txt) | 108 legal preceding shapes, including 28 with equal first and second rows. Modular elimination of integer matrices gives an upper bound on rational kernel dimension. The natural map from the ordinary increment gives the opposite inequality. The two numbers agree in these cases. |
| [Finite witnesses](witnesses.txt) | Three adjacent pairs beyond half width, checked by full ordinary characters as well as centered counts. At $(14,15)$ the certified lower bound on the difference is 9 and the exact difference is 1,277. |
| [Inequalities](budgets.txt) | 1,444 large parameter triples, 43,320 cap and restriction indices, and 96 choices in the strict family. Decimal ceilings are checked away from their endpoints. |

The tests concern specific identities, bounds and examples. They do not provide independent verification of the general argument.

## Remaining difficulty

For $e\ge H$ the scalar gain before the fixed overhead is $\min(d,N-w-H)$, where $N=a-1$. Once $w$ reaches $a$ this estimate has no room even at large $d$. The capped scalar construction has a second restriction from $L=a-w-1$. A continuation toward wider diagrams must address both losses. Also the partition estimates in this proof require a large multiple of $\sqrt m\log a$ available in the grading. They do not reach second rows comparable with $a^2$.

