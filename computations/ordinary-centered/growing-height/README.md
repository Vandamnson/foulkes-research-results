# Growing height and a subquadratic second row

Local research draft prepared with OpenAI Codex, 16 December 2026. Independent review is pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

[Statement and proof](Theorem.md). For each $0<\delta\le 1/10$, the proposed result gives some $\kappa>0$ such that, for all sufficiently large $a$, all $b\ge a$ and all $\lambda\vdash ab$,
\[
 \ell(\lambda)\le a^\kappa,\qquad \lambda_2\le a^{2-\delta}
 \quad\Longrightarrow\quad [s_\lambda]h_b[h_a]\ge[s_\lambda]h_a[h_b].
\]
No value of $\kappa$ or onset is claimed. The second row can be much larger than $a$. The proof does not fix a number of leading rows. For comparison, see [the preceding result for arbitrary leading rows and a small tail](../arbitrary-leading-rows/Theorem.md). The two statements have different ranges.

## Reading the argument

1. [Choice](Choice.md) uses the finite inequality from [Peng, Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). The strip leaves a new longest row, and this length determines the cutoff for the count. [Prices](Prices.md) proves bounds without a fixed dimension in the constants.
2. [Short](Short.md) evaluates the coefficient on small parts using falling factorials. Check both the power of the linear coefficient and the positive power $r^\beta$ in (3). [Alternation](Alternation.md) moves the log radii in a complex domain and divides out the alternating zero before estimating errors at close rows. Only a local integral is extended.
3. [Singleton](Singleton.md) covers the small third rows that do not give a power saving from the strip method. After shifting the first singleton, the difference of the two comparison products has positive coefficients in the secondary Schur basis. One term uses just two boxes. The error estimate needs the same factor $x^j$ on the two sides, even for large gaps.

This is an argument about ordinary multiplicities. It supplies no conclusion about injectivity of a prescribed map or exclusions at all finite pairs.

## Reproduction

Extract the archive with its directory structure, enter this directory and run `python3 -B reproduce.py` using Python 3.10 or newer with assertions enabled. The four new scripts use the standard library. The runner checks hashes, then replays this directory's tests against the recorded outputs. Two diagnostics use floating point, so the last printed digit can depend on the platform. The optional `--inherited` requests the older stages as well. To rebuild the archive from the workspace use `python3 -B package.py`.

* [Strip choices](choice.txt) include 125,510 exact comparisons of deletion costs and seven numerical solutions of the spatial equations in the two count cases. The cases check the stated finite rank bound and the count displacement in standard deviation units.
* [Short coefficients](short.txt) compare 120 rational coefficient extractions by direct finite mode products and by the exponential series followed by falling factorials. Ten pure linear tests check which sign of the radius power removes the large dependence on the scale.
* [Tied rows](tied.txt) compare integer coefficients at two equal parts with the leading joint Gaussian formula, using a cap large enough to truncate nothing. A separate recursion cross-checks the two smallest coefficients. The estimate is about 16.5 percent high at size 192. These are diagnostics for the formula, with no claim of a finite error threshold.
* [Singleton cancellation](singleton.txt) compares the two shifted products with their positive difference in 27 exact tests. The last eight examples compute the actual adjacent increments for third row two via Gaussian polynomials. The last column is the actual difference divided by the shifted difference, minus one.

The computations check individual identities and examples. Uniform asymptotic estimates and positivity still need mathematical review.

