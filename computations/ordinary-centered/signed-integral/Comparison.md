# Ordinary comparison below a quadratic product of upper scales

Local research draft, 15 December 2026. All proofs await independent review. Work in characteristic zero with $1\le a<b$, $\lambda\vdash ab$, $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. Missing parts are zero.

**Theorem.** Fix $\delta,C>0$. There exists $b_0$ such that for $b\ge b_0$ we have $T\ge S$ under any of the following sets of hypotheses.

| Lower part bound | Upper part bounds |
|---|---|
| $\lambda_4\le C a$ | $\lambda_1\ge\delta ab$, $\lambda_3\ge \delta b\,a^{3/4}$ |
| $\lambda_5\le C a$ | $\lambda_1\ge\delta ab$, $\lambda_4\ge\delta b\,a^{3/5}$ |
| $\lambda_4\le C a$ | $\lambda_2\ge\delta ab$, $\lambda_3\ge\delta b\,a^{2/3}$ |

For any fixed $K>1$ at $b\le K a$ and height at most $a$, with the threshold allowed to depend also on $K$, the draft gives
\[
                           T\ge a^{(b-a)/3} S>0.                  \tag{1}
\]
At $b=a+1$ the second case permits just one macroscopic part and three parts of order $a^{8/5}$, followed by an arbitrary list bounded by $Ca$. The third allows as few as two macroscopic parts followed by one of order $a^{5/3}$. The numbers of remaining parts can grow to the height limit. The constants and thresholds are implicit.

## 1. Comparable endpoints and parameter bounds

At height greater than $a$ the source vanishes. It suffices to exclude any sequence of failures as $b$ tends to infinity. Take $a<b\le K a$ and pass to further subsequences with all upper proportions and pairwise ratios converging in the extended sense.

Use $r=3,4,3$ in the three cases, respectively, with $\alpha=(\lambda_1,\ldots,\lambda_r)$ and $\beta$ the remainder. Let $h$ be the number of positive limiting proportions, so $h\ge1$, or $h\ge2$ in the third case. We have $\beta_1\le C a$. If $h\ge3$ we have $\sum_{i>r}\lambda_i^2\le C^2 a^3$ and can use [the third-row theorem](../intermediate-rows/Comparison.md). Otherwise $h<r$ and we take $n=a,b$ and inner degree $d=ab/n$ in [Integral](Integral.md). In particular $D=|\alpha|/n\asymp n$.

The intermediate scales $A_i$ of [Contour](../intermediate-rows/Contour.md) are the first parts of their groups divided by $n$. In the first case every such $A_i\gg n^{3/4}$. Therefore $B\gg n^{3/2}$, $P=O(n^{1/4})$, $\omega=n^2/B=O(\sqrt n)$, and $\omega P^2=O(n)$. In the second $A_i\gg n^{3/5}$, so $B\gg n^{9/5}$, $P=O(n^{2/5})$, $\omega=O(n^{1/5})$, and $\omega P^2=O(n)$. In the third $h=2$ and $A_3\gg n^{2/3}$, giving $B\gg n^{5/3}$, $P,\omega=O(n^{1/3})$. A part on the macroscopic scale only improves these lower bounds for $B$. These are exactly the conditions of Integral (2). Thus [Fourier, (1)](Fourier.md) applies with a positive leading estimate at both endpoints.

## 2. Change of the trace parameter

Put $m=|\beta|$, $q=b-a$ and $L=|\alpha|$. The trace in Fourier is $Z_{n-r}(z_n)$, where $z_n=H_{2,n}/H_n^2$ at the actual finite tilt. In particular $z_n$ is real positive for large $a$ by the contour limits. We show
\[
                       Z_{b-r}(z_b)\ge e^{-O(q)} Z_{a-r}(z_a).     \tag{2}
\]
First, for any real $z\ge0$ the trace $Z_N(z)$ is nondecreasing under increasing the rank at fixed label $\beta$. Each weight $K$ in the original rank extends by zeros. Its weight space in the higher rank is canonically the same by the polynomial tensor construction. Old equal-content transpositions act as before and each extra transposition preserving that extended weight interchanges two unused letters. It acts as the identity, as it does on all tensors of that content. The operator $T_K$ thus acquires a nonnegative scalar. The other weights contribute nonnegative traces.

It remains to compare $z_n$ at the two saddles. Use the same group choices and interpolate a real outer parameter $s\in[a,b]$ **only in the finite contour formulas**. Write $d_i(s)=c_i/s$ with $c_i=L$ for the first block and the first upper part of the group otherwise. Put $X_i(s)=e^{w_i s/c_i}$ and $D(s)=L/s$. On every fixed compact tilt region used in comparing the saddles, including a sufficiently small complex neighborhood,
\[
             \partial_s\log H_s(w)=O(1/a),\qquad
             \partial_s\log H_{2,s}(w)=O(1/a).                   \tag{3}
\]
Here logarithmic derivatives mean the ratio of derivative to value, and $H_{2,s}$ uses the squared letters. Indeed the contour estimates of Contour are uniform throughout that parameter interval since scale ratios are unchanged. Locally in $s$ differentiate with the circles held fixed. Changing the exponent gives the multiplier $D'(s)\log u$ of mean absolute size $O(1/a)$ by (5) of Contour, as $D'(s)=O(1)$. Changing a pole gives the multiplier $X_i'(s)/(u-X_i(s))$, uniformly $O(1/a)$ since $X_i'(s)=O(1/(s d_i(s)))$ and every contour stays at distance at least $c/d_i(s)$ from that pole. The same proof works for squared letters. The normalizing integrals are bounded away from zero after scaling by $B_s$. Cauchy estimates on a smaller neighborhood give the same bounds for one tilt derivative of (3).

Let $w_a,w_b$ denote the two finite real critical points. The critical equations on the common gauge have right sides obtained by projecting the vector with entries $(\alpha_i+r-i-m/s)/c_i$. Its derivative is $O(1/a)$ since $m=O(a^2)$ and $c_i\gg a$. By (3) the two gradients at the same point therefore differ by $O(q/a)$. The limiting Hessian is uniformly positive on a real compact set containing the segment between the saddles by Contour, so $\|w_b-w_a\|=O(q/a)$. In particular the bounded first tilt derivatives of both log integrals and (3) imply
\[
                          |z_b-z_a|\le C q/(a B_a).
\]
Here $B_b\asymp B_a$ by comparable scales and $z_n=O(1/B_n)$. Since $\|T_K\|\le n^2/2$, changing the argument in rank $b-r$ costs at most $O(q\,a/B_a)=o(q)$ in the log trace. This proves (2).


## 3. Gain in the ordinary comparison

The remaining factors are compared as in [the finite-minimum argument](../intermediate-rows/Comparison.md). Evaluate the source real function at the target radii to bound its minimum above. The corresponding coordinates are multiplied by $b/a$ when expressed in source scales and stay in a convex compact subset of the real parameter domain with positive log Hessian. At fixed letters the degree derivative of $\log H$ is $O(1/a)$ by the same log contour moment as in (3), and the degrees differ by $O(q)$. Hence the gain in the log of the two minimized factors is at least $q\log B_b-O(q)$, including the shift $m/n$ in the upper exponents. The shifted Vandermondes have bounded ratio from (7) of Contour, since within-group part differences after staircase shift agree at both ranks. The scale powers and Hessian factors also have bounded positive ratios.

Using (2) to compare the unnormalized traces, and paying at most $q\log b$ for the factorial, gives
\[
             \log(T/S)\ge q\log(B_b/b)-O(q)
                                 \ge \tfrac12 q\log a-O(q).
\]
This proves (1) on the subsequence. As every alleged failure sequence at bounded ratio has such a subsequence, this gives the asserted uniformity.

## 4. Larger gaps

At $b\ge a^2$ use [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), with equality for $a=1$. It suffices to treat sequences with $b/a\to\infty$, $b<a^2$, so $a\to\infty$.

We need the following block estimate. At $K_1a\le n\le K_2a$, $1<K_1<K_2$ fixed, outer degree $n$ and inner degree $a$, take a sequence as in one of the table rows, with $b$ replaced by $n$, and height at most $a$. Then eventually
\[
            [s_\lambda]h_n[h_a]\ge
                          s_\beta(1^a)\exp(\tfrac13 n\log a).      \tag{4}
\]
For $h\ge3$ on a subsequence this follows from [the third-row block bound](../intermediate-rows/Comparison.md) at the given value of $r$. For $h<3$ use Fourier (1). The contribution $n\log H_n$ is at least $\tfrac32 n\log a-O(n)$ by Section 1, $Z_{n-r}(z_n)\ge s_\beta(1^{n-r})e^{-C\omega}\ge s_\beta(1^a)e^{-C\omega}$, the upper exponent terms cost $O(n)$ since their orders are their respective scales times $O(n)$, and the other powers and shifted alternant cost only $O(\log n)$ by Contour. The factorial costs $n\log a+O(n)$, proving (4). This is uniform in the sense that any failing sequence of blocks would have a contradicting subsequence.

Use the reserved subdivision of [the product test, Section 3](../volume-gain/Comparison.md) with $R=k=r$. Its algebraic construction only uses that $\lambda_1\ge\delta ab$, the reserve $|\beta|+r\beta_1=O(a^2)$, the bound $\beta_1=O(a^{3/2})$ and $\lambda_r/(b\sqrt a)\to\infty$. These hold here. Specifically choose a large fixed $K_0$ and take the largest successive difference in the first $r$ parts including $\lambda_r-\beta_1$, at index $j$. Split the outer degree into blocks of size $j\lceil K_0a/j\rceil$ with the remainder added to the last. Reserve $\beta_1$ in each upper row and all of $\beta$ below them in the last block. Apply the cited rounding to all gaps except $j$ and determine that gap by area. For $K_0$ sufficiently large, each upper row $i\le r$ in a block of size $n_l$ is at least $n_l\lambda_i/(3b)$ by (5) there. The lower partition is unchanged or empty. Thus each block satisfies its table hypotheses with constants reduced by a factor of three in the lower bounds.

Apply (4) in every block. Nonzero highest vectors in the other blocks multiply the last highest weight space injectively into the target. With $n_*$ the last size, this gives
\[
   T\ge s_\beta(1^a)e^{n_*\log a/3},\qquad
   S\le s_\beta(1^a)\binom{b+r-1}{r-1}^a
\]
by [the source estimate](../virtual-tails/Comparison.md). Choose $K_0/3>2(r-1)$ as well. Then $n_*\ge K_0a$ and $b<a^2$ give the result. This completes the proof.

A remaining example at $b=a+1$ has one macroscopic first row, three more of order $a^{3/2}$, and a lower list bounded by $Ca$. Here $P\asymp\sqrt n$ and $\omega P^2\asymp n^{3/2}$ violate (2) of Integral. In particular, the present absolute estimates for exceptional weights no longer justify retaining only the good contents in Trace. This draft does not settle the unrestricted conjecture.

