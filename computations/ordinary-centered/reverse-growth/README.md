# Ordinary Foulkes with a fixed gap and a bounded number of exceptional rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent mathematical review is pending. The arguments have not been formalized. The unrestricted conjecture remains open in this investigation.

## Statement for review

For each fixed $q\ge1$ and $k\ge0$, put $b=a+q$ and pad $\lambda\vdash ab$ to $a$ rows when it has at most that many. The [combined theorem](Theorem.md) asserts that for all sufficiently large $a$ depending on $q,k$,
\[
 \boxed{\quad\max_{c\ge0}\#\{i\le a:\lambda_i=c\}\ \ge\ a-k
     \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}
\]
There is no extra restriction on $c$ or on the exceptional rows. No numerical onset is obtained.

The [earlier stage](../growing-exceptions/README.md) covers $c\le b$, including the fixed-height input [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1) at $c=0$. Its main new case is a boundary where distinct monomials nearly fill a minimum-price region. See also the [degree-cap test](../odd-cap/Cap.md), the [explicit ratio](../exterior-boundary/Simplex.md) and the earlier [transition calculation](../logarithmic-traces/Saddle.md). The cumulative archive includes all local dependencies of the combined statement. It relies on multiple earlier research drafts.

## What this directory adds

Here $c>b$, so the two alphabets in the [mixed character calculation](../mixed-center/Mixed.md) exchange roles on both sides. Put $j=c-b$, $d=c-a$ and $M=\sum_i(\lambda_i-c)_+$. All of $q,j,d$ are bounded. At odd $c$ the source vanishes eventually by distinctness. At even $c$ the [harmonic algebra](../harmonic-products/Algebra.md) is a domain, which allows multiplication of highest vectors.

1. [Growth](Growth.md) treats $M\to\infty$, including arbitrarily slow growth. Check the application of [Few](../unequal-rows/Few.md) with size parameter $M$ after stripping off rectangles, and the separate source count for $j=1,2$.
2. [Multipliers](Multipliers.md) treats independent invariant polynomials at more than one height. The invariant subrings at successive heights need not be nested. Independence is chosen in their common polynomial algebra.
3. [Seed](Seed.md) treats bounded $M$ at degree $d\ge3$ with at least four growing positive weights in the reversed target. Its normalization removes the raising and contraction equations at a generic form. The remaining generators contain all the corresponding source generators as representations of the small-letter groups.
4. [Balanced](Balanced.md) perturbs the Fermat form and projects to a prescribed core representation. The residue class of the desired highest weight and the total scalar degree must agree. Inspect the finite stabilizer on the normal monomials and the sign of the quadratic term in the projection.
5. [Product](Product.md) treats the remaining quadratic and ternary cubic cases. The source dimensions are bounded by functions on a slice at a linear form or a nonsingular binary quadratic. The target realizes the corresponding finite space eventually. For cubics the choice of a perturbed Fermat form is important. For quadratics one degree must be moved before averaging. In both cases the even determinant power is used on permutations.

## Checks

Keep the sibling directories together after extraction. Run with assertions enabled from this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The default verifies the cumulative manifest and repeats the three new programs using the Python standard library. The second invocation includes all earlier checks, some using NumPy, SciPy and mpmath. [Archive builder](package.py).

* [slice.py](slice.py) computes the two low-degree spaces independently by exact diagonal weights and permutation traces, including the tensor factor by Jacobi–Trudi. The [record](slice.txt) has 199 pairs and 119 positive source spaces.
* [ordinary.py](ordinary.py) calculates 150 actual ordinary pairs from the mixed formula, with 33 pairs cross-checked in the original alphabets. See the [record](ordinary.txt). In 91 small cases the finite space in Product is larger than the actual target. Its realization is only claimed for sufficiently large $c$ with the other residual data fixed.
* [checks.py](checks.py) follows three such examples through $c=24$, checks the two dimension inequalities on 12,240 and 37,323 integer parameter choices, checks the low-degree substitutions for 209 generators, and calculates the finite stabilizer kernels at selected Fermat forms. [Record](checks.txt).

These checks test finite identities, hypotheses and failure of overly strong small-size conclusions. They do not verify the asymptotic arguments.
