# A lower bound after retaining the smaller upper differences

Research draft, 15 December 2026. Use [the symmetric harmonic algebra](../harmonic-products/Algebra.md) with fixed numbers $r,p\ge1$ of positive and deficit letters. Write $A$ and $E$ for the respective partitions, and $m_0/a\to1$ for the initial number of sites. Suppose
\[
      0\le d\le a,\qquad |A|-|E|=m_0 d,\qquad |E|\asymp a,\qquad
                  B=\prod_{i=2}^r(1+A_i/a)=o(a).
\]
If $d=1$ we use the following additional property, proved in the applications. On sequences with $A/a,E/a$ convergent, for any $N\to\infty$ with $N=o(a)$ there are harmonic multipliers leaving $n=N+O(1)$ sites, with residual partitions whose entries divided by $a$ have positive limits exactly at the original positive limiting entries. The new limits are independent of $N$, and entries originally $o(a)$ are unchanged.

**Proposition.** Define $L_0$ by
\[
 L_0 \prod_{i=2}^r \left(1+\min(A_iL_0/a,d+L_0)\right)
                     \prod_{j=1}^p(1+E_jL_0/a)=a.                 \tag{1}
\]
Then
\[
                    \liminf \frac{\log M_{m_0}^+(A,E)}{a/L_0}>0 .
\]
The saturation in the minimum is needed when the first few entries are much larger than those after them.

## 1. Scales and multipliers

Use the solution $L=L(C)$ with right side $Ca$ for a fixed $C\ge1$. The function is continuous strictly increasing from zero to infinity. At fixed $L$ the left side is $O_L(B)=o(a)$, hence $L\to\infty$. The first deficit is comparable to $a$, so $L=O_C(\sqrt a)$. Write
\[
   N=a/L,\qquad D=d+L,\qquad
     U_i=1+\min(A_i/N,D)\ (i>1),\qquad V_j=1+E_j/N .
\]
Thus $\prod_{i>1}U_i\prod_j V_j=C N$. We have $L_0\le L\le C L_0$, and each $U_i,V_j$ at $C$ is between its value at one and $C$ times that value.

At $C=1$ take limits of the ratios $U_i/D,1/U_i,1/V_j,E_j/a$, passing to subsequences. Include index one and all $i>1$ with positive limiting $U_i/D$ in the first group, of size $k$. This is an initial segment. It is unchanged at any fixed $C$ since $A_i L/(a(d+L))$ is nondecreasing in $L$ and can increase by a factor at most $C$. The positive lower bounds for this group's ratios for $i>1$ persist uniformly in $C$. Among later positive letters and all deficit letters retain as main the ones with limiting inverse scale strictly less than one. The remaining letters will be extra, with prescribed exponents $o(N)$. This division too is independent of the fixed $C$. The main inverse scales outside the first group have limits in $[0,h_*]$ for some $h_*<1$ independent of $C$.

Pass also to a fixed case $d=0$, $d=1$ or $d\ge2$ and take limits of $A/a$ in the bounded cases. At $d=0$ use the scalar generator to leave $\lfloor N\rfloor$ sites. At $d=1$ use the property in the statement. In both cases the first group consists precisely of the positive limiting entries of $A/a$, since $ND\sim a$. Write $\tilde A,\tilde E$ for the remaining partitions. Entries of $\tilde A/(ND)$ in the first group have positive limits, and $\tilde E/a\to\lambda$ with the same positive support as $\lim E/a$. All later upper entries and every $o(a)$ deficit are unchanged.

For $d\ge2$ put $\tilde E=E$ and choose $t$ by
\[
                        \sum_i\min(A_i,t)=Nd+|E|.
\]
Such $t$ exists since $N<m_0$, and $t\asymp ND$ because the sum is between $t$ and $rt$ for $t\le A_1$. For the list $\rho_i^0=(A_i-t)_+$ round its successive differences down to multiples of the common step $J=O_r(d)$ in [Algebra, Sections 3–4](../harmonic-products/Algebra.md). This gives a multiplier of weight $\rho$, leaving $n=m_0-|\rho|/d=N+O_r(1)$ sites. The residual $\tilde A=A-\rho$ is a partition with entries $\min(A_i,t)+O_r(d)$, exactly $A_i$ wherever $A_i\le t$. In particular all entries outside the first group are untouched. Inside, every entry divided by $ND$ has positive lower bound uniform in fixed $C$, since $d/(ND)\to0$ and $\min(A_1,t)=t$.

Consequently in all cases
\[
       M_{m_0}^+(A,E)\ge M_n^+(\tilde A,\tilde E),\qquad
              |\tilde A|-|\tilde E|=nd,\qquad n/N\to1.             \tag{2}
\]
On further subsequences put $\sigma=\lim d/D$, $\lambda=\lim\tilde E/a$ with $\lambda_1>0$, and
\[
             \lim \tilde A_{1:k}/(ND)=
                    X_*=(\sigma+(1-\sigma)|\lambda|)x.
\]
Here $x$ is a probability vector bounded in a compact subset of the open simplex, uniformly for all the possible subsequential limits at fixed $C\ge1$. When $k=1$ the simplex is a point. The entries after $k$ divided by $ND$ tend to zero. For $d=1$ use a modified deficit scale $V_j=1+a\lambda_j/N$ wherever $\lambda_j>0$. This changes the limiting mode density by a fixed positive factor. More precisely, with the modified scales set
\[
                C_*=\lim D^{k-1}\prod_{i>k}U_i\prod_j V_j/N .
\]
Take further subsequences for existence. Then $c_1 C\le C_*\le c_2 C$ for fixed positive constants independent of $C$, by the first-group bounds for $U_i/D$. All scale divisions made above persist.

## 2. The limiting problem

We give the modifications to [Variable scales](../unequal-deficits/Scales.md) in detail. For the site use $e^H/C_*$ and for the first group use $e^{v_i/D}$ with $\sum v_i=0$. For secondary main letters use $e^{w_j/R_j}$, where $R_j$ denotes either a later positive scale $U_i$ or a deficit scale $V_j$. For these coordinates take $h_j=\lim 1/R_j\le h_*<1$. Write $\lambda_j=0$ in the secondary positive directions, and retain the corresponding entries of $\lambda$ in the deficit directions. Thus $h_j\lambda_j=0$. The positive total in the first group at fixed secondary integer indices is $d$ plus the total deficit minus the sum on all later positive letters. At bounded scaled coordinates its ratio to $D$ tends to
\[
                        S(t)=\sigma+(1-\sigma)\sum_j\lambda_j t_j .
\]
Indeed all later positive scales are $o(D)$. The extra variables use exponent lists with no scaling in the local analytic expansion.

Let $\mu_h=h\sum_{l\ge0}\delta_{lh}$ for $h>0$ and Lebesgue measure for $h=0$, and $\mu=\bigotimes_j\mu_{h_j}$. At zero extra variables the limiting normalized log product is
\[
 \Phi=\int\frac{S(t)^{k-1}}{(k-1)!}\int_\Delta
       -C_*\log(1-e^{H+S(t)v\cdot u+w\cdot t}/C_*)\,du\,d\mu(t).    \tag{3}
\]
Use uniform probability on the simplex of $k$ parts and
\[
       H+\sigma\max v_i<\log C_*,
                  \qquad w_j+(1-\sigma)\lambda_j\max v_i<0 .
\]
Riemann convergence with derivatives follows as in Variable scales. The normalized count of the first-group compositions with nonnegative remaining total is bounded by a fixed polynomial in the scaled deficits. At negative total it is zero. The exponential estimate is unaffected by the later positive letters, since $R_j/D\to0$ there. At $k=1$ the first-group count is an indicator. Its possible limiting discontinuity at $S(t)=0$ has measure zero, since if $\sigma=0$ the first deficit has positive $\lambda$ and a continuous mesh limit. More explicitly one may discard a strip of width $\eta$ at that coordinate's origin, of normalized measure $O(\eta+1/V_1)$ on bounded boxes, then let $\eta\downarrow0$. This also handles any fixed extra powers. The limiting derivative at zero in any extra letter replaces the inner logarithmic integrand by the exponential, hence is strictly positive.

The desired main gradient is $(1,\Pi X_*,(1-h_j)_j)$ with $\Pi$ projection on the sum-zero hyperplane. At positive limiting deficits the modified scale at $d=1$ ensures that the requested normalized slope is still one. The support and boundary argument of [Variable scales, Section 3](../unequal-deficits/Scales.md) applies verbatim to (3), with $C_*$ in place of $C$. At $k=1$ omit the zero-dimensional hyperplane and use simplex volume one. The convex hull has interior in the remaining coordinates, and at a continuous boundary the integrand still fails to decay along the free coordinate. The compact parameter set can include the possible $x$ here since they stay in a compact subset of the open simplex. Thus for sufficiently large fixed $C$, every subsequent limit has an interior solution with
\[
            \Phi-H-v\cdot X_*-\sum_j w_j(1-h_j)+\log C_*
                        =\log C_*+O(1)>0 .                        \tag{4}
\]
This choice is made after the first subsequence at $C=1$ and before choosing the actual limits for that fixed $C$.

## 3. Angular estimates

Use the angular reduction of [Reduced](../harmonic-products/Reduced.md) with a pivot in the first positive group. Keep the site angle. Scale the first $k-1$ positive angle differences by $D$, and secondary angle differences or sums by $R_j$ respectively. Locally the change to imaginary displacements subtracts the mean of the first $k$ unscaled positive angles from all positive angles and adds it to all deficit angles and, multiplied by $d$, to the site angle. Its inverse is bounded in scaled coordinates since $R_j/D=O(1)$. The extra angles are independent arguments after this translation.

For exterior decay use exponent intervals from $\lceil R_j\rceil$ to $3\lceil R_j\rceil$ on all secondary main letters and zero on the extra letters. The total in the first group is at least a fixed positive multiple of $D$ on this box since $V_1\asymp L$ and the later positive scales are $o(D)$. In the first $k-1$ coordinates choose intervals $[\kappa D,2\kappa D]$ for sufficiently small fixed $\kappa>0$. The pivot fills the remaining degree. This gives order $N$ modes, each real monomial bounded below and away from the pole. Geometric summation and the bounded-angle box argument of Variable scales give the required exponential bound. This includes $k=1$ where only the secondary intervals and the site angle remain.

Use common coordinates on comparable scales within each alphabet as in [Many, Section 3](Many.md) and [Variable scales, Section 4](../unequal-deficits/Scales.md). The positive cross factors and the deficit cross factors are handled separately in their own ordered lists. For contractions between the first positive group and a deficit use the normalization of Variable scales. For a later main positive scale $U$ and main deficit scale $V$, normalize $1-e^{w_i/U+w_j/V}$ by $\min(U,V)$. This has strictly positive limit since both real $w$ coordinates are strictly negative and scale ratios can be taken to converge. Normalizations are independent of the tilt parameters. All shifted slopes at main ties are separated by inverse powers of $N$. When $k=1$ the first group has no slope differences to estimate.

Finally apply [Rare](../unequal-deficits/Rare.md) in the two alphabets as justified in Many, with the scaled Hessian from (3). It gives positivity with logarithm divided by $N$ tending to (4). By (2) and $L\le C L_0$ this rules out a subsequence violating the claimed lower bound.
