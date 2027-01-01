# Comparing positive sites when the transverse size grows

Work over the complex numbers. In the adjacent problem put
$$
  n=a+1,\quad N=a-1,\quad B=n+K,\quad
  p=|\nu|,\quad q=\nu_1\ge2,\quad E=a-1-q,\quad
  W=\sqrt{K+p},\quad \lambda_0=\frac{\pi}{\sqrt6}.
$$
Assume $\ell(\nu)\le a-2$. Denote by $T_i$ the multiplicity on $i$ sites of degree $a$ at tail $(B,\nu)$, and by $I_N(K,\nu)$ the unrestricted marked dimension on $N$ sites, centered separately in the scalar and transverse letters.

**Proposed theorem.** For each $\epsilon>0$, uniformly as $K+p$ tends to infinity with $K\ge0$, the inequality
$$
                 T_{a+1}-T_a\ \ge\ I_N(K,\nu)                     \tag{1}
$$
holds if
$$
     a-1-3p = E+q-3p
             \ \ge\ (3/\lambda_0+\epsilon)\, W\log W .            \tag{2}
$$
Logs are natural. In particular this gives the coefficient $3\sqrt6/(2\pi)+o(1)$ in the sense that for any positive fixed margin the condition
$$
 E\ge \left(\frac{3\sqrt6}{2\pi}+\epsilon\right)\sqrt K\log K,
 \qquad p=o(\sqrt K\log K)
$$
suffices uniformly along such sequences. The cap loss is bounded **before** imposing the transverse equations, while retaining the scalar translation equation. This avoids an alternating sum over transverse strips.

## 1. The two stable algebras

Use scalar letter $y$ and transverse alphabet $Z$ with as many letters as needed. A bracket represents a generator indexed by the indicated monomial, and $\operatorname{Sym}[A]$ denotes the graded symmetric algebra on $A$. The scalar degree is recorded by $z$, possibly with negative powers. At each fixed transverse degree the series are bounded below in scalar degree. Write
$$
 P(z)=\prod_{j\ge1}(1-z^j)^{-1},\qquad
 Q(z)=(1-z)P(z),\qquad
 M=\operatorname{Sym}\left[
            \sum_{\substack{j\ge -1\\d\ge1}} z^j S^d Z\right].
$$

Use the polynomial algebra of positive brackets $[y^i Z^\beta]$ with $i+|\beta|\ge1$, and normalize $[y]=1$. Give the bracket scalar degree $i-1$. The positive-site space of exactly $n$ brackets, with each degree at most $a$, embeds by this normalization. Indeed the power of the deleted generator is determined from the number of other factors. The equations on this space are the derivations acting within brackets
$$
         D=\partial_y,\qquad D_j=\partial_{Z_j},\qquad
                     C_j=y\partial_{Z_j},
$$
where constants inside brackets are set to zero. All annihilate $[y]$, so the embedding preserves the equations and their common kernel is the intersection with the stable kernel. The coefficient at degree $K$ and transverse highest weight $\nu$ of the finite common kernel is $T_{a+1}-T_a$ by [the positive-site description](../site-differentiation/Proof.md#1-positive-sites). Indeed $a^2-2B-p\ge0$ under (2) for large $W$, since $2K+p\le2W^2$ and $a/W\to\infty$.

The stable scalar kernel $\ker D$ has character $QM$ since $[y^2]/2$ is a slice. The stable common kernel has character
$$
 J_\infty=Q\,
    \operatorname{Sym}\left[
        \sum_{j\ge1}z^j Z+
        \sum_{\substack{j\ge-1\\d\ge2}}z^j S^d Z\right].
$$
To see this, first take the common kernel of the commuting $D_j$ with slices $[y Z_j]$. On that kernel $D$ and the $C_j$ commute since $[D,C_j]=D_j$. They have independent slices $[y^2]/2$ and $[Z_j]$, respectively. Each time multiplication decomposes the algebra as the tensor product of the kernel with the polynomial algebra on the slices. This follows by successively subtracting the highest derivative times the matching divided power of the slice, using local nilpotence. The decomposition respects scalar and transverse gradings and the transverse linear group, as the slices used together span invariant spaces.

For the unrestricted marked problem take brackets including the constant and normalize $[1]=1$, with scalar degree $i$ on $[y^iZ^\beta]$. The finite space on $N$ brackets embeds as above. Here only $D,D_j$ are required and their independent slices are $[y],[Z_j]$. Consequently $I_N(K,\nu)$ is bounded above by the coefficient of
$$
 I_\infty=Q\,
    \operatorname{Sym}\left[
        \sum_{j\ge1} z^j Z+
        \sum_{\substack{j\ge0\\d\ge2}}z^j S^d Z\right].
$$
Thus the stable surplus is $Q S$, where $S$ is the part of $J_\infty/Q$ containing at least one nonlinear generator of scalar degree $-1$. Here “nonlinear” means transverse degree at least two. It suffices to cover the loss in the scalar kernel by this surplus. In fact the quotient of the stable common kernel by its finite intersection injects into the corresponding quotient of scalar kernels, equivariantly for the transverse group.

## 2. A uniform scalar shift

Fix $0<\rho<\lambda_0$ and put $x=\exp(-\rho/W)$. Write $q_0(t)=[z^t]Q$. There is a constant $C_\rho$ such that
$$
      q_0(s)\le C_\rho x^{t-s}q_0(t)\qquad
       (0\le s\le t\le W^2,\quad t-s\ge 2) .                     \tag{3}
$$
Indeed $tq_0(t)=\sum_{j=1}^t a_j q_0(t-j)$ with
$a_j=\sum_{d\mid j,\ d\ge2} d$. Choose fixed $M_0,H$ so that
$$
 \sum_{m=1}^{M_0}\int_0^{H/m} v e^{-\rho m v}\,dv>1 .
$$
This is possible since the limit is $\lambda_0^2/\rho^2>1$. The Riemann sums using $v=d/W$ for $2\le d\le HW/m$ show that $\sum_{j\le HW}a_j x^j>W^2$ for large $W$. The sequence $q_0(t)$ is nondecreasing from $t=2$, by increasing a largest part, and $q_0(0)=q_0(2)$. For $2\le t-s\le HW+2$ this gives (3) with a fixed constant. For larger gaps use induction in the recurrence at $t$, keeping only $j\le HW$.

## 3. Comparing raw mixed factors with the surplus

For a transverse character series $A$ with nonnegative Schur coefficients write
$$
             A_\nu(h)=[s_\nu z^h] A .
$$
A profile specifies the occupation numbers of the different pairs $(j,d)$ in $M$. Its transverse representation is the product of the corresponding symmetric powers of $S^d Z$. For $S$ use the same convention. Write $S_\nu(k)$ for the total multiplicity in scalar degree $k$, and similarly for $M$. For every integer $b$ with $b-2p\ge2$ one has
$$
 \sum_h M_\nu(h)\,q_0(K-h-b)
       \ \le\ C_\rho' W^2 x^{b-2p}\,[s_\nu z^K](Q S).              \tag{4}
$$
We take $q_0(t)=0$ at negative arguments.

First consider profiles with a nonlinear generator. Raise the scalar indices of all linear generators by two, say $l$ such factors. If a nonlinear factor at $-1$ already occurs, this gives a profile in $S$ of weight $k=h+2l$. It recovers the input by shifting back. Otherwise choose an occupied nonlinear pair $(j,d)$ with $j\ge0$, by a fixed rule, and move one of its factors to $(-1,d)$. This injects the original representation into the resulting one since
$\operatorname{Sym}^m(S^d Z)$ is a summand of $S^d Z\otimes\operatorname{Sym}^{m-1}(S^d Z)$. There was no nonlinear factor at $-1$ before this move. The single new such factor identifies $d$, and given $j$ the entire input is recovered. Now $k=h+2l-j-1$. Apply (3) between $K-h-b$ and $K-k$. The ratio is bounded by $C_\rho x^{b-2p}$ in the first case and by that quantity times $x^{j+1}$ in the second. Summing over $j\ge0$ costs $O_\rho(W)$. The larger scalar index $K-k$ is at most $K+p=W^2$ since all factors have scalar degree at least $-1$.

If there are only linear factors, their multiplicities count semistandard tableaux of $\nu$ with entries at least $-1$, by repeated Pieri. Fix a subshape $\eta$ obtained by removing a horizontal strip of two boxes. It exists since $q\ge2$, for example remove a bottom box in each of the last two columns. Restrict a tableau to $\eta$ and raise all retained entries by two. Insert one nonlinear factor $(-1,2)$. By Pieri the resulting tableaux on $\eta$ contribute to $S$ at type $\nu$. For given entries $i,j\ge -1$ in the two specified removed boxes this operation is injective on the tableaux. Its output weight is $k=h-i-j+2(p-2)-1$. Apply (3) as before. Summing $x^{i+j+5}$ over $i,j\ge-1$ costs $O_\rho(W^2)$. This proves (4).

## 4. The two finite losses

At transverse degree $p$ there are at most $p$ mixed brackets and $n>p$ by (2). Call a mixed profile good if every occupied pair satisfies $j+d+1\le a$. Denote by $M^{\rm good}_r$ the part of $M$ with a good profile of $r$ mixed factors. The finite scalar kernel at degree $K$ and transverse type $\nu$ has multiplicity
$$
 [s_\nu z^K](1-z)
       \sum_{r=0}^{p} M^{\rm good}_r
                {n-r+a-1\brack n-r}_z .                           \tag{5}
$$
Indeed before taking the kernel the pure $y$ factors are $n-r$ symmetric letters on the scalar string $0,\dots,a-1$. Each mixed factor of transverse degree $d$ is a scalar string on $-1,\dots,a-d-1$. Fix the multiplicities of transverse degrees, forgetting their scalar indices. In the tensor product of the indicated symmetric powers the scalar lowering operator is $D$ after rescaling the bases of the strings. The common midpoint for these strings together is
$$
                  \frac{n(a-1)-p-r}{2}>K
$$
under (2) for large $W$. The binary string decomposition, which commutes with the transverse linear group, therefore gives (5) by taking the difference in consecutive degrees.

Subtract (5) from the stable scalar count $[s_\nu z^K]Q M$. We bound the result by considering good and bad profiles separately.

**Pure finite rectangle.** For a good profile of $r$ mixed factors the correction in the scalar series is
$$
 Q(z)\left(1-\prod_{i>n-r}(1-z^i)
               \prod_{j=a}^{a+n-r-1}(1-z^j)\right).
$$
Each index in either product is at least $b_0=a-1-p$. Take absolute values after expanding the parentheses as a sum over nonempty subsets of these indexed factors, with repetitions distinguished. For a given weight $b$ extend the sum over good mixed profiles to all mixed profiles of $M$ and apply (4). To sum independently of the profile, allow two copies of every index $\ge b_0$. As $b_0-2p\ge2$ and $Wx^{b_0}\to0$ for $\rho$ sufficiently close to $\lambda_0$, we have
$$
       \prod_{i\ge b_0}(1+x^i)^2-1
                   \le \exp(2x^{b_0}/(1-x))-1
                   = O_\rho(Wx^{b_0}).
$$
Hence this loss is at most $O_\rho(W^3 x^{b_0-2p})$ times the stable surplus.

**Mixed cap.** For every bad profile select one offending pair $(j,d)$ by a fixed rule. We have $j\ge a-d$. Move one of its factors to scalar degree $-1$ and raise every other mixed scalar degree by one. This is a representation injection into a profile of $M$ by the same symmetric-power summand as in Section 3. There is now exactly one factor at $-1$, determining $d$. Given the nonnegative integer $u=j-a+d$, one recovers the entire input profile. If the old scalar weight is $h$ and there were $r$ factors, the new weight $k$ satisfies
$$
              h-k=j+1-(r-1)=a-d-r+2+u\ge a+1-p+u
$$
since $p\ge d+r-1$. For fixed $u$ we may bound the corresponding contribution to $[s_\nu z^K]Q M$ by
$$
                       \sum_k M_\nu(k)q_0(K-k-b_0-u).
$$
Indeed the index of $q_0$ has been increased by at least two, and one has the required monotonicity even from degree zero. Apply (4) and sum the geometric series in $u$, obtaining the same bound $O_\rho(W^3 x^{b_0-2p})$ times the stable surplus.

Finally choose $\rho<\lambda_0$ close enough that $\rho(3/\lambda_0+\epsilon)>3$. By (2)
$$
             W^3 x^{b_0-2p}
              \le W^{3-\rho(3/\lambda_0+\epsilon)}\longrightarrow0.
$$
Both losses together are bounded by the stable surplus, proving (1), even if that surplus vanishes. $\square$

## 5. Propagation

For every $b\ge a$ the ordinary comparison follows in the same range when $K+p$ is sufficiently large. Indeed at step $a+1+j\le B$ the shifted parameter is $K'=K-j$. If $K'+p$ is sufficiently large the condition (2) persists and (1) applies. Otherwise $K'+q\le a$ for sufficiently large original $K+p$ because $a$ tends to infinity. Use the [first-difference comparison](../last-power/Proof.md) there. The same positive-site propagation as in [the first-row argument](../missing-site/Proof.md) then gives the desired comparison. The first-row inequality used there was checked in Section 1.
