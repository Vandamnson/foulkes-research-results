# A uniform estimate after fixing the first power sum

This is the character estimate used in [the multiplicity argument](Proof.md). Work over the complex numbers. It extends the inverse moment calculation in [the earlier study of cycle sums](../cycle-sums/Cycles.md#6-an-exact-coefficient-integral). We will need a log bound on a whole disk of coefficients, including all the angles in the subsequent coefficient integral.

## 1. The functional

For $\gamma\vdash D$ put $h=\max(\gamma_1,\ell(\gamma))$. For a partition $\rho$ with parts at least two, $b=|\rho|$, use power sums $P_j$ and write $P_\rho=\prod_{l\in\rho}P_l$. Define a **linear** functional by
$$
    \mathcal X_\gamma(P_\rho)=
       \begin{cases}
       \chi^\gamma(\rho,1^{D-b})/f^\gamma,&b\le D,\\
       0,&b>D ,
       \end{cases}
$$
where $f^\gamma=\chi^\gamma(1^D)$. In particular $\mathcal X_\gamma(1)=1$. The character formula for the Schur coefficient in ordinary power sums reads
$$
       [s_\gamma]F(p_1,p_2,\ldots)
         = f^\gamma [y^D]\mathcal X_\gamma F(y,y^2P_2,y^3P_3,\ldots).             \tag{1}
$$
The first power sum has become a single variable $y$. All other cycles will be estimated **after** this substitution.

**Lemma 1.** Let $a\to\infty$, $0<\sigma\le1/10$, $a^\sigma\ge(\log a)^{10^{23}}$ and
$$
     a^{1-\sigma/10}\le D\le a(\log a)^{10},\qquad h\le a^{1-\sigma}.
$$
For arbitrary complex coefficients on partitions with parts at least two put
$$
      B=\sum_{2\le|\rho|\le D} b_\rho P_\rho,\qquad
      \sum_{|\rho|=l}|b_\rho|\le a\left(a^{\sigma/1000}D/a\right)^l .           \tag{2}
$$
Uniformly on this domain, for all sufficiently large $a$,
$$
               \mathcal X_\gamma(e^B)=\exp E,\qquad
                           |E|\le D a^{-\sigma/10}.                           \tag{3}
$$
Here $E$ is holomorphic continued from zero and real for real arrays. The exponential inside the functional may be truncated through total degree $D$.

### 1.1. A polynomial with falling factorials

Define
$$
     Z(v)=\frac{D!}{f^\gamma}[s_\gamma]\exp\left(
                  p_1+\sum b_\rho(v/D)^{|\rho|}p_\rho\right).
$$
This is a polynomial of degree at most $D$. For $|v|\le a^{\sigma/100}$ we claim that
$$
                    Z(v)=e^{J(v)},\qquad |J(v)|\le D a^{-\sigma/6}.            \tag{4}
$$
We detail the quantitative variant of [the distinguished label argument](../fixed-sites/Marks.md#2-an-analytic-estimate-with-two-sets-of-labels), since a bound with just a fixed coefficient constant would not suffice here.

Take one color and scale $a$, with $u=\max(1,D/a)$, $U=8u$. The coefficient on a block of size $l$ in that argument is $a^{1-l}c_\rho$, so that
$$
       \sum_{|\rho|=l}|c_\rho|\le a^{\sigma l/80}.
$$
Use $\tau=a^{-\sigma/8}$ as the weight of each moving position and $\alpha=a^{-\sigma/3}$ for the fraction at which to use the diagonal hook bound. We recall the proof with these values.

On a subset $A$ of the $D$ labels take the central element $Z_A$ summing over unordered disjoint blocks, with unused letters fixed. Each block of $l$ specified labels has weight $a^{1-l} c_\rho l!$ times the class average for $\rho$, summed over the types. On the full Specht module its scalar at the full set is $Z(v)$ by the exponential product rule. For a permutation pattern $\pi$ on $j$ named positions, possibly including in addition a specified label $i$ outside $A$, put
$$
       M_\pi(A)=\sum_{\phi:[j]\hookrightarrow A}
                         \pi_\phi Z_{A\setminus{\rm im}\phi}Z_A^{-1},
$$
with $\pi_\phi$ moving the chosen labels and the specified one as prescribed. The induction uses single deletion inverse ratios of norm at most two in a unitary realization. We need
$$
                         \|M_\pi(A)\|\le (Ua)^j\tau^{v(\pi)},                 \tag{5}
$$
where $v(\pi)$ counts all moved positions.

Given the inverse bounds through a subset size, let $K$ be the maximum of one and the ratios in (5) through that size. A named fixed letter may first be given its image and the resulting deletion ratio restored on the right, costing at most $2uK/U$. With no specified label one ordinary letter may likewise be made specified at the same cost. A fixed specified letter can be omitted. Thus a ratio greater than one attaining $K$ would have a moving specified letter and no fixed positions.

If $j\ge\alpha a$, condition on the image sets of the cycle through $i$ and the other cycles. Their class averages act on disjoint sets. A uniformly ordered cycle through $i$ gives the full cycle average on its set. The [diagonal hook bound](../fixed-sites/Marks.md#1-a-bound-from-diagonal-hooks) on each restricted constituent bounds the product by $(2C_1 h/(j+1))^{(j+1)/2}$ by entropy. The other factors cost at most $2^j(ua)^j$. Since $h/(\alpha a\tau^2)\to0$, this excludes the maximum.

For $j<\alpha a$ delete the predecessor of $i$ from $\pi$ and multiply the shorter sum on the left by $\sum_{b\in A}(i\,b)$. The unused case recovers the original pattern. The transposition may instead hit a named position or a block. In the latter case it splices a cycle of length $d$ of that block into the specified cycle, with multiplier $a^{1-l}d c_\rho$ per such cycle. This is exactly [the recurrence (6)](../fixed-sites/Marks.md#22-a-maximum-argument). Its normalized bound divided by $K$ is at most
$$
      \frac h{Ua\tau^2}
       +\frac{\alpha}{U\tau}+\frac2{Ua\tau^3}
       +\sum_{l\ge2}l a^{\sigma l/80}(U\tau)^{l-1}=o(1).
$$
Here the first term uses the content bound for the transposition sum. Except at the neighbors of $i$ a collision loses at most one moving position relative to $\pi$, and the at most two other collisions lose at most three. No block has a fixed point. This proves (5).

To extend the inverse bounds, insert one new letter. If it lies in a block the same counting and (5) bound the change of $Z_{A\cup\{i\}} Z_A^{-1}$ from the identity by
$$
             \sum_{l\ge2} l a^{\sigma l/80} U^{l-1}\tau^l
                                  \le a^{-\sigma/5}
$$
eventually. Start with the empty set of scalar one. Multiplying the edge ratios on any branching path and taking the logs near one proves (4). All estimates allow complex coefficients throughout the indicated domains.

## 2. Removing the falling factorials

With $Z(v)=\sum_{l=0}^D z_l v^l$, the scalar sought is
$$
             \mathcal X_\gamma(e^B)
                =\int_0^\infty Z(D/t)\frac{e^{-t}t^D}{D!}\,dt .               \tag{6}
$$
Indeed $z_l$ includes $(D)_{\downarrow l}/D^l$ times the corresponding term in the functional. The inverse gamma moment cancels this factor even at $l=D$.

Write $x=t/D$. The integral outside $[1/2,2]$ in $x$ has absolute value $O(e^{-cD})$. To see this, (4) and Cauchy's estimate give $|z_l|\le\exp(Da^{-\sigma/6})a^{-\sigma l/100}$. The inverse moment over the full interval is at most $e^l$, since the geometric mean of the largest $l$ factors in $D!$ is at least $D/e$. This suffices for $l>D/5$. For the other terms the relative outside mass after multiplication is that of a gamma variable of shape $D-l+1$. It is exponentially small by applying Markov's inequality to the positive and negative exponential moments $(1-s)^{-(D-l+1)}$ at fixed small $|s|$.

On $[1/2,2]$ cancel the constant factors in (6) against the same integral at the zero array. Put
$$
             L(x)=\log x-x+1+D^{-1}J(1/x).
$$
This is an analytic perturbation of size $O(a^{-\sigma/6})$ on a fixed complex neighborhood. Its stationary point $x_*$ near one is holomorphic in the coefficients and $x_*=1+O(a^{-\sigma/6})$ by the simple zero of the unperturbed derivative and Rouché's theorem. Shift the interval by $\mathrm i\Im x_*$, including the short joining segments at its ends. The end segments are exponentially negligible. On the shifted interval the real part has second derivative bounded above by a strictly negative constant by Cauchy's estimate. Thus outside $|x-x_*|\le D^{-2/5}$ the contribution relative to $e^{DL(x_*)}$ is $O(\exp(-c D^{1/5}))$. Inside, the cubic remainder in the exponent is $O(D^{-1/5})$. Integrating the complex Gaussian and dividing by the unperturbed value yields
$$
        \mathcal X_\gamma(e^B)
              =\frac{\exp(D L(x_*))}{\sqrt{-L''(x_*)}}(1+O(D^{-1/5})).
$$
The omitted ends in (6) are still negligible since $D|L(x_*)|=o(D)$. Take the square root and the log of the relative factor near one. All factors have the required analytic continuation and $D|L(x_*)|=O(Da^{-\sigma/6})$, proving (3). $\square$
