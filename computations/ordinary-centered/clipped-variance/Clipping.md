# Clipping long rows in ordinary Foulkes multiplicities

Research draft of 20 December 2026. We propose a sufficient condition for the ordinary comparison at every positive gap, including one. The test limits the influence of arbitrarily long parts. The proof gives a restriction on the shape of any counterexample. Independent review and formal verification remain pending.

## 1. A test at every gap

Work over $\mathbb C$. Let $1\le a<b$, $H=\log b$ and $\lambda\vdash ab$ with at most $a$ rows. The source is zero at greater heights by Pieri. Pad with zeros and write
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
For a decreasing real list $\alpha$ of length $n\ge2$ set
$$
 \begin{aligned}
 d_\alpha&=|\alpha|/n,\qquad L(\alpha)=\sum_i(\alpha_i-d_\alpha)^2,\\
 R(\alpha)&=\sum_{i<j}(\alpha_i-\alpha_j),\qquad
 v_n(\alpha)=\frac{L(\alpha)+R(\alpha)}{n^2-1}.
 \end{aligned}
$$
Here $|\alpha|$ denotes the sum of the entries. For a highest weight, $v_n$ is the variance parameter of its diagonal weights. Define the list $\beta$ by
$$
                    \beta_i=\min(\lambda_i,bH^{40}).
$$

**Theorem 1.** There is an absolute $C_{\star}$ such that for all sufficiently large $b$, uniformly in $a$ and $\lambda$,
$$
 \boxed{\quad v_b(\beta)\ge C_{\star} H^{84}
     \quad\Longrightarrow\quad T\ge b^{b-a}S,\qquad T>0.\quad}     \tag{1}
$$
The powers are chosen for slack. No numerical onset is claimed.

**Consequence.** In any counterexample at sufficiently large $b$, remove the rows longer than $bH^{40}$. There are fewer than $4C_{\star}H^4$ of them. For some integer $c$ between zero and $2a$, the remaining padded rows satisfy
$$
                  \sum_{\lambda_i\le bH^{40}}|\lambda_i-c|
                                  \le 2C_{\star} bH^{84}.                  \tag{2}
$$
Indeed $d_\beta\le a$, so each clipped row contributes at least $b^2H^{80}/4$ to $L(\beta)$. A lower median of $\beta$ is an integer at most $2a$ for large $b$. Its sum of absolute deviations is at most the average over all entries as centers, which is $2R(\beta)/b$. The first $a$ rows alone also obey (2) after the same removals. The common length $c$ can be zero. The area in the removed rows is unrestricted by (2).

The [previous area test](../shifted-layers/Layers.md) gives a smaller exceptional region at fixed limiting ratios $b/a>1$. The point of (1) is that it remains available as the ratio tends to one. A small value of $v_b(\beta)$ gives no conclusion on the sign of $T-S$.

## 2. Reduction to permutation traces

Let $\gamma\vdash nd$ have length at most $n$ with $d$ a positive integer. Write $V_\gamma$ for $\mathbf S_\gamma\mathbb C^n$, $D_n(\gamma)$ for its dimension and $K_n(\gamma)$ for the multiplicity of $(d^n)$. This is a largest weight multiplicity by the two-coordinate strings. Write $\chi_\gamma(\pi)$ for the trace of a permutation of the coordinates on that weight space. Matrix Cauchy gives
$$
         [s_\gamma]h_n[h_d]=\frac1{n!}\sum_{\pi\in\mathfrak S_n}
                                                    \chi_\gamma(\pi).
$$
The following estimate will be proved in Sections 3 through 10.

**Proposition 2.** Suppose $2b/3\le n\le b$, $nd\le b^2$ and
$$
 v_n\big((\min(\gamma_i,bH^{40}))_i\big)\ge C_{\star}H^{84}/4.
$$
Uniformly for permutations moving $k\ge2$ coordinates, for large $b$,
$$
                    |\chi_\gamma(\pi)|\le b^{-3k}K_n(\gamma).       \tag{3}
$$
Hence the ordinary multiplicity is $(1+O(b^{-4}))K_n(\gamma)/n!$, by counting at most $b^k$ permutations of support $k$. The factorial in this estimate is important when comparing nearby ranks.

**Proof of Theorem 1 from Proposition 2.** Use $g=b-a$, $M=|\beta|$ and let $K_j^{\ast}$ be the largest weight multiplicity of the original $\lambda$ at rank $j$. We have
$$
       M\ge c_0 bH^{44},\qquad
       G=\log\frac{D_b(\lambda)}{D_a(\lambda)}
                \ge\frac{gM}{2bH^{40}}.                            \tag{4}
$$
Indeed $L(\beta)\le bH^{40}M$, $R(\beta)\le bM$, and each new rank contributes at least $\sum_i\log(1+\beta_i/b)$ by Weyl dimension. Use $\log(1+x)\ge x/(1+x)$. Here and below $c_0,c_1,\ldots$ or $c,C$ in estimates denote positive constants, allowed to change between estimates.

Proposition 2 at $b$ gives $T\ge D_b(\lambda)\exp(-O(bH))$ by maximality and counting at most $(1+b^2)^b$ weights. We have $S\le D_a(\lambda)$. Thus $G/(bH)\to\infty$ suffices. This applies if $a\le2b/3$ by (4). Also, writing $\beta$ at either rank by deleting or adjoining zeros,
$$
       (b^2-1)v_b(\beta)-(a^2-1)v_a(\beta)=g M(1+M/(ab)).
$$
If $a>2b/3$ but $v_a(\beta)<C_{\star}H^{84}/4$, this gives $gM\ge c b^2 H^{84}$ since $M\le ab$. Again (4) suffices.

In the remaining range Proposition 2 applies at both ranks. For $a\le j<b$ we have $v_j(\lambda)\ge c H^{84}$, since the numerator increases when adding zeros, and clipping can only decrease pair differences, with $nL=\sum_{i<l}(\alpha_i-\alpha_l)^2$. Moreover
$$
           \sum_{i>\lceil H\rceil}\lambda_i
                   \ge M-\lceil H\rceil b H^{40}\ge b H^5.
$$
Thus the [ordered weight estimate, equation (2)](../logarithmic-traces/Minors.md) gives $K_{j+1}^{\ast}\ge b^{10}K_j^{\ast}$ at every step. It applies to the original area $ab$ at all intermediate ranks, allowing rounded weights. Since $a!/b!\ge b^{-g}$, (3) now gives the claimed comparison and positivity.

**Plan for (3).** We follow restrictions that retain the moved coordinates. Alongside the actual diagram we evolve an auxiliary diagram with controlled width. A horizontal strip coupling makes it possible to return from the auxiliary diagram even if it differs from the actual one by many boxes. For small supports a last restriction prevents a large cluster of nearly equal parts. We then use a spanning tree in a Weyl determinant estimate to recover the factor lost in projecting onto the balanced weight.

## 3. Coupling the two restrictions

Ordinary restriction from rank $n$ to rank $m$ means sampling the smaller label with probability proportional to its dimension times its branching multiplicity. Equivalently take a uniform integral Gelfand–Tsetlin pattern. Fully balanced restriction conditions all $n$ weight entries to equal $d$. Both processes can be started again at the current label. In balanced restriction the new size is $md$. Only the actual label is subject to this conditioning.

**Lemma 3.** Two labels of the same rank differing by addition of a horizontal strip admit a coupling under ordinary restriction to any smaller rank in which the new labels differ by addition of a horizontal strip, possibly empty. More generally the same is true for a chain of additions and removals with all directions prescribed.

**Proof.** If $\alpha/\nu$ is a horizontal strip of size $l$, embed $V_\alpha$ isometrically into $V_\nu\otimes\operatorname{Sym}^l\mathbb C^n$ by Pieri with invariant Hermitian forms for the unitary group. The normalized orthogonal projection onto $V_\alpha$ has partial trace on $V_\nu$ equal to the identity divided by dimension, by unitary invariance and trace one. Measure the isotypic label for $\mathrm U(m)$ on the tensor product and the isotypic label on the first factor. The projections commute because the first-factor projections commute with the diagonal action. Their joint probabilities are nonnegative traces against the normalized projection. Their marginals are the desired dimension laws. The second factor restricts to copies of $\operatorname{Sym}^j\mathbb C^m$ for $0\le j\le l$. Hence the two observed labels obey the horizontal strip rule by Pieri. For a chain glue successive joint laws along their common marginals using conditional probabilities on finite sets.

If the actual label $\alpha$ is obtained from a reference label $\nu$ by $t_+$ additions and $t_-$ removals of horizontal strips in any order, then
$$
            \nu_{i+t_-}\le\alpha_i\le\nu_{i-t_+}                   \tag{5}
$$
whenever the indicated indices exist, using each side separately. This follows by interlacing at every step. The full chain, including the directions, can be retained for the next coupling.

**Cost of conditioning.** At an actual parent of rank $n$ and size at most $b^2$ the balanced law of a child is dominated by $e^{3 nH}$ times its ordinary law. Indeed the probability of the balanced event is $K_n/D_n\ge(1+b^2)^{-n}$. We may reweight the joint ordinary coupling by the likelihood ratio of the actual child alone. This changes its marginal to the balanced law and preserves (5). Thus a failure of ordinary probability at most $\exp(-20 nH)$ for the reference child has probability at most $\exp(-17 nH)$ after reweighting. We repeat this at each restriction with a newly chosen reference parent.

If the deleted coordinates are fixed by $\pi$, the normalized trace $\chi/K$ of the actual parent is the balanced expectation of the child normalized trace. This follows by branching off the fixed coordinates successively, keeping weight $d$ in each. All normalized traces have modulus at most one.

## 4. A halving estimate for ordinary restriction

Use the parameters
$$
                   W=B_0 H^4,\qquad s=\lceil B_1 H^3\rceil,\qquad C_{\star}=10B_0 .
$$
The absolute constants $B_1$ and then $B_0$ are sufficiently large. Let $F\ge H^{40}$ be fixed during the restrictions. Let a reference parent $\nu$ of rank $n$ have variance parameter $v$ between $WF^2/2$ and $2WF^2$. Suppose its deviations above and below its mean $d_\nu$ are bounded by $nB_+$ and $nB_-$ respectively, where
$$
            \epsilon F\le B_\pm\le 2F
$$
for a fixed small $\epsilon>0$. Put $m=\lfloor n/2\rfloor$ and take $n\ge A W$ for a sufficiently large absolute $A$. Use
$$
         \eta=h/H+D(W/n)^{1/3},\qquad 0<\eta<1/8 .                 \tag{6}
$$
Here $h>0$ is small and fixed, $D$ sufficiently large depending on $\epsilon$, then $A$ large depending on $D$.

**Lemma 4.** For an ordinary child $\omega$ at rank $m$, except with probability at most $\exp(-20 nH)$, both assertions hold.

* $|v_m(\omega)-v|\le v/H^{5/4}$.
* Fewer than $s$ entries exceed $d_\omega+(1+\eta)m B_+$, and fewer than $s$ fall below $d_\omega-(1+\eta)m B_-$.

**The variance.** We recall the ingredients of [concentration along the branching graph](../balanced-flags/Chain.md). The variance parameter is a martingale under ordinary restriction, by the trace pairing of two traceless infinitesimal actions. On an interlacing step from rank $j$ with variance parameter $v_j$ and normalized width at most $C F$, any function of the child with single-entry differences bounded by $L_0$ has centered log moment at most $C t^2 L_0^2 v_j$ for $|t|\le c/(F L_0)$. This is equation (5) there, from positive association of the interlacing decrements and the one-coordinate moment estimate. It holds at arbitrary mean.

By interlacing the entire spread on this halving is at most $4nF$. A unit change in one child entry changes its variance parameter by at most $CF/n$ by differencing $L$ and $R$. Stop the martingale on exiting the required window. Summing the conditional log moments gives at most $C t^2 F^2v/n$ for $|t|\le c n/F^2$. Taking $|t|=c_1 n/(F^2 H^{5/4})$ with $c_1$ small yields a failure bound $2\exp(-c nW/H^{5/2})$, as required.

**A joint exponential moment.** We give the details that permit using a different width on each side. For one sign, use the list $\nu$ or its reversed negative, writing $B=B_+$ or $B_-$ and $d_0$ for its signed mean. A determinant twist makes any such label polynomial without changing centered quantities. If $X_i$ are diagonal weights drawn with multiplicity under the dimension law, $l\le n$, and $e^t-1=(1-\delta)/B$ with $0<\delta<1$, then
$$
          \log\mathbb E\exp\left(t\sum_{i=1}^l(X_i-d_0)\right)
                               \le C l v t^2/\delta.                \tag{7}
$$
For $l=1$ this is the proof of equation (2) of the same branching note. In detail put $u=e^t-1$ and $u'=1-e^{-t}$. The flag bound after centering is the expectation of $\exp(\sum c_i |z_i|^2)$ on a uniform complex unit vector, with $c_i=u(\nu_i-d_0)_+-u'(d_0-\nu_i)_+$ for the signed list (using its entries in the notation $\nu_i$). It follows by bounding the logarithms of the one-coordinate factors separately above and below the mean. Replacing the proportions by independent exponentials divided by $n$ increases the bound by Jensen conditional on the proportions. We have $c_i/n\le1-\delta$, which uses only the upper width. Expansion with $-\log(1-x)\le x+C x^2/\delta$ for $x\le1-\delta$ proves the claim since $\sum c_i/n=O(t^2v)$ and $\sum c_i^2/n^2=O(t^2v)$.

To obtain (7) branch off a tested coordinate first. Its exponential is decreasing in the child while the conditional expectation of the remaining uncentered exponentials is increasing. Indeed coordinatewise larger labels have a coupling of their weights by adding boxes one at a time. The Pieri argument of Lemma 3 with the diagonal torus gives this coupling, the added weight being a single coordinate vector. By positive association of the interlacing child the two functions have nonpositive covariance. Induction on the number tested, using exchangeability for the marginal of the remaining coordinates, bounds the joint exponential by the product of single-coordinate moments.

**Controlling the mean.** The child mean times $m$ has the law of the sum of $m$ coordinates. Use (7) for both signs at $e^t-1=1/(2B_\pm)$. For any sufficiently small fixed $c_4>0$, the probability of
$$
            |d_\omega-d_\nu|>c_4\eta^2 m\epsilon F
$$
is at most $2\exp(-c_\epsilon\eta^2 n^2+C_\epsilon n W)$ where the constants may depend on $c_4$. Since $n\eta^2/W\ge D^2(n/W)^{1/3}$, by (6) and the choices of constants this is at most $\exp(-c nH^2)$.

**Excluding many extreme parts.** Work on the mean window and suppose at least $s$ parts exceed the asserted upper threshold for the signed list. In up to $s-1$ further ordinary deletions the largest surviving part is still above this threshold by interlacing. The running mean changes by at most $CsF$ from the mean of the rank $m$ child, since each deleted degree lies within the spread. Thus at every one of the next $s$ ranks $l$ before deletion the largest part exceeds its current mean by at least $(1+\eta/2)l B$, since $s=o(\eta n)$.

Take $e^t-1=(1-\eta/8)/B$. At each such step the moment of the next weight centered at the current mean is at least $\exp(c l\eta^2-C)$. For clarity, condition the one-coordinate flag integral on the squared modulus $z$ of the first direction. For top part $P$ and current mean $d'$ the conditional centered moment is at least
$$
           \exp\left(\frac{P-d'}{l-1}
                    \big(l\log(1+(e^t-1)z)-t\big)\right).
$$
This is the chord estimate of [the branching note, equation (4)](../balanced-flags/Chain.md), obtained by concavity of the logarithm in the remaining proportions followed by Jensen. On $z\ge c_2\eta$ the bracket is positive. The event has probability $(1-c_2\eta)^{l-1}$. Use
$$
  (1+\eta/2)B\log(1+(1-\eta/8)c_2\eta/B)+\log(1-c_2\eta)
                                                   \ge c_3\eta^2
$$
for a sufficiently small absolute $c_2$.

To center all $s$ coordinates at the original parent mean, the lower bound loses at most $t s(|d_\omega-d_\nu|+CsF)$ in its logarithm. Fix $c_4$ small enough before choosing $D$ and $A$ to absorb the first term. The remaining loss is negligible since $s/(\eta^2 n)=o(1)$ uniformly by $\eta\ge D(W/n)^{1/3}$ and $n\ge A W$. Iterating the conditional lower bounds thus gives at least $\exp(c s n\eta^2)$ for the joint moment on any such child. The unconditional moment is at most $\exp(C_\epsilon sW/\eta)$ by (7). Since $n\eta^3\ge D^3 W$, the ratio is at most $\exp(-c s n\eta^2)$ by taking $D$ large. Since $s\eta^2\ge B_1 h^2H$, choose $B_1$ large enough that this is at most $\exp(-30 nH)$. Together with the two preceding bounds this proves Lemma 4 for both signs.

## 5. Transporting a clipped diagram

We start the proof of Proposition 2 at rank $n_0$. For $F\ge bH^{40}/n_0$ form the real list with entries $\min(\gamma_i,n_0 F)$. Its variance parameter divided by $F^2$ is continuous. At the left endpoint it is at least $C_{\star}H^4/9$ by hypothesis and $n_0\ge2b/3$. It tends to zero at infinity. Choose $F$ where it is $W$. In particular $F\ge H^{40}$. The initial reference label is
$$
                         \nu_i=\min(\gamma_i,\lfloor n_0 F\rfloor).
$$
Rounding changes the variance parameter by $O(F)$, by differencing its two sums. The initial mean is at most $d\le 3n_0$, so the widths $B_+=F$, $B_-=\epsilon F$ suffice. At most $4W$ rows were shortened, since each changed row of the real list contributes at least $(n_0 F/2)^2$ to $L$. Restoring one row at a time from the top takes at most $4W$ horizontal strip additions.

We halve the rank as long as needed, stopping above $A W/3$. Each split starts at rank $n>A W$. Maintain the reference by coupling from Section 3 and then clipping the exceptional reference entries from Lemma 4. More precisely, project them into the interval
$$
         [d_\omega-(1+\eta)m B_-,\ d_\omega+(1+\eta)m B_+]
$$
by clipping at its innermost integer endpoints. The entries in the interval do not change. Each end requires fewer than $s$ strips to undo, restoring upper rows from the top down and lower rows from the bottom up. Nonnegativity is preserved because the upper endpoint is positive and we clip only entries outside the interval. Concatenate these strips with the transported chain. This choice is made on a successful split only.

The spread in the raw reference child is at most $4nF$. Clipping changes the mean by $O(sF)$ and the variance parameter by $O(sF^2)$, since the changes involve at most $2s$ entries and $m\asymp n$. We can therefore multiply both widths by $1+2\eta$ in passing to the new parent. The following estimates hold simultaneously throughout a successful path.

* The accumulated relative error in $v/(WF^2)$ is $O(H(H^{-5/4}+s/W))+o(1)=O(B_1/B_0)+o(1)$, smaller than $1/4$ for $B_0$ large enough. There are at most $2H$ splits.
* By summing the geometric series backwards, $\sum\eta\le 2h+C D A^{-1/3}$. Choose $\epsilon$ small first, $h$ small, $D$ large for Lemma 4, then $A$ sufficiently large. The width multipliers have product below two.
* The strip counts from the current reference to the actual label satisfy $t_+\le 4W+2Hs\le5W$ and $t_-\le 2Hs\le 3(B_1/B_0)W$.

Choose $\epsilon,h,D,A$ as above, then $B_1$ for Lemma 4 and finally $B_0$ sufficiently large compared with $B_1$. The bounds justify iteration by induction. The failure probability per split with actual balanced branching is at most $\exp(-17 nH)$ by Lemma 4 and the conditioning cost. We never condition the reference chain on its own weight.

**Recovering variation in the actual label.** At a retained rank $n$ let $d_0$ be the current reference mean. Let $\alpha$ be the actual label, and let $\zeta$ be obtained by clipping it to
$$
                       [d_0-2\epsilon nF,\ d_0+2nF].
$$
The reference $\nu$ already lies in this interval, so (5) holds also for $\zeta$. We claim
$$
         v_n(\zeta)\ge c W F^2,\qquad R(\zeta)\ge c n^2 W F .       \tag{8}
$$
To see this, first use $d_0$ as center. Compared with $\nu$, the sum of squared positive deviations loses at most $t_-(2nF)^2$ by the lower bound in (5). The negative deviations lose at most $t_+(2\epsilon nF)^2$ by the upper bound. Also
$$
               \sum_i|\zeta_i-\nu_i|\le C(t_++t_-)nF .
$$
Indeed sum the two index shifts separately, extending the reference at both ends by the corresponding interval endpoints. Replacing $d_0$ by the true mean costs at most $C n W^2 F^2$ in the squared sum. The change in $R$ is at most $C n^2 W F$. Relative to $n^2WF^2$ these losses together are bounded by
$$
                12B_1/B_0+20\epsilon^2+C W/n+C/F .
$$
They are small for the choices just made, proving the first assertion in (8). The second follows from $nL\le(\zeta_1-\zeta_n)R$.

## 6. Many moved coordinates

For a unitary $U$ put $E(U)=n-|\operatorname{tr}U|^2/n$ and $\phi_\alpha(U)=s_\alpha(U)/D_n(\alpha)$. We need the following useful form of the real flag bound. Whenever $\zeta$ is obtained by clipping $\alpha$ to an interval of length at most $4nF$ with $F\ge1$,
$$
              |\phi_\alpha(U)|\le
                 \exp\left(-c\,\frac{R(\zeta)}{n^2F}E(U)\right).    \tag{9}
$$
Indeed the [flag formula](../balanced-flags/Flow.md) integrates products of initial determinants of the compression of $U$ to a random flag. The absolute value of each determinant is at most one. We can decrease each exponent $\alpha_i-\alpha_{i+1}$ to $\zeta_i-\zeta_{i+1}$, also for a real clipped list. Let $P_i$ be the random flag projections and set
$$
            Z=\frac12\sum_{i<n}(\zeta_i-\zeta_{i+1})
                                      \|(1-P_i)UP_i\|_{\mathrm{HS}}^2 .
$$
The absolute integrand is bounded by $e^{-Z}$ using singular values. The [relative concentration estimate, Section 1](../balanced-flags/Relative.md) applies unchanged to nonnegative real coefficients. Specifically $\mathbb E Z=R(\zeta) E(U)/(2(n^2-1))$ and $\|\nabla Z\|^2\le C nF Z$ by differentiated Cauchy–Schwarz. Using its equation (4) at $-c_0/F$ with $c_0$ small gives (9).

For a diagonal unitary $Z_0$ and the matrix $P_\pi$ of a permutation moving $k$ positions, $E(Z_0P_\pi)\ge k$. Fourier projection onto the balanced weight, with $d$ the actual fixed degree throughout the restrictions, gives
$$
       \chi_\alpha(\pi)=\int(\det Z_0)^{-d}
                                    s_\alpha(Z_0P_\pi)\,dZ_0        \tag{10}
$$
with probability Haar measure on the diagonal torus. Thus (8), (9) and $D_n/K_n\le e^{C nH}$ give
$$
                     |\chi_\alpha(\pi)|/K_n
                            \le \exp(C nH-c kW).                   \tag{11}
$$
For $k\ge H^2$ halve while $n>A W k/H^2$, deleting fixed coordinates only. All moved ones fit. At the resulting rank the positive term in (11) is $o(kW)$. A split starts at $n>A W k/H^2$, so the sum of its and all other split failure probabilities is at most $2H\exp(-c A W k/H)$. Averaging the normalized traces as in Section 3 gives (3) for these $k$.

For $2\le k<H^2$, halve while $n>A W$. Since $n_0\ge 2b/3$ the terminal rank $n$ is between $A W/3$ and $A W$. At this point there exist two groups of at least $\delta n$ parts of $\alpha$ each, separated by $\delta nF$, for a fixed $\delta>0$. Indeed $R(\zeta)\le4n^3 F=o(n^2 W F^2)$ in this range. Thus $L(\zeta)\ge c n^3 F^2$ by (8) and $n\asymp W$. A positive fraction of the pairs differ by at least $c_1 nF$ by the squared pair formula and the bounded clipped spread. Removing sufficiently small fixed fractions from each end leaves one such pair. The removed groups work, since clipping never enlarges a difference.

We next make one more restriction to disperse these part differences across most of the label. The actual largest parts can still be arbitrarily large relative to $nF$.

## 7. A corner with no large cluster

Keep the terminal $n,\alpha,\delta$ from the end of Section 6. Take an even integer $r$ with $\delta n/16\le r\le\delta n/8$, reducing $\delta$ if needed. Thus $r,n\asymp H^4$, with fixed constants. For a label of length $j$ use $\rho^{(j)}_i=(j+1-2i)/2$.

**Lemma 5.** Under ordinary restriction of $\alpha$ to rank $r$, except with probability $\exp(-c r^2\log H)$, no interval of length $H^{24}$ contains at least $0.1 r$ parts of the smaller label. The same conclusion, with a possibly smaller $c$, holds under fully balanced restriction of the actual label.

The proof uses an off-diagonal block of a Gaussian matrix. Controlling this block avoids any loss depending on the range of the extreme parts.

**Continuous corner.** Put $\Lambda=\operatorname{diag}(\alpha+\rho^{(n)})$. Let $Y$ be the leading $r$ by $r$ block of a uniform unitary conjugate of $\Lambda$. Let $G$ be an $r$ by $n$ matrix of independent standard complex Gaussians with mean squared modulus one, and write
$$
             P=GG^{\ast},\qquad B=G\Lambda G^{\ast},\qquad
             Y=P^{-1/2}BP^{-1/2}
$$
in distribution. Indeed $P^{-1/2}G$ is a uniform frame independent of $P$ by right unitary invariance. We may require $\operatorname{tr}P\le 2rn$ at cost a factor at most two in probability for an event on $Y$ alone.

Suppose $0.1r$ or more eigenvalues of $Y$ are in an interval of length $4H^{24}$. Then for some integer $t$ with $|t|\le 3b^2$, $Y-tI$ differs from a matrix of rank at most $r-r/10$ by a matrix of operator norm at most $5H^{24}$. Here the range bound follows from $|\alpha|\le b^2$ and compression. Consequently on the trace event
$$
                     M=B-tP=G(\Lambda-tI)G^{\ast}
$$
has at least $r/10$ singular values at most $\sigma=10rnH^{24}\le C H^{32}$. This follows by multiplying the approximation on both sides by $P^{1/2}$.

**A small Schur complement.** Put $p=\lfloor r/40\rfloor$, $l=2p$. The imaginary part of $(M-i\sigma I)^{-1}$ dominates $(2\sigma)^{-1}VV^{\ast}$ where $V$ is an isometry onto any $l$ eigenvectors with eigenvalues of modulus at most $\sigma$. Select $l$ rows $I$ of $V$ of greatest absolute determinant. Every row of $V V_I^{-1}$ has all entries of modulus at most one by row replacement. Therefore
$$
              \|V_I^{-1}\|_{\mathrm{op}}
                  =\|V V_I^{-1}\|_{\mathrm{op}}\le\sqrt{rl}.
$$
The compression of the resolvent to $I$ has imaginary part at least $(2rl\sigma)^{-1}$ times the identity. The inverse of this compression has norm at most $2rl\sigma$ by Cauchy–Schwarz on the numerical range. By block inversion that inverse is the Schur complement of the complementary block of $M-i\sigma I$. The latter block is invertible because its imaginary part is $-\sigma I$.

Fix $I,t$ and condition on the rows $G_0$ indexed by the complement. Write $D_0=\Lambda-tI_n$. The Schur complement is
$$
   G_I D G_I^{\ast}-i\sigma I_l,\qquad
   D=D_0-D_0 G_0^{\ast}(G_0 D_0 G_0^{\ast}-i\sigma I)^{-1}G_0D_0 .           \tag{12}
$$
At least $4r$ diagonal entries of $D_0$ have modulus at least $c nF$ by the two separated groups, since the staircase increases separation. The correction has rank at most $r-l$. Intersecting its kernel with the span of these $4r$ coordinate vectors shows that $D$ has at least $3r$ singular values at least $c nF$. This argument needs no bound on the correction norm.

**An off-diagonal block.** Split $G_I$ into two blocks $G_1,G_2$ of $p$ rows each. The event just found requires $\|G_1 D G_2^{\ast}\|_{\mathrm{op}}\le2rl\sigma\le C H^{40}$. Conditional on $G_0,G_1$, its columns are independent complex Gaussians of covariance $G_1 DD^{\ast}G_1^{\ast}$. This dominates $(c nF)^2 U U^{\ast}$ with $U$ the restriction of $G_1$ to $3r$ left singular vectors of $D$. Given $G_0$, $U$ is a standard complex Gaussian $p$ by $3r$ matrix. After using the trace event to bound the norm by $C H^{40}$, drop that event when estimating the probability for fixed $I,t$.

A complex Gaussian of covariance $C_1$ in dimension $p$ has probability at most $R_0^{2p}/\det C_1$ in a ball of radius $R_0$, by its maximum density. Thus the probability for the fixed choice is at most
$$
            \left(\frac{C H^{40}}{nF}\right)^{2p^2}
               \mathbb E\left[(\det(UU^{\ast}))^{-p}\right]
                              \le \exp(-c r^2\log H).               \tag{13}
$$
Indeed $nF\ge c H^{44}$. Orthogonalizing the independent Gaussian rows of $U$ gives independent squared residual lengths with gamma shapes $3r-i+1$, $1\le i\le p$, and unit scale. Their product is $\det(UU^{\ast})$. Each inverse moment of order $p$ is at most one since it is $\Gamma(3r-i+1-p)/\Gamma(3r-i+1)$. The union over at most $2^r$ choices of $I$ and $O(b^2)$ integers preserves the estimate. This proves the continuous assertion.

## 8. Returning to the discrete label

Let $\mu$ be the ordinary rank $r$ child, and let $X$ be an independent uniform conjugation of $\operatorname{diag}(\mu+\rho^{(r)})$. Work on the real Euclidean space of Hermitian matrices, with Hilbert–Schmidt norm and dimension $d_{\ast}=r^2$. We use the [corner Fourier identity, equation (2)](../random-corners/Fourier.md)
$$
      \widehat Y(T)=\widehat X(T)Q(T),\qquad
      Q(T)=\det(\operatorname{sinc}(T/2))^{n-r},                    \tag{14}
$$
where the characteristic functions use the trace pairing and $\operatorname{sinc}(z)=\sin(z)/z$ with value one at zero. It follows by dividing the orbital integral for a shifted label by that for the staircase, then appending $n-r$ zero test eigenvalues. The staircase cross factors are exactly $Q$.

Here the smoothing estimate needs a higher truncation order because the full spectral range can be exponentially large in $H$. Take
$$
         N=\lceil H d_{\ast}\rceil,\quad s_0=H^{16},\quad
         P_{<N}=\sum_{j=0}^{N-1}P_j ,
$$
where $P_j$ are the Taylor terms of $1/Q$ at zero. On the complexification, $|P_j(T)|\le(Cnr\|T\|)^j$ for $j\ge1$. This follows by Cauchy's inequality along a unit direction at radius $c/(nr)$ using the analytic logarithm of sinc. As in the Fourier identity note, for all real $T$,
$$
    |\widehat X(T)-\widehat Y(T)P_{<N}(T)|\le(Cnr\|T\|)^N .
$$
Use the geometric remainder near zero and the bound one on both characteristic functions outside that neighborhood.

For a standard real Gaussian $Z$ on this space and a fixed Hermitian $A_0$, use the preceding bound at $T=Z/s_0$ with phase $\exp(-i\operatorname{tr}(ZA_0)/s_0)$. The expected error is at most $(Cnr\sqrt N/s_0)^N$ by Gaussian moments. For the other term, condition on $Y$ and put $Y_0=(Y-A_0)/s_0$. The Gaussian generating function evaluates each term as
$$
       e^{-\|Y_0\|^2/2}\,\mathbb E_Z P_j((Z+i Y_0)/s_0).
$$
For $1\le j<N$ this is bounded in modulus by $e^{-\|Y_0\|^2/4}(Cnr\sqrt N/s_0)^j$ by the Gaussian norm moments and the maximum of $x^j e^{-x^2/4}$. Since $nr\sqrt N=O(H^{12.5})$, summing the series gives the pointwise comparison of densities after adding independent noise
$$
 f_{X+s_0 Z}\le 2^{1+d_{\ast}/2} f_{Y+\sqrt{2}s_0 Z}
                 +(2\pi s_0^2)^{-d_{\ast}/2}(Cnr\sqrt N/s_0)^N .       \tag{15}
$$

If the discrete label violates Lemma 5, the spectrum of $X$ has such a cluster of length at most $H^{24}+r$. Also $\|X\|\le b^3/2$ for large $b$. Integrate (15) over the ball of radius $b^3$ intersected with the event of a cluster of length $2H^{24}$ and size at least $0.1r$. With probability at least $1-\exp(-c H^{12})$ the noise on either side has norm at most $H^{22}$ by a Gaussian norm bound. Eigenvalues move by at most this amount. The left integral thus includes at least half the failure probability, while the first term on the right is bounded by the continuous estimate for length $4H^{24}$ plus the noise error, multiplied by $2^{1+d_{\ast}/2}$. The uniform error term has integral at most
$$
                 (2 b^3)^{d_{\ast}}(C H^{-3.5})^{N}
                                  \le e^{-c d_{\ast} H\log H}.
$$
Both estimates suffice for the ordinary law. The cost $e^{C nH}$ of changing to the fully balanced law is absorbed since $r,n\asymp H^4$. This proves Lemma 5.

## 9. Integrating a character by trees

For a rank $m$ partition $\omega$ let $L_0=1+\omega_1-\omega_m$. Consider any $m$ eigenvalues drawn from a phased permutation in rank $r$ moving $k$ positions. We perturb the radii as follows. Assign distinct integers $1,\ldots,\#\text{cycles}$ to the cycles, including fixed points. Multiply each diagonal phase of a cycle with integer $j$ by $\exp(j/b^5)$. Write $z$ for any sublist, in a fixed order of the cycle roots. Every pair of eigenvalues then has distance at least $b^{-5}$, for large $b$, by radial separation or root spacing. The fixed phases remain independent uniform angles. Use the same perturbation when a sublist is taken.

**Lemma 6.** For $2\le m\le r=O(H^4)$ and $|\omega|\le 2b^2$,
$$
       \int |\phi_\omega(z)|\,d\theta
             \le \exp(C k H+C m)
                   \left(\frac{H m^2}{L_0}\right)^{m-1}.          \tag{16}
$$
Here $\phi_\omega(z)$ is the normalized Schur polynomial and the integral is over all original independent phases, with total mass one.

**Proof.** We have $|\phi_\omega(z)|\le 2$ by positivity of Schur coefficients and the radial perturbations. Put $a_i=\omega_i+m-i$. In a split of the rows into sets of sizes $l,m-l$, expand the alternant along the first set of rows. In each term cancel the two internal eigenvalue Vandermondes. The remaining two Schur polynomials use the selected exponents with their own smaller staircases subtracted. Each normalized polynomial is bounded by two since the sizes are at most $2b^2+m^2$. Their dimensions cancel the internal factors of the full dimension. Consequently each normalized term is bounded in modulus by
$$
        4\prod_{i\in I,\ j\notin I}\frac{m}{|a_i-a_j|}
                \prod_{u\in J,\ v\notin J}|z_u-z_v|^{-1},           \tag{17}
$$
where $I$ is the chosen row set and $J$ the column set of the term. We used $\Delta_m/(\Delta_l\Delta_{m-l})\le m^{l(m-l)}$ for $\Delta_m=\prod_{i<j\le m}(j-i)$.

Cut the rows at the largest successive gap of the $a_i$, which is at least $L_0/m$. Take the power $\alpha=(m-1)/(l(m-l))\le1$ of the bound obtained by summing (17). This is allowed with an additional factor two by the absolute bound on $\phi_\omega$. Subadditivity lets us use this power term by term. The row factors give $(m^2/L_0)^{m-1}$.

A uniformly chosen spanning tree of the complete bipartite graph between $J$ and its complement contains each edge with probability $\alpha$, by symmetry and the number of edges in a tree. Thus the powered product of inverse distances is the geometric mean of the corresponding tree products. Bound it by their arithmetic mean. Orient each tree from a root and bound the factor on any edge entering a moved vertex by $b^5$. This costs at most $b^{5k}$. The remaining edges form a forest. Given the moved phases, integrate the free fixed angles from leaves to roots. Each edge costs at most $CH$, since the integral of reciprocal distance on two circles with radii differing by at least $b^{-5}$ and near one is $O(\log b)$ by the chord formula. Isolated vertices cost one. Summing over at most $2^m$ choices of $J$ proves (16).

## 10. Few moved coordinates

Suppose $2\le k<H^2$. Use Lemma 5 to restrict to rank $r$ by deleting fixed coordinates. We now have a balanced label $\mu$ of rank $r\asymp H^4$ with no cluster of size at least $0.1r$ in length $H^{24}$. Put $L_0=1+\mu_1-\mu_r$. Then
$$
                          D_r(\mu)/K_r(\mu)\le L_0^r,               \tag{18}
$$
since each weight entry lies between the extreme parts. Use (10) with the radii of Section 9. Indeed the constant coefficient of a Laurent polynomial does not depend on the radii, and the determinant factor has modulus at most one. A moved cycle supplies two roots separated by at least one. Projection of all the eigenvalues onto the line through these two points gives a gap of at least $1/r$ between consecutive projections. This partitions the eigenvalues into sets of sizes $q,m=r-q$, with $1\le q\le r/2$, at cross distances at least $1/r$.

Expand the alternant along the smaller eigenvalue set. For a term take its $q$ row indices $I$ and complementary $m$ indices $J$. Write $a_i=\mu_i+r-i$. As in (17), but retaining the normalized character of the larger group, the absolute value of the normalized term is at most
$$
            2 (r^2)^{qm}\prod_{i\in I,\ j\in J}|a_i-a_j|^{-1}
                                       |\phi_{\omega_J}(z_J)| .      \tag{19}
$$
Here $\omega_J$ is obtained from the exponents on $J$ by subtracting the rank $m$ staircase and $z_J$ denotes the larger eigenvalue group. Its size is at most $b^2+r^2$. For integration we sum over all possible splits of the eigenvalues and row indices, at most $4^r$ choices. For each choice we bound the term where the separation holds, then integrate the remaining absolute character over the entire torus. In particular the angular selection does not impose any independence assumption.

For each $i\in I$ all but at most $0.1r$ of the $m$ factors have $|a_i-a_j|\ge H^{24}/2$. The others are at least one. At least $0.8m$ per $i$ are therefore large. With $L_1=1+(\omega_J)_1-(\omega_J)_m$ we claim
$$
       \prod_{i\in I,\ j\in J}|a_i-a_j|
               \ge (H^{24}/2)^{0.8qm}
                                \left(\frac{L_0}{C L_1}\right)^m.   \tag{20}
$$
Indeed the range of exponents on $J$ is $L_1+m-2$, at least $H^{24}$ by absence of clusters. Thus $L_1\ge H^{24}/2$ and the range is at most $2L_1$. If $L_0\le 8L_1$ the preceding count suffices. Otherwise one extreme exponent outside $J$ is at distance at least $L_0/4$ from every member of $J$. For that one row use these stronger bounds on all $m$ factors. Since $L_1\ge H^{24}/2$, this gives (20), increasing $C$ if needed.

By (16), (18), (19) and (20), after division by the balanced dimension the integrated contribution of this choice is at most
$$
  e^{C kH+C r}\,
      (r^2)^{qm} (H^{24}/2)^{-0.8qm}
              (H m^2)^{m-1} L_0^q L_1 .                           \tag{21}
$$
Both $L_0,L_1$ are at most $3b^2$. The factors involving $r^2$, $H^{24}/2$ and $H m^2$ together have log at most
$$
            (8-19.2)qm\log H +9m\log H+O(qm)
                          \le -2.2qm\log H+O(qm).
$$
All the remaining costs including $4^r$ have log $O(kH+r+(q+1)H)=o(qm\log H)$. Thus $|\chi_\mu|/K_r\le\exp(-c r\log H)$ on this event. The failure probability of Lemma 5 and those of the previous halvings have sum at most $\exp(-c H^5)$ for large $b$. Averaging back to the original rank proves (3) for small supports as well. This completes Proposition 2 and Theorem 1.

## 11. Examples and limits

Let $b=a+1$, $p=\lfloor H/5\rfloor$ and $t=\lceil H^5\rceil$. Start with
$$
    \lambda_i=\lfloor 2^{1-i} b^{1.9}\rfloor\quad(1\le i\le p),
                 \qquad \lambda_i=\lfloor b^{1.4}\rfloor
                                      \quad(p<i\le t).
$$
In the first example increase only the first part to absorb all remaining boxes. In the second divide the remaining area as equally as possible among rows $t+1$ through $\lfloor a/2\rfloor$, placing larger parts first. These are partitions for large $b$, since the prescribed area is $o(ab)$ and the last geometric part is at least $b^{1.7}$. Every one of the first $t$ rows contributes at least $b^2H^{80}/4$ to $L(\beta)$. Thus (1) applies to both heights at gap one.

For comparison, after deleting any $j\le p/2$ initial rows, let $\tau$ be the padded remainder of rank $r=b-j$. The ratio
$$
                 \frac{v_r(\tau)}
                    {\max(1,(\tau_1-d_\tau)/r)^2}
$$
stays bounded uniformly. Indeed the geometric block has squared sum $O(\tau_1^2)$, including the possible increase in the first example. The other rows have squared sum $O(t b^{2.8}+b^3)$ and $R(\tau)\le b^3$, both negligible compared with $\tau_1^2$. Thus [the earlier variation test](../logarithmic-traces/Growing.md) at its stated depths does not explain these examples. The comparison here concerns particular sufficient conditions.

At fixed limiting ratios $b/a>1$ the preceding area estimate remains useful. At bounded gaps (2) leaves a long block of approximately equal row lengths, with a polylogarithmic number of unrestricted rows. No comparison for every such diagram follows from this argument. The unrestricted ordinary conjecture remains open in this work.
