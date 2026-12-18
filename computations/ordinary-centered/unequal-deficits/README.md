# Ordinary Foulkes with arbitrary sizes of the shorter rows

Research draft prepared with OpenAI Codex, 15 December 2026. Independent mathematical review is pending. No formal verification, priority claim or publication is implied.

## Statement for review

Fix $r\ge1$, $l\ge0$, $q\ge1$ and $\delta>0$. Let $a$ grow and put $b=a+q$. Take a partition $\lambda$ of $ab$ padded to $a$ rows of the form
\[
     (c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                                \ c-\beta_l,\ldots,c-\beta_1).
\]
Here $0\le c\le a$ and both lists are weakly decreasing and nonnegative with $\beta_1\le c$ if present. Require
\[
                     \alpha_r\ge\delta|\alpha|,\qquad
                     |\alpha|=a(a-c+q)+|\beta|.
\]
The second equality just specifies the area. For all sufficiently large $a$ depending on $r,l,q,\delta$, the proposed comparison in characteristic zero is
\[
                 S=[s_\lambda]h_a[h_b]\ \le\
                 T=[s_\lambda]h_b[h_a].
\]
In particular the $l$ final row lengths can be any allowed integers, including zero, and may vary independently in size subject to ordering. This removes the lower bound on positive deficits in [Harmonic products](../harmonic-products/README.md).

For example let $b=a+1$, $c=a-1$, and let the last three row lengths be $0,c-\lfloor\sqrt a\rfloor,c-1$. Take three upper differences splitting $2a+c+\lfloor\sqrt a\rfloor+1$ as equally as possible. All other rows equal $c$. These labels have a proportional, a growing sublinear and a bounded deficit at once. The comparison includes all sufficiently large members of this family with either parity of $c$.

This is an ordinary multiplicity comparison. The unrestricted conjecture remains open in this investigation. In particular this result still uses fixed numbers of exceptional rows, fixed gap, comparable positive differences above the common base and $c\le a$. For $r=1$ the argument below is exact with no comparison of upper differences required.

## Proof by cases

At $r=1$ apply the first argument under “How the cases fit together” in [Harmonic products](../harmonic-products/README.md). It uses independence of the source at fixed tail and multiplication from the diagonal. Neither uses a size condition on $\beta$. For $r\ge2$ put $d=a-c$ and $H_d=\binom{d+r-1}{r-1}$. On any proposed failing sequence take subsequences with limits of $H_d/a$ and $c/a$ in the extended sense.

1. When $H_d/a\to0$, [Sparse](Sparse.md) proves the comparison. The odd source vanishes eventually. For even base the target grows exponentially on the scale $N$ defined in [Variable scales](Scales.md), while $\log(1+S)=o(N)$.
2. When both limits are positive, [Finite](Finite.md) proves $\liminf a^{-1}\log(T/S)>0$ along sequences with positive source. The proof compares the two products after discarding the asymptotically negligible contribution of small deficits to their normalized logarithms. Their Schur extraction still needs a relative error estimate.
3. When $c/a\to0$ and $r\ge3$, use [Third row](../separate-saddles/Third-row.md). Indeed $\lambda_3\ge\delta a(a-c+q)$ and every row after $r$ is at most $a$.
4. When $c/a\to0$ and $r=2$, [Binary](Binary.md) treats both parities. The case of growing odd $c$ uses [the earlier odd deficit estimate](../deficit-comparison/Deficits.md), Sections 1–7.

These alternatives rule out any sequence of failures.

## Analytic points for review

* [Rare](Rare.md) gives the common coefficient argument for deficits of size $o(N)$. Bounded parts give a standard-tableau coefficient. For slowly growing parts, the angular error is divided by the small differences only in the groups whose angles are near zero. This prevents a polynomial loss in a larger group from overwhelming the decay in a smaller group.
* [Variable scales](Scales.md) uses one mesh $1/(1+g_j/N)$ for each main deficit. A limit may contain both discrete and continuous directions. The division into main and extra indices is fixed before the choice of a large constant. Check compactness of the parameter set, the boundary of the Laplace integral and the normalization of cross factors between different meshes.
* [Sparse](Sparse.md) uses the joint harmonic multipliers from [Degree one](../harmonic-products/Degree-one.md) only on the positive limiting part of the deficit list. The smaller entries are left unchanged. The logarithmic estimate for the source first allows arbitrary mode counts at a fixed price and then sends that price to zero.
* [Binary](Binary.md) corrects the comparison parity when the total source deficit is odd. At base one it gives a direct equality of binary characters by Gaussian identities.

The archive includes the earlier [degree-cap transition](../logarithmic-traces/Saddle.md), [relative window](../logarithmic-traces/Relative-window.md) and [centered variance comparison](../centered-variance/Comparison.md).

## Reproduction

Keep the sibling directories together. From this directory run the following with Python assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the SHA-256 manifest and exact tests. The second also runs numerical diagnostics and the earlier suites, including the independently packaged odd deficit tests. NumPy, SciPy and mpmath are needed for the full replay. Outputs are compared byte for byte. [package.py](package.py) builds the archive.

* [profiles.py](profiles.py) tests 428 binary profiles across 9,450 types. There are 69 column equalities and 286 checks by a second character computation. [Record](profiles.txt).
* [rare.py](rare.py) tests the leading coefficient of 60 auxiliary small-variable products by exact finite differences, including 24 tied cases. It checks 72 ordinary comparisons with three upper rows and two deficits, including 12 individual unshifted multiplicities. [Record](rare.txt).
* [meshes.py](meshes.py) compares a mixed product of discrete sums and integrals to finite lattice expressions for 12 choices of the limiting parameters, using equal upper proportions. This is a floating-point diagnostic. [Record](meshes.txt).

These checks test identities and sample instances. They do not establish the asymptotic comparison or its onset.
