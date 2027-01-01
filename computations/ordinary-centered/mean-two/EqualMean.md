# Ordinary Foulkes for tails of mean two

Research draft over the complex numbers. This argument uses the [general occupied calculation](GeneralRow.md), its [binary comparison](GeneralPair.md), the earlier [two-moment theorem](../rank-compensation/Proof.md) and the exact checks given here.

**Theorem.** Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$. If $p=|\nu|\le2m$, $m=\ell(\nu)$, then
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].                \tag{1}
$$
This includes partitions of length two by Hermite reciprocity. For a nonempty tail, the condition is that its number of ones is at least the total number of cells to the right of its first two columns.

## 1. Setup

It remains to treat $p=2m$ and $q=\nu_1\ge5$. Keep the notation of [GeneralRow](GeneralRow.md#1-statement-and-notation). Thus $\rho=\nu-(1^m)$ has size $R=m$, $s=m+1+r$ with $1\le r\le m-1$, and $L=m+2$. Set
$$
     j=m-\rho_1=m-q+1,\qquad k=\ell(\rho),\qquad
     f=m-k=N=\sum_i(\nu_i-2)_+\ge q-2 .
$$
In particular $k\le j+1$ and $m\ge4$.

The reduction (4) of GeneralRow still holds, including $m=q-1$. Indeed $q\le L-1$, and deleting the first part at any positive shuffle with $t<m$ in the correction list gives at most $2m+q-2$ cells, fewer than the required $2(m+1)+f$. Thus only $(t,h)=(m,0)$ can survive. Again we take $b>a\ge L$ and need only compare $G(a,b-s)P_{s,a}$ with $G(b,a-s)P_{s,b}$ for $L\le s\le \min(a,p)$.

For $r\ge2$ condition (2) of GeneralRow holds. Use its decomposition (10) and compare the relations (11) as in its final section. At $m=4$ the binary calculation still applies. For $r=2$ one has $B=s-M+1\le5$ in the notation of GeneralPair, so $K=2B-6\le B$ and both terms are separately genuine. For $r=3$ one has $M=4$, $B=5$, $K=8$ and the product estimate there for $r\ge3$ requires only $n\ge5$, $M-1\le n-2$, both satisfied. For $r=1$ we give a different free decomposition in Section 2. At every $s$ denote the resulting free generators of shift $s-t$ by $W_t$, $0\le t\le s-2$. Thus at $r\ge2$ we use just $W_t=F_{s,s-t}$ of GeneralRow, since the separate relation comparison already pays (11).

The [adjacent theorem](../adjacent-twists/Proof.md#1-the-result) and the other gap arguments of GeneralRow now leave only
$$
 b=a+1,\qquad A=B,\qquad
       s=a-1\quad\text{or}\quad s=a-2\in\{5,7,9\}.
$$
In particular $m+3\le a\le2m+1$, since $s\le 2m$. For $4\le m\le8$ we use the finite check in Section 5. For $m\ge9$ only $s=a-1$ remains, $s\ge11$.

We use the following [scalar criterion](../rank-compensation/Proof.md#4-the-binary-estimate). For a list of binary characters $W_t$ put
$$
  \mathscr R=\sum_t\dim W_t,\qquad
  \mathscr T=\sum_t t\dim W_t,\qquad
  \mathscr J=\sum_{t,i}\big(i(i+2)+3st^2\big)(i+1)[U_i]W_t .
$$
At $s=a-1\ge11$ and $p$ even, if all $W_t$ are genuine it suffices for their aggregate scalar comparison that
$$
                 12s^2(\mathscr T-2\mathscr R)\ge\mathscr J.                 \tag{2}
$$
Indeed use Lemma 3 there, with parity $s(s-t)-p\equiv s(t+1)\bmod2$, and include the zero twist on the right of that lower bound, which only decreases it.

## 2. A free decomposition at the minimal site count

Here $s=L=m+2$. For $c\ge L$, $P_{s,c}=K_{s,c}$ by [the correction identity](../third-width-transfer/Proof.md#5-the-exact-formula) since $s-M\le m$ at each starting degree $M\ge2$. Remove a determinant from the full label as in [the hook endpoint](GeneralRow.md#61-the-hook-at-the-lower-endpoint). This gives the transverse $\rho$ shear kernel on **alternating** sites of degree $c-1$, preserving the binary special linear character. Use this alternating kernel at all $c\ge1$, with $X$ of dimension $k$.

Its positive shear cohomology vanishes. Indeed apply the shuffle formula in GeneralRow with $\rho$ in place of $\nu$, using $k$ transverse positions and total size $s(c-1)$. For a positive shuffle with first position fixed, deleting the first entry of the full label leaves size at most $m+q-3$. In the exterior power this size must be at least $2s-2-(k+1)=2m+1-k$. Of the $s$ distinct monomials at most one costs zero letters outside the first coordinate, and at most $k+1$ cost one. The two bounds conflict since $q\le m-k+2$.

If the first position moves, the first part is $q-3$. The two selected entries are at most $q-3$, and both displacements are positive. Hence
$$
                     s(c-1)\le m+2(q-3)-2\le3m-6 .
$$
This excludes $c\ge4$. At $c=3$ the bound needs $2q\ge m+12$, but in a product of distinct quadratic monomials a fixed coordinate occurs at most $k+3\le m-q+5<q-3$ times. At $c=1,2$ the exterior space itself is zero since $k+2<s$.

Use the product-of-lines complex in GeneralRow §2 with all $d_i\ge0$, full transverse type $\rho$, simultaneous twist $c-1$ and site alternants. For $c\ge1$ at most $c$ sites of degree zero can occur, by the exterior power of $U_{c-1}$. Thus any first cohomology site, with $d_i\ge c+1$, would force total transverse degree at least $s-c+c=s$, impossible. Only sections remain and the preceding argument gives just the kernel in degree zero. At $c\le0$ only sheaf degree $s$ is possible, and at zero even this requires every $d_i\ge1$, again impossible.

The [base-point-free Koszul argument](../occupied-splitting/Proof.md#4-freeness-in-the-binary-degree) now gives freeness with shifts $2$ through $s$. Indeed rows of height at least $s$ can reach only column zero of the bottom row, and only at total internal degrees at most $s$. This proves the asserted decomposition.

### 2.1. Its moments

Put $H=\sum_{i\ge0}h_i(X)$, $H_d=H(X^d)$, $D=\sum_{i\ge1}i p_i(X)$ and let $d_\rho(n)=s_\rho(1^n)$. The Gaussian sum on the free generators is the alternating-site Euler character at large $c$,
$$
 [s_\rho]\prod_{x\in X}(1-xz)(1-xz^{-1})
                 e_s\left[\sum_{i\ge0}U_{c-1-i}(z) h_i(X)\right].
$$
Thus the cycle calculation [equations (2)–(3) of the two-moment proof](../rank-compensation/Proof.md#2-a-character-identity) applies with the site alphabet $H$ in place of $H-1$, costs $i$ in place of $i-1$, and each transposition taking the opposite sign. Indeed the dimension of the site string is now $c-i$ and the cycle sign is that of an exterior power. The double transpositions still have positive sign and cancel as in that calculation.

In detail let $L_i(y)=s_\rho[1^{m-i}+w(1,\xi,\ldots,\xi^{i-1})]$, $\xi$ primitive of order $i$, $w^i=y$. Write $D_0=[s_\rho]D H^m$. Then
$$
 \begin{aligned}
  \mathscr R &=d_\rho(m),\qquad
  \mathscr T=\tfrac{s-1}2(\mathscr R-L_2(1))-\mathscr R,\\
  \mathscr J &=3s\left((s-1)\mathscr T+
       \mathscr R+\tfrac{m-1}{m}D_0+(s-1)L_2'(1)\right)
        +4\binom s3(L_3(1)-\mathscr R)-6D_0 .                                 \tag{3}
 \end{aligned}
$$
Here the cycle terms use Cauchy with the indicated roots of unity. To see the first and second costs let $Z$ be the first coordinate of a random weight of $\mathbf S_\rho\mathbb C^m$ with multiplicity. Then $\mathbb E Z=1$ and, by [the trace identity (5)](../rank-compensation/Proof.md#3-bounding-the-second-moment),
$$
      \frac{D_0}{\mathscr R}=\frac{m^3+2\kappa_\rho m-m^2}{m(m^2-1)}
         \in[0,2],\qquad
          \kappa_\rho=\sum_{(i,j)\in\rho}(j-i).
$$
This ratio is half the expected square of the difference of two coordinates. Their fixed sum over all coordinates gives $\mathbb E Z^2=1+(m-1)D_0/(m\mathscr R)\le3$. Also $|L_2'(1)|\le\mathscr R$ since each absolute weight is charged by half the sum of the two chosen coordinates, and $L_3(1)\le\mathscr R$.

By a transfer between two coordinates,
$$
                 \Pr(Z\text{ odd})\ge\Pr(Z=1)\ge m/(5m-4).
$$
For completeness, if $U,V$ count zero and unit coordinates then $V+2U\ge m$. For each zero receiver transfer one unit from each positive donor, charging the weight comparison by the donor coordinate. The two-slot strings inject on the input weight. Summing gives $m\mathbb E U\le(2m-2)\mathbb E V$ since each output unit coordinate sees total possible donor charge $2m-2$. This implies the bound. Thus
$$
 \mathscr T/\mathscr R=(m+1)\Pr(Z\text{ odd})-1\ge(m+1)m/(5m-4)-1,\qquad
 \mathscr J\le3s((s-1)\mathscr T+(s+2)\mathscr R).
$$
For $m\ge19$ the former lower bound is at least $289/91$. These estimates imply (2), since $(3/4+1/(4s))289/91\ge9/4+1/(2s)$ at $s\ge21$.

## 3. Shifting two rows at higher site counts

Let $m\ge19$ and $r\ge2$. We may take $N\ge10$. Indeed if $N\le9$, put $v=\#\{i:\nu_i\ge3\}$, $w=\#\{i:\nu_i=2\}$ and $e=N-v$. Then $w=m-v-N\ge e+1$, so [Theorem 1 for neighboring tails](../neighboring-tails/Proof.md#1-the-result) applies directly in its $w>e$ range since $B_v(w)\ge2w>e$.

We prove the first-twist shift (15) of GeneralRow, except possibly for
$$
                  (r,j)\in\{(2,0),(2,1),(2,2),(3,0)\}.                       \tag{4}
$$
It suffices to show that the Euler coefficient $V_r$ remains genuine on deleting two ones, since $r\ge2$. Denote the shorter parameters by $m'=m-2$, $s'=m'+1+r$, $p'=m'+m$, $f'=N-2$. Here $\rho$ and $R=m$ are unchanged. We check the hypotheses actually used in GeneralRow §§2–6.

First, in the shuffle formula for this shorter tail a final cut $t<m'$ is impossible. Indeed the [strip estimate](Strip.md) gives a contradiction when $N\ge10$. Explicitly, the centered type has at least $h\ge N-2$ ones and size at most $p'+q-2$. With $C_*=N-q+2$, the excess over two in parts after the first two is at most $C_*$, since discarding the two largest parts minimizes the remaining excess and we can discard the two exceptional entries in the shuffle. The excess over twice its length plus $h$ is at most $2-C_*$. Thus that strip estimate gives $h\le3+C_*+2(2-C_*)\le7$, a contradiction.

For $2\le c\le q-2$ we have
$$
           nc-R\ge c(m'+r-c)-m\ge q-2 .
$$
At $c=2$ the bound is $m+2r-8$ and at $q-2$ it is $(q-2)(m+r-q)-m$. These suffice by $m\ge q+2$ at $r=2$, $m\ge q$ at $r=3$, and $m\ge q-1$ otherwise, using (4) to exclude the stated cases. Concavity proves the assertion throughout. Thus only the single shuffle at $t=m'$ survives the necessary tests, and the Weyl-wall convention in GeneralRow §3 works. The increment calculation uses $s'=m+r-1>R$.

The line count is $c(1-\#H^1)\ge m'+s'-p'=r-1\ge1$. At $c=1$ all sites would be single, forcing width at least $s'>q$. At zero $p'<2s'$. The repeated-root rows at $J=s'-M$ have $J\ge2$ for $e_M>0$. Indeed $J\ge r-1$, and when $r=2$ the potential $M=m$ has $e_m=0$ by formula (6) of GeneralRow since $\rho$ is not a row. The twist offset is now $-2$, but $Mc-2-J\ge0$ for $2\le J\le c$ and $M\ge2$. At the leftmost chain of length $c+1$, $Mc-2\ge0$ already suffices. In (9) of GeneralRow we still have $b_1=rm'-R\ge0$ at $M=r+1$. Thus the two Koszul calculations there continue to give genuine free coefficients. The pole calculation has $m'\ge N$ since $k\ge2$ except for a single row $\rho$.

In fact the two required poles work uniformly even when $k=1$. In [the continued-twist calculation](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity) set aside the Vandermonde in **all** variables after the first. Then the total degree needed there is $R$. At $t=0,1$ the polynomial part in $x_1$ has degree at most $q-1+R-(t+3)$, less than $m'+q-1$ since $R=m'+2$. At a fixed pole in $x_1$ every factor of $u$ from the other terms costs at least one degree after the first variable, and the scalar denominator costs $t+1$ powers at infinity. The maximum $R-t-1$ is below $s'$. Thus only the moving poles contribute, yielding the same two-power formula.

Consequently the shift in GeneralRow (15) is valid here. Both terms on its right are genuine since $r\ge2$, so (1) holds at these sites.

## 4. Euler and free moments at higher sites

For $r\ge2$ we use the following exact computation of the left and right sides of (2). Write
$$
 H=\sum_{l\ge0}h_l(X),\quad A=H-1,\quad C=\sum_{l\ge1}(l-1)h_l,\quad
 E=\sum_{l\ge1}(l-1)^2 h_l,\quad D=\sum_{l\ge1}l p_l,\quad
 \langle Y\rangle=[s_\nu]H^{-2}Y .
$$
Subscripts on $A,C$ denote Adams substitution. The [two-moment calculation](../rank-compensation/Proof.md#2-a-character-identity) for the occupied Euler character gives the virtual moments
$$
 \begin{aligned}
  R_* &=\langle A^s\rangle,\qquad
  T_*=\tfrac{s-1}{2}\left(R_*+\langle A_2 A^{s-2}\rangle\right)-\langle CA^{s-1}\rangle,\\
  J_* &=3s\left((s-1)T_*+\langle EA^{s-1}\rangle
              -(s-1)\langle C_2 A^{s-2}\rangle\right)
             +4\binom s3(\langle A_3 A^{s-3}\rangle-R_*)-6\langle D A^s\rangle .
 \end{aligned}                                                               \tag{5}
$$
The proof of these identities uses only the Euler character and the Gaussian expansion, here provided by GeneralRow §6. At large $c$ the Euler calculation uses strings of dimension $c-l+1$, with $l$ the positive transverse degree.

Subtract from $(R_*,T_*,J_*)$ the following triples for all $r<M\le m$ and $r\le h\le M$:
$$
 \begin{gathered}
       b=h(s-M+1)-m-r,\qquad
       c=\begin{cases} \max(-b,0)& h=r,\\
                        (-1)^{h-r-1}b & h>r ,
          \end{cases}\\
 e_M \binom Mh c\,\big(1,\ h,\ b^2-1+h(M-h)(M+1)+3s h^2\big).                \tag{6}
 \end{gathered}
$$
Here $e_M$ is the increment of the centered multiplicity in GeneralRow §3. This gives $(\mathscr R,\mathscr T,\mathscr J)$ of the genuine free coefficients. Indeed GeneralRow §6 leaves exactly the Tor indices below $M-r$ in the Euler expression. Set $h=M-i$ in the first line of (9) there. For $h>r$ combine it with the second line at $i-1$. At $h=r$ only that second line survives. A signed bracket $[b]$ has normalized second moment $b^2-1$ when nonzero, and the Gaussian $E_h^M$ has $h(M-h)(M+1)$. These moments add under tensor product.

For the remaining parameters (4) and $m\ge32$, [the interval proof](EqualMoment.md) verifies (2) using (5)–(6).

## 5. Exact finite checks

All programs use integer or rational arithmetic with assertions enabled.

- For $4\le m\le8$, [edge_small.py](edge_small.py) enumerates $\rho\vdash m$, $\rho_1\ge4$ and tests the adjacent comparison directly for $m+3\le a\le 2m+1$ by [ordinary Weyl extraction](../root-contraction/involution.py) in $m+2$ letters. The packing base exceeds the dimension of either plethysm. There are [157 successful comparisons](edge_small.txt).
- For $9\le m\le18$, [edge_moments.py](edge_moments.py) enumerates the same tail parameters and tests (2) at every $m+2\le s\le2m$. This gives [19,078 successful tests on 1,297 tails](edge_moments.txt). For $19\le m\le31$ it checks all five cases of (4) at each $m$, meaning $\rho=(m),(m-1,1),(m-2,2),(m-2,1,1)$ at $r=2$ and $(m)$ at $r=3$. These [65 tests](edge_moments.txt) also pass.

For the first site the program uses (3) by Jacobi–Trudi, with complete series $(1-t)^{-(m-i)}(1-yt^i)^{-1}$ for $L_i(y)$. In (6) it obtains $e_M$ by taking differences of invariant dimensions at consecutive site counts. For $l$ sites and a permutation of cycle lengths $c_i$ the trace of $\mathbf S_\rho$ on the sum-zero space uses complete series $(1-t)\prod_i(1-t^{c_i})^{-1}$. Average over cycle types with their exact class sizes. Counts at $l\le\ell(\rho)$ vanish by dimension.

For (5) the same program uses [ranksweep.py](ranksweep.py), expanding powers of $A$ by the binomial theorem. At $H^h$ with an $i$-cycle marked by $y$ in its degree, dual Jacobi–Trudi uses elementary series $(1+t)^{h-2}(1-(-t)^i y)$. For $D$ take the linear coefficient in $y$ instead with elementary series $(1+t)^{h-2}(1+y\sum_{i\ge1}(-1)^{i-1}i t^i)$. The determinants have degree at most $q$ in $y$, so $q+1$ consecutive values suffice for interpolation. On the last 65 tests we omit $4\le h<m-1$ since even three marked coordinates cannot reach $m$ rows there. For $D$ use the trace identity in Section 2 at $h-2$ on $\nu$ itself, which vanishes there as well.

These comparisons finish (2) in every remaining case, proving (1).
