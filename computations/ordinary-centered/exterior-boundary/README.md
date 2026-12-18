# Ordinary Foulkes comparison at the boundary of the distinct monomial sums

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent review is pending. No claim of priority or formal verification. The unrestricted ordinary characteristic-zero conjecture remains open in this investigation.

## Result for review

Let $b=a+q$ with $q$ fixed and positive, and pad $\lambda\vdash ab$ to $a$ rows. Fix an odd positive integer $c$, a constant $\delta>0$, and bounds on the number of exceptional rows and on the small changes. Suppose that all but the bounded number of exceptional rows have length $c$. For every exceptional row below the first, assume that its difference from $c$ in absolute value is bounded by that fixed size bound or its length is at least $c+\delta a$.

The [proposed result](Theorem.md), including the earlier results it cites, is
\[
                       S=[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]=T
\]
for all sufficiently large $a$ depending on the fixed data. The case with no large secondary differences follows already by the vanishing argument in Section 1 with the positive list empty. There is no effective onset here.

The new calculation treats $\lambda_2=o(a^2)$ and $\prod_{i=2}^a(1+(\lambda_i-c)_+/a)\asymp a$. This includes the limit in which filling the cheapest lattice points accounts for the entire leading size of the prescribed degrees. The [finite cap test](../odd-cap/Cap.md) either gives the ordinary inequality directly or implies enough excess over the minimum to control the multiplicity estimate.

### A quantitative consequence

For $d\ge2$ fixed, $a=\binom{m+d}d$, $B=\binom{m+d}{d+1}$ and $s/a\to\delta>0$, take
\[
           \lambda=(ab-a+1-d(B+s),\ (B+s+1)^d,\ 1^{a-d-1}).
\]
[The simplex calculation](Simplex.md) gives positivity of both coefficients eventually and
\[
                           T/S\sim(6\delta m/\pi^2)^{dq/2}/q! .
\]
At $s=0$ one has exactly $S=T=1$ for large $m$. The formula with positive $\delta$ uses the explicit price comparison with a filled simplex. It does not require a decision about feasibility of the integer test.

## Reviewing the proof

1. [Theorem](Theorem.md) uses the [odd mixed formula](../mixed-center/Mixed.md) to separate the sites carrying bounded changes. Check the exponent of the site variable in (4) and the negative powers of $X$ in (5).
2. [Tilt](Tilt.md) uses the necessary condition for cap loss to bound $L$, the scale of the logarithmic parameters, by $O(\sqrt R)$ with $R=\max(1,\mu_1/a)$. Each coordinate has a positive mean of order at least $a$. This is used in (4) to keep the unit vectors inside the occupied region at diverging parameters.
3. [Phases](Phases.md) integrates on a sheared fundamental domain. The count phase may wind around the circle even inside the main region. Check the fiber bound on successive first coordinates, the unit choices on bounded axes and the last cancellation in (5).
4. [Extraction](Extraction.md) averages prices within groups of nearby slopes and antisymmetrizes the prescribed weights. The Gaussian transform of the Vandermonde gives a positive factor even for equal rows. The proof controls other marked terms by the same integral or an exponential gain at large $L$.

Unbounded changes of order $o(a)$ and growing common lengths require more work. The finite cap obstruction remains applicable, but the bounded marked-site expansion would no longer have a bounded number of terms.

## Reproducibility

Keep the sibling directories together after extraction. Run from this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric
python3 -B reproduce.py --numeric --inherited
~~~

The default verifies the manifest and repeats the two standard-library tests. Numerical diagnostics also require NumPy and SciPy. The inherited tests include earlier checks, some using mpmath. [Archive builder](package.py).

* [marked.py](marked.py) and [record](marked.txt) compare the signed decomposition to the full exterior recurrence on 84 pairs including 28 ties. The leading term is checked by dual Jacobi–Trudi. In 145 of the 168 individual calculations, lower terms change the leading value.
* [alternant.py](alternant.py) and [record](alternant.txt) check 45 exact Weyl symmetrizations and 216 rational determinants of the Gaussian derivative polynomials, including close rows.
* [shell.py](shell.py) and [record](shell.txt) calculate eight exact pairs using packed integer arithmetic, compare four with the full calculation and evaluate the asymptotic factors numerically at the seven examples with positive spatial price. At $a=10,b=11$ for $(69,17,17,1^7)$ the source loses $10$ of $482$ centered invariants and the target loses $76$ of $2254$, leaving $472$ and $2178$. At $a=6$, $\mu=(10,10)$ the spatial price is zero, so only exact values are reported.
* [tilts.py](tilts.py) and [record](tilts.txt) test the moment equations and constants on 15 simplex examples and five examples with very different prices. At $m=4096,d=2,\delta=1$ the saddle factor $G$ divided by $6m/\pi^2$ is about $1.021$. This diagnostic evaluates the saddle, without computing multiplicities of that size.

The finite checks do not establish a uniform local limit.
