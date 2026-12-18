# When an odd determinant twist excludes every oversized site

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent review is pending. These are partial results on the ordinary characteristic-zero Foulkes conjecture. No claim of priority or formal verification is intended.

## Results for review

The [finite criterion](Cap.md) works for any $2\le a<b$ and partition $\lambda$ of $ab$ of height at most $a$. A test can be run for each odd base $1\le c\le a$. If it succeeds, it proves the ordinary comparison and gives the stronger conclusion that **every** centered invariant of the target type already satisfies the degree cap.

After separating one forbidden site by Pieri, the other $b-1$ sites must have distinct monomials in a specified budget. The cheapest such set at any chosen positive prices gives a certificate when its cost exceeds the budget. Varying the prices tests a finite linear relaxation. Check the use of dominance after removal of the strip, the zero mode, and the support of the relaxed solution. The full test can be inconclusive even in cases without any cap loss.

The [example family](Family.md) has a positive source for every $b>a$. With $a=\binom{m+d}d$ and $L=\binom{m+d}{d+1}$, its secondary positive rows are all $L+s+1$, with $s$ even in the stated interval. The determinant of evaluations on a full simplex, times a power of a centered Gram determinant, gives an explicit highest vector in the alternating model. For example at $(a,b)=(10,11)$ the multiplicities of $(73,15,15,1^7)$ are $68$ and $238$. The example with $a=120$ in the note uses a price certificate and an existence proof only.

These notes use [the mixed character identity](../mixed-center/Mixed.md). They address a portion of the range with $\lambda_2=o(a^2)$ left by the [two large rows result](../two-fractions/README.md). They leave open the comparison for general labels, particularly when loss is possible and the coefficient is near the boundary of the possible sums of distinct monomials.

## Checks

Run with assertions enabled from this directory after extraction. Preserve the other directories.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The default verifies checksums and repeats both local checks with the standard library. The second invocation includes the earlier checks, some requiring NumPy, SciPy and mpmath. [Build script](package.py).

* [criterion.py](criterion.py) implements the strip, minimum price, and exact small-box search. [verify.py](verify.py) compares the search with brute force and the exterior calculation with permutation traces on the standard representations. There are 1,601 labelled tests and 384 direct ordinary pairs, including different choices of base. With nonautomatic strip size there are 296 exclusions, 134 with positive source, and 762 cases of actual target loss in the sample. [Record](verify.txt).
* [family.py](family.py) tests the price formula including its tie case, evaluates the two polynomial factors on integer sites, and calculates the actual coefficients for five small labels. Of 4,492 family parameters, 153 pass the weighted test with strictly negative unit-price slack. [Record](family.txt).

Finite computations are checks on the formulas and do not verify a universal result.
