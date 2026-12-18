# Random corners and the ordinary Foulkes comparison

Byline-free research draft, 14 December 2026. Developed with OpenAI Codex. Independent mathematical review and formal verification are outstanding. No priority claim is made.

**Start with [Comparison](Comparison.md).** In characteristic zero let $1\le a<b$, $N=ab$, $H=\log b$, $\lambda\vdash N$, $\ell(\lambda)\le a$. The proposed criterion is
\[
              \exists m\le a^\kappa\quad m^2\lambda_m\ge A H N .
\]
For absolute $A,\kappa>0$ and all sufficiently large $b$ it implies
\[
                [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                    \qquad [s_\lambda]h_a[h_b]>0 .
\]
No size bound is imposed on earlier parts. The criterion covers the harmonic example in Comparison even though $\max_m m\lambda_m/N\to0$. It improves the earlier fixed-fraction hypothesis and yields a necessary restriction on the mass in rows $L$ through $\lfloor a^\kappa\rfloor$ of any remaining counterexample. The constants may be very unfavorable and no finite onset is asserted. The unrestricted conjecture remains unresolved here.

## Proof and audit guide

The [trace proof](Traces.md) chooses two successive ranks, retaining all sites moved by a given permutation. It needs the following inputs.

1. [Threshold](Threshold.md) takes $M=N/\lambda_m$. The fully balanced restriction to $R\ge B M$ retains at least $cm$ rows above $cR d/M$ except with probability $\exp(-c mR/M)$. The [equal-trace polynomial identity](../balanced-compression/Polynomial.md) controls interlacing residues. Check the localized comparison (3), the transformation of the residues in (4), and the square bound (7). The descending threshold pays a multiplicative drift, and the exponential parameters are chosen backwards from $R$.
2. [Large-gap](Large-gap.md) treats larger supports by integrating a block of a Haar projection. Check the two dimensions of the block, the density after exposing one column, and the inverse determinant moments. The log factor in the exponent permits $R$ on the order of $km$ for support $k$.
3. For small supports [Fourier](Fourier.md) first compares the **ordinary** discrete restriction with a continuous Hermitian corner by a Gaussian test. The centered staircase matters in the multiplier. The analytic input is the [Harish-Chandra–Itzykson–Zuber formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/). Check the order $r^2$ of the error after truncation and the complex shift of the Gaussian moments.
4. [Density](Density.md) bounds the joint density of two Gaussian quadratic forms by pairing separated rows in Fourier space. After smoothing, [Weyl integration on Hermitian matrices](https://www.dam.brown.edu/people/menon/publications/rmt-2021.pdf#page=27) bounds the volume of spectra with many close eigenvalues. This is where we use the small exponent $\kappa$. Check the price $(Cd)^R$ for conditioning the entire pattern on balanced weights. The choice $R=O(m^2/\log b)$, $r\asymp m$ pays this price.
5. [Traces, Section 1](Traces.md) uses a Weyl alternant split and a bound on the volume of clustered phases. At both endpoint ranks this gives the multiplicity up to a relative $o(1)$ by averaging. [Comparison](Comparison.md) then uses [Minors](../logarithmic-traces/Minors.md) on the ordered multiplicities at intermediate ranks for $a>2b/3$. The entire argument concerns ordinary invariants and requires no injectivity statement for the canonical map.

[Separation](Separation.md) gives an alternative estimate for near-scalar spectra by one rectangular Gaussian block and a covering argument. [First-traces](First-traces.md) combines it with a weaker flag estimate to obtain a version with $H^2$ in the denominator of the upper bound on $M$. These are optional. The stronger proof uses the elementary Gram–Schmidt and pattern-conditioning calculations from Separation.

## Other results included

* [Degree caps](../logarithmic-traces/README.md) includes the relative formula $b!T/D\sim e^{-bp}$ with its hypotheses, the cubic correction to the limiting distribution and sufficient conditions with several large rows removed.
* [Full variation](../logarithmic-bound/Comparison.md) and [variation below the first row](../tail-compression/Comparison.md) give complementary sufficient conditions $w_0\ge A\log b$ and $w_1\ge A(\log b)^5$. The statistics are defined in the [tail guide](../tail-compression/README.md).
* [Balanced compression](../balanced-compression/README.md) gives the earlier row criterion and exact moment relations.

## Reproduction

Extract every directory and run from the directory containing this file.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies hashes and runs the new rational checks. The second includes NumPy diagnostics and the inherited suites, which also use SciPy. The programs compare each output with the accompanying record. The archive can be rebuilt by [package.py](package.py). No rebuilding step is needed for testing.

* [threshold.py](threshold.py) checks the expected residues on 2,393 parents, the partial trace inequalities and moving threshold tangent on 21,035 balanced steps. [Results](threshold.txt).
* [fourier.py](fourier.py) expands the orbital determinant by Cauchy–Binet, evaluating its coefficients by Jacobi–Trudi independently of the branching mixture. It checks 8,523 rational coefficients including repeated test eigenvalues. [Results](fourier.txt).
* [blocks.py](blocks.py) compares Haar inverse moments with beta Hankel determinants on 252 parameter choices and verifies Jacobian powers. [Results](blocks.txt).
* [diagnostics.py](diagnostics.py) tests the Gaussian polar calculation, projection block formula, phase split and the harmonic family. [Results](diagnostics.txt).

These finite checks can detect normalization and sign errors. They do not certify the uniform bounds or the main implication.

