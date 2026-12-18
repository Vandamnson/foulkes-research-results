# Balanced weights and the ordinary Foulkes comparison

Research draft, 14 December 2026. Independent review and formal verification pending. No priority claim. We work in characteristic zero. All the estimates concern individual partitions.

Write $D_n(\lambda)=\dim\mathbf S_\lambda(\mathbb C^n)$. Suppose $|\lambda|=nd$ and $\ell(\lambda)\le n$. The weight space of content $(d^n)$ has dimension $K_n(\lambda)$ and the permutations of the coordinates act on it with character $\chi_n$. By Cauchy, taking the balanced multidegree in $n$ slots and then taking invariants gives
\[
 M_n(\lambda)=[s_\lambda]h_n[h_d]
                        =\frac1{n!}\sum_{\pi\in S_n}\chi_n(\pi).
\]
Thus $K_n$ is the multiplicity before imposing the symmetry among the slots.

**Theorem 1.** Fix $C,c>0$. With the notation of [Flow.md](Flow.md), assume
\[
                \lambda_1\le C n^{1.001},\qquad R\ge c n^{2.999}.    \tag{1}
\]
Uniformly for sufficiently large $n$,
\[
 \left|\log\frac{K_n}{D_n}+\frac n2\log(2\pi v_n)\right|=O(n^{0.990}),
 \qquad
           \sum_{\pi\ne1}|\chi_n(\pi)|\le K_n \exp(-n^{0.995}).       \tag{2}
\]
In particular $M_n=(1+O(\exp(-n^{0.995})))K_n/n!$. The trace estimate also applies to all other outer Schur functors by character averaging.

**Theorem 2.** Let $a<b$, $\ell(\lambda)\le a$, $|\lambda|=ab$. Fix $C,c>0$. Assume
\[
       \lambda_1\le C a^{1.001},\qquad
                   \sum_{i=1}^{b}|\lambda_i-a|\ge c b^{1.999}.      \tag{3}
\]
Pad by zeros in this sum. For all sufficiently large $a$ we have
\[
 [s_\lambda]h_b[h_a]\ \ge\
    \exp\big(a^{0.998}(b-a)\big)\,[s_\lambda]h_a[h_b],
                    \qquad [s_\lambda]h_b[h_a]>0.                   \tag{4}
\]
For instance (3) applies to all shapes of width $O(a)$ with $b-a\ge c' a^{0.999}$, or at any positive gap if the indicated distance is large enough. It also applies at the adjacent gap to rectangular shapes of height bounded between fixed positive fractions of $a$ and width determined by the area. No regularity or spacing of the rows is required. The part of the ordinary conjecture outside this range remains open here.

## 1. Fourier inversion for the trace

Let $Z$ be diagonal with independent uniform unit complex entries. Then, writing $P_\pi$ for the permutation matrix, 
\[
             \frac{\chi_n(\pi)}{D_n}
                     =\mathbb E_Z(\det Z)^{-d}\phi(ZP_\pi).        \tag{5}
\]
Indeed the torus average projects to the prescribed weight. The case $\pi=1$ gives $K_n/D_n$. Write $k$ for the support size of $\pi$ and $E=E(ZP_\pi)=n-|\operatorname{tr}(ZP_\pi)|^2/n$. Since only the fixed coordinates enter the trace, $E\ge k$.

In the region $E\ge n^{0.02}$, (1) of Flow gives the upper bound $\exp(-c_1 n^{1.016})$ for the absolute integrand. This is negligible even after summing over all $n!$ permutations and dividing by the lower estimate for $K_n/D_n$ in [Branching.md](Branching.md), applicable since $c_2n^{0.999}\le v_n\le C_2 n^{1.002}$. All constants in this note may depend on the two constants in (1).

## 2. A few exceptional phases

Suppose now $E<n^{0.02}$. Put $\zeta=\operatorname{tr}(ZP_\pi)/|\operatorname{tr}(ZP_\pi)|$. On the fixed coordinates we have
\[
                   \sum_{\pi(i)=i}|Z_{ii}-\zeta|^2\le 2E.
\]
Discard the fixed coordinates whose angular distance from $\zeta$ is greater than $\delta=n^{-0.04}$. There are $r=O(n^{0.1})$ of them. Keep all $k$ moved coordinates. Write $m=n-r$ and $p=m-k$.

Removing the exceptional coordinates costs no factor at the level of the normalized character. Indeed by repeated branching its absolute value is bounded by a convex combination of absolute normalized characters of $\mathrm{GL}_m$ on the remaining unitary. The nonnegative weights are obtained from dimensions of the smaller representations divided by $D_n$ along paths, since every removed scalar has modulus one. For every resulting label $\mu$,
\[
 \mu_1\le\lambda_1,\quad R_m(\mu)\ge c_3 n^{2.999},\qquad
                    |v_m(\mu)-v_n(\lambda)|=O(r n^{0.002}).        \tag{6}
\]
In fact a single interlacing step decreases total size by at most $\lambda_1$. The change in the uncentered sum of squares is $O(\lambda_1^2)$, by padding the smaller label with a zero and comparing componentwise. The change in the square of total size divided by the current dimension is also $O(\lambda_1^2)$, and that of $R$ is $O(n\lambda_1)$ by its linear formula. The change of denominator in $v$ costs $O(n^{0.002})$ per step. These estimates prove (6), including uniformity over all branching paths.

Unwrap the $p$ remaining fixed phases in the short arc and subtract their arithmetic mean. This is multiplication of the whole matrix by a scalar, immaterial in absolute value. The resulting matrix has the form $e^{i\Theta}T$ with $\Theta$ diagonal and traceless, supported on the $p$ fixed positions, $\|\Theta\|\le 2\delta$. The unitary $T$ is identity on these positions and has trace zero on the $k$ moved coordinates. Hence $\operatorname{rank}(T-I)\le k$ and $E_m(T)\ge k$.

Use (2) of Flow in dimension $m$ with (6). The cost $O(n W^2 k\delta)=O(n^{0.962}k)$ is absorbed by the negative term of order $n^{0.996}k$. The error coefficient $O(nW^3\delta)=O(n^{0.963})$ multiplying $\operatorname{tr}\Theta^2$ is $O(n^{-0.036})$ relative to $v_n$. Uniformly over the discarded phases and over all the smaller labels we therefore have
\[
       |\phi(ZP_\pi)|\le
               \exp\left(-\frac{h}{2}\operatorname{tr}\Theta^2
                         -c_4 n^{0.996}k\right),
       \qquad h=v_n(1-C_4 n^{-0.036}).                             \tag{7}
\]

## 3. The volume of the remaining angles

For a given discarded set use one retained fixed phase as origin and principal differences $x_1,\ldots,x_{p-1}$ from it. In the short arc
\[
                   \operatorname{tr}\Theta^2
                         =\sum_i x_i^2-\frac{(\sum_i x_i)^2}{p}.
\]
The density of these differences before restriction is $(2\pi)^{-(p-1)}$. Extend their integral in (7) to $\mathbb R^{p-1}$ and integrate the other coordinates with total measure at most one. The quadratic form has determinant $1/p$. Thus the cost is at most
\[
               \sqrt p\,(2\pi h)^{-(p-1)/2} e^{-c_4 n^{0.996}k}.
\]
There are at most $\exp(O(n^{0.1}\log n))$ possible discarded sets. Since $p=n-O(n^{0.1})$ and $v_n$ is polynomially bounded, the integral over $E<n^{0.02}$ is at most
\[
              (2\pi v_n)^{-n/2}
                        \exp(O(n^{0.964})-c_4n^{0.996}k).          \tag{8}
\]
This upper bound at $\pi=1$ and the lower bound of Branching prove the first part of (2). For $\pi\ne1$, sum (8) over at most $n^k$ permutations of each support size and use the same lower bound. Include the negligible region of Section 1 to obtain the second part of (2).

## 4. Changing the number of slots

For (3) we have $b\le\lambda_1\le C a^{1.001}$. Also
\[
        2R_b=\sum_{i,j}|\lambda_i-\lambda_j|
               \ \ge\ b\sum_i|\lambda_i-a|.
\]
Thus Theorem 1 applies at $n=b$. In particular the target is positive for sufficiently large $a$. Write $q=b-a$.

The Weyl dimension formula gives
\[
 \log(D_b/D_a)=
 \sum_{j=a+1}^b\sum_{i=1}^a\log(1+\lambda_i/(j-i))
                  \ge q\,\frac{ab}{b+\lambda_1}
                  \ge c_5 q\,a^{0.999}.                           \tag{9}
\]
For $q\ge a^{0.02}$ use $[s_\lambda]h_a[h_b]\le D_a$ and the target estimate $\log M_b\ge\log D_b-O(b\log b)$. The error is $o(q a^{0.999})$ because $b=a+q$. This proves (4) in the indicated range.

For $q<a^{0.02}$, $R_a=R_b-qab$ satisfies the lower bound of (1) with a smaller constant. Thus Theorem 1 also applies at $a$. On padding by $q$ zeros, $|v_b-v_a|=O(q a^{0.002})$ by the same calculation as in (6). Consequently
\[
 \left| b\log(2\pi v_b)-a\log(2\pi v_a)\right|
                  =O(q\log a+q a^{0.003}).
\]
The logarithm of $b!/a!$ is $O(q\log a)$. Both costs and the two errors $O(a^{0.990})$ from (2) are $o(q a^{0.999})$. Using (9) gives (4).

