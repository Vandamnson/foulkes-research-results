# A logarithmic comparison uniform in the number of rows

Research draft, 13 December 2026. Independent mathematical review pending. The auxiliary calculations are in [Growing-tails.md](Growing-tails.md), referred to as **G**. This argument improves the size range of that note. It uses ordinary multiplicities over characteristic zero.

**Theorem.** There exist absolute constants $\epsilon>0$ and $a_0$ such that if $a_0\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$, then
\[
                 |\nu|\le\epsilon\sqrt a
                 \quad\Longrightarrow\quad
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
More precisely, for $B>3a/2$ it suffices that
\[
                      |\nu|\le \epsilon\min(a,\sqrt B).
\]
In this latter region the comparison is strict for $a<b\le a^2$ and $\nu_1\ge2$. For $B\le3a/2$ we retain the bound $|\nu|\le a/4$ of G, Section 2.

Thus when $B$ is of order $a^2$ the theorem permits linearly many boxes below the first two rows, even if they lie in linearly many rows. The constant is not explicit. In general the number of boxes can be much larger and the theorem does not resolve the unrestricted conjecture.

The treatment of $b>a^2$ is the same as in G, by [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/tree/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026). We use the short-row argument and the exact column cancellation of G, Sections 2 and 3. As in G it suffices by contradiction to treat all sequences
\[
 a\to\infty,\qquad a<b\le a^2,\qquad B>3a/2,\qquad
       \nu_1\ge2,\qquad m=|\nu|=o(\min(a,\sqrt B)).                  \tag{1}
\]
We keep $N=a+b$, $d=b-a$, $f=\dim[\nu]$, $\eta=1+\chi^\nu((12))/f$, $J=\binom m2\eta$. Thus $J>0$ and $f\eta$ is a positive integer.

## 1. What to estimate

Let $q=e^{-w}$ with $w=t-i\theta$, $r=e^{-t}$, and use the notation of G:
\[
 \begin{gathered}
 L=\min(a,1/t),\quad M=\min(N,1/t),\quad
 u=q^a,\quad v=q^b,\quad s=1-q,\quad
 \alpha=1-u,\quad\beta=1-v,\quad\gamma=1-uv,\\
 T=\alpha\beta/(s\gamma),\qquad
 \delta=s(u-v)/(\alpha\beta)=q^a\frac{1-q^d}{T(1-q^N)}.
 \end{gathered}
\]
Apparent singularities at $w=0$ are removable. We use $0\le t\le1$, $L\to\infty$, $m=o(L)$, and the disk $|w-t|\le c_0/M$ for a small absolute $c_0$. The elementary estimates in G, Section 4 apply throughout this disk. Indeed if $Nt\le1$ then $|hw|\le 1+c_0$ for $1\le h\le N$, else $\Re w\ge(1-c_0)t$ and $|\Im w|\le c_0 t$. In either case
\[
           |(1-q^h)/s|\asymp\min(h,1/t),\quad
           |T|\asymp L,\quad |\delta|\le C/L,\quad |s|\le C/L.
\]
In the first case $|u|,|v|\le e^{c_0}$, which permits an extra constant to the power $kh$ in the estimates of G, (10). For clarity, the bounds on $A_j$ in (10) that required $m^2=o(L)$ will be replaced completely.

Let $V^+(q)$ be the target term of $D_\nu(q)$ in G, Section 3, including both cross factors, and $V^-(q)$ the analogous source. We prove
\[
 \begin{split}
      V^\pm(q)&=\frac{f}{m!}\,g_{a,b}(q) T^m\exp P^\pm(q),
                         \qquad |P^\pm(q)|\le C m^2/L,\\
       \Delta(q)&=P^+(q)-P^-(q)
                      =J\delta\left(1+O(m/L)\right).                \tag{2}
 \end{split}
\]
The logarithms $P^\pm$ are analytic in the disk and real at its center. In particular this controls the **logarithm of the ratio** with relative error tending to zero even when $\Delta$ is unbounded. Merely approximating each of the two characters to relative error $o(1)$ would lose the sign at very small gaps.

## 2. A labeled expansion in a group algebra

We give the target construction. The source interchanges $u$ and $v$, leaving $q,T$ fixed. For each subset $S$ of the $m$ labels work in the complex group algebra of its permutations, included in $\mathbb C[S_m]$ by fixing the complement. Use the sum of absolute coefficients as norm. This is submultiplicative. Elements on disjoint sets commute.

A configuration on the labels starts with a set partition. The following choices on each block are independent until the scalar interaction in Section 2.2 is applied.

### 2.1. Block weights

An ordinary block of size $n=kh$, $k,h\ge1$, carries an operator $D_{k,h}$ of norm one. Take a uniform random permutation of $h$ letters, multiply each of its cycle lengths by $k$, then take the uniform distribution on permutations of the block with these cycle lengths. This defines $D_{k,h}$ as a central probability element. Mark a uniformly chosen $k$-subset of the block, independently of this operator. The total block weight, averaged over the markings, is
\[
 \frac{n!}{k}\,T^{1-n}(\beta/\gamma)^{k-1}
 B_{k,h}(u)D_{k,h},\qquad
 B_{k,h}(u)=\frac{s}{1-q^k}\frac{1-u^k q^{-k(h-1)}}{\alpha}.        \tag{3}
\]
An ordinary singleton is marked and has weight one. A cross block of size $n\ge1$ has no marks. Its weight is
\[
                    -(n-1)!(1+q^{-n})T^{-n}D_{n,1}.              \tag{4}
\]
The negative sign is independent of $n$.

If there are $j$ marked labels, multiply the product of weights by
\[
 A_j(v)=\prod_{i=0}^{j-1}
          \frac{1-(q^{-i}-1)v/\beta}{1-(q^{-i}-1)uv/\gamma}.
\]
Let $Z$ be the sum over configurations. It is central by relabeling. Its scalar on $[\nu]$ is $m!V^+/(f g_{a,b}T^m)$.

To verify the assertion, use the cycle expansion of G, (8), in one orientation with the ordinary Schur coefficient in place of the subtracted linear form. The symmetric function $h_h(X^k)$ is represented by the cycle distribution defining $D_{k,h}$, since the coefficient of $p_\rho$ in $h_h$ is the probability of cycle type $\rho$. Disjoint products combine the cycle types, so the normalized trace is the Schur coefficient divided by $f$. The cross factors have logarithm $-\sum_{n\ge1}(1+q^{-n})p_n(X)/n$, giving (4). A block has the factor $n!$ because assigning labels to an ordered list of block sizes gives $m!/\prod n!$ possibilities and then one divides out the ordering. The ordinary blocks account for $j=\sum k$ marks. The binary Gaussian ratio supplies $A_j(v)(\beta/\gamma)^j$, and the elementary relation
\[
          T^{-n}(\beta/\gamma)^k
             \frac{1-u^k q^{-k(h-1)}}{1-q^k}
          =T^{1-n}(\beta/\gamma)^{k-1} B_{k,h}(u)
\]
gives (3). This establishes the expansion, including its factorials.

### 2.2. Scalar interactions among marks

Define
\[
 \Phi_v(y)=\log\big(1-(q^{-y}-1)v/\beta\big)
                -\log\big(1-(q^{-y}-1)uv/\gamma\big)
\]
using logarithms near one and $q^{-y}=\exp(wy)$. On $|y|\le c_1 L$ for sufficiently small absolute $c_1$, both deviations from one have modulus at most $1/2$. In fact $|q^{-y}-1|\le C |ys|$ there. Also
\[
           |\Phi_v|\le C,\qquad |\Phi_v-\Phi_u|\le C L|\delta|.
\]
The difference bound follows by subtracting the first logarithms using $v/\beta-u/\alpha=(v-u)/(\alpha\beta)$.

Write $\nabla F(y)=F(y+1)-F(y)$. For $n\ge2$ put
\[
             \psi_n(v)=\nabla^{n-1}\Phi_v(0),\qquad
             b_n(v)=e^{\psi_n(v)}-1 .
\]
The Newton expansion on integers, summed from zero to $j-1$, gives
\[
             A_j(v)=\prod_{n=2}^j(1+b_n(v))^{\binom jn},
\]
since $\Phi_v(0)=0$. Expand this product by allowing one optional scalar interaction of weight $b_n(v)$ on each $n$-subset of the marked labels. For $2\le n\le m$,
\[
 |b_n(v)|\le (n-1)!(C/L)^{n-1},\qquad
 |b_n(v)-b_n(u)|\le (n-1)!(C/L)^{n-1}L|\delta|.                 \tag{5}
\]
Indeed the finite difference is the integral of the derivative of order $n-1$ over the unit cube with argument the sum of its coordinates. Cauchy's estimate on disks of radius $c_1 L/2$ applies since $m=o(L)$. Both $\psi_n$ are uniformly small, so exponentiation changes only the constants.

## 3. Controlling the logarithm

The proof below keeps the order of products when supports overlap. The scalar interactions and the disjoint block products in a single configuration pose no ordering issue.

Insert a bookkeeping variable $z$. Give an ordinary block of size $n$ and an interaction of size $n$ degree $n-1$ in $z$, and a cross block of size $n$ degree $n$. The original operator is recovered at $z=1$. To compare the two orientations, interpolate every elementary block and interaction weight linearly as
\[
                  \text{source}+\lambda(\text{target}-\text{source}).
\]
This auxiliary variable $\lambda$ is unrelated to the partition in the theorem. All estimates below hold simultaneously for $|\lambda|\le 2/(L|\delta|)$ and at $0,1$, enlarging the radius to $2+2/(L|\delta|)$ when needed. On our disk $\delta$ is nonzero by its product expression.

For each fixed support of size $n$, the norms of the interpolated ordinary weights summed over the possible factorizations and markings are at most
\[
                     n! C^n (|z|/L)^{n-1}.
\]
The singleton of this type is just one. For cross blocks the bound is $n! C^n (|z|/L)^n$, and for interactions it is $n! C^n(|z|/L)^{n-1}$. To justify interpolation, (5) covers interactions. For (3) use the bounds on $B_{k,h}$ in G, (10), and $|(\beta-\alpha)/\gamma|=|T\delta|$. In particular the change of each ordinary weight is at most the same bound times $L|\delta|$ with an increased $C$. The proof of (10) for $B_{k,h}$ needs only $kh\le m=o(L)$ and remains valid for $|u|,|v|\le e^{c_0}$ by allowing $C^{kh}$. The cross weights agree. Marking probabilities sum to one.

### 3.1. Connected sets

Regard the nonsingleton blocks and present interactions as edges on their labels, each edge joining all its vertices. A singleton cross block is also designated as a nonempty component of size one when isolated. Discard the isolated ordinary singletons. The remaining connected components have independent choices, because absence of an interaction has weight one. Let $W(S)$ be the sum on a fixed nonempty support $S$ of the choices making it one such component. The entire configuration sum on any subset $\Lambda$ is therefore
\[
              Z_\Lambda=\sum_{\mathcal P}\prod_{S\in\mathcal P}W(S),      \tag{6}
\]
over unordered collections of disjoint nonempty subsets of $\Lambda$, including the empty collection.

For $n=|S|\ge2$ we have, when $|z|\le c_2 L/m$,
\[
                       \|W(S)\|\le n! C^n (|z|/L)^{n-1}.         \tag{7}
\]
For $n=1$ use $C|z|/L$. Here is the counting detail. On these $n$ labels, set $|z|=c_2 L/n$ and overcount by allowing all nontrivial blocks and interactions independently on all subsets, ignoring incompatibility and marks, charging the full ordinary weight bound summed over markings. For ordinary singletons there is no charge. The sum of absolute values is at most
\[
 \exp\left(Cn\frac{c_2}{n}
       +\sum_{h=2}^n\binom nh h! C^h(c_2/n)^{h-1}\right)\le e^{C'n}
\]
for small enough $c_2$. This follows by bounding the product over optional choices by the exponential of their summed weights. Every connected choice on $n$ vertices has degree at least $n-1$, since an edge of size $h$ reduces the component count by at most $h-1$. Scaling back to $|z|\le c_2 L/m$ gives (7), using $n^n\le e^n n!$.


### 3.2. Ratios on nested sets

For $|z|\le R=c_3 L/m$ with $c_3>0$ sufficiently small, all $Z_\Lambda$ are invertible and
\[
             \|Z_\Lambda Z_{\Lambda\setminus\{i\}}^{-1}-1\|
                               \le 1/2 \quad (i\in\Lambda).        \tag{8}
\]
To see this start with $Z_\varnothing=1$. From (6), separating the component containing $i$,
\[
   Z_\Lambda=Z_{\Lambda\setminus\{i\}}
                +\sum_{S\subseteq\Lambda,\ i\in S} W(S)Z_{\Lambda\setminus S}.
\]
In the induction step the norm of $Z_{\Lambda\setminus S}Z_{\Lambda\setminus\{i\}}^{-1}$ is at most $2^{|S|-1}$ by removing the other elements of $S$ one at a time. Each factor is the inverse of a ratio on a smaller set. Thus the left side in (8) is bounded by
\[
     C c_3/m+\sum_{n=2}^m\binom{m-1}{n-1}2^{n-1}n! C^n(c_3/m)^{n-1}
       \le C c_3/m+\sum_{n=2}^\infty n C^n(2 c_3)^{n-1}.
\]
Choose $c_3$ to make this strictly below $1/2$. The ratio is then invertible by its geometric series, closing the induction.

Choose the nested chain adding one label at a time. Each $Z_\Lambda$ is central in its own group algebra by relabeling, so the operators along this chain commute. Define $\mathcal P(z,\lambda)$ as the sum of the logarithms of the successive ratios, using the convergent series at one from (8). Its norm is at most $Cm$, and its exponential is $Z$ on all labels. Near $z=0$ it equals the ordinary series $\log Z$, so it is central throughout the disk by analytic continuation. Every coefficient of $z^h$ is supported on permutations expressible by at most $h$ transpositions. Indeed a permutation on an ordinary block of size $n$ uses at most $n-1$ transpositions, cross blocks satisfy the same bound, and the interactions are scalar. The support assertion persists in products and the logarithm series at zero.

By Cauchy's estimate in $z$ followed by the estimate in the interpolation variable,
\[
 \begin{split}
       \|[z^h]\mathcal P(z,1)\|,\ \|[z^h]\mathcal P(z,0)\|
                                &\le C m R^{-h},\\
       \|[z^h](\mathcal P(z,1)-\mathcal P(z,0))\|
                                &\le C m R^{-h}L|\delta|.        \tag{9}
 \end{split}
\]
For the latter sum the positive-degree coefficients in $\lambda$ using radius $2+2/(L|\delta|)$. The constant term in $z$ is zero. Since $R\to\infty$, at $z=1$ this gives $\|\mathcal P\|\le C m^2/L$. The endpoint scalars of $\mathcal P(1,\lambda)$ on $[\nu]$ give the analytic $P^\pm$ in (2). For positive real $q$ these scalars are real by the series and real symmetric-group characters.

### 3.3. Subtraction of the sign scalar

At $z=1$ the scalars of $Z$ on the sign representation are identical for target and source by the column cancellation of G. The logarithms on sign therefore agree: for real positive $q$ they are real, and the equality extends through the analytic disk. Thus to compute $\Delta$ we can apply to the log difference the normalized trace on $[\nu]$ **minus** sign. By (6) of G and the support assertion this functional has absolute value at most $h\eta$ times the coefficient norm in degree $h$. In particular all terms of degree at least two contribute at most
\[
                 C m L|\delta|\eta \sum_{h\ge2} h R^{-h}
                              =O(J|\delta| m/L).                 \tag{10}
\]

At degree one in $z$, the logarithm equals the configuration sum in that degree. Isolated cross singletons and interactions on two ordinary singletons are scalar and disappear under this functional. On each pair of labels, with transposition $\tau$, the two ordinary blocks give
\[
 \begin{array}{ll}
 (k,h)=(2,1): & \displaystyle
        \frac{s}{1+q}\frac{1+u}{\alpha}\,\tau,\\[4pt]
 (k,h)=(1,2): & \displaystyle
       T^{-1}\big(1-(q^{-1}-1)u/\alpha\big)(1+\tau).
 \end{array}
\]
Subtracting the swapped terms gives $2\delta\tau/(1+q)$ and $-\delta(1+\tau)/(qT)$. The normalized trace minus sign takes $\tau$ to $\eta$. Summing over pairs gives
\[
                  J\delta\left(\frac{2}{1+q}-\frac{1}{qT}\right).
\]
The parenthesis is $1+O(1/L)$. With (10) this proves (2).

## 4. The modified saddle

Set $U=V^+$ and use its actual logarithm for the saddle calculation, rather than expanding the exponential in (2). With $\mu,\sigma$ as in G, (14), put
\[
       \mu_U(t)=-\frac{d}{dt}\log U(e^{-t}),\qquad
       \sigma_U(t)^2=\frac{d^2}{dt^2}\log U(e^{-t}).
\]
We work for $0\le t\le C_*/\sqrt B$ with $C_*$ fixed and sufficiently large. Then $L\gtrsim\min(a,\sqrt B)$ and (1) implies $m=o(L)$ uniformly. For orders $1,2,3$ the derivatives of $\log U-\log g$ are bounded by $C m M^j$ in order $j$ on the disk with its radius reduced by a fixed factor. Indeed the $P^+$ term is bounded by $C m^2/L$ on the original disk, so Cauchy applies. The logarithmic derivative of $T$ is $O(M)$ by the geometric-sum argument of G, (13), valid also on the disk: if $Nt\le1$, the sum of differentiated absolute terms is at most $C h^2$, and for $Nt>1$ use $\Re w\ge(1-c_0)t$. Cauchy bounds its next two derivatives. In particular
\[
   \mu_U(t)=\mu(t)+O(mM),\qquad
   \sigma_U(t)^2=\sigma(t)^2+O(m M^2)\asymp L M^2.
\]
The Taylor estimate (14) of G holds for $U$ with $\mu_U,\sigma_U$ on a smaller fixed arc $|\theta|\le c_4/M$. In particular
\[
               |U(r e^{i\theta})|/U(r)\le e^{-c L M^2\theta^2}.   \tag{11}
\]
Since the symmetry (5) of G holds separately for each orientation, $\mu_U(0)=(ab-m)/2$.

Write $x=(ab-m)/2-B$, $S_0=\sigma_U(0)$. For $0\le x\le S_0$ take $t=0$. Otherwise choose $t>0$ such that $\mu_U(t)=B-a$. At zero the mean is larger by $x+a$. At $t=C_*/\sqrt B$ it is at most $C B/C_*^2+O(m\sqrt B)$, by G, Section 7.2. This is smaller than $B/3<B-a$ for sufficiently large $C_*$ and then large $a$. The variance bound shows strict decrease and uniqueness in the interval. As in G, Section 7.2, $t\sigma_U(t)\gtrsim1$ in the positive case, by integrating the variance when $Nt\le1$ and using $t M=1$ otherwise.


## 5. Retaining the difference at this saddle

On the small arc put
\[
        R(q)=q^{-a}(1-e^{-\Delta(q)}),\quad
        D_\nu(q)=q^a U(q)R(q),\qquad
        W(q)=q^{-a}\Delta(q).
\]
The $R$ here is a function of $q$, separate from the bookkeeping radius in Section 3. We have $R(r)>0$ by (2). The following two bounds suffice:
\[
 \begin{split}
 R(q)/R(r)&=1+o(1)\qquad (|\theta|\sigma_U(t)\text{ bounded}),\\
 |R(q)/R(r)|&\le C\exp(o(1)L M^2\theta^2)
                      \qquad (|\theta|\le c_4/M).                  \tag{12}
 \end{split}
\]
To check them write $R=W\mathcal E(\Delta)$ with $\mathcal E(z)=(1-e^{-z})/z$ and $\mathcal E(0)=1$. By (2),
\[
        W(q)=J\frac{1-q^d}{T(1-q^N)}(1+O(m/L)).
\]
The geometric-sum estimate in Section 4 bounds the ratio to $W(r)$ by $C$ on the arc and gives $1+o(1)$ on bounded scaled intervals. Put $D_0=\Delta(r)>0$. We have
\[
 D_0\le C(m^2/L)e^{-at},\qquad
 \Delta(q)/D_0=e^{ia\theta}\,W(q)/W(r).
\]
On bounded scaled intervals, if $a/M\le L^{1/4}$ then $a\theta=o(1)$ and $\Delta(q)/D_0=1+o(1)$. This implies $\mathcal E(\Delta(q))/\mathcal E(D_0)=1+o(1)$, by continuity for bounded $D_0$ and by the exponential formula for diverging $D_0$. If $a/M>L^{1/4}$ then $at=a/M$ and $D_0=o(1)$, so both arguments tend to zero. This proves the first bound.

For the full arc, reduce $c_4$ so $W(q)/W(r)$ is within $1/4$ of one, using its displayed estimate. If $|a\theta|\le1/4$ then $\Re\Delta(q)\ge D_0/2$, and the ratio of the two $\mathcal E$ values is bounded by a constant, using $\mathcal E(D_0)\asymp1/(1+D_0)$. Otherwise use the crude bound $C\exp(C D_0)$ for that ratio. Since $(a/M)^2e^{-at}$ is bounded in both cases $M=N$ and $M=1/t$, we have in this region
\[
              D_0\le C(m/L)^2 L M^2\theta^2 .
\]
This proves the second bound in (12).

A useful uniform lower bound is $R(r)\gtrsim 1/(L N)$. In fact $J\ge2$: the $+1$ spaces of all transpositions span the representation, as their common orthogonal complement would transform by sign. Thus $W(r)\gtrsim1/(L N)$ by $d\ge1$, and $R(r)\gtrsim\min(W(r),r^{-a})$.

## 6. The rest of the circle with a larger tail

The rough factorial loss of G, Section 6 would be too costly now. We show directly that for $c_4/M\le|\theta|\le\pi$,
\[
                |D_\nu(q)|\le r^a U(r) e^{-cL}.                  \tag{13}
\]
Write $T_0=T(r)\asymp L$, $g=g_{a,b}$. Recall $U(r)=(f/m!)g(r)T_0^m \exp(O(m^2/L))$. We can afford a factor $\exp(O(m))$ since $m=o(L)$.

We use the ordered lists of G, (8), bounding each Schur coefficient by $f$ times the sum of absolute power-sum coefficients. The latter is at most $(e+1)e^{te}$ for the transverse product, with $e$ the degree taken from the cross factors. The loss $\ell=m-l$ counts the excess over the number of cycles. For each $\ell$ the number of lists is at most $\binom m\ell 2^\ell$, **retaining the binomial coefficient**. Including $m!/l!\le m^\ell$ and ignoring $\prod k_i$ in the denominator, a bound of $C^m L^l$ on the factors from the alphabet therefore costs only $\exp(O(m))$ relative to $T_0^m$, since
\[
              \sum_{\ell=0}^m\binom m\ell (2m/L)^\ell
                        =(1+2m/L)^m .
\]

**If $at\le1$**, use the separate Gaussians $g_{a,b-j}$ and $g_{b,a-j}$ in the two orientations. Bound them by their positive values times $(N+1)e^{-cL}$ by G, (15), since $m=o(L)$, the smaller parameter is at least $a-m$, and $M$ changes by at most a constant factor. The ratio $g_{a,b-j}(r)/g(r)$ is at most one, and each target geometric sum is bounded by $a=L$. In the source the geometric sums have modulus at most $C M$ apiece, but
\[
         g_{b,a-j}(r)/g(r)=\prod_{i=0}^{j-1}
                   \frac{1-r^{a-i}}{1-r^{N-i}}
                         \le (C L/M)^j .
\]
Since $j\ge l$, this gives the needed $C^m L^l$. Here $r^a\ge e^{-1}$.

**If $at>1$**, use $g(q)$ times the difference in braces in G, (8). Its denominators $1-uv q^{-i}$ are bounded away from zero as $i<m$, and $|1-q^{k_i}|^{-1}\le C L$ since $L=1/t$. Each numerator factor has bounded size since $mt=o(1)$. The numerator product difference is at most $C^m r^a$: subtract one factor at a time, using $|u-v|\le2r^a$ and $|u^k-v^k|\le k|u-v|$ for $|u|,|v|\le1$. Thus we have $C^m L^l r^a$ for the braces. Apply G, (15) to $g$.

In either case the polynomial prefactor $N+1$ is harmless since $L\gtrsim\sqrt a$ and $N\le a+a^2$. This proves (13). In particular (13) is small relative to $r^a U(r)R(r)$ even after multiplication by any fixed power of $a$.

## 7. Coefficients

For $x\le S_0$, use (17) of G at $r=1$. With $w'=S_0\theta$ and $y=(x+1/2)/S_0$, equations (11) and (12) give
\[
        \frac{e^{-i(ab-m)\theta/2}D_\nu(e^{i\theta})}
             {U(1)R(1)}= e^{-(w')^2/2}+o(1)
\]
on bounded scaled intervals, dominated by $C e^{-c(w')^2}$ on the small arc. Here the mean of $U$ at zero is $(ab-m)/2$ and $a/S_0=o(1)$. The same sine estimate as in G, Section 7.1 and the tail estimate (13) give
\[
        c(\lambda)=\frac{U(1)R(1)(x+1/2)}{\sqrt{2\pi}S_0^3}
                        \big(e^{-y^2/2}+o(1)\big)>0
\]
eventually.

For $x>S_0$ use the positive $t$ chosen in Section 4. After factoring $q^a$ from $D_\nu$, the desired exponent is $B-a=\mu_U(t)$. On the scale $w'=\sigma_U(t)\theta$, use (12), the Taylor estimate of Section 4 and
\[
       \frac{1-r e^{i\theta}}{1-r}
                =1-i\frac{r w'}{(1-r)\sigma_U(t)}+o(1)
\]
on compact intervals. The coefficient of $w'$ is bounded and the odd term integrates to zero. Equations (11) and (12) give a bound $C(1+|w'|)e^{-c(w')^2}$ on the small arc. With (13), the calculation of G, Section 7.2 now gives
\[
       c(\lambda)=\frac{r^{a-B} U(r)R(r)(1-r)}{\sqrt{2\pi}\sigma_U(t)}
                              (1+o(1))>0
\]
eventually. This proves the theorem.

The small parameter of Section 3 is $m/L$. The result includes growing height, but does not show that the logarithm stays controlled when that parameter is large. In particular a sequence of partitions with a positive fraction of all boxes below row two is outside this argument.

