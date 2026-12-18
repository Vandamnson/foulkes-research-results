# Allowing one or two macroscopic parts

Local research draft, 14 December 2026. Use [the separated scales](../intermediate-rows/Contour.md), [the lower extraction](../intermediate-rows/Lower.md) and [the Fourier integral](../intermediate-rows/Fourier.md). Change the first hypothesis to $1\le h<r$ and impose
\[
      B=\frac{D^{h-1}}{(h-1)!}\prod_{i>h}A_i\ge c n^2              \tag{1}
\]
with $c>0$ fixed. All other hypotheses are unchanged. In particular $\alpha_i/n^{3/2}\to\infty$ on the intermediate groups, $P=\max_{i>h}n/A_i=o(\sqrt n)$, $\sum\beta_i^2=O(n^3)$, $D=d-|\beta|/n\asymp n$ and $d\asymp n$.

**Claim.** The multiplicity formula (1) of Fourier holds under these hypotheses, with the analytic amplitude in (2) below. It remains bounded above in modulus near the critical point and bounded below by a positive constant on the real locus. Constants may depend on $c$ and on the subsequential limits.

## 1. Changes in the contour and Fourier estimates

The first-block contour in (2) of Contour now allows $h=1$, when it encloses just the pole $X_1=1$ and the first simplex factor is one. The first log coordinate is then zero in the gauge. The bound on secondary circles uses $(A/D)^{h-1}\le1$ even at $h=1$, and yields the same exponential moments (5) there. The limiting Hessian is still positive on the gauge space. For $h=1$ all its directions come from the independent exponential factors. For $h=2$ the first simplex factor is an integral on an interval and has strictly positive second log derivative along the first gauge line. The compact-ball and transposition arguments for the finite tilt work as stated. The lower estimate on the Vandermonde and the scaling of the gauge measure still apply, with no first-block pair at $h=1$.

In Section 2 of Fourier, when $h=1$ the maximum first-block circular distance is zero. For large angles there is always a pair formed by an intermediate letter and the sole first-block letter. Formula (2) there then uses $O(D^0)=O(1)$ as the bound for free first-block choices. When $h=2$ and the most separated pair is in the first block, there are likewise no free first-block choices. The compact-angle estimate uses the full nonconstant directions of the limiting simplex and exponential laws, even if there are only the latter. The local division argument is unchanged.

## 2. Keeping the transpositions

Without $n^2/B=o(1)$ we have to retain all bounded sets of disjoint transpositions. Let $H_2$ denote the contour integral in (2) of Contour with $X$ replaced by $X^2$, still with the real exponent $D+r-1$. It uses the same estimates on enlarged contours, since scaling the tilt by two preserves the required signs. Let $A_\beta$ be the mean of all transpositions acting on the $N=n-r$ coordinate letters of $\mathbf S_\beta(\mathbb C^N)$, let $J=s_\beta(1^N)$, and define
\[
   W|_K=\exp(n^2 V S(K)/2)I|_K,\qquad
   \Omega=\frac{n^2 H_2}{2H^2}.
\]
Here $a_0,V$ are the centered contour quantities of [Lower, Section 2](../intermediate-rows/Lower.md), and $S(K)=\sum_i\min(v_i^2,v_i)$, $v_i=|K_i-\mu|/n$ for a content $K$ of $\beta$. We assert that the exact amplitude of Lower (1) is
\[
          \mathcal A(w)= e^{a_0 r\mu}
                       \frac{\operatorname{Tr}(W e^{\Omega A_\beta})}{J}
                            +o(1).                                 \tag{2}
\]

Here are details to check the change of estimates. In (9) of Lower the $l=2$ parameter is bounded by (1), and the sum of the parameters at $l\ge3$ is $O(1/n)$. Thus the total of the majorant is bounded, its part with any $l\ge3$ tends to zero and its tail on transpositions is uniformly summable. The insertion of $n^{f/8}$ still bounds the part with $f\ge n/4$ by $e^{-c' n\log n}$ since the resulting total is at most $e^{O(n^{1/4})}$. This gives exactly the summability required throughout Lower, Sections 2–3, and for the angular estimates above, including when $H$ is replaced as a normalizer on the compact exterior. In particular every cap error, the terms above the rank cutoff and all terms with at least one subtracted log assignment are still negligible by those estimates.

Fix $j$ transpositions, $p=f=2j$, no error letters, and put $M=N-p$. Initially normalize this term by $H^{n-p} B^j J\prod_i X_i^\mu$. As in (5) of Lower, use the ordinary rank-$N$ tableau law to bound the sum through degree $M$ in absolute value. With no subtracted assignments, the ratio to independent log evaluation at $l$ used indices is $(M+r)^{\underline l}/M^{\underline l}$, which tends to one at each fixed $l$. The doubled-degree estimate of Lower (6) with (2)–(3) there pays the remaining degrees in expectation, also after multiplication by $e^{C\sum_{i>M}v_i}$ because $p$ is fixed. Thus the approximation in (10) of Lower applies on the first $M$ content coordinates, with weight $\exp(n^2 V\sum_{i\le M}\min(v_i^2,v_i)/2)$. The prefactor tends to $e^{a_0 r\mu}$ in absolute mean difference because $|a_0|n=O(1)$ and $\sum_{i>M}v_i\to0$ in probability. The exponential moment estimates justify the replacement in the full sum.

For each transposition we have
\[
       |h_{d-k}(X^2)-H_2|\le CB\, |k-\mu|/n .
\]
Indeed if $|k-\mu|\le c_2 n$ with $c_2$ small, then $k\le d$. In the contour for $X^2$ integrate the difference of $e^{(k-\mu)y}$ from one, using (5) of Contour. The bound on the absolute exponential moment implies $\int |y|e^{c_2 n |y|}\,d|\mathcal D_2|=O(B/n)$ by decreasing $c_2$. For larger displacements use the absolute $O(B)$ bound on both terms. On a root pair, odd totals cancel identically and for even totals $k$ is their average. The bound thus permits replacement by evaluation at the two roots of one times $H_2$ with $o(1)$ error in the temporary normalization. This follows by the content tail and exponential moments of Lower (2)–(3), including the bounded fixed-block corrections in absolute mean of every fixed order.

Taking the trace at the fixed first-block weights, the remaining character on the $p$ coordinates can now be evaluated at the permutation rather than its eigenvalues. Only after this change insert the moved coordinates in $W$. The normalized trace change is bounded by the normalized trace norm of the difference of the two diagonal operators, which tends to zero by the same content estimates since $p$ is fixed. This is the [weighted trace argument](../square-sum/Cycles.md) with the scale $n$ in place of $D$ in the truncated square.

Disjoint transpositions can be replaced in this normalized trace by $A_\beta^j$ with error $O_j(1/N)$ since random independent transpositions overlap with that probability, coordinate permutations preserve $W$, and its normalized trace norm is bounded. There are $n^{\underline{2j}}/(2^j j!)$ permutations of this type. Restoring the normalizers and summing with the majorant gives the exponential in (2). On the real ball $W$ is positive with normalized trace bounded below by Jensen, $A_\beta$ is self-adjoint of norm at most one, and $\Omega$ is real and bounded. On the complex neighborhood use the trace norm and $|\Omega|=O(1)$. This proves the asserted bounds and completes the changes to the Fourier formula.

