# Ordinary Foulkes with a linear third row

Local research draft developed with OpenAI Codex, 16 December 2026. No byline. Independent mathematical review pending. No claim of priority, formal verification or resolution of the unrestricted problem.

## Main result for review

Read the [integrated proof](Comparison.md) or its [13-page reading copy](output/pdf/Foulkes-comparison.pdf). The proof includes the elementary partition estimate in Appendix D. It uses standard representation theory. The comparison by increments builds on [Xuyang Peng, Section 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). No assumption about the rank of a particular Foulkes map is used.

For $\lambda=(ab-m-p,m,\nu)$ put $p=|\nu|$, $w=\nu_1$, $s=\ell(\nu)$ and $H=\lceil20\sqrt m\log a\rceil$. The draft proves the ordinary comparison for all integers $b\ge a\ge2$ under
\[
                         3w+4H+6\le a .
\]
The additional tall case $s\ge w+3H+6$ uses the unrestricted centered gain. Both conditions allow the number of rows to increase. There is no unspecified lower threshold in the integrated draft. Earlier development notes used weaker asymptotic bounds.

Appendix E gives a strict example for every multiple of eight $a\ge10^8$, $b=a+1$, $m=2a$, $w=a/4$, $\nu=(w^s)$ and $1\le s\le a/4$, filling the first row by total size. The source is nonzero and the excess is at least $(1-2/a)Q_{a-1+s}$, where $Q_j$ counts partitions of $j$ into parts at least two. For a separate illustration of the tall case, $m=2a$, $w=\lfloor a/2\rfloor$ and $s=\lfloor3a/4\rfloor$ work for all sufficiently large $a$. The argument does not settle general third rows or second rows on the quadratic scale.

## Review priorities

1. **The two different inequalities in (2).** The centered loss can charge every scalar degree up to $J$, while the telescoping formula only charges the degrees present at the given gap. Section 7 takes a convex combination of the bounds to cancel $D$. It does not add the two subspaces.
2. **Support in (4).** The last-site substitution can drop one occupied transverse site. The overlap at $d_0$ between the two upper counts is deliberate. The no-singleton spanning argument uses the centered quotient.
3. **Lifting in (5).** Check the differential on the initial pure-power quotient, the exterior contribution to the degree, and the norm estimate on the tensor permutations. The positivity hypothesis is used on the preceding site degree.
4. **Solving (6)–(7).** Check the commutator with $X$ and the rank-two perturbation before passing from independent polarized sites back to generators. The wedge $u\wedge v$ removes a possible cubic pole. The tests include examples requiring the entire exponent $2w$ for the slice substitution.
5. **Finite differences and the extra term.** Finite scalar differences can be negative in general. Section 5 uses an estimate in a specified range. In Section 6 check the adjustment for the missing partition of one, and the exceptional single row at $J=0$ in Section 7.
6. **Appendix B.** In the centered specialization, reduction modulo powers of the free scalar variables kills every incorrect pair of distinguished sites. Equal parity preserves the remaining leading coefficient. The lower bound is for an unrestricted kernel, and a separate bound handles the cap.
7. **Appendix C.** The example uses $H=1$ and the finite construction only. Both orientations and the support counts are checked separately. It is outside the numerical hypotheses of the main numerical test.
8. **Explicit constants.** Appendix D keeps just two divisors in the logarithmic derivative recurrence. Verify the initial range in (D1), the two levels in (9) and the different exponents used for loss and growth in (B3).

## Reproduction

Extract the complete review archive, enter ordinary-centered/two-anchors, and run the following with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The check verifies the manifest and replays the seven tests against the text records, byte for byte. No extra Python packages are needed for those tests. The optional flag --inherited requests the preceding review tests. To rebuild the reading copy use reading_copy.py with ReportLab and TeX Live. To rebuild the archive use package.py after updating any affected records.

| Test record | What was checked |
|---|---|
| [Recovery](recovery.txt) | 465 formal polynomial recoveries with integer transverse specializations, including 189 unequal exponents, and 465 shear evaluations. |
| [Scalar grading](scalar.txt) | 30,324 coefficients by tableaux and cycle traces, and 6,888 partition growth examples. |
| [Comparison](comparison.txt) | 4,189 pairs of adjacent multiplicities, 736 larger-gap pairs and 20,945 choices of the scalar cutoff for the bound. The bound is insufficient on many small inputs. |
| [Rectangles](rectangle.txt) | 1,051 checks of the two-letter involution formula and 20 strict comparisons with a nonzero source and cap loss. The three positive support contributions in Appendix C are 3, 9 and 3. |
| [Translations](transverse.txt) | 54 rational orbit identities, 54 scalar translation identities, 108 fixed-vector checks and denominator checks on 216 two-row inputs. |
| [Finite slice](finite_slice.txt) | 4,015 comparisons of the exact increments with the finite estimates, including 1,138 strict certificates. Among 10,505 component estimates the finite difference is negative in 229. The test uses the positive part separately at each count where the kernel dimension is nonnegative. |
| [Effective constants](effective.txt) | 2,400 partition recurrences, 13,332 rational estimates, nine checks of the combined constants and 35 degree checks in the positive family. |

These are tests of identities and finite instances. They do not replace a mathematical review of the general arguments. The grids overlap.

The [first version](Proof.md) used two equal exponents and a flag estimate. The [small-cut argument](Small-cut.md) introduced the second construction. [Slice](Slice.md) and [Unequal](Unequal.md) improved the constants. The integrated proof supersedes these development notes. The review archive also preserves the [preceding work on batch symmetries](../batch-symmetry/README.md).

