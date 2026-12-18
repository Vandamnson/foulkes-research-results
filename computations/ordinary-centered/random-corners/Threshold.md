# Moving a row threshold through balanced restrictions

Local research draft. Consider a polynomial irreducible of rank $n$ with label $\lambda\vdash nd$. Work down the fully balanced chain of [Polynomial](../balanced-compression/Polynomial.md), keeping weight $d$ on all sites. Let $n,d\le b$, $H=\log b$. Constants are absolute. Write $M\ge m\ge1$ for two real numbers, with $m$ integral, and $F=d/M$.

**Proposition.** Suppose $\lambda_m\ge nd/M$. For sufficiently large absolute $C$ and sufficiently small absolute $c>0$, if
\[
           n\ge R\ge C M,\qquad F\ge C M H/m ,
\]
then the label $\nu$ at rank $R$ has at least $c m$ parts of size at least $c R d/M$, except with probability
\[
                             \exp(-c m R/M).                       \tag{1}
\]
Increasing $C$ if necessary we can ensure these parts have size at least $4d$. Constants in the lower bounds for count and size are independent of $M/m$.

## 1. Residues for a single deletion

At the current rank $j>R$ let the parent and child be $\nu,\mu$. Put
\[
    a_i=\nu_i+j-i,\quad b_i=\mu_i+j-1-i,\quad
    W_i=\frac{\prod_{l<j}(a_i-b_l)}{\prod_{l\ne i}(a_i-a_l)} .
\]
The two lists interlace and the parent entries are distinct, so $W_i\ge0$. Partial fractions and the first two coefficients at infinity give
\[
 \frac{\prod_l(z-b_l)}{\prod_i(z-a_i)}=\sum_i\frac{W_i}{z-a_i},
 \qquad \sum_i W_i=1,\qquad \sum_i W_i a_i=d+j-1 .
\]
Here $\sum_i a_i-\sum_l b_l=d+j-1$ uses the balanced size. The expected polynomial identity [Polynomial, (1)](../balanced-compression/Polynomial.md) at the zeros of the parent gives
\[
        \mathbb E(W_i\mid\nu)=p_i
                  =\frac1j\prod_{l\ne i}(1+1/(a_i-a_l)).          \tag{2}
\]

We will use the following localized comparison. If $f$ is Lipschitz with constant $L$ on $[0,\infty)$ and vanishes on $[0,A]$, and $p$ of the $a_i$ exceed $A$, then
\[
                 \sum_i p_i f(a_i)
                  \le j^{-1}\sum_i f(a_i)+C p L                   \tag{3}
\]
when $f\ge0$. To verify this, for any decreasing sublist $x_1,\ldots,x_h$ of distinct integers set $P_i=\prod_{l\ne i}(1+1/(x_i-x_l))$ on that sublist. They are nonnegative and
\[
            \sum_iP_i=h,\qquad
            \sum_i x_i(P_i-1)=h(h-1)/2 .
\]
These follow from the residues of $\prod_l(1+1/(z-x_l))$. Each initial sum of $P_i$ is at least its length, since the omitted factors from smaller entries only increase the products on that initial segment. Thus summation by parts gives
$\sum_i(P_i-1)f(x_i)\le L h(h-1)/2$.
Take the first $p$ entries as sublist. If $0<p<j$ the remaining factors for a top index $i$ have product at most
$1+(j-p)/(a_i-a_{p+1})$ by integer spacing and telescoping. As $f(a_i)\le L(a_i-a_{p+1})$, their extra contribution after division by $j$ is at most $L p(j-p)/j$. This proves (3), including the evident endpoint cases.

## 2. A deterministic bound from a rank-one matrix

Write $s=jF$, $u(x)=x/(s+x)$, $u_i=u(a_i)$, $v_i=u(b_i)$ for $i<j$, $v_j=0$, and $D_i=u_i-v_i\ge0$. For any decreasing nonnegative $g_i$ we have
\[
 \sum_i g_i D_i\le
      \sum_i g_i u_i\,\frac{W_i(1-u_i)}{\sum_l W_l(1-u_l)}.        \tag{4}
\]
Indeed the change $x\mapsto u(x)$ preserves interlacing. In partial fractions for the transformed lists, the residues are
$W_i'=W_i(1-u_i)/\sum_l W_l(1-u_l)$ by the difference formula for $u$. Take $U=\mathrm{diag}(u_i)$ and a unit vector $w$ with squared coordinates $W_i'$. The eigenvalues of the compression of $U$ to $w^\perp$ are $v_i$, $i<j$, by the cofactor formula for the resolvent. Consequently $U^{1/2}(I-ww^*)U^{1/2}$ has eigenvalues $v_1,\ldots,v_j$, since the two Gram matrices have the same nonzero eigenvalues. Its first $l$ diagonal entries sum to at most the sum of the $l$ largest eigenvalues by the variational principle. This proves (4) for initial-segment indicators, hence in general.

The denominator in (4) is at least $1-(d+j-1)/s\ge1-M/j-1/F$. For $\alpha\in[1/8,1/4]$ define $g_i=2(u_i-\alpha)_+$. There are at most $C M$ active entries, since $a_i\ge s/7$ there and $\nu_i\ge s/8$ for $F$ sufficiently large. On these entries
\[
                  \sum_{i:g_i>0}D_i
            \le (d+C M)/s\le C M/j .                              \tag{5}
\]
In fact each index before the last contributes at most $(\nu_i-\mu_i+1)/s$, the last at most $\nu_j/s$, and $\sum(\nu_i-\mu_i)=d$ with a zero appended. This localized bound avoids a loss of $1/F$ per step at ranks much larger than $d$.

For either $q=1$ or $2$, apply (4), (2) and (3) to
$f(x)=[2(u(x)-\alpha)_+]^q u(x)(1-u(x))$, Lipschitz with constant $C/s$ and vanishing up to $\alpha s/(1-\alpha)$. Thus conditionally on the parent
\[
   \mathbb E\sum_i g_i^q D_i
       \le \frac{1+C(M/j+1/F)}j\sum_i g_i^q u_i(1-u_i)
                            +\frac{C M}{jF}.                      \tag{6}
\]
The use of the active count in (3) matters in this estimate.

## 3. Moving the threshold and exponentiating

Take $\alpha_n=1/4$ and decrease it by
$h_j=C_0(M/j^2+1/(jF))$ on going from $j$ to $j-1$. Here $C_0$ is a large absolute constant, chosen before $C$ in the assumptions. Since $\sum_{j>R}h_j\le C_0(M/R+H/F)$, all thresholds remain in $[1/8,1/4]$. Put
\[
                  T_j=\sum_i(u_i-\alpha_j)_+^2 .
\]
For the child, the new variables are $\eta(v_i)=v_i/(1-(1-v_i)/j)$ with the final zero harmless. For $v_i\le u_i$,
\[
             \eta(v_i)\ge u_i+u_i(1-u_i)/j-(1+2/j)D_i
\]
since $\eta'(x)\le j/(j-1)$ on the unit interval. Apply the tangent inequality for the squared positive part at $u_i-\alpha_j$. With $g_i$ at threshold $\alpha_j$, this gives
\[
     T_{j-1}\ge T_j+B-Z,\quad
     B=\sum_i g_i(h_j+u_i(1-u_i)/j),\quad Z=(1+2/j)\sum_i g_iD_i .
\]
By (6) with $q=1$ and the choice of $C_0$, $\mathbb E Z\le B+C M/(jF)$. We also have $0\le Z\le C M/j$ and
\[
             \mathbb E Z^2\le
                     C M T_j/j^2+C M^2/(j^2 F).                   \tag{7}
\]
Use (5), Cauchy–Schwarz with weights $D_i$ on active entries and (6) with $q=2$, noting $\sum g_i^2=4T_j$.

For $0<t\le c_0 R/M$ expand $e^{tZ}$ up to a remainder bounded by $C t^2 Z^2$. The previous bounds imply
\[
     \mathbb E(e^{-tT_{j-1}}\mid\nu)\le
       \exp\big(-(t-C_1 t^2 M/j^2)T_j+C_1 t M/(jF)\big).           \tag{8}
\]
Starting with $t_R=c_0R/M$, put $t_j=t_{j-1}-C_1t_{j-1}^2 M/j^2$. For small $c_0$ these parameters stay in $[t_R/2,t_R]$, since the total decrements are bounded by $C_1t_R^2 M/R$. Iterate (8) to obtain
\[
           \mathbb E e^{-t_R T_R}
            \le \exp(-t_R T_n/2+C_1t_R M H/F).
\]
Initially $u_i\ge1/2$ for $i\le m$, so $T_n\ge m/16$. Make $C$ in the hypothesis large enough to have $C_1 M H/F\le m/128$. Markov's inequality gives $T_R\ge m/128$ outside an event of probability at most $\exp(-c m R/M)$. Each term is at most one and active terms satisfy $\nu_i\ge R F/8$. This proves the proposition.

