# Reserving scalar sites in the ordinary Foulkes comparison

Local mathematical draft developed with OpenAI Codex on 16 December 2026. The byline is blank. Independent review and formal verification are pending. The unrestricted ordinary conjecture remains open here. No claim of priority is made.

Read [the eight-page companion](output/pdf/Scalar-sites.pdf) or [its editable text](Comparison.md) with [A, the preceding proof](../two-anchors/output/pdf/Foulkes-comparison.pdf). The precise inputs from [A](../two-anchors/Comparison.md) are its increment bounds, the cochain lift, the rank-one shear calculation, the column case, the centered model, the two-site construction, the tableau count and the elementary partition estimate. The increment comparison draws on [Xuyang Peng, Section 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5).

For integers $b\ge a\ge2$, let $\lambda\vdash ab$, $m=\lambda_2$, $w=\lambda_3$. The proposed sufficient condition for $[s_\lambda]h_b[h_a]\ge[s_\lambda]h_a[h_b]$ is
\[
                   2w+10\lceil60\sqrt m\log a\rceil+20\le a.
\]
In particular, if $m=o(a^2/(\log a)^2)$, the third row may be as large as $(1/2-\delta)a$ for any fixed $\delta>0$ and sufficiently large $a$. The earlier explicit condition in A can still be better for smaller $w$ at particular parameters. In the new proof the second equation in the transverse letters is solved by centering. This leaves a single pole of order at most $w$. The scalar raising equation is solved recursively, using a tensor product with a group of pure scalar sites. Section 8 gives a family with positive source and a strictly larger target at $b=a+1$, $m=2a$, $w=2a/5$ and any tail height from one to $a-6$ for multiples of ten $a\ge10^{11}$.

## Review priorities

1. In Section 3 the slice kills the linear generators with scalar exponent zero. Translation on zero-exponent sites acts modulo constants and linear terms. The other sites have ordinary translation and can be centered using their own mean. Check that the scalar cutoff respects the transverse representation after the change of variables.
2. Separate the scalar derivative according to whether the number of zero-exponent sites stays fixed or increases. It is only the first component that uses the binary chains. The correction process moves upward in that count. Multiplication preserves the initial nonzero component even if it has a kernel on the whole tensor product.
3. Section 4 uses the two-site lower bound in A at every count $d$, only comparing grades at least $H$ apart. Check the placement of the extra symmetric factors at a vacant scalar level and the separate recording of a moved high exponent. In Section 5 subtract one from each occupied pure scalar site only for the restriction losses.
4. In Section 6 the mixed scalar and transverse coefficient tests form an upward closed set of bidegrees. On the residual kernel two nonlinear sites are interchangeable because their scalar exponents are both zero. The case of just one such site uses either a free symmetric algebra or a large support estimate. This is how the proof handles the absence of a degree-one centered scalar invariant.
5. Compare (3) and (9) by a convex combination. There is no claim that the images underlying those two estimates are independent. The only direct sum of constructed solutions is inside (4).

## Reproduction

Extract the review archive, enter ordinary-centered/scalar-sites and run the following with Python 3.10 or newer and assertions enabled. The tests need only the standard library.

~~~sh
python3 -B reproduce.py
~~~

This verifies the SHA-256 manifest and replays four records byte for byte. The option --previous also replays the seven tests in A. Use reading_copy.py with ReportLab and TeX Live to rebuild the reading copy and package.py to rebuild the archive after updating the records.

| Record | What it tests |
|---|---|
| [Operators](operators.txt) | 216 leading spaces and 287 rational polynomial lifts, including 212 two-row shapes counted with multiplicity. The tests solve for the initial vectors by sparse elimination, apply the inverse of Section 9 and expand the shear. They check the caps, leading terms and all raising derivatives in the pure-power quotient. |
| [Dimensions](dimensions.txt) | 3,193 pairs of increments at 11,797 choices of scalar site count. The auxiliary character calculation uses cycle traces. Negative differences at small values are replaced by zero. In 2,050 choices the first term falls short while the three terms give a strict certificate with positive cap increment. |
| [Losses](losses.txt) | 5,520 one-site restrictions and as many free algebra restrictions, 16,560 cutoff tests, 9,699 nonzero placements of marks, 1,206 free comparisons and 3,666 centered comparisons for the additional terms. |
| [Budgets](budgets.txt) | Integer inequalities at 923 triples of parameters including near the permitted boundary, and 112 choices for the positive family. The calculation of the ceiling uses high-precision arithmetic with a check that it is separated from the endpoints. |

These finite tests do not verify the general theorem. Formula (4) has its own finite hypotheses. It can be useful far below the onset of the analytic estimates.

## Remaining range

The inequality $k\ge B+3H$ in Section 5 compares the site count remaining after the shear and scalar corrections with the two-site recovery cost. Both spend approximately $w$ in different parts of the proof. The full-cap scalar chains also use $L=a-w-1$. Extending the half-width range will require improving how these costs enter the loss estimate or a different comparison. The partition estimates do not cover $m$ comparable to $a^2$.

