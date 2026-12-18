# The ordinary comparison near a tail of size twice the outer degree

Research draft developed with OpenAI Codex on 16 December 2026. It is awaiting independent review. The unrestricted ordinary Foulkes conjecture remains open in this work. No assertion of priority or formal verification is intended.

## Result

Write $\lambda=(ab-m-p,m,\nu)$, $p=|\nu|$ and $s=\ell(\nu)$. [Profile](Profile.md) gives the strongest result here. A simple consequence for $b>a$ and fixed $0<\delta\le1$ is the ordinary comparison
\[
       [s_\lambda] h_a[h_b]\le [s_\lambda] h_b[h_a]
\]
eventually along sequences with
\[
 \begin{gathered}
      a<m\le\left(\frac{\delta a}{2000\log a}\right)^2,\qquad
                   p\le(2-\delta)a,\qquad
                \nu_1(a+s^2)=o(a^2).
 \end{gathered}
\]
Empty tails give equality. The more general statement in Profile allows a shrinking relative distance from $2a$, and a separate choice of how many rows of the tail to inspect. In its example $b=a+1$, $m\asymp a^{7/4}$ and $p=2a-\Theta(a^{15/16})$. It gives strict comparison with positive source for all sufficiently large members of that family. The proof has no effective onset. It makes no assertion about injectivity of a prescribed map.

For noncolumn tails the proof compares the ordinary difference with a nonnegative leading term, with exact vanishing when the leading term vanishes. The new step is the [compression of linear generators](Compression.md). A symmetric power arising from high occupancy at a single level is itself a single generator type at a lower level. Shifting only selected types into disjoint slots makes this replacement reversible. It is used in the range where expanding the pure count correction in unrestricted orders can consume the entire available grade.

## Reading and review

1. [Comparison](Comparison.md) derives the positive series and an exact support estimate. Its initial asymptotic range is already covered by [Partition-shift](../binary-asymptotics/Partition-shift.md). It gives an alternative proof using the injections of [Minors](Minors.md). The main argument needs the definitions, elementary injections and scalar partition estimate, not this preliminary asymptotic conclusion.
2. [Theorem](Theorem.md) splits the count correction by a marker, including both exterior factors in that marker. Check that the $i=0$ contribution is unrestricted in marker degree, that the scalar cap product in (3) is included, and that only the part with few marked factors is expanded in $i\ge1$. The restored first-order term is estimated separately. The [earlier profile calculation](../binary-asymptotics/Tail-profile.md) supplies a placement of levels.
3. [Compression](Compression.md) is used for high marker degrees. The injection retains the chosen interval as a copy index and recovers all multiplicities from the reserved slots.
4. [Vertical](Vertical.md) improves the height condition. It first bounds the total weighted sum over vertical strips at a real radius by a determinant calculation. It then compares individual grades, using two reserved pure parts and a Berry–Esseen interval estimate. In particular, the real evaluation alone would not give the coefficient comparison.
5. [Profile](Profile.md) gives the variable threshold and the strict family. It replaces the width estimate in Compression by a Pieri bound on the sum of the first $J$ rows. A remaining obstruction is that symmetric powers of the degree-two generators can use $p/2$ slots with no positive grade.

The archive also preserves [the preceding investigation](../mixed-deletions/README.md). Its multivariate saddle arguments are separate from the proof in this folder. External mathematical inputs include the [partition estimate](https://dlmf.nist.gov/27.14.E8), [principal specialization of Schur functions](https://sagemath.gitlab.io/documentation/html/en/reference/combinat/sage/combinat/sf/schur.html) and [the independent-summand Berry–Esseen theorem](https://www.math.uci.edu/~rvershyn/papers/berry-esseen.pdf#page=1).

## Reproduction

Extract the complete archive and run `python3 -B reproduce.py` in this folder with Python 3.10 or newer and assertions enabled. This verifies the manifest and compares the current outputs byte for byte. The optional flag `--height` replays five preceding stages, and `--inherited` requests older tests as well. Rebuild with `python3 -B package.py`.

* [Marker tests](marker_check.txt) compare the count correction in the low marker degrees with an independent expansion at each marker value. The direct computation has finite Gaussian polynomials for the pure sites and a recurrence on transverse monomials. The expansion uses the logarithmic derivative of the marked products in Theorem. The integer cutoff is varied for finite tests, using $a-\lfloor(p_{\max}+\mathrm{cut})/2\rfloor>0$ for local finiteness. This is a test of the identity, not of the asymptotic choice of cutoff. The tests compare 8,392 coefficients, including nondominant weights. A separate cycle-character calculation checks 2,062 individual multiplicities in 1,031 dominant shapes. In 641 cases the computed ordinary difference is smaller than the leading term. There are 133 support checks of (6) in Comparison.
* [Injection tests](injection_check.txt) check 52,488 small occupation lists and 192 larger cases. They compare the tensor factors before and after placement, reconstruct the original list, and check the grade change. They also test the compound-matrix identity and row grades with nonsingular integer matrices in dimensions one through seven.
* [Vertical tests](vertical_check.txt) check 25,762 weighted sums from (4) of Vertical with and without additional zero rows and 10,052 rational bounds. The finite coefficient test compares the total over both exterior degrees using all pure partitions with the answer without exterior powers using partitions without ones, at an extra grade $4(|\rho|+\ell(\rho)^2)$. These last finite inequalities are diagnostics. They do not establish the general grade estimate or its asymptotic hypotheses.

