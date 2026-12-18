# A multiplicity gain with boundedly many rows and no bound on the lower sizes

Local proof draft, 13 December 2026. Characteristic zero. Independent review pending. This proof uses centered polynomials and a count of vector partitions. It is independent of the counting argument for site wedges in [Height.md](Height.md).

Let $2\le a<b$ and
\[
 \lambda=(L,W,\tau)\vdash ab,\qquad W=a+k,\quad k\ge1,\quad
 Z=\tau_1,\quad \ell(\tau)\le R-1 .
\]
Write $S=[s_\lambda] h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. For $\tau\ne\varnothing$ define $M$ by the unique positive solution of
\[
                          M=\prod_i(1+\tau_i/M).                  \tag{1}
\]
In particular $M\ge\sqrt Z$ and $M=O_R(Z^{(R-1)/R})$ for $Z\to\infty$. The latter bound follows by testing at a sufficiently large constant times $Z^{(R-1)/R}$.

**Theorem 3.** For each fixed $R\ge2$ there exist $c_R>0$ and $Z_R$ such that
\[
       Z\ge Z_R,\qquad 1\le k\le c_R M
           \quad\Longrightarrow\quad T-S\ge \exp(c_R M).         \tag{2}
\]
There is no bound on $b$ or on the ratios of the rows of $\tau$. For example, if all $R-1$ rows of $\tau$ are comparable to $a$, the permitted excess over $a$ in the second row is of order $a^{(R-1)/R}$. The constants here are not numerical.

The comparison is based on an extra letter in a symmetric algebra. That letter gives an exponential gain in the number of available monomials. It must also be shown that the gain survives highest-weight extraction, centering and the site degree cap. We first describe the representations for these steps.

## 1. The gain and loss on centered sites

Write $\rho=(W,\tau)$, $n=a+1$, and let $I_j(\eta)$ be the dimension of the space of symmetric translation-invariant highest polynomials of type $\eta$ on $j$ sites. We recall two arguments of [Degree-profiles.md](../degree-profiles/Degree-profiles.md). Put $D_n=I_n(\rho)-I_{n-1}(\rho)$. Then
\[
       T-S\ge D_n-
       \sum_{\substack{\rho/\eta\text{ horizontal}\\|\rho|-|\eta|\ge a+1}}
                                    I_{b-1}(\eta).                \tag{3}
\]
Indeed the centered unrestricted dimension is nondecreasing, by lifting power sums when a zero site is appended, as in Section 1 of Height. It bounds the source from above at $j=a$. At $j=b$ the site cap can be tested at one site by symmetry. In the sum-zero representation, split off the line of that site vector orthogonally, leaving the sum-zero representation on $b-1$ sites. A variation at the independent input moves along that line after centering. Thus all components of line degree above $a$ must vanish for the cap. By branching of the Schur module, the sum of dimensions of the possible projections of symmetric vectors is bounded by the sum in (3), because the complementary components are invariant under the permutations of the other $b-1$ sites. This proves (3).

We lower bound $D_n$ using polynomials on $n$ sites of positive degree at every site. A profile is a multiset of their positive degrees, with counts $m_d$ at degree $d$. Before centering, symmetric polynomials in this profile have character $\prod_d h_{m_d}[h_d]$. For a fixed total degree, the direct sum over the profiles whose **largest degree occurs at least $R+1$ times** injects by restriction to the sum-zero locus in $R$ letter coordinates. To verify this take a nonzero combination and choose the lexicographically smallest nonzero multidegree. By symmetry it is weakly increasing. Write $\alpha$ for its first $n-R-1$ entries. No other multidegree in the support has this prefix. Indeed it would have the same total in the last $R+1$ positions, which in the smallest multidegree are equal. If unequal, permuting the smallest of these entries to the first of the final positions would contradict minimality.

Substitute $t_i x_i$ at the first $n-R-1$ sites. Start the last $R+1$ at an arbitrary tuple of sum zero and subtract $\sum t_i x_i$ from the last site. In the coefficient of $t^\alpha$ only that chosen component with the final sites unshifted can occur, since the shift adds nonnegative exponents. Its vanishing for every centered last tuple would force it to vanish identically. In fact a generic tuple of $R+1$ vectors in dimension $R$ can be separately rescaled by nonzero scalars to sum to zero, and the component is multihomogeneous. This proves injectivity. All images vanish on appending a zero to centered inputs, so they lie in the restriction kernel. Consequently
\[
           D_n\ \ge\
     [s_\rho]\sum_{\substack{\sum m_d=n,\ \sum d m_d=|\rho|\\
                          m_{\max\{d:m_d>0\}}\ge R+1}}
                               \prod_{d\ge1} h_{m_d}[h_d].       \tag{4}
\]

## 2. Parameters for the vector partition count

To prove (2) it suffices to work on arbitrary sequences $Z\to\infty$, $k=o(M)$ and obtain, after passage to a subsequence, $T-S\ge \exp(c M)$ with a positive constant on that subsequence. Otherwise taking $Z_R=j,c_R=1/j$ in the negation would contradict this conclusion. In particular $k=o(Z)$ and $n\gtrsim Z$.

Pad $\tau$ to $R-1$ rows and pass to limits of $\tau_i/M$ in $[0,\infty]$. Let $p$ be the number of rows with positive limit, counting infinite limits. We have $1\le p\le R-1$ and $\sum_{i>p}\tau_i=o(M)$. In the rest of the proof constants may depend on these limiting ratios and $R$. In particular $\tau_p\ge c M$ for a fixed $c>0$.

Use the series
\[
 \mathcal P(X)=\prod_{\alpha\in\mathbb N^s,\ |\alpha|\ge1}
                        (1-X^\alpha)^{-1}
\]
in any specified number $s$ of variables. It counts multisets of nonzero vectors. For real arguments in $(0,1)$ the product converges. We use variables $x=(x_1,\ldots,x_p)$ and an extra variable $y$. Choose $0<y\le1/2$ small and $0<\delta\le1/8$ small, in that order, as specified below. Set $x_i=e^{-t_i}$ by requiring the mean of the $i$th total exponent in the distribution proportional to monomial weights in $\mathcal P(x,y)$ to be $(1-\delta)\tau_i$. Existence follows by minimizing
\[
       \log\mathcal P(e^{-t},y)+(1-\delta)\sum_{i\le p} t_i\tau_i .
\]
This tends to infinity at the boundary $t_i=0$ and as any $t_i\to\infty$. The Hessian is positive definite since the exponent covariances include independent singleton contributions. Therefore the minimum is unique. Symmetry and rearrangement give $x_1\ge\cdots\ge x_p$.

We record estimates uniform in the choices of small $y,\delta$. Write
\[
       B=\prod_{i\le p}(1-x_i)^{-1},\quad P_i=x_i/(1-x_i),
       \quad B_l=(1-y^l)^{-1}\prod_{i\le p}(1-x_i^l)^{-1},
       \quad P_{i,l}=x_i^l/(1-x_i^l).
\]
The mean and variance of the $i$th exponent are respectively
\[
                \sum_{l\ge1} B_l P_{i,l},
        \qquad \sum_{l\ge1} l B_l(P_{i,l}+2P_{i,l}^2).
\]
This follows by differentiating $\sum_{l\ge1}(B_l-1)/l$. They are respectively comparable to $B P_i$ and bounded above by $C B P_i(1+P_i)$. The corresponding estimates also hold for $y$ and $P_y=y/(1-y)$. For details, for the coordinate $v$ in question use
\[
  B_l/B_1\le\frac{1-v}{1-v^l}\le 1-v+1/l,\qquad
       P_{v,l}/P_v\le v^{(l-1)/2}/l .
\]
For the first inequality on the right write the ratio as $1-v+(1-v)v^l/(1-v^l)$ and use $1+\cdots+v^{l-1}\ge l v^{l-1}$. The second follows by the arithmetic-geometric mean inequality. These estimates directly bound the mean by summing the two series. For the variance one may instead use
\[
  \sum_{l\ge1} l P_{v,l}
       =\sum_{m\ge1}\frac{v^m}{(1-v^m)^2}
       \le \frac{v}{(1-v)^2}\sum_{m\ge1}\frac1{m^2}.
\]
For the square term $lB_l P_{v,l}^2$ the two displayed ratio bounds give a total at most $C B_1 P_v^2$. The mean lower bound is its $l=1$ term.

In particular
\[
   B\asymp M,\qquad P_i\asymp\tau_i/M,\qquad
   x_p\gtrsim1,\qquad t_i\asymp M/\tau_i .                        \tag{5}
\]
Indeed $B=\prod(1+P_i)$ is comparable to $\prod_{i\le p}(1+\tau_i/B)$, whose value at $B=M$ is comparable to $M$ by (1). Monotonicity gives the comparison. The bounds on $t_i$ follow since all $P_i$ are bounded below. Choose $y$ fixed small enough that $y<x_p$ uniformly and that the mean of the last exponent is less than $\tau_p/8$ and $B/16$.

## 3. The upper bound for the lost space

Each $\eta$ in (3) contains $\tau$ row by row by horizontal interlacing and $|\eta|-|\tau|\le k-1$. Thus there are at most $(k+1)^R$ possibilities. Since the unrestricted centered space embeds in the uncentered one, $I_j(\eta)$ is at most the vector partition count of weight $\eta$ in $R$ variables. Indeed multisets of monomials are a basis before centering, and discarding the zero monomials from a multiset of prescribed cardinality is injective. The highest multiplicity is bounded by this weight multiplicity.

Put $X_*=\prod_{i\le p} x_i^{\tau_i}$. Evaluate the vector partition product in the first $p$ arguments at $x$ and the other $R-p$ arguments at a fixed small $\theta>0$. The change in its logarithm from $\log\mathcal P(x)$ is bounded by $C_R B\theta$ for $\theta\le1/2$, by summing
$B((1-\theta^l)^{-(R-p)}-1)/l$. All exponents beyond the first $p$ have total $o(M)$ and the increases in the first $p$ are also $o(M)$. Choose $\theta$ so that $C_R\theta<y/8$. Since $\log(k+1)=o(M)$ this proves
\[
   \sum_{\eta\ {\rm in}\ (3)} I_{b-1}(\eta)
         \le X_*^{-1} \mathcal P(x)\exp(yB/8+o(B)).               \tag{6}
\]

## 4. The extra variable and highest weights

Let $\mathcal P_2(x,y)$ denote the product on $p+1$ variables with each vector required to have total degree at least two. The logarithmic expansion of the full product shows
\[
             \log \mathcal P_2(x,y)
                  \ge\log\mathcal P(x)+ yB-O(\log Z).             \tag{7}
\]
Indeed the $l=1$ increment is $By/(1-y)$ and the other increments are positive. Discarding the singleton variables costs at most $O(\log Z)$ by (5).

Fix $q=R+1$ and $J=8qR$. We use a small constant $c_1>0$, for example $1/(100J)$, and let $D=\lfloor c_1\delta Z\rfloor$. Multisets of monomials under $\mathcal P_2(x,y)$ have independent geometric counts, one for each allowed vector $\alpha$, with ratio $(x,y)^\alpha$. The following events hold jointly with probability $1-o(1)$.

1. Every monomial has degree at most $D$.
2. The number $m$ of monomials with multiplicity satisfies $B/2\le m\le M\log^2 Z$.
3. The total weight $\beta$ satisfies
\[
                (1-2\delta)\tau_i\le\beta_i\le(1-\delta/2)\tau_i
                         \qquad (1\le i\le p).
\]

For the first assertion there are at most $(l+1)^R$ vectors of degree $l$, each present with probability at most $\exp(-cMl/Z)$ since $t_1\gtrsim M/Z$ and $y<x_p$. Their sum above $D$ tends to zero. For the second assertion the number of distinct occupied vectors has mean at least $B-O_R(1)$ by summing the ratios and variance at most its mean. For the upper bound on $m$ its expectation is at most $\sum_{l\ge1}(B_l-1)$. For $l\le1/t_1$, $B_l\le C B(1-x_1+1/l)$, giving $O(B\log Z)$. For larger $l$ we have $B_l-1\le C_R e^{-l t_1}$, giving $O(1/t_1)=O(B)$ since $M\ge\sqrt Z$. Markov's inequality suffices. For the last assertion removing the singleton changes the $i$th mean by $P_i=O(\tau_i/B)$ and decreases the variance. The variance estimate of Section 2 is $O(\tau_i^2/B)$. Apply Chebyshev's inequality at fixed $\delta$.

Consider the finite-dimensional representation on $p+1$ letters given by all profiles with monomial degrees in $[2,D]$ and $B/2\le m\le M\log^2 Z$. Its character is the corresponding sum of products of $h_{m_d}[h_d]$. By the preceding paragraph its monomials satisfying the bounds in item 3 have combined evaluation at least $(1-o(1))\mathcal P_2(x,y)$.

We claim that after retaining only those irreducible summands of highest weight $\mu$ with
\[
   \mu_i\le (1-\delta/2)\tau_i\ (i\le p),\qquad
             \mu_{p+1}\le \min(B/4,\tau_p/2),                    \tag{8}
\]
the same assertion holds. To see this, first use the full product $\mathcal P(x,y)$. The probability that its weight fails any upper bound in (8) is at most $C\exp(-c_\delta B)$. For the first $p$ coordinates use an exponential tilt replacing $t_i$ by $t_i-s$ for $s=\epsilon t_i$, with small fixed $\epsilon>0$. Along this segment the corresponding $P_i$ and $B$ stay within constant factors of their original values by (5). Hence the logarithm of the moment generating function, after subtracting its linear term, is at most
\[
                       C s^2 B P_i(1+P_i)\le C' \epsilon^2 B .
\]
The scaled excess over the mean is at least $s\delta\tau_i/2\gtrsim\epsilon\delta B$, so taking $\epsilon$ sufficiently small proves the bound. For $y$ the same calculation uses a small constant $s>0$ and the fixed positive margin of order $B$ from Section 2.

Every rejected summand has its own highest weight as a monomial, counted once per copy. Its dimension is polynomially bounded in $Z$ by the Weyl dimension formula in bounded rank, since its degree is at most $D M\log^2 Z$. Each of its weights evaluates to at most the highest monomial at the ordered argument $x_1\ge\cdots\ge x_p\ge y$. This follows by subtracting positive roots from the highest weight. The total evaluation of all rejected summands is therefore at most a polynomial times $\mathcal P(x,y)\exp(-c_\delta B)$. The ratio $\mathcal P(x,y)/\mathcal P_2(x,y)$ is itself polynomial in $Z$, so the rejected mass is negligible. This proves the claim.

For the retained monomials satisfying item 3 the individual evaluations are bounded by
\[
             X_*\exp\left(2\delta\sum_{i\le p}t_i\tau_i\right)
                      \le X_* \exp(C\delta B).
\]
The constant is uniform for $\delta\le1/8$ by (5). Choose $\delta$ fixed small enough that $C\delta\le y/8$. By (7), dividing out this upper bound, the maximum dimension of one summand and the polynomial number of possibilities for $(m,\mu)$, some fixed pair satisfying (8) has at least
\[
                       X_*^{-1}\mathcal P(x)
                             \exp(7yB/8-o(B))                   \tag{9}
\]
copies over all the retained profiles with that $m$. Moreover this pair can be required to contain a weight satisfying item 3, by counting only copies contributing such a weight. Its exact multiplicities remain unchanged on increasing the number of letters to $R$, by specialization of Schur functions.

## 5. Completing to the requested shape

We now use $J$ further sites of large degree and $n-m-J$ sites of degree one. The latter count is positive eventually since $M\log^2 Z=o(Z)$ and $n\gtrsim Z$. We seek a partition $\xi$ of size
\[
                 |\xi|=|\tau|+k-1+m+J
\]
with $\mu\subseteq\xi$ and $\rho/\xi$ a horizontal strip. Set $\tau_0=W$ and $\tau_R=0$. For horizontal interlacing we need $\tau_i\le\xi_i\le\tau_{i-1}$ for $1\le i\le R$. The bounds in (8) give $\mu_i\le\tau_i$ except possibly at $i=p+1$, where $\mu_{p+1}\le\tau_p$ and $\mu_{p+1}\le B/4\le m$. Thus the sum of the lower endpoints $\max(\tau_i,\mu_i)$ is at most $|\tau|+m$ and the sum of the upper endpoints is $|\rho|$. All intermediate sizes are possible because the row intervals force dominance independently. This proves existence.

Let $F=|\xi|-|\mu|$. Since $\mu$ contains a weight from item 3, its size is at least $(1-2\delta)\sum_{i\le p}\tau_i$. By (8) the size is at most $(1-\delta/2)\sum_{i\le p}\tau_i+B/4$. Consequently for all sufficiently large $Z$,
\[
                         \delta Z/2\le F\le 3\delta R Z .
\]
Here the lower bound uses $m\ge B/2$. We may choose $J$ positive integers of sum $F$, all greater than $D$, with the largest occurring exactly $q=R+1$ times and all others distinct. We may arrange that after combining the largest $q$ into one part every part is at most $F/R$. For an explicit choice set $v=\lfloor F/J\rfloor$, take $v+2J$ repeated $q$ times, and use $v-1,\ldots,v-(J-q)$ as the other parts before adjustment. Their total is below $F$ since $(J-q)(J-q+1)/2>2Jq$. Add the shortfall, which is $O(J^2)$, to the repeated block by increasing all $q$ entries equally by the quotient upon division by $q$. Add the remainder to the single entry $v-1$. This preserves distinctness among the single entries and keeps them below the repeated maximum. All parts are $F/J+O_R(1)$, so the required bounds follow from $J=8qR$ and the choice of $D$.

Each of the corresponding profile characters contains the product of the single-row characters of the combined degrees. For the repeated maximum $d$ this uses the top row $h_{qd}$ in $h_q[h_d]$ by multiplication. This product adds the desired skew diagram $\xi/\mu$ by Pieri. Indeed some Schur label $\gamma$ of size $F$ and length at most $R$ occurs in $s_{\xi/\mu}$, since the skew Schur function is nonzero on $R$ letters by filling each row with its index. Every such $\gamma$ dominates the sorted list of combined degrees since its first $j\le R$ entries have sum at least $jF/R$. Thus the product of the single-row characters contains $s_\gamma$ by the tableau criterion for Kostka numbers, and the Littlewood–Richardson rule gives the required occurrence. Equivalently the corresponding sequence of horizontal strips exists. Finally $h_{n-m-J}$ adds $\rho/\xi$ by horizontal Pieri, since $|\rho|-|\xi|=n-m-J$.

The padding is common to every copy in (9) and uses degrees disjoint from $[2,D]$. Distinct original profiles stay distinct. The repeated maximum ensures (4) applies simultaneously to them all, so (9) is a lower bound on $D_n$. Comparison with (6) proves (2) by (3), since $B\asymp M\to\infty$. This finishes the proof.
