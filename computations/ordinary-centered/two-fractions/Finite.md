# An exact finite comparison from integer occupancies

Research draft for independent review, 15 December 2026. This separate result has no asymptotic hypotheses. The gap, number of exceptional rows and number of zero rows can vary.

## 1. Data and result

Take positive integers $d,A,w_1,\ldots,w_d$ with $w_1\le\cdots\le w_d<A$. Use nonnegative multi-indices of length $d$ and put
\[
        \mathcal I=\{I:w\cdot I<A\},\quad
        r_I=(A-w\cdot I)_+,\quad M=|\mathcal I|,\quad
        N=\sum r_I,\quad \rho=\sum I r_I,\quad E=\sum\binom{r_I}2 .
\]
The vector $\rho$ has positive weakly decreasing entries by pairing indices differing by a transposition. We have $N\ge d+2$. Fix any $l\ge0,q\ge1$ and put $a=N+l$, $b=a+q$. Consider the legal partitions
\[
     \lambda=(\lambda_1,\lambda_2,1+\rho_1,\ldots,1+\rho_d,
                          1^{N-d-2})\vdash ab,\qquad J=\lambda_2-1-E .
\]
Define the nonnegative integer
\[
       K_0=\min\left(\min_{I\in\mathcal I} r_I,\
                       \min_{I\notin\mathcal I}(w\cdot I-A)\right).
\]
The minima exist. In particular $K_0\le A-w_d$ and $K_0\le w_1-1$, the latter by considering successive multiples of the first unit vector. Also $a-A\ge K_0$.

**Finite theorem for review.** For every $J\le K_0$,
\[
        S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a],\qquad
                         S=T \iff J\le l .                         \tag{1}
\]
There is an exact coefficient formula. Write $Q_m=\prod_{i=1}^m(1-t^i)$, with $Q_0=1$ and $Q_\infty$ interpreted as a formal power series. For a permutation $\pi\in\mathfrak S_d$ set $v_{\pi,i}=\pi(i)-i$ and $\sigma_\pi=-w\cdot v_\pi\ge0$ by rearrangement. Define
\[
 \Theta(t)=
   \sum_\pi \operatorname{sgn}(\pi)t^{\sigma_\pi}
   \sum_{\substack{z\in\mathbb Z^{\mathcal I},\ \sum z_I=0\\
                         \sum I z_I=v_\pi}} t^{\frac12\sum_I z_I^2}.
\]
The exponents are integral since $\sum z_I=0$. Put $F=(1-t)\Theta/Q_\infty^M$. Then
\[
             S=[t^J]\,F/Q_l,\qquad T=[t^J]\,F/Q_{l+q}.             \tag{2}
\]
A negative index means zero. The signs in $\Theta$ cannot in general be dropped.

## 2. Counting the displacement

Use the exterior formula (1) of [the mixed binary setup](../retained-sites/Theorem.md) at $c=1$ with $d$ positive letters and deficit label a column of length $y$. The triples $(n,f,y)$ are $(a,b-1,l)$ for the source and $(b,a-1,l+q)$ for the target. Thus $n-y=N$. Apply the positive Weyl determinant before extracting individual monomials. Its term at $\pi$ requires positive weight $\rho+v_\pi$ and has sign $\operatorname{sgn}(\pi)$.

As in [the finite two-row calculation](../paired-colors/Theorem.md), the column permits at most one deficit unit on a site. The pure deficit sites give a symmetric binary power and a group of equal positive monomials with one deficit each gives a symmetric binary power as well. The pure positive monomial at $I$ with no deficit has count $b_I$ and contributes $\bigwedge^{b_I}U_{f-|I|}$, including $I=0$. Write $c_I$ for the count at $I\ne0$ with a deficit unit. Let $i_P,i_Y,i_0$ be the three prefactor degrees, and $v$ the nonnegative positive weight in them, so $|v|=i_P+i_0$. We have
\[
       \sum b_I=N+i_Y+i_0,\qquad
       \sum I b_I=\rho+v_\pi-v-\sum_{I\ne0}I c_I .
\]
The highest binary weight from the prefactors is at most $i_P+i_Y$. Thus the minimum displacement in descending steps of two from $nf+y-|\rho|-2E$ is at least
\[
                   D_0=\sum_I\binom{b_I}2-E-i_P .
\]
The required index from this reference weight is $J$ by area. Using $z_I=b_I-r_I$ on the full lattice gives the exact identity
\[
 \begin{split}
 D_0={}&(A-\tfrac12)(i_Y+i_0)+\sigma_\pi+
                  w\cdot v-i_P+\sum_{I\ne0}(w\cdot I)c_I\\
       &+\sum_{I\notin\mathcal I}(w\cdot I-A)b_I
                                      +\tfrac12\sum_I z_I^2.       \tag{3}
 \end{split}
\]
Indeed the linear part of the binomial expansion uses $r_I-1/2$. Replace $r_I$ by $A-w\cdot I$ plus the positive part of $w\cdot I-A$.

All terms in (3) are nonnegative, combining $w\cdot v-i_P$ as shown. If $i_Y+i_0>0$ the half-square costs at least $1/2$, and $D_0\ge A$. Any $c_I>0$ costs at least $w_1>K_0$. If there is any occupancy outside $\mathcal I$ and $i_Y+i_0=0$, the half-square costs at least one since the deviations have zero sum. The total then exceeds $K_0$. Finally, if $i_P>0$ is the only remaining prefactor degree and all $c_I=0$, the deviations cannot be zero since the total positive degree has fallen. Hence $D_0\ge(w_1-1)i_P+1>K_0$. This leaves only pure sites, with no prefactors, and deviations exactly as in $\Theta$.

## 3. Finite factors and the sign

At a remaining term write $D_0=\sigma_\pi+\frac12\sum z_I^2$. For $D_0\le K_0$ the zero sum and integrality imply $|z_I|\le\frac12\sum z_I^2\le D_0$ for every $I$. Thus
\[
      b_I\ge K_0-D_0,\qquad
      f+1-|I|-b_I\ge a-A+w\cdot I-|I|-D_0\ge K_0-D_0
                   \qquad (I\in\mathcal I).
\]
So every such term is realizable and its normalized exterior polynomial, counting partitions in the indicated rectangle, agrees with $1/Q_\infty$ through degree $K_0-D_0$. The pure deficit factor $\operatorname{Sym}^y U_{f+1}$ agrees with $1/Q_y$ through this degree since $f+1\ge a$. This proves (2) after the binary Weyl difference $1-t$.

For positivity consider the genuine binary character
\[
        [s_\rho(P)]\,
          \bigwedge^N\left(\bigoplus_{i\ge0} U_{a-1-i}
                                      \otimes\operatorname{Sym}^i P\right),
\]
omitting negative degrees. The same calculation with no deficit letters and no prefactors shows that its normalized weight polynomial measured from $N(a-1)-|\rho|-2E$ agrees with $\Theta/Q_\infty^M$ through degree $K_0$. There are no higher weights by (3). The constant term is one since $z=0$ forces $v_\pi=0$. This reference weight equals
\[
             \sum_I r_I(a-|I|-r_I)\ge N(a-A)\ge2K_0 .
\]
The binary Weyl difference therefore counts actual nonnegative multiplicities in all the required degrees. Thus $F$ has constant one and nonnegative coefficients through $K_0$. The difference $1/Q_{l+q}-1/Q_l$ counts partitions with largest part from $l+1$ through $l+q$ and has positive coefficients in every degree at least $l+1$. This proves (1).

## 4. A family with two positive letters on some sites

For $d=1,A=5h,w_1=2h$ the three positive counts are $(5h,3h,h)$, so $N=9h$, $\rho=(5h)$, $E=(35h^2-9h)/2$ and $K_0=h$. The deviation lattice is $(u,-2u,u)$, giving $\Theta=\sum_{u\in\mathbb Z} t^{3u^2}$. The previous [finite criterion](../paired-colors/Theorem.md) has $R=4h<5h=\rho_1$ here and does not apply.

At $h=3,l=0,q=1$ and $J=3$, the partition is $(568,148,16,1^{24})$ of $27\cdot28$. Formula (2) gives $S=15,T=24$. The terms $u=1,-1$ both occur at this endpoint.
