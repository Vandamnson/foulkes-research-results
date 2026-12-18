# Character compression and the variation below the first row

Byline-free research drafts, 14 December 2026. Developed with OpenAI Codex. These are partial arguments awaiting independent mathematical review. No formal verification or priority claim is made.

For $1\le a<b$, take $\lambda\vdash ab$ of length at most $a$. Pad to $b$ entries, remove the first $t$ and write $\rho$ for the rest, of length $r=b-t$ including zeros. Define
\[
 \xi=|\rho|/r,\qquad x=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}
                              {r^2-1},\qquad
 w_t=\frac{x}{\max(1,\max_i|\rho_i-\xi|/r)^2}.
\]
The two most recent sufficient conditions for the ordinary characteristic-zero comparison, with absolute $A$ and sufficiently large $b$, are

* $w_0\ge A\log b$ by [the full-label estimate](../logarithmic-bound/Comparison.md).
* $w_1\ge A(\log b)^5$ by [the tail estimate](Comparison.md), with no further restriction on the first row.

Under either condition the proposed conclusion is
\[
           T=[s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                          \qquad T>0 .
\]
The constants and onset are not explicit. Section 3 of Comparison gives a family satisfying the second test with $w_0\to5$. Neither test suffices to cover all shapes. The ordinary conjecture remains unresolved here.

## Proof guide

1. [Compression](Compression.md) proves a unitary character bound in terms of the rows remaining after any number of top or bottom deletions. The loss in the exponent is proportional to the number deleted. The argument averages a character on a compression and uses a bounded discrepancy for the associated Poisson measures. Check the determinant twist, the direction of logarithmic subaveraging and the rank change in (5).
2. [Terminal](Terminal.md) uses that estimate on the full balanced trace. For small support a separate Weyl estimate preserves the staircase factors on the rows close to one another. Check that the two groups of separated rows survive ordinary branching, including for a transposition.
3. [Step](Step.md) and [Survival](Survival.md) estimate the ordered ratio $K/D$ using the midpoint cutoff $d+1/2$. Here $D$ is the tail dimension. The log estimate (1) of Survival applies whenever $w_1\ge c(\log b)^{19/4}$ and the midpoint gap in standard deviations is at least $c'/\sqrt{\log b}$. One may decrease the working ratio to $H^{19/4}$ when allowed. Check the one-step error in Step (8), the center penalty in Survival (6) and the first-exit induction there.
4. [Comparison](Comparison.md) uses these probability estimates until the terminal trace bounds pay the remaining losses. It gives (2) for the invariant multiplicity, then (1) for ordinary Foulkes. The [degree-cap archive](../logarithmic-traces/README.md) contains the separate relative limit at the transition and the older sufficient criteria after removing several leading parts. The [full-label archive](../logarithmic-bound/README.md) explains the logarithmic estimate and its dependencies.

## Reproduction

From this directory in the extracted archive run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the manifest and runs the new exact tests. The second repeats the numerical and inherited suites, using NumPy and SciPy.

* [compression.py](compression.py) computes the rank-one average independently using Dirichlet moments on the coefficients of the compressed characteristic polynomial and dual Jacobi–Trudi. It compares with the full alternant for 882 labels and spectra in total, using invertible diagonal matrices with the inverse in the compression formula. It also verifies 492 rectangular probabilities and child variances by exact branching. [Output](compression.txt).
* [midpoint.py](midpoint.py) checks 1,600 smoothed arc discrepancies by eigenvalues and resolvent arguments. It then tests a rectangular tail of height $k$ and rank and width $r=k^2$ with $d=k+\operatorname{round}(k^{1/4})$. The removal probabilities use the exact recurrence tested above, evaluated numerically. It compares the integer cutoff, the midpoint and the moving multiplier. To avoid cancellation it integrates the derivative of the log potential over one step by Simpson's rule and checks against direct subtraction for $k\le64$. [Output](midpoint.txt).

The scripts give finite checks of identities and diagnostics for one sequence. They do not establish the uniform asymptotics or verify a full proof. The package builder [package.py](package.py) is only needed to make a new archive.

