# A finite interval of exact differences

This calculation is independent of the stationary estimates. It uses the [mixed character formula at base one](../durfee-interval/Shell.md#2-proof). As in the other drafts, independent review is pending.

## 1. A price criterion

Fix $b>a\ge H\ge k\ge3$ and a legal partition of $ab$ of the form
$$
   \lambda=(A,B,\gamma_1+1,\ldots,\gamma_{k-2}+1,1^{H-k}),
$$
where $\gamma$ is a partition with $k-2$ positive parts. Denote the ordinary coefficients by $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Put $s=a-H$, $t=b-H$. Take any prices
$$
   1=p_2\le p_3\le\cdots\le p_k .
$$
In increasing order with repetitions let $c_i$ be the costs $p\cdot v$ of all nonnegative integral vectors on axes $2,\ldots,k$. Write
$$
  \Omega_H=\sum_{i=1}^H c_i,\qquad
  E=B-1+\sum_{i=3}^k p_i\gamma_{i-2}-\Omega_H,\qquad
  P_l(x)=\prod_{i=1}^l(1-x^i)^{-1}.
$$

Take $W=\mathbb C^{k-2}$ with letters on axes $3,\ldots,k$. Let $D_r(x)$ be the graded multiplicity of $\mathbf S_\gamma W$ in
$$
        \bigwedge^r\left(\mathbb C[x]\otimes
                              \bigoplus_{d\ge1}\operatorname{Sym}^d W\right),   \tag{1}
$$
graded by total degree in $x$. Each coefficient at this fixed $\gamma$ is finite and one can cut the inside sum at $|\gamma|$. In particular $D_0=0$.

**Theorem 3.** If
$$
                      E<s+\min(c_{H+1},p_3),                                  \tag{2}
$$
then
$$
 \boxed{\quad
 T-S=[x^{B-1}]\sum_{r=1}^H
       x^{\binom{H-r}2}(1-x)D_r(x)
              \left(P_{s+r}(x)P_t(x)-P_{t+r}(x)P_s(x)\right)\ge0 .
       \quad}                                                                \tag{3}
$$
Write $m_r$ for the least degree in $D_r$, taking $+\infty$ if zero. In this interval the inequality is strict exactly when
$$
             B-1\ge s+1+\min_{1\le r\le H}
                                  \left(\binom{H-r}2+m_r\right).              \tag{4}
$$

The result holds at all degrees, including $H=a$. Unlike [the first possible difference](../durfee-interval/Shell.md#3-the-first-possible-difference), the interval can allow arbitrarily many values of the second row with strict inequality. A small $p_3$ can make the interval short. The strict cutoff in (2) matters. At $(a,b,\lambda)=(3,4,(6,4,2))$ use $p=(1,2)$. Then $E=2=c_4=p_3$ and $s=0$. The proposed right side at equality would give $[x^2]\,(P_1^2-P_2)=1$. The [ordinary cycle traces](difference.txt) give $S=T=1$.

### 1.1. Terms that cancel

Use [the exact expansion (3)](../durfee-interval/Shell.md#2-proof) with $x=x_2$, $x_1=1$ and $M=(B-1,\gamma)$. It extracts $x^M z^H y^{n-H}$ from
$$
 \Delta\prod_{i=1}^k(1+yx_i/z)^{-1}
   \prod_{|v|\le f-1}(1+z x^v)
   \prod_{|v|\le f}(1-yx^v)^{-1},\qquad
           \Delta=\prod_{i<l}(1-x_l/x_i),
$$
at $(n,f)=(a,b),(b,a)$. In a term let $j$ be the degree from the first reciprocal product and $l$ the number of nonconstant multiset letters. There are $H+j$ distinct exterior sites. Once the multiset units are left out, only the constraint $j+l\le n-H$ and the degree caps depend on the endpoint.

Compare both endpoints on the common unlimited set of choices before those constraints. A difference requires $j+l\ge s+1$, or some exterior degree at least $a$, or some multiset degree at least $a+1$. All root costs are nonnegative. Note $c_H\le H-1$, $c_{H+1}\le H$ and $E<a$ by (2).

* If $j+l\ge s+1$ and $j\ge1$, then $E\ge j c_{H+1}+l\ge s+c_{H+1}$. A multiset letter involving a later axis or a root crossing from 1 or 2 to a later axis gives $E\ge j+l+p_3-1\ge s+p_3$.
* A multiset degree greater than $a$ is impossible. An exterior degree at least $a$ with $j\ge1$ gives $E\ge a$ since at least $H$ other exterior sites remain. For $j=0$ it gives $E\ge a-c_H\ge s+1$. If that large site uses a later axis, or if any multiset letter uses one, or if a crossing root is used, there is an additional cost at least $p_3-1$, again impossible.

Consequently for the **difference** we may keep only $j=0$, scalar multiset sites and no crossing roots. The exterior sites involving later axes may have their degree caps removed at both endpoints, since any such site of degree at least $a$ would already violate (2). Roots among later axes extract exactly (1). The remaining root is $1-x$.

### 1.2. The two scalar factors

With $r$ exterior sites involving later axes, put $J=H-r$. The $J$ distinct scalar sites and $n-H$ scalar multiset sites give
$$
  x^{\binom J2}{f\brack J}_x{f+n-H\brack n-H}_x
           =x^{\binom J2}P_{f-J}P_{n-H}\prod_{i=J+1}^{a+b-H}(1-x^i).
$$
This uses the Gaussian binomial formulas for subsets and multisets of exponents, with $0\le i<f$ and $0\le i\le f$, respectively. The upper product limit is the same at both endpoints. The difference of the two $P$ products is the bracket in (3), of order at least $s+1$ at zero.

We show the product with indices above $J$ can be omitted in this difference at the requested degree. If $[x^u]D_r>0$, the weight $\gamma$ itself occurs, so take the corresponding $r$ distinct sites and add the $J$ scalar sites $0,\ldots,J-1$. Their excess cost over $\Omega_H$ is at least $(c_H-J)_+$. Indeed if $J<c_H$ the scalar site $J$ is missing and it can replace some site of cost at least $c_H$. Therefore using a nonconstant term of the upper product would require
$$
                   E\ge (c_H-J)_+ + s+1+J+1\ge s+c_H+2 .
$$
This is impossible since $c_{H+1}\le c_H+1$, by taking the next integer cost on the scalar axis if necessary. This proves (3) as an identity.

### 1.3. Positivity and strictness

For $r\ge1$, $(1-x)D_r$ is coefficientwise nonnegative. In the tensor power before taking the alternating subspace, multiply by $X_1+\cdots+X_r$ in the $r$ independent scalar variables. This is an injective degree-one operator commuting with permutation of the sites and with $\mathrm{GL}(W)$. Hence the graded multiplicities in (1) are weakly increasing. Their first positive coefficient is preserved in $(1-x)D_r$.

The bracket in (3) is
$$
             P_s P_t\left(
                 \prod_{i=1}^r(1-x^{s+i})^{-1}
                    -\prod_{i=1}^r(1-x^{t+i})^{-1}\right).
$$
For each nonzero list of multiplicities in the two products the corresponding difference of powers is $x^d(1-x^h)$ with $d\ge s+1$ and $h\ge1$. Since $t\ge1$, $P_t$ contains $(1-x)^{-1}$, proving nonnegativity. In fact every degree starting at $s+1$ is positive. If $s\ge1$ use the single occurrence of index 1 and the extra $(1-x)^{-1}$ in $P_s$. If $s=0$ use arbitrarily many copies of index 1, one choice for each starting degree. This proves (4) and the theorem. $\square$

## 2. A hook product and an adjacent family

There is a version of (3) requiring no exterior multiplicities. Take $Q=|\gamma|$, $J=H-Q\ge2\gamma_1$ and
$$
    B=1+\binom J2+\sum_i\binom{\gamma_i}2+E,\qquad
    0\le E\le s+\min(J-\gamma_1-1,J+1-2\gamma_1).
$$
Use prices $p_{i+2}=J-\gamma_i$. The $H$ cheapest sites are precisely the $J$ pure scalar powers through $J-1$ and, for each later axis $i+2$, a single unit there times scalar powers through $\gamma_i-1$. Indeed two later units cost at least $2(J-\gamma_1)\ge J$. Thus $c_H=J-1$, $c_{H+1}=J$, and $E$ has the meaning in Theorem 3.

For $r<Q$ in (1), some site has at least two later units. Its excess over the last occupied level is at least $J+1-2\gamma_1$. As the bracket of (3) starts in degree $s+1$, this cannot contribute. For $r>Q$ the multiplicity is zero. For $r=Q$ all later degrees equal one. Exterior Cauchy gives $D_Q=s_{\gamma'}(1,x,x^2,\ldots)$, and principal specialization gives
$$
 T-S=[x^E]\,(1-x)
            \prod_{\square\in\gamma}\frac1{1-x^{h(\square)}}
                 \left(P_{s+Q}P_t-P_{t+Q}P_s\right),                         \tag{5}
$$
where $h(\square)$ is the hook length. Indeed the initial exponent in the specialization is $\sum_i\binom{\gamma_i}2$. In this range the difference is positive exactly for $E\ge s+1$.

For example take $m\ge1$, $a=H=2m+2$, $b=a+1$, $\gamma=(1^m)$ and $1\le E\le m$. Thus
$$
            \lambda=(ab-B-3m,B,2^m,1^m),\qquad B=1+\binom{m+2}2+E.
$$
These are legal by direct substitution. We get
$$
                 T-S=[x^{E-1}]\prod_{i\ge1}(1-x^i)^{-2}.                      \tag{6}
$$
Indeed $(1-x)(P_m P_1-P_{m+1})=(x-x^{m+1})P_{m+1}$, and the hook product is $P_m$. Thus the gap counts ordered pairs of partitions of total size $E-1$. For $m=4,E=4$, the gap is $20-10=10$.

For this particular family one can also count the endpoints separately by the three finite factors in [the check](pairs.py). For $E\le m$ there can be no reciprocal correction, no nonscalar multiset site and no exterior site carrying two later letters. A crossing root costs at least $m$ and equality would leave exactly the unique cheapest exterior set. This set already has one unit on each later axis, so a crossing is impossible by total later degree. Thus the later sites give the complete symmetric function of degree $m$ on powers through $f-2$, with no other changes to the scalar extraction of Section 1.2.

This example concerns labels ending in ones, outside the full-height adjacent theorem requiring two complete columns.
