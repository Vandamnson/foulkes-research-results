# A logarithmic sufficient condition for ordinary Foulkes

Byline-free local research drafts, 14 December 2026. Developed with OpenAI Codex. Independent review and formal verification remain outstanding. No priority claim is made.

Start with [Comparison](Comparison.md). For $1\le a<b$ and $\lambda\vdash ab$ with at most $a$ rows, pad to $b$ entries and set
\[
 u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
                 {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.
\]
The proposed result for sufficiently large $b$ is
\[
         u_b\ge A\log b
          \quad\Longrightarrow\quad
 [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
             \qquad [s_\lambda]h_b[h_a]>0 .
\]
This improves the power $4/3$ of the logarithm in the [previous argument](../conditional-moments/README.md). The absolute constant and the onset are not explicit. Neither the unrestricted comparison nor any assertion of injectivity of a prescribed map is proved.

## How to review the argument

1. [Third](Third.md) derives the third Casimir moment from the two-coordinate transform. The removal of the apparent factor $n$ in (4) uses the exact second moment before any approximation. The differential formula for the square is from [Two](../conditional-moments/Two.md).
2. [Parity](Parity.md) improves the one-step error from $w^{-3/2}+1/n$ to $w^{-2}+1/n$. Check the averaging of opposite Fourier lines, the conditioning estimate at the new threshold, and the cancellation of the product term in the signed change of the fourth cumulant. Three independent asymptotic families determine the remaining universal coefficients.
3. [Tilt](Tilt.md) improves the one-step bound for the auxiliary exponential moment. The main points to check are the scaled commutator, the fifth cumulant under interlacing, and the Lipschitz estimate for the logarithm of the moment on the entire child box.
4. [Accuracy](Accuracy.md) gives the corrected estimate on the logarithm of the balanced weight probability. Its induction is on the accuracy of that estimate. In (7) the probability at a first exit may use the preceding accuracy even if the rank has barely decreased. [Traces](Traces.md) then bounds every normalized permutation trace by $e^{-c k w}$ for support $k$, including $k=2$. Check the order of choosing the constants in both proofs.
5. [Comparison](Comparison.md) combines the trace estimate with the enlargement of maximum weight multiplicities at variance at least a sufficiently large multiple of $(\log b)^5$. For smaller variance the change in the corrected weight estimate can instead be controlled directly. The [inherited degree-cap results](../logarithmic-traces/README.md) also give complementary tests after deleting leading rows and a limiting multiplicity formula at the degree-cap transition.

All local dependencies of the previous review package are included. The earlier character estimates use the unitary logarithmic Sobolev inequality specified in [Flow](../balanced-flags/Flow.md).

## Running the checks

From this directory in the extracted archive run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the SHA-256 manifest and the new exact tests. The second adds the numerical test and repeats the inherited suites. The new scripts use only the standard library. The inherited numerical tests use NumPy and SciPy.

* [third.py](third.py) checks all polynomial coefficients in the two-coordinate product formula and the third moment identity after removing the common twist, using 1,996 labels. It checks the fifth cumulant and the calibration determinant as well. [Exact output](third.txt).
* [signed.py](signed.py) uses $\lambda=((2n)^k,n^k,0^{n-2k})$, $n=k^3$, $4\le k\le512$ at powers of two. It computes rational cumulants, numerical Weyl dimension ratios and all central children. It reports the errors in the two conditional moments, the signed cubic moment, the signed correction drift and the total transfer mass error multiplied by $k^2$. [Numerical output](signed.txt).

The finite calculations test formulas and one asymptotic sequence. They do not certify the uniform estimates or the final multiplicity comparison. Use [package.py](package.py) only for rebuilding the archive from the sources.

