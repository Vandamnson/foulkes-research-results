# Equal coordinates and the lower rows in ordinary Foulkes multiplicities

Research draft of 21 December 2026. Independent review and formal verification are pending.

We propose a bound linear in the smaller degree for the total deviation below a second row of quadratic size. More generally, variation below a fixed number of long rows can compensate for a smaller product of their lengths. The proof uses a joint probability bound for prescribed entries of a Schur weight. The bound persists under a change of measure that arises when the different terms of a permutation sum have different critical points.

## 1. The comparison

Over $\mathbb C$ write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
              \qquad 1\le a<b,\qquad \lambda\vdash ab .
$$
We may assume $\ell(\lambda)\le a$ by Pieri. Pad by zeros to length $b$. A counterexample means $S>T$.

**Theorem 1.** Fix $\delta>0$. Every sufficiently large counterexample with $\lambda_2\ge\delta a^2$ must satisfy
$$
       \boxed{\qquad \sum_{i=3}^b|\lambda_i-c|\le C_\delta a
                            \qquad\text{for some integer }0\le c\le2a .\qquad}       \tag{1}
$$
For $b\ge2a$ take $c=0$. The same conclusion holds from row $r+1$ onward for fixed $r\ge3$ if $\lambda_r\ge a^{1+\eta}$ and $\prod_{i=2}^r(\lambda_i/a)\ge\delta a$, with $\eta>0$ fixed and constants also depending on $r,\eta$.

In particular a second row of positive area share permits only linear total deviation below it. When $b/a$ is bounded away from one, the padded zeros in (1) force $c=O(1)$ and the whole area below that row is $O(a)$. Near the diagonal the deviation and the area can be very different.

For a weakly decreasing list $\gamma$ of length $j\ge2$ set
$$
 \begin{aligned}
 \bar\gamma&=|\gamma|/j,\qquad R(\gamma)=\sum_{i<l}(\gamma_i-\gamma_l),\\
 v_j(\gamma)&=\frac{\sum_i(\gamma_i-\bar\gamma)^2+R(\gamma)}{j^2-1},
       & Z_j(\gamma)&=\sqrt{1+v_j(\gamma)} .
 \end{aligned}
$$
Fix $r\ge2$. Use the lower list $\beta$ after $r$ rows, padded only through row $m=\min(b,2a)$ when defining
$$
 Z=Z_{m-r}(\beta),\qquad
 P=\min(1,\lambda_2/a^2)\prod_{i=3}^r(\lambda_i/a).
$$

**Theorem 2.** For fixed $\eta>0$ and $0<p<1$, on any sequence of counterexamples with $a\to\infty$ and $\lambda_r\ge a^{1+\eta}$,
$$
        \boxed{\qquad P Z^p=O_{r,\eta,p}(1),\qquad
                            P Z^p\longrightarrow0\quad\text{if } Z\to\infty .\qquad}       \tag{2}
$$
No numerical onset is asserted. We use the previous [absolute row bounds](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds), which give $P=O(1)$ and a bound of order $a^{3/2}$ from row three without any condition on the first two rows. Under $\lambda_2\ge\delta a^2$ the previous product bound at $r=3$ gives $a^{1+o(1)}$ for the total deviation there. Equation (1) bounds the ratio to $a$ by a constant.

To deduce (1), its hypotheses give $P$ bounded below. For $r\ge3$ this is immediate even when $\lambda_2>a^2$, since all later factors diverge. Hence $Z$ stays bounded by (2). A lower median $c$ of the padded list minimizes the sum of absolute deviations, so
$$
     \sum|\beta_i-c|\le 2R(\beta)/(m-r)=O(a).                                    \tag{3}
$$
If $m=2a$ the median is zero. Otherwise the mean is at most $ab/(b-r)=a+O_r(1)$ and (3) puts $c$ within a constant of it. This also proves the assertion on the whole area away from the diagonal.

**Example.** Let $b=a+1$, $L=\lfloor\log a\rfloor$, and take
$$
 \lambda_2=\lambda_3=\lfloor a^{3/2} L^{-1/4}\rfloor,\qquad
 \beta=(aL,L^{\lfloor a/2\rfloor})
$$
after the third row, filling the first row by total size. Here $P\sim L^{-1/2}$ and $Z\sim L$. Taking $p=3/4$ rules out a counterexample. The product through row three divided by $a$ in the earlier criterion tends to zero, and row four is below every fixed power threshold $a^{1+\eta}$.

**Plan.** Sections 2 through 4 control the probability of prescribed coordinates, first in the ordinary dimension law and then under a positive operator. Sections 5 through 7 apply this to the signed formula for Foulkes multiplicities. Section 8 compares the two ranks. Sections 9 and 10 handle changes of the lower variance and arbitrarily large ratios. The unrestricted conjecture remains open here.

## 2. Restrictions and a width moment

For a partition $\gamma$ in rank $j$ write $D_j(\gamma)=\dim\mathbf S_\gamma\mathbb C^j$. An ordinary restriction to $j-1$ samples an interlacing child $\nu$ with probability $D_{j-1}(\nu)/D_j(\gamma)$. The next content is $|\gamma|-|\nu|$. Continuing samples the weight $K$ with probability proportional to its multiplicity. In this section put
$$
       W_j=3+(\gamma_1-\gamma_j)/j,\qquad Z_j=\sqrt{1+v_j(\gamma)} .
$$
In particular $W_j\le C Z_j$. We record precise estimates for a chain started in rank $d$. Subscripts on $W,v,Z$ follow the chain.

**Width.** For any fixed $\delta_0>0$ and integer $0\le t\le(1-\delta_0)j$,
$$
                \mathbb E (W_j/W_{j-1})^t\le C_{\delta_0}                     \tag{4}
$$
conditionally at each sufficiently large rank. Use [the two ends estimate, Lemma 4](../three-long-rows/Three.md#4-the-two-ends-of-an-ordinary-restriction) with one entry at each end. In its notation $x+y=jW_j$ and $x'+y'=(j-1)W_{j-1}+1$. Thus $W_j/W_{j-1}$ is at most $(1+C/j)\max(x/x',y/y')$. Each $t$th moment on the right is bounded by $\exp(t/(j-2-t))$.

We also need a small proportional loss. For fixed $\xi>0$ choose $F$ large. If $d/2\le l\le d$ and $W_d>F e^\xi$, then
$$
                \Pr(W_l< e^{-\xi}W_d)\le e^{-c_\xi d}.                        \tag{5}
$$
This follows by summing [the logarithmic width estimate, Lemma 5](../three-long-rows/Three.md#5-a-logarithmic-measure-of-spread) with one pair and statistic $\log^+(W_j/F)$. For $t=\lfloor c_0\xi d\rfloor$ with $c_0$ small and $0<\xi<1$, the log moment of the loss is at most
$$
          t\sum_{j=l+1}^d
              \left(\frac1{j-2-2t}-\frac1j+\frac1{F(j-1)}\right)
                         \le t\xi/2 .
$$
We use only small $\xi$.

**Variance.** For fixed $0<\rho,\xi<1$ and $v_d\ge1$, ordinary restriction satisfies
$$
 \Pr\{\exists j\ge\rho d,\ j\le d,\ |v_j-v_d|>\xi v_d\}
                \le 2d\exp(-c_{\rho,\xi} d v_d/W_d^2).                       \tag{6}
$$
This is the stopped martingale proof of [the branching estimate](../balanced-flags/Chain.md#4-following-the-variance) on a fixed fraction of the ranks. Indeed $v_j$ is a martingale by restriction of the traceless trace pairing. Until the first exit, $W_j\le C_\rho W_d$ by interlacing and a unit change of a child entry changes $v_{j-1}$ by at most $C_\rho W_d/d$ by differencing the numerator. The conditional log moment of the centered increment is at most $C_\rho t^2 v_d W_d^2/d^2$ for $|t|\le c_\rho d/W_d^2$ by [positive association on the interlacing box](../balanced-flags/Chain.md#3-positive-association). Sum over steps, take $|t|=c_{\rho,\xi}' d/W_d^2$ with small constant, and sum the two tail bounds over ranks.

**One site.** A content at rank $j$ has every atom at most
$$
                 C/Z_j+C\exp(-c v_j/W_j^2).                                  \tag{7}
$$
In [the diameter bound](../balanced-flags/Diameter.md) take the diagonal with one eigenvalue $e^{i\theta}$ and all others one. On $[-\pi,\pi]$ its character divided by dimension is bounded in modulus by $\exp(-c v_j\theta^2/(1+W_j^2\theta^2))$. Split Fourier inversion at $1/W_j$.

## 3. Many prescribed contents

We first work with ordinary restriction. Let $d\to\infty$ and $H=Z_d\to\infty$, with $H=d^{o(1)}$. For each fixed $\epsilon>0$, uniformly in $1\le u\le d$ and prescribed nonnegative integers,
$$
          \Pr(K_1=k_1,\ldots,K_u=k_u)\le H^{-(1-\epsilon)u}.                   \tag{8}
$$
Coordinate permutations preserve the law. The estimate permits $u$ proportional to $d$.

**A point bound with a width factor.** Fix a small $\rho>0$ and first take $u\le (1-\rho)d$. Consider a later rank $j\ge\rho d$ and write $Z=Z_j$, $W=W_j$ locally. Always $Z\le C_\rho H$. Indeed interlacing bounds the positive deviations from the original mean by the corresponding positive deviations at the upper end of the original list, and the negative ones by those at the lower end. Hence the square sum tested at that mean cannot increase. The sum of absolute deviations at that mean is at most $2R(\gamma^{(d)})/d$ and bounds the new linear sum after multiplication by $j$.

Fix $0<\zeta<1/10$. Suppose $Z\le H^\zeta W$. For $0\le t\le j-\rho d$ integral and any prescribed next value $k$, we claim
$$
 \mathbb E\left[\mathbf1_{\{|\gamma|-|\nu|=k\}}(W/W_{j-1})^t
                                     \mid\gamma\right]\le C_\rho H^{2\zeta}/W .      \tag{9}
$$
Bounded $W$ follows from (4). Otherwise let $\Delta=\gamma_1-\gamma_j$. An end part has distance at least $\Delta/2$ from the mean. At most $C H^{2\zeta}$ parts have distance at least $\Delta/4$ by the centered squares. These are $o(j)$ parts. Walking inward from that end gives a gap $G=\gamma_i-\gamma_{i+1}\ge c jW/H^{2\zeta}$.

Use the law tilted by $W_{j-1}^{-t}$, and condition on all child parts except $\nu_i$. Each value of the missing part in its interval of length $G$ gives a different next content. Its conditional mass is proportional to
$$
      \prod_{l<i}(\nu_l-\nu_i+i-l)
      \prod_{l>i}(\nu_i-\nu_l+l-i)
                      (3(j-1)+\nu_1-\nu_{j-1})^{-t}.                         \tag{10}
$$
From any point move toward the farther endpoint through $\lfloor G/(8j)\rfloor$ steps. Every decreasing Vandermonde factor starts at least $G/2$ and retains a fraction $1-O(1/j)$. If the last factor decreases, the moving entry is an endpoint moving outward. All $j-2$ Vandermonde factors increase, each by a relative amount at least that of the width denominator, and $t\le j-2$. Thus the new mass is at least a constant times the old throughout the segment. This gives a maximum atom $Cj/G$ under the tilted law, also when the interval of steps is empty. Removing the conditioning and using (4) proves (9). The width tilt in this calculation is important for long lists of prescriptions.

**When $Z>H^\zeta W$.** For any $l$ remaining prescriptions leaving rank at least $\rho d$, apply (6) starting at $j$ with relative tolerance $1/2$. The exit probability is at most $2d\exp(-c_\rho d H^{2\zeta})$. Until exit, variance stays comparable to $Z^2$ and normalized widths are at most $C_\rho W$. By (7) the next atom is at most $C_\rho/Z$, since $Z\le C_\rho H$. By successive conditioning the probability of all the prescriptions is at most
$$
              (C_\rho/Z)^l+2d e^{-c_\rho d H^{2\zeta}}
                                      \le (C'_\rho/Z)^l\quad(l\ge1).          \tag{11}
$$

**Induction.** At any rank $j$ and with $l$ entries still prescribed the conditional probability is at most $(C_\rho H^{2\zeta}/W_j)^l$. This holds for $l=0$, follows from (11) in its range, and otherwise follows by inserting the child bound in (9) with $t=l-1$. At the initial rank use (11) directly if applicable. In the other case $W_d\ge H^{1-\zeta}$, giving $(C_\rho H^{-1+3\zeta})^u$. For $u>(1-\rho)d$ keep the first $\lfloor(1-\rho)d\rfloor$ prescriptions. Taking $\rho,\zeta$ sufficiently small gives (8).

## 4. Changing the law

Let $V=\mathbf S_\gamma\mathbb C^d$, $H=Z_d\to\infty$, $H=d^{o(1)}$, and let $Q$ be positive definite and weight preserving. Use the law with probabilities $\operatorname{Tr}_{V_K}Q/\operatorname{Tr}_V Q$. Suppose for each subset $I$ there is a positive operator $Q^I$ commuting with the general linear group on those coordinates, such that
$$
             e^{-\tau |I|}Q\le Q^I\le e^{\tau |I|}Q,\qquad
                                  \tau\log^2 H\to0 .                          \tag{12}
$$

**Proposition 3.** For every fixed $\epsilon>0$, (8) holds under this law for $d/H\le u\le d$ and any specified sites.

To prove it, first fix a small $\xi>0$ and choose $F$ as in (5). For a row at rank $j$ use
$$
                    Y_j=\max(W_j/F,\ Z_j/K_0)
$$
with a sufficiently large fixed $K_0$. While $Y_j\ge 3$, a restriction to any $l\in[j/2,j]$ in the ordinary law loses a factor greater than $e^\xi$ in $Y$ with probability at most $e^{-c_\xi j}$. If the width realizes the maximum use (5). If the other term does, $Z_j/W_j\ge K_0/F$, so (6) with small fixed tolerance gives the assertion.

Choose nested subsets containing all prescribed sites, starting with all $d$ and halving by ceilings until the last size $j_0$ is between $u\log^2 H$ and $2u\log^2 H$. If the full set is smaller, use just that set. The isotypic projections onto the successive highest weights commute by nesting. Their joint trace against $Q$ defines a probability even though $Q$ need not commute with them. Given the previous labels through rank $j$, the probability of a transition to any set of labels at the next rank is at most $e^{2\tau j}$ times its ordinary probability. Indeed use (12) on the $j$ sites in the numerator and denominator. The product of the previous projections commutes with this general linear group. After compression to that product, $Q^I$ acts on the multiplicity factor alone, so normalized traces on the representation factor give ordinary restriction. This proof also works for a final weight projection on the remaining sites. Such a projection commutes with the previous label projections because those commute with the diagonal torus.

There are at most $1+\log_2 H$ halvings. For any small fixed $\epsilon_1>0$ choose $\xi$ so small that, from $Y_d\ge H/K_0$, even that many losses of a factor $e^\xi$ leave $Y\ge H^{1-\epsilon_1}$. Hence except with probability at most $\exp(-c u\log^2 H)$ the last row has $Z_{j_0}\ge c H^{1-\epsilon_1}$. The estimate follows by summing the conditional bounds, since $\tau=o(1)$ and whenever there is a halving all parent ranks are at least $u\log^2 H$. Also $Z_{j_0}\le C(d/j_0)H\le C H^2$ by the interlacing argument of Section 3, so $Z_{j_0}=j_0^{o(1)}$. Apply (8) with a smaller error at this rank, losing at most $e^{2\tau j_0}=e^{o(u)}$ in returning to the tilted law. Taking $\epsilon_1$ sufficiently small proves Proposition 3.

**Consequence for permutations.** Suppose $d\asymp n$, the possible contents are between zero and $O(n^2)$, $0<p<q<1$ are fixed and
$$
          B\ge c n H^{-p},\qquad L\asymp n H^{-q}.                            \tag{13}
$$
Call an equal-content group large if its size $j$ exceeds $L$. Write $h_0$ for the total number of sites in large groups, and set
$$
              M(K)=\prod_{j>L} \big[C(1+j/B)\big]^j
$$
over those groups with any fixed $C\ge1$. There are constants $\theta,c'>0$ such that
$$
     \mathbb E_Q\left[\mathbf1_{\{h_0\ge x\}} M(K)^{1+\theta}\right]
                             \le e^{-c' x\log H}\qquad(L\le x\le d).           \tag{14}
$$
For sizes summing to $u\ge x$, the choices of lists of sizes and values cost at most $n^{O(u/L)}=e^{o(u)}$. The assignments of sites cost at most $\prod(ed/j)^j$. For each assignment apply Proposition 3, since $L\ge d/H$ eventually. For each large size,
$$
         (ed/j) C(1+j/B)\le C' H^q,\qquad C(1+j/B)\le C' H^p .
$$
Choose $\epsilon,\theta$ with $q+p\theta<1-\epsilon$. Multiplication and summation prove (14).

For a permutation $\pi$ preserving the contents let $f_0$ be its support size and $k_0$ its number of nontrivial cycles. The sum of $C_1^{f_0}B^{k_0-f_0}$ on a group of size $j$ is at most
$$
                     \prod_{i=0}^{j-1}(1+C_2 i/B) ,
$$
by inserting letters in cycles, since $f_0\le2(f_0-k_0)$. For large groups this cost fits in $M$. For all other groups together, even inserting $H^{\omega f_0}$ on their own supports, the cost is $\exp(O(n H^{2\omega} L/B))=e^{o(n)}$ if $0<2\omega<q-p$. It follows that the expected total is $e^{o(n)}$, and the expected sum on $f_0\ge c_0 n$ is $e^{-c_1 n\log H}$ for each fixed $c_0>0$. Use (14) when $h_0\ge c_0 n/2$ and the extra factor on the other groups otherwise. These conclusions persist with any additional nonnegative factor of bounded $L^{(1+\theta)/\theta}$ norm up to $e^{o(n)}$, by Hölder applied to $M$.

## 5. A formula at smaller products

We state the changes to [the absolute row formula, Sections 2 through 6](../absolute-rows/Absolute.md#2-the-multiplicity-formula). In particular we will allow **two** upper rows. Let $n\asymp d\to\infty$, $(\alpha,\beta)\vdash nd$ with $s\ge2$ fixed upper parts, and
$$
     N=n-s,\qquad J=D_N(\beta),\qquad \mu=|\beta|/N,\qquad
                       D=d-\mu>0,\qquad Z=Z_N(\beta).
$$
Take limits of upper shares in $|\alpha|$ and extended pairwise ratios along subsequences. The first $h$ shares have positive limits. Take $d_i=D$ for $i\le h$ and group the remaining parts by positive finite limiting ratio. For each such group take $d_i$ equal to its first part divided by $n$. Set
$$
            A=\min_i d_i,\qquad B=\frac{D^{h-1}}{(h-1)!}\prod_{i>h}d_i .
$$
In place of the old condition $B/n\to\infty$, assume for fixed $\eta>0$ and $0<p<1$
$$
         A\ge n^\eta,\quad Z\to\infty,\quad Z=n^{o(1)},\qquad
                                      B/n\ge c Z^{-p}.                       \tag{15}
$$
Write $E=\{w:\sum_{i\le h} w_i=0\}$ and $X_i=e^{w_i/d_i}$. Secondary real parameters $w_i$ for $i>h$ are negative. Use the [contours enclosing the upper letters](../intermediate-rows/Contour.md#1-contours) and the functions
$$
 \begin{aligned}
  \mathcal D(F)&=\frac1{2\pi\mathrm i}\int_\Gamma
                   \frac{u^{D+s-1}F(-\log u)}{\prod_i(u-X_i)}\,du,
        &\mathcal{H}&=\mathcal D(1),\\
  f(w)&=n\log\mathcal{H}-\sum_i(\alpha_i+s-i-\mu)w_i/d_i,
        &\Delta(X)&=\prod_{i<j}(X_i-X_j).
 \end{aligned}
$$
Let $w_\ast$ be the minimum on a small fixed real ball about the limiting critical point, $\mathcal{B}$ the Hessian of $\log\mathcal{H}$ there at $w_\ast$ on $E$. Use Euclidean measure and orthonormal bases on $E$. As in [the contour estimates](../absolute-rows/Absolute.md#2-the-multiplicity-formula), $\mathcal{H}/B$ converges locally with derivatives to the product of the Laplace transform of the uniform simplex on the first $h$ letters and $\prod_{i>h}(-w_i)^{-1}$. This gives strict convexity of the limiting normalized exponent and its interior critical point. With $z=-\log u$ the contours give $|z|\le C/A$ and $\int e^{cD|z|}|d\mathcal D|\le CB$. These facts use no lower bound on $B/n$.

**Proposition 4.** With the positive trace $\mathcal{Z}$ below, under (15),
$$
 \begin{aligned}
 [s_{(\alpha,\beta)}]h_n[h_d]
   &\sim \frac{\mathcal{Z}}{n!}
        \frac{\sqrt h\, D^{1-h}\prod_{i>h} d_i^{-1}}
             {(2\pi n)^{(s-1)/2}\sqrt{\det\mathcal{B}}}\,
                                   \Delta(X(w_\ast))>0,\\
 \log\mathcal{Z}&=\log J+f(w_\ast)+o(n).
 \end{aligned}                                                              \tag{16}
$$
The first line uses the trace itself. An additive $o(n)$ in its logarithm can be too large at gap one.

**A central logarithm on all groups.** Fix $p<q<1$ and an integer $L\asymp n Z^{-q}$. Locally put $a_0=\mathcal D(z)/\mathcal{H}$, and
$$
 \begin{aligned}
   x(k)&=|k-\mu|/A,\qquad v(k)=|k-\mu|/D,\qquad \delta=n^{-\eta/4},\\
   p_k&=e^{-a_0(k-\mu)}h_{d-k}(X)/\mathcal{H},\qquad
   u_l(k)=\chi(v(k))\, h_{d-k}(X^l)/h_{d-k}(X)^l\quad(l\ge2).
 \end{aligned}
$$
Here $h_j=0$ for $j<0$, $X^l$ is the list of $l$th powers, and $\chi$ is one through a small fixed $\epsilon_0$, linear down to zero at $2\epsilon_0$, then zero. Set $u_l=0$ before evaluating off the support. On the support $p_k=1+O(v(k)^2)$ by the centered contour expansion, so $|u_l(k)|\le C^l B^{1-l}$ on a fixed complex neighborhood. A site is good when $x(k)\le\delta$.

On a group $I$ of $j$ sites with common content $k$ take
$$
       Y_I=\sum_{\pi\in S_I}\pi\prod_{c:\,|c|\ge2}u_{|c|}(k).
$$
For $j\le L$, the [central logarithm estimate](../separate-saddles/Minima.md#1-central-logarithms) gives a holomorphic log of norm $O(j^2/B)$ changing by $O(j/B)$ on one deletion. It uses $L/B=o(1)$. For every group define
$$
       \Lambda_I=\binom{j}{l}^{-1}\sum_{J'\subseteq I,\ |J'|=l}\log Y_{J'},
                           \qquad l=\min(j,L).                               \tag{17}
$$
The average is central and self-adjoint at real parameters. For $j>L$ it need not be the log of $Y_I$. Deleting a site changes it by $O(L/B)$ uniformly. Couple a uniform $L$-subset with one in the reduced group, replacing the deleted point if present by a uniform unused point. Compare each pair through its intersection. This also handles $j=L+1$.

Write $\ell_{K,\rho}$ for the scalar of $\sum_I\Lambda_I$ on an isotypic component $\rho$ for the stabilizer of content $K$ in $V=\mathbf S_\beta\mathbb C^N$. With logs near one define
$$
 \begin{aligned}
      R_K&=\sum_{i:\,x(K_i)\le\delta}\log p_{K_i},\\
      F_{K,\rho}&=f+R_K+\ell_{K,\rho},\qquad
      Q|_{V_{K,\rho}}=\exp\left(\min_w F_{K,\rho}(w)\right)\operatorname{Id},
             \qquad \mathcal{Z}=\operatorname{Tr}_V Q .
 \end{aligned}                                                              \tag{18}
$$
The perturbations are $O(n(\delta^2+L/B))=o(n)$ with fixed derivatives on smaller neighborhoods. This proves the second line of (16) and ensures unique interior minima at distance $o(1)$ from $w_\ast$ uniformly.

**Removal of coordinates.** Omit the terms and group memberships of any subset $I$ before minimization. Full and reduced operators commute on each weight space by centrality in the larger stabilizer. Their log difference on common eigenvectors is bounded by $C|I|(\delta^2+L/B)$, since the bound holds before minimization. The reduced family depends only on the complementary contents and permutations there, so it commutes with $\mathrm{GL}(I)$, also after taking the scalar minima on the joint eigenspaces. This proves (12). The same statements apply if $R_K$ is omitted entirely.

For a pair $i,j$, the reduced operator also commutes with the off-diagonal blocks of the squared centered coupling in [the centered weight estimate](../centered-variance/Weights.md#1-centering-the-block-matrix). These change just the two contents and commute with permutations on the complement. Thus the estimate there with test scale $\sqrt n Z$ gives for any set $I$
$$
     \mathbb E_Q\exp\left(\frac{c_0}{Z}\sum_{i\in I}|K_i-\mu|\right)
                               \le C_0^{|I|}.                                \tag{19}
$$
It also holds for ordinary weights. The constants may change when $R_K$ is omitted.

## 6. The signed integral including large supports

We give the error estimates for (16), since a bound obtained by summing over all permutations before looking at the weights can be too large here. For a second alphabet $Y$ of sufficient length use
$$
       \mathcal R(X)=[s_\beta(Y)]\prod_{i,j}(1-Y_j/X_i)\ h_n[h_d(X,Y)] .
$$
The Weyl denominator gives the required multiplicity by upper alternant extraction. On bounded scaled angles use any normalizer $H_0$ of modulus comparable to $B$ and $a_0=O(1/D)$, with the local choices $H_0=\mathcal{H}$, $a_0=\mathcal D(z)/\mathcal{H}$ near the positive critical point. Put $y=\sum t_i$ for $t_i\ge0$, $c_H=\mathcal{H}/H_0$ and
$$
 \begin{aligned}
 q_k(t)&=H_0^{-1} e^{-a_0(k-\mu)}h_{d-k}(X)
                  -c_H\sum_j t_j e^{(k-\mu)(-\log X_j-a_0)},\\
 g_l(k)&=H_0^{-l}e^{-l a_0(k-\mu)}h_{d-k}(X^l),\\
 U_K(t)&=\sum_{\pi\in S_K}\pi\prod_{\pi i=i}q_{K_i}(t)
                                      \prod_{c:\,|c|\ge2}g_{|c|}(k_c).
 \end{aligned}
$$
Here $S_K$ is the content stabilizer and $k_c$ the common content on the cycle. The [signed integral (10)](../absolute-rows/Absolute.md#3-the-signed-integral-at-the-smaller-scale) still holds,
$$
       \frac{n!\mathcal R(X)}{H_0^n\prod X_i^\mu}
           =\frac{n!}{N!}c_H^s\int_{y\le1}\sum_K
                        \operatorname{Tr}_{V_K}U_K(t)\,dt+O(J e^{-cn}).        \tag{20}
$$

**The order of summation.** At a fixed site mark the difference of $h_{d-k}(X)$ and $\mathcal D(e^{(k-\mu)z})$, which vanishes through $k=d$. Use the [signed Taylor identity](../signed-integral/Integral.md#1-an-algebraic-identity) on the sites left after $f_0$ moved sites and $p_0$ such [marked cap corrections](../tilted-weights/Cap.md#1-capped-fixed-factors). With $F=n-f_0-p_0$, the two expressions agree through degree $F-s$ of log dilation whenever $F\ge s$. The factor $F!/(F-s)!$ from the identity and the counting ratio for moved and marked sites give $n!/N!$. Homogeneity in the fixed rule gives $c_H^s$, including at its zeros as in [the centered normalization](../centered-variance/Integral.md#2-a-normalization-also-valid-at-zeros-of-the-contour-integral).

On the original side of the Taylor comparison first expand the subtracted alphabet by dual Pieri. This gives unsigned rank-$n$ shapes $\nu\subseteq\beta$ with at most $sn$ boxes removed and total dimension cost $J e^{O(n)}$ as in [the unsigned expansion](../square-sum/Cycles.md). For each $\nu$, $Z_n(\nu)\asymp Z$. Padding $\beta$ changes the linear sum by $s|\beta|$ and the square sum by $|\beta|^2(1/N-1/n)$, both $O(n^2)$. Removals change the linear sum by $O(n^2)$ and the square root of the centered square sum by at most $sn$ by orthogonal projection. As $Z\to\infty$ these give both inequalities. The new mean differs by $O(1)$, so (19) holds with the same reference $\mu$.

On each moved cycle the roots of a formal variable are the eigenvalues of a scalar times the cyclic permutation. In the original weight basis a trace receives contributions only from weights fixed by that permutation. The power of the variable is then the common content. This remains true at every dilation of the other letters, since the moved letters are untouched. Bound the trace on the invariant weight by its dimension and sum the permutations **inside** the expectation over contents of $\nu$. On the simplex side the same argument applies directly at rank $N$. In summing absolute errors after the Taylor comparison one may label all moved and marked sites again at their own ranks, since the combinatorial ratio was taken before estimation. In particular, the number of positive shapes and the unsigned dimension bound are independent of the permutation. The contour variation factors are bounded independently of the moved labels.

**Error bounds.** On all angles the actual cycle rule satisfies $|h_{d-k}(X^l)|\le C^l B e^{Cl v(k)}$ by geometric summation of the secondary letters. After normalization the moved sites therefore cost $C^{f_0}B^{k_0-f_0}$ besides content exponentials, where $k_0$ counts moved cycles. For $F\ge n/2$ use the [Taylor circle estimate](../centered-variance/Integral.md#3-error-in-4) at a fixed radius $R_0>1$. The extended and subtracted logs after recombination have size $O(R_0/A)$. Their cost, with the centering and removed letters, is at most
$$
          C^n \exp(CR_0 n/A+ C R_0\sum_i x(K_i))
$$
besides the profile and dimension factors, with $C$ independent of fixed $R_0$. This follows from the contour variation bound and the same estimate for the extended rule above the cap. For any fixed positive moment the exponential costs $e^{o(n)}$ by (19) and log convexity. Thus Section 4 bounds the profile sum even with this exponential. Cauchy's estimate beyond $F-s\ge n/3$ pays the factors $e^{O(n)}$, including the choices of marks, by taking $R_0$ large.

For $F<n/2$ use actual dilation one. Either $f_0\ge n/4$ or $p_0\ge n/4$. In the former case Section 4 gives $e^{-c n\log Z}$ before the $e^{O(n)}$ costs. In the latter each marked site has $|K_i-\mu|>D$, giving $e^{-c p_0 D/Z}$ from (19) even after Hölder with (14). Since $D/Z\to\infty$, both estimates suffice, including when $F<s$. This proves (20).

## 7. Relative extraction

We check the remaining uses of the old hypothesis $n/B=o(1)$ in [the amplitude and integration argument](../absolute-rows/Absolute.md#5-local-amplitudes-and-exceptional-weights). Let $I_0$ be the set of sites that are not good. For every fixed $C_1$ and every fixed moment, the random variable
$$
             E_0=\exp\left(C_1\sum_{i\in I_0}(1+x(K_i))\right)
$$
has bounded norm and has norm $O_R(n^{-R})$ on $I_0\ne\varnothing$ for each fixed $R$. Indeed $\delta A/Z\gg\log n$ with diverging ratio. Use (19) for each possible set, paying the exponential with half its coefficient and the restrictions with the other half. This works under $Q$ and under the ordinary law. By (14) the same conclusions hold for the first moment of $E_0 M(K)$, with a superpolynomial saving also on $h_0>0$.

**Local amplitudes.** For $y\le y_0$ sufficiently small and all sites good, $q_k(t)/p_k=1-y+O(\delta y)$. If also all groups have size at most $L$, the scalar of $U_K$ on the component in (18) satisfies
$$
          U_{K,\rho}e^{-R_K-\ell_{K,\rho}}
                   =(1-y)^N\exp\big(O((\delta+L/B)ny)\big).                    \tag{21}
$$
Indeed extract the $q_k$. Replacing the cycle denominators $p_k^l$ by $q_k^l$ changes the weights by $O(C^l B^{1-l}y)$. The central logarithm bound along this interpolation costs $O(j^2 y/B)$ on a group of size $j$. Sum using $\sum j^2\le NL$.

On every other content use the same argument on the small good groups. Each remaining group is wholly bad or large. Its fixed and moved rules cost at most $C$ per site besides the profile and $e^{C x(k)}$ on bad sites. Removing its own terms in (18) costs at most $e^{Cj(\delta^2+L/B)}$. The missing factors $1-y$ cost a constant per site. By the permutation product bound after (14), the absolute value on the left of (21) is bounded by
$$
                       e^{-cny} E_0 M(K)
$$
after increasing the constants in $E_0,M$. This estimate is uniform on a fixed complex neighborhood. Consequently after integrating $y\le y_0$ and multiplying by $n!/N!$ the normalized amplitudes are $1+o(1)$ on good contents with small groups. This uses $\int_{y\le1}(1-y)^N dt=N!/n!$ and domination after scaling $ny$. Their absolute bounds have superpolynomially small expectation on the exceptional contents under either law.

The region $y>y_0$ in (20) costs $O(J e^{-cn})$ locally. On good fixed sites $|q_k|\le1-y_0/2$. With $f_0<n/4$ keep this gain on the fixed sites, charging the bad exceptions to $E_0$ and applying the ordinary profile bound of Section 4. Larger supports have the stronger tail there.

**Fourier inversion.** On bounded scaled angles outside the local ball use (20) with $H_0=(1-\epsilon)\mathcal{H}(w_\ast)$, $a_0=0$. The limiting simplex and exponential coordinates give $|c_H|\le1$ for small $\epsilon>0$ by strict decay off zero on the gauge. Good fixed factors have $q_k=c_H(1-y)+O(\delta)$ and cost $e^{o(n)}$ in total. Section 4 and $E_0$ pay for the rest. On larger scaled angles use the original unsigned expansion with the trace order of Section 6. The geometric sum on a separated pair gives a factor $C/U$ per fixed site besides $e^{C v(k)}$ after normalization, where $U$ is the maximum scaled separation as in [the exterior estimate](../absolute-rows/Absolute.md#6-integration-and-division-at-ties). This works also for two letters, where no other free choices are needed. Choose the large cutoff for $U$ to absorb $e^{O(n)}$ at $f_0<n/4$, and use the support tail otherwise.

This gives the identical local integral as in that proof with exponent $F_{K,\rho}$, the new amplitudes and the alternant. In detail, translate each center to its own minimum, an $o(1)$ shift. The boundary error is exponentially small relative to $J e^{f(w_\ast)}$ by strict curvature on the fixed ball and the ordinary amplitude bound. The real part decays quadratically from each shifted center in imaginary directions, so the tilted amplitude bound removes the exceptional components even after polynomial losses. The normalized Hessians converge uniformly to the same positive form. Within a tied group the exponents apart from the linear term, and the amplitudes, are symmetric in the upper letters. Subtraction of the two gradient equations gives $w_i-w_j$ equal to $(\alpha_i-\alpha_j+j-i)/(n d_i)$ divided by the mean curvature along the transposition segment. The quotient of shifted and original differences tends to one. The local Gaussian error is holomorphic and alternating on each such group, so division by the tied differences retains the relative error as in [the alternant argument](../absolute-rows/Absolute.md#6-integration-and-division-at-ties). Distinct scale groups have differences of order $1/d_j$ for $i<j$. The common-phase projection has Gram determinant $1/h$, including $h=1$. This proves (16) with the same measure for every $s\ge2$.

**A simplification for $D\asymp n$.** In this case one may omit $R_K$ in defining $\mathcal{Z}$ with relative error $o(1)$. Before minimization it is bounded in modulus by $C\sum_{i\notin I_0}v(K_i)^2$. Under the operator omitting $R_K$ we still have (19). On good sites $e^{C v(k)^2}-1\le C'(Z/D)^2 e^{c_0 |k-\mu|/Z}$. Expand the product and apply (19). Its expectation is at most $\exp(O(n Z^2/D^2))=1+o(1)$, proving the assertion by comparison of the minima.

## 8. A gain for each additional coordinate

Suppose $a<b\le C a$, with the same $s$ upper rows and fixed lower shape at ranks $a,b$. Assume (15) at both ends with $Z_{a-s}\asymp Z_{b-s}$ and $D\asymp a$ at both ends. Here $Z_j$ uses the lower shape padded to rank $j$. Let $g=b-a$. We claim
$$
               \log(T/S)\ \ge\ g\log\left(\frac{B_b}{b}
                                \frac{|\beta|}{b-s}\right)-O(g),              \tag{22}
$$
where subscripts on upper parameters denote the outer rank. Use common scale groups, a common $L$ and a common $\chi$. The upper parameters have comparable scales at the endpoints by $D_n=(|\alpha|-s d)/(n-s)$ and $d=ab/n$. We may omit $R_K$ by Section 7.

**Putting the two exponents on the same letters.** Hold the target parameters fixed in (18), including $f_b$ and the ball, and evaluate this operator on $\mathbf S_\beta\mathbb C^j$ for each $a-s\le j\le b-s$. Denote these operators by $Q_j$ and their traces by $A_j$. In particular $A_{b-s}$ is the simplified target trace. At $j=a-s$ compare with the simplified source trace. Test the source minimum at the target minimizing letters, replacing $w_i$ by $w_i d_{i,a}/d_{i,b}$. As in [the comparison at identical letters](../row-products/Rows.md#9-bounded-ratios-in-the-product-criterion), the compact convex region joining the two sets of parameters has uniformly positive limiting curvature, with intermediate parameters negative away from zero. The log perturbations divided by $a$ have derivatives $O(L/B_a)=o(1)$ there. Thus the test gives an upper bound on the source minimum even if it lies outside the original ball. Take $\epsilon_0$ small on this region.

At identical letters $f_b-f_a\ge g\log B_b-O(g)$. Indeed $D$ and $\mu$ change by $O(g)$, the contour derivative in $D$ has relative size $O(1/a)$ by its log moment, and the linear shift costs $O(g)$. The change in the logarithms (17) is $O(g L/B_a)$. For $g\asymp a$ use their two norm bounds. Otherwise the cutoff varies by $O(g/a)$, and on either support $d-k\asymp a$ at intervening degrees. The complete homogeneous difference at fixed letters satisfies
$$
                |h_t(X^l)-h_{t-1}(X^l)|\le C^l B_a/a,\qquad t\asymp a.
$$
For $h\ge2$ omit the first letter and count the remaining first-block choices, with the factor $|X_1^l-1|\le C^l/a$ for the other term. For $h=1$ omission leaves only secondary letters, whose largest scale $d'$ gives an extra factor $e^{-ca/d'}/d'\le C/a$ by reserving half their geometric decay and fixing that letter's exponent from the sum. This is the same difference argument as in the cited comparison. The denominator on the support is bounded below by $(cB_a)^l$. Hence the cycle weights change by $O(C^l B_a^{1-l}g/a)$. The log difference on each averaged subset costs $O(\min(j',L)^2 g/(a B_a))$ for group size $j'$. Summing proves the bound. Since the groups at this rank are identical on both sides we obtain
$$
                 A_{a-s}\ge e^{g\log B_b-O(g)}\,\mathcal{Z}_a,                 \tag{23}
$$
with $\mathcal{Z}_a$ the simplified source trace.

**Increasing the rank with fixed parameters.** The zero extension preserves the old module. We obtain more copies of part of it by varying the new content. Fix an old site $i$ and write $\mu_j=|\beta|/j$. We have $Z_j\le C(1+\mu_j)$ by bounding the uncentered square sum by $|\beta|^2$ and $R$ by $j|\beta|$. In particular $\mu_{b-s}\to\infty$. The $Q_j$ are permutation invariant, so $\mathbb E_{Q_j} K_i=\mu_j$. Applying [the centered estimate](../centered-variance/Weights.md) now at the actual rank and its own mean, with test scale $\sqrt j Z_j$, gives $\mathbb E_{Q_j} K_i^2\le C\mu_j^2$. Indeed $v_j\le C v_{b-s}$ by deleting padded zeros, and the pair removal comparison is unchanged. Thus by Cauchy–Schwarz
$$
                   \Pr_{Q_j}(K_i\ge\mu_j/2)\ge c>0 .                          \tag{24}
$$

In rank $j+1$ identify the subspace with new content zero with the entire old module. Delete $i$ from the old operator and $i,j+1$ from the new one before minimization. The reduced operators agree on that subspace, since their remaining terms and all parameters agree. For every $0\le k\le\lfloor\mu_j/2\rfloor$ the map
$$
                (E_{j+1,i})^k:\ \{K_i\ge\mu_j/2,\ K_{j+1}=0\}
                       \longrightarrow \{K_{j+1}=k\}
$$
is injective on the indicated sum of weight spaces. In each two-coordinate string the starting vector is highest with weight difference $K_i$, since a negative new coordinate is impossible. Different $k$ have disjoint images. The reduced operators intertwine the maps, so each image carries exactly the reduced trace of the starting subspace. Restoring the deleted terms costs $e^{o(1)}$ per step by (12) and (17), independently of $k$. By positivity and (24),
$$
                       A_{j+1}\ge c' \mu_j A_j .                              \tag{25}
$$
Combining (23) and (25) with (16) gives (22). Indeed the factorials cost at most $g\log b$, and the ratios of the scale, Hessian and alternant factors are bounded above and below. The upper limiting fractions within each scale agree and the integers $\alpha_i-\alpha_j+j-i$ in the tie estimates are identical.

## 9. Applying the comparison

Suppose (2) fails. It suffices to rule out a sequence of counterexamples with $Z\to\infty$ and $P\ge c Z^{-p}$, since $P$ is bounded by [the absolute product criterion](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) for $r\ge3$ and by definition for $r=2$. We can assume $b<a^2$ by [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Decrease $\eta$ if necessary.

**Reduction to slow growth.** For each fixed $\xi>0$, the absolute bounds from every fixed index imply
$$
                       Z\le C_\xi(1+\lambda_{r+1}/a+a^\xi).                  \tag{26}
$$
Indeed take a fixed index $t>r+1$ with $1/(t-1)<\xi$. Beyond and including it the deviation sum about some $c\le2a$ is $O_t(a^{1+\xi})$, and through the intervening fixed rows the extra cost is $O_t(\lambda_{r+1}+a)$. Bound the square sum by the square of the total deviation, the linear sum by the rank times the deviation. If $Z\ge a^\epsilon$ along a subsequence, choose $\xi<\epsilon$. Then $\lambda_{r+1}/a\ge c'Z$, and the product through $r+1$ in the earlier criterion divided by $a$ is at least $c''Z^{1-p}\to\infty$. This is impossible. Hence $Z=a^{o(1)}$.

**Bounded ratios.** Pass first to $b\le C a$. Let $Z_a',Z_b'$ be the lower scales at ranks $a-r,b-r$ respectively. Then $Z_b'\asymp Z$, since beyond rank $2a-r$ the list gains only more zeros, and at rank $2a-r$ at least half the entries are already zero. In detail the linear sum increases by at most $C a|\beta|$, already bounded by a constant times its old value there, and the centered square sum is at least half the uncentered sum there. Also $Z_a'\le C Z_b'$.

The target obeys (15) with $s=r$ and possibly a smaller fixed power in the lower bound for $A$. Indeed $D_n\asymp\lambda_1/a$, the smallest scale is comparable to $\lambda_r/a$, and $B_n/n\asymp P$ at either endpoint, with constants along a convergent subsequence. The cap on the first factor of $P$ costs only a constant at bounded ratios.

If $Z_a'\asymp Z_b'$, (15) holds at both ends. For a positive limiting first share apply (22), since $D_a,D_b\asymp a$. The factor inside its log is at least $c Z^{1-p}$ by $Z_b'\le C(1+|\beta|/(b-r))$. If $\lambda_1=o(ab)$, then $|\beta|\sim ab$. The sum of absolute deviations about the lower mean at rank $b-r$ is $O(a Z^2)=o(a^2)$ by the linear sum. Thus $b/a\to1$ by the padded zeros, and deviations about $a$ sum to $o(a^2)$. The same [dimension calculation as in (18)](../absolute-rows/Absolute.md#7-applying-the-formula-at-bounded-ratios) gives
$$
                     \log(T/S)=(\log 4+o(1))a(b-a).                            \tag{27}
$$
Indeed both $f_n(w_\ast)/n-\log B_n$ have the same limit, the corresponding scales have ratios $1+O((b-a)/a)$, and both trace errors in (16) are $o(a)$. The extra rank in the lower Weyl product contributes $a(\int_0^1\log(1+1/x)\,dx+o(1))$ uniformly at each step. Both alternatives contradict $S>T$.

**Variation created by the new zeros.** On the remaining subsequence $Z_a'=o(Z_b')$. Write $g=b-a$, $u=|\beta|/(a-r)=O(a)$. The increase in the linear numerator is $g|\beta|$ and that in the centered square numerator is $|\beta|^2(1/(a-r)-1/(b-r))$. Consequently
$$
                            Z^2\asymp gu/a .
$$
In particular $u\to\infty$ and the old sum of deviations about $u$ is $O(a(Z_a')^2)=o(au)$. A positive fraction of the old entries are at least $u/2$, so the rank gain in the lower Weyl product has log at least $c gu\ge c' a Z^2$.

By [the multiset bound and dimension comparison](../absolute-rows/Absolute.md#10-an-upper-bound-by-multisets),
$$
            S\le D_{a-r}(\beta)e^{O(a)},\qquad
            T\ge D_{b-r}(\beta)e^{-p b\log Z-O(a)} .                          \tag{28}
$$
For the first inequality the multiset parameter $\prod_{i=2}^r(1+\lambda_i/a)$ is $O(a)$. If it is below $a$ take fugacity $1/2$ in the same bound, whose product then costs at most $e^a$. For the second inequality use (16) and $f_b(w_\ast)=b\log B_b+O(b)$. The Weyl gain exceeds the loss, again a contradiction.

## 10. Arbitrarily large ratios

Now suppose $b/a\to\infty$. At rank $2a-r$ at least half the lower entries are zero. Therefore $|\beta|\le C a Z^2=a^{1+o(1)}$. Also $|\beta|/a\ge c Z$ eventually by the uncentered bounds. Fix a large integer $K$ with $K(1-p)>2$. We retain a target of outer rank $l\asymp a$ with $l\ge Ka$. The following binary estimate keeps track of multiplicities discarded in this reduction.

**Binary rectangles.** Let $d$ be even with $d/a\to\infty$ and $d\le a^2$. Then
$$
       [s_{((ad/2)^2)}]h_d[h_a]\ \ge\
                                  \exp(a\log(d/a)-O(a)).                     \tag{29}
$$
Here is a direct proof. Let $N=a+1$, $u=d/N$, $\sigma^2=u(1+u)$, and take independent geometric random variables $G_j$ on the nonnegative integers of mean $u$, indexed by $0\le j\le a$. Set $C=\sum G_j$, $M=\sum j G_j$. In the binary monomial basis the multiplicity is the difference of the counts with $C=d$ and $M=ad/2,ad/2-1$. Its product with $(1+u)^{-N}(u/(1+u))^d$ is therefore
$$
 \frac1{(2\pi)^2}\int_{[-\pi,\pi]^2}
      (1-\cos y)\prod_{j=0}^a \phi(x+j y)\,dx\,dy,\qquad
                  \phi(t)=\mathbb E e^{\mathrm i t(G_0-u)} .                 \tag{30}
$$
Symmetry $j\mapsto a-j$ at $C=d$ permits the cosine. The product is periodic by integrality of both means.

For completeness this integral is asymptotic to $12^{3/2}/(4\pi\sigma^4 a^5)$. Indeed $|\phi(t)|=(1+4\sigma^2\sin^2(t/2))^{-1/2}$. Let $z$ be the principal value of $x+ay/2$. For $|y|\ge 10/a$ the modulus of the geometric sum $\sum_j e^{\mathrm i j y}$ is at most $\pi/|y|$, so $\sum\sin^2((x+j y)/2)\ge c a$. The same lower bound holds for $|y|\le10/a$ outside $|z|+a|y|\le\epsilon$ by uniform Riemann sums and positivity of the limiting integral off $(0,0)$. These regions cost $e^{-ca}$. In the small box, a positive proportion of the arguments have distance to zero modulo $2\pi$ at least $c(|z|+a|y|)$, by their mean square and maximum. Thus the modulus of the product is bounded by
$$
                  (1+c\sigma^2(z^2+a^2 y^2))^{-c'a}.
$$
Set $v=\sigma\sqrt a\,z$, $w=\sigma a^{3/2}y$. The bound becomes $(1+c(v^2+w^2)/a)^{-c'a}$, dominated after multiplication by $w^2$ by an integrable function for all sufficiently large $a$. The expansion $\log\phi(t)=-\sigma^2 t^2/2+O(\sigma^3 |t|^3)$ on $|\sigma t|\le c$ follows from the geometric third absolute moment. The product tends to $\exp(-(v^2+w^2/12)/2)$, and $\sigma^2a^3(1-\cos y)$ tends to $w^2/2$. The Jacobian is $1/(\sigma^2 a^2)$, proving the claimed asymptotic since $\sigma=O(a)$. Undoing the probability factor proves (29).

**A product of highest spaces.** Suppose a retained label $\gamma$ of area $al$ admits $D'$ independent highest vectors in $\operatorname{Sym}^l(\operatorname{Sym}^a V)$. If the binary rectangle in (29) has multiplicity $D''$, their rowwise sum admits at least
$$
                            D'D''/\binom{l+a+1}{a+1}                         \tag{31}
$$
independent highest vectors at rank $l+d$. Indeed choose bases with distinct leading monomials in a common monomial order on the symmetric algebra. Binary vectors on the first two coordinates are highest also in the whole space. Their products have leading monomials given by multiplication. Given such a monomial, its first factor is determined off the $a+1$ binary generators. On them the possible exponents of the first factor sum to at most $l$, giving the displayed denominator. Each distinct leading monomial supplies an independent vector. A further fixed one-row factor preserves independence by the domain property.

**Reduction.** If $\lambda_2/a^2$ stays bounded, shorten only the first row by $a(b-l)$, taking $l=C_1 a$ for a sufficiently large fixed integer $C_1\ge K$. Indeed the other upper rows total $O(a^2)$ and $|\beta|=o(a^2)$, so the shortened row is still the largest. The discarded one-row label is available by a pure power. If $\lambda_2/a^2\to\infty$ then $r=2$ by [the earlier product criterion](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at $r\ge3$. Take
$$
          t=\lfloor\lambda_2/a\rfloor-Ka,\qquad
                         h=\lfloor(\lambda_1-\lambda_2)/a\rfloor .
$$
Remove $at$ columns of height two and $ah$ of height one. The two retained parts are $Ka^2+O(a)$, the lower list is unchanged, and $l=b-2t-h\sim 2Ka$. In (29) use $d=2t\le b<a^2$. Equations (29) and (31) retain an extra factor $\exp(a\log(\lambda_2/a^2)-O(a))$ because $l=O(a)$.

In both reductions let $Y=\max(1,\lambda_2/a^2)$. For the retained target $Z_{l-r}\asymp Z$ by the zero padding, all upper scales exceed a fixed positive power of $a$, and $B_l/l\asymp P$. Thus (16), the binary gain when needed and the source multiset bound give
$$
 \begin{aligned}
      T&\ge D_{l-r}(\beta)\exp(a\log Y-p l\log Z-O(a)),\\
      S&\le D_{a-r}(\beta)\exp(a\log Y+O(a)).
 \end{aligned}                                                               \tag{32}
$$
For the second line the multiset parameter is $O(aY)$ and the lower area is $O(a^2)$. Each new coordinate in the lower Weyl product gives a factor at least $1+|\beta|/l\ge c Z$, by multiplying out the nonnegative terms. Hence the logarithmic gain after cancellation is at least
$$
                      ((1-p)l-a)\log Z-O(a)\longrightarrow\infty .
$$
This final contradiction proves (2) and thus (1).

**Limit of the argument.** The lower scale must diverge to make the repeated-content groups small relative to $B$. At bounded $Z$ the estimate permits a linear sum of deviations spread over a growing number of rows. For instance a block of order $a$ entries can differ from the median by one. Even at $Z\to\infty$ it does not address products smaller than every fixed inverse power $Z^{-p}$ with $p<1$. No conclusion for arbitrary labels follows from (1) or (2).
