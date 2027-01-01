# Scalar growth for the support quotient

Write $\sigma=\pi/\sqrt6$, $h=\sqrt K/\sigma$ and $L=\log h$. We take $K\to\infty$, $N\ge hL$ and $m=N,N+1$. Let $U_m$ denote the permutation representation and $V_m$ the sum-zero representation. Set $P_j(m)=\operatorname{Sym}^j U_m$, $R_j(m)=\operatorname{Sym}^j V_m^*$ and $\langle X,Y\rangle_m=\dim(X\otimes Y)^{\mathfrak S_m}$. Write $[\theta:X]$ for Specht multiplicity.

## 1. The recurrence

Write
$$
       p_\theta(j)=[\theta:P_j(m)],\qquad
       S_\theta(z)=\sum_{j\ge0}p_\theta(j)z^j
                         =s_\theta(1,z,z^2,\dots)
$$
when $\theta\vdash m$. Call $c=m-\theta_1$ the tail size. Coefficients at negative indices are zero. Write $n(\theta)=\sum_i(i-1)\theta_i$. We use the two forms
$$
 S_\theta(z)
  =\prod_{i=1}^m(1-z^i)^{-1}\sum_{T}z^{\operatorname{maj}(T)}
  =z^{n(\theta)}\prod_{\square\in\theta}(1-z^{d(\square)})^{-1}. \tag{1}
$$
Here $T$ ranges over standard tableaux of shape $\theta$ and $d(\square)$ is the hook length. The first follows by standardization as in [the scalar tableau formula](../missing-site/Scalar.md#2-larger-supports-by-a-slide). The second is the [stable principal specialization formula](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/sf/schur.html), Stanley, *Enumerative Combinatorics II*, Corollary 7.21.3.

We need two versions of the following estimate, with constants independent of $\theta$ and $0\le s\le t\le K$. The estimate is
$$
           p_\theta(s)\ \le\ O(1)\exp(-\beta(t-s)/h)\,p_\theta(t).     \tag{2}
$$

* For $m=N,N+1$ the estimate holds at every shape for any fixed $0<\beta<1$.
* For any fixed $0<\beta<\sqrt2$ it holds at all shapes with $c\ge M_0h$, for a sufficiently large constant $M_0=M_0(\beta)$.

To prove this use a product $P(z)=\prod_{d\in\mathcal A}(1-z^d)^{-1}$ for positive integers $d$ with multiplicity, containing a one. The coefficients $p(t)$ are nondecreasing. By logarithmic differentiation
$$
        tp(t)=\sum_{j=1}^t a_jp(t-j),\qquad
                    a_j=\sum_{\substack{d\in\mathcal A\\d\mid j}}d .
$$
It suffices that some fixed $A>0$ give
$$
            \sum_{j\le Ah}a_j\exp(-\beta j/h)>K .                     \tag{3}
$$
Indeed (2) for the product then holds with constant $\exp(\beta A)$ for gaps at most $Ah$ by monotonicity. For a larger gap induct on the gap, applying the recurrence at $t$ and retaining $j\le Ah$.

If every integer from one through $\lfloor Ah\rfloor$ occurs, the left side of (3) divided by $h^2$ is at least
$$
        \sum_{l=1}^{J}\int_0^{A/l} y\exp(-\beta l y)\,dy-o(1)         \tag{4}
$$
for any fixed $J$, by taking terms $j=ld$ and Riemann sums. As $A,J$ increase the expression without the error tends to
$\sum_{l\ge1}(\beta l)^{-2}=\sigma^2/\beta^2$. Since $K=\sigma^2 h^2$, this proves the first version of (2) for the product in the first expression in (1). Here $m\ge hL$ is large enough for all fixed $A$. Multiplication by the nonnegative standardization sum preserves (2), by applying the estimate at degrees shifted by the cost of each tableau.

For the second version, take the hook product in (1). The case $n(\theta)>K$ is vacuous, so assume $n(\theta)\le K$. Then
$$
       \ell(\theta)\le1+\sqrt{2K}<2h,\qquad
             j\binom{\theta'_j}{2}\le n(\theta)\le K .
$$
The second inequality counts the contribution of the first $j$ columns. In particular $\theta'_j=O(\sqrt h)$ whenever $j\ge h$.

Fix $A,J$ so large that twice the sum of integrals in (4) exceeds $\sigma^2$ by a fixed positive amount. Set $H=A+2$. If $\theta_2\ge Hh$, take the last $\lfloor Ah\rfloor$ boxes in each of the first two rows. In each row $i=1,2$ their hook lengths
$$
                         \theta_i-j+1+\theta'_j-i
$$
are strictly increasing from right to left and at most $\lfloor Ah\rfloor+O(\sqrt h)$ since $j\ge h$. Thus each row supplies the integers through $\lfloor Ah\rfloor$ with at most $O(\sqrt h)$ omissions. Every missing integer $d$ costs at most $\sum_{l\ge1}d\exp(-\beta ld/h)\le h/\beta$, so both rows together give (3).

If $\theta_2<Hh$, every lower box has hook length $d\le(H+2)h$. At cutoff $(H+2)h$, its contribution to (3) is at least
$$
    d\left\lfloor\frac{(H+2)h}{d}\right\rfloor
               \exp(-\beta(H+2))\ \ge\
           \tfrac12(H+2)h\exp(-\beta(H+2)).
$$
There are at least $M_0 h$ such boxes, so (3) follows by choosing $M_0>2\sigma^2\exp(\beta(H+2))/(H+2)$. The enlarged cutoff works in both cases. Applying the product estimate at degrees shifted by $n(\theta)$ proves (2).

## 2. Two sources of growth

For any $\mathfrak S_m$-module $X$ put $D_X(j)=\langle P_j(m),X\rangle_m$. Extend by zero to negative indices. Then
$$
        D_X(s)\le O(1)\exp(-\beta(t-s)/h)D_X(t)
                       \qquad(0\le s\le t\le K)                     \tag{5}
$$
with any fixed $0<\beta<1$, by summing (2).

Fix now a rate $1<\beta<\sqrt2$ and a constant $\gamma>0$. For a sufficiently large constant $M$ depending only on the rate, (5) holds at this rate if
$$
 X=A_e(m),\qquad e+q\le m,\qquad
                  e\ge Mh,\qquad m-e\ge\gamma hL .
$$
In fact the estimate holds on each summand of the [singleton decomposition](Singleton.md). By restriction to $\mathfrak S_b\times\mathfrak S_{m-b}$, its generating function is
$$
          S_\rho(z) S_{(m-e,\tau)}(z),\qquad
             |\rho|=b,\quad |\tau|=e-b,\quad \tau_1\le q .         \tag{6}
$$
Use $S_\varnothing=1$. When $e-b\ge Mh/2$, the second factor already satisfies (2) at this rate by its tail size. The proof there uses only $n(\theta)\le K$ and the lower bound on the tail. Multiplying by a series with nonnegative coefficients preserves (5). Otherwise $b\ge Mh/2$ and $m-b\ge\gamma hL$. Use the first formula in (1) on each factor. We have two copies of every denominator up to $Ah$, with $A$ large enough for twice (4) to exceed $\sigma^2$. Indeed choose $M\ge2A$, as well as $M\ge2M_0$. The same recurrence proves (5).

## 3. One marked label

Whenever (5) holds and $0\le j\le K-3h$, we have
$$
        \langle U_m\otimes R_j(m),X\rangle_m
             \le O(1)\exp(-\beta(K-j)/h)D_X(K-1).                  \tag{7}
$$
To see this, first take one constituent $[\theta]$ of $X$. By restriction to $\mathfrak S_{m-1}$ and branching the multiplicity of $[\theta]$ in $U_m\otimes R_j(m)$ equals
$$
        [z^j]\prod_{i=1}^{m-1}(1-z^i)^{-1}
                  \sum_{T'}z^{\operatorname{maj}(T')},
$$
where $T'$ ranges over standard tableaux obtained by removing one corner of $\theta$ and filling the remaining boxes. The centered representation restricts to $U_{m-1}$. Apply the reverse slide of [the scalar argument](../missing-site/Scalar.md#2-larger-supports-by-a-slide). This bijects the tableaux $T'$ to tableaux of shape $\theta$ and shifts the descent cost by at most $\lfloor\sqrt{2K}\rfloor+1$ on contributing tableaux. By monotonicity of the product coefficients and adjoining the factor $(1-z^m)^{-1}$, the multiplicity is at most $p_\theta(j+\lfloor\sqrt{2K}\rfloor+1)$. Sum this last bound with the multiplicities in $X$ **before** applying (5). As $\sqrt{2K}<2h$, this gives (7). In particular the improved rate on (6) need not hold at every Specht constituent separately.

## 4. Comparing the two ranks

Here the rank in the elementary observation can be any positive integer $n$. Take $\theta=(n-c,\kappa)$ and $\theta^+=(n+1-c,\kappa)$ with $R=n-c-\kappa_1\ge1$. The following inequality is coefficientwise:
$$
                S_{\theta^+}(z)\le S_\theta(z)/(1-z^{R+1}).           \tag{8}
$$
Indeed in (1) extending the first row preserves the numerator and the lower hooks. In columns after $\kappa_1$ the first-row factors telescope to the extra denominator. Each of the other first-row hooks increases by one. If $\kappa$ is nonempty, retain a lower corner factor $(1-z)^{-1}$ while increasing each remaining first-row hook in turn. This weakly decreases every coefficient because
$$
                [z^j]\frac1{(1-z)(1-z^d)}=1+\lfloor j/d\rfloor .
$$
If $\kappa$ is empty the telescoping is equality.

Apply this with $n=N-b$, $\kappa=\tau$ in (6). Suppose $e\le E-1$ where $E=N-q$. The first-row margin is
$$
                   R=N-e-\tau_1\ge E-e\ge1 .
$$
Writing $D_m(j)=\langle P_j(m),A_e(m)\rangle_m$, we conclude
$$
 D_{N+1}(K-1)\le
     \left(1+\frac{O(1)}{\exp(\beta(E-e)/h)-1}\right)D_N(K-1).      \tag{9}
$$
Indeed the multiplicities of these summands are independent of $m$. Apply (5) to each summand at rank $N$ after expanding the extra denominator in (8), and sum the resulting geometric series. For the rate below one use (5) on each induced module separately. For the larger rate require $e\ge Mh$ and $N-e\ge\gamma hL$ as in Section 2. $\square$
