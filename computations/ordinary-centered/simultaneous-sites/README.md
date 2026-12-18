# A finite near-rectangle comparison by simultaneous projection

Research draft prepared with OpenAI Codex, 15 December 2026. Independent mathematical review is pending. No formal verification or priority claim is implied.

## Main result for review

Let $1\le a<b$, $q=b-a$ and $\lambda\vdash ab$ have at most $a$ rows. Pad to length $a$. Write
\[
         M=\frac12\sum_{i=1}^a|\lambda_i-b|,\qquad
                  l=\#\{i:\lambda_i<b\}.
\]
Thus $M$ counts boxes moved from the $a$ by $b$ rectangle. The proposed characteristic-zero comparison is
\[
                     [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
\]
under either of the following inequalities.
\[
                \boxed{M+2l\le 2a-b+1}
                      \qquad\text{or}\qquad
                \boxed{M\le a-\lceil b/2\rceil}.
\]
Neither the gap nor the number of changed rows has to stay fixed. The first criterion can be stronger when deficits occur in few rows. The second can be stronger when the deficit list is long. The unrestricted ordinary conjecture remains open here.

For even $b$ these are [Injection, (1)–(2)](Injection.md), with the elementary cases included. At odd $b$ a positive $M$ in the first range satisfies $M\le a-2$ and in the second range also $M\le a-2$. Thus the source vanishes by Section 1 of Injection. At $M=0$, $a\ge2$ the odd source likewise vanishes. At $a=1$ both coefficients are one on the only possible label.

For example take $a=8$, $b=10$ and $\lambda=(15,10^6,5)$. Then $M=5$ and $l=1$. The first criterion holds at equality, while the second requires $M\le3$. The [exact calculation](blocks.txt) gives multiplicities $2$ and $65$. The construction works on the ordinary highest vector spaces. It makes no assertion about the kernel of a prescribed routing.

## Proof guide

1. [Injection](Injection.md) takes the two mixed character realizations from [Mixed](../mixed-center/Mixed.md) and [Algebra](../harmonic-products/Algebra.md). In the source one can remove the constant generator and the degree-one generators while retaining injectivity on the joint kernel. This gives a polynomial in which every occupied site has degree at least two in each alphabet.
2. To obtain the extra positive highest weight in the target, multiply by a single symmetric relative invariant and project to the kernel of the additional raising operators. The invariant is constructed using [Ground](../unequal-rows/Ground.md). In Section 3 of Injection a coefficient is tested by assigning its letters to later blocks. Each correction increases the weighted sum of their positions. The symmetric multiplier is independent of the coefficient used in the test.
3. [Restriction](Restriction.md) proves that the second projection, imposing the joint contractions, retains injectivity in the stated range. The proof uses successive derivatives on a linear space. Its final example obstructs a weaker bound for the auxiliary lemma. It does not obstruct the Foulkes comparison.
4. [Scalar](Scalar.md) computes the actual projection on a pair of scalar alphabets at gap one. The calculation gives independent finite tests of the composed map using evaluations on the contraction equations.

The earlier [localized construction](../unequal-rows/Injection.md) uses rational substitutions and a denominator bound. The two proofs are separate. The cumulative archive also includes the [asymptotic constant-block comparison](../unequal-rows/README.md), the [centered variance result](../centered-variance/Comparison.md) and the [degree-cap limit](../logarithmic-traces/Saddle.md).

## Reproduction

Keep all extracted sibling directories. With Python assertions enabled run the following in this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the SHA-256 manifest and replays the local tests, which require only the standard library. The second also runs all inherited tests including numerical diagnostics, requiring NumPy, SciPy and mpmath. The scripts compare output byte for byte with the recorded results. [package.py](package.py) builds the archive.

* [restriction.py](restriction.py) certifies full column rank by nonzero modular minors in 36 cases with 978 monomials altogether. It also tests three one-column-short examples. [Record](restriction.txt).
* [blocks.py](blocks.py) checks 8,160 assignments including 1,728 at the capacity bound, verifies 288 exact leading coefficients and shear identities in two-column blocks, and checks 41 ordinary multiplicity pairs, nine at equality in the first criterion. [Record](blocks.txt).
* [projection.py](projection.py) checks 1,710 scalar projector coefficients over the rationals. Multisite evaluation at seven parameter pairs certifies full rank on all seven tested spans. [Record](projection.txt).

These calculations verify the specified finite claims. The general theorem rests on the written argument.
