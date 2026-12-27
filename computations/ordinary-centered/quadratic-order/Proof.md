# A quadratic bound for orders of coincidence in the adjacent lift

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Result

Let $b=a+1$. Take $\lambda$ of size $a(a+1)$ with exactly $a$ rows and $\lambda_a=1$. Put
$$
        \mu=\lambda-(1^a),\qquad
        g=\sum_{j<a}(a+1-\lambda_j)_+ .
$$
Use the [two-operator map](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) $\mathcal L$ on $X=\bigwedge^a\operatorname{Sym}^a V$ for $\dim V=a-1$. A vector belongs to $X_{\ge r}$ when substituting $x+\epsilon z/2,x-\epsilon z/2$ in its first two slots gives zero through degree $r-1$ in $\epsilon$. This includes zero. Use $[\mu]$ for a space of highest vectors.

**Theorem 1.** For every odd $R\ge3$,
$$
          \boxed{\quad a\ge8192(R+g)^2\quad\Longrightarrow\quad
                 \ker\mathcal L[\mu]\subseteq X_{\ge R+2}[\mu].\quad}    \tag{1}
$$

If $S,T$ are the ordinary source and target multiplicities at $\lambda$, then under (1)
$$
               T\ge\operatorname{rank}\mathcal L[\mu]
                   \ge S-\dim X_{\ge R+2}[\mu].
$$
Indeed removing one determinant identifies the multiplicities at $\lambda$ with those at $\mu$ in the domain and target of $\mathcal L$. The map is $\pi(D+\mathrm i B)$ where $D$ extracts one letter from each argument into a new receiver, $B$ adds the terms obtained by omitting one extraction and swapping that slot with the receiver, and $\pi$ passes to the determinant quotient. See [the definition and kernel equations](../first-and-third/Proof.md#2-the-residual-first-derivative).

For example, if $a$ is odd, $r\ge3$ odd and $a\ge8192r^2$, the [cofactor construction](../fixed-order/Proof.md#7-a-family-below-the-first-row-cutoff) gives
$$
       \operatorname{rank}\mathcal L[\mu]\ge p(r),\qquad
                   \mu=(2a-r,a+r,a^{a-3}),
$$
where $p(r)$ is the partition number. Here $r$ can grow on the scale of $\sqrt a$ with a small constant. At $r=3$ and $g\le1$ the [earlier argument](../first-and-third/Proof.md#1-result) gives order at least five for $a\ge7$.

This improves the [fourth-power threshold](../growing-order/Proof.md) on the kernel. The [ordinary inequality](../first-coordinates/Proof.md) already holds in a larger asymptotic range of these shapes in this project. This argument leaves higher orders open and does not settle unrestricted Foulkes.

## 2. Reduction and notation

We recall the reduction in [Fixed orders, Sections 2 to 4](../fixed-order/Proof.md#2-the-polynomial-to-be-tested) and [Orders growing with the width, Sections 2 to 4](../growing-order/Proof.md#2-coefficients-as-independent-variables). Suppose a lost vector has exact odd order $r\le R$. For $r=1$ the necessary first derivative equation is justified separately in [the cubic argument, Section 2](../first-and-third/Proof.md#2-the-residual-first-derivative). A nonzero initial coefficient requires a nonzero formal input $H$ killed by (3) below, for some integers
$$
  0\le t\le r,\quad 0\le p\le g,\quad P=r+p-t,\quad
  n=\max(3,r+p),\quad L=2n,\quad d=a-1,\quad m=a-2 .
$$
Here $t$ is the last part of a residual type and $p$ is its deficit from $a$ among the first $m$ rows. The size condition implies $a\ge8192 n^2$. For even $a$ the reduction already excludes the vector by alternation on $m>P+1$ sites, with $m\ge P+p$. Take odd $a$ in the argument below.

At $d$ sites use vector columns $X_i$, auxiliary rows $b_i$, scalars $w_i$, and a separate common shift $\xi$. A moment is a sum over the sites, written
$$
        [X^\beta b^\gamma w^h]=\sum_i X_i^\beta b_i^\gamma w_i^h,
                      \qquad \omega=|\beta|-|\gamma|-h .
$$
Its imbalance is $\omega$. Omit the constant monomial. The relations are $[X]=[Xb]=0$. The remaining formal moments can be used as independent symbols in the total degrees through $2n$ used here, by the [degree and matrix argument](../growing-order/Proof.md#2-coefficients-as-independent-variables). Its hypotheses $d\ge 2n$ and $m\ge P+p$ hold. Only these inequalities from the width are used for that independence. Our input uses balanced moments, with total degrees in $X,b,w$ equal to $P,p,r-t$ respectively. Call $Z=[Xw]$ the first moments and the other balanced moments of vector degree at least two the higher moments.

With $i$ as receiver and $u_j$ scalar variables for $j\ne i$, put
$$
     T_0=1-\sum_{j\ne i}u_j,\quad M_i=\xi T_0+w_i-\sum_{j\ne i}u_jw_j,
                  \quad N_i=b_i-\sum_{j\ne i}u_j b_j.
$$
Form $K_i$ by taking the coefficient of $\prod_{j\ne i}u_j$ in
$$
  T_0^{a-r-p}M_i^t
     H\big((X_j+u_j X_i,\ b_jT_0-N_i,\ (\xi+w_j)T_0-M_i)_{j\ne i}\big)       \tag{2}
$$
and dividing by $(-1)^m a!/2$. Use the exact first moment substitution $T_0Z$ before expanding. The necessary condition is
$$
       \mathcal A_a H=
          \sum_i(\partial_{w_i}-\alpha(\xi+w_i)\partial_{w_i}^2)K_i=0,
                  \qquad \alpha=\frac{a-r+2}{2(a-r+1)} .              \tag{3}
$$

Here is the counting rule for (2). A main scalar or auxiliary factor is $\xi T_0$ in $M_i$, or $w_jT_0,b_jT_0$ in a higher moment. A different choice is a loss, including when it is differentiated. Taking a vector letter to the receiver via $u_j X_i$ is a move. Let
$$
 \begin{array}{ll}
 e=\text{number of losses},&s=\text{number of moves},\\
 v=\text{number of losses supplying a separate }u\text{ label},
                 & q=s+v .
 \end{array}
$$
Thus $q$ labels must be distinct and different from $i$. Other higher moments have their own labels restricted only to differ from $i$. A move leaves at least one vector letter in its donor. The exact normalized multiplier from the squarefree extraction is
$$
                         \frac{2(-1)^q}{(a)_e(2+q-e)!}.              \tag{4}
$$
Here $(a)_e$ is falling and a negative factorial in the denominator gives a zero term. This follows by choosing the other $m-q$ variables from $T_0^{a-e}$.

In expanding into products of moments, enforce distinctness of the $q+1$ labels including the receiver by summing over signed permutations with labels identified along each cycle. Indeed the sum of signs of the stabilizer of a tuple is zero unless all its labels are distinct. For the other higher moments use independent exclusions of the receiver. Only an empty receiver block after identifications can supply the scalar $d$.

Use the leading operator $\mathcal A$ consisting of the terms at $e=0$ with $\alpha$ replaced by $1/2$, together with
$$
                           2t\xi^{t-1}H-2\xi^t D_0 H,                 \tag{5}
$$
where $D_0$ differentiates higher moments by a common shift of their scalar letters, holding $Z$ fixed. Omit the first summand at $t=0$. The exact terms at $e=1$ with an empty receiver block equal $d/a$ times (5). These descriptions follow from (4), or see [the leading operator](../growing-order/Proof.md#4-the-part-of-the-operator-to-invert).

## 3. Weights for recovery

Use weighted sums of absolute coefficients. Write $B$ for the number of moment factors of an input monomial and $z$ for its number of first moments $Z$, counting multiplicity. For $t>0$ use weight $L^B$ and observe only the coefficient of $\xi^{t-1}$ with every moment balanced, with the same weight. For $t=0$ use input weight
$$
                   L^{B-z}W_z,\qquad W_0=r,\quad
                     W_z=L\quad(z>0).                              \tag{6}
$$
Here $z$ counts occurrences of the whole vector of first moments, with one occurrence per coordinate factor.

At $t=0$ observe the following disjoint sets, requiring every moment to contain a vector letter. A pure pair is a moment with two vector letters and no others. Write $B',z'$ for the corresponding counts in the output.

| set | power of $\xi$ | moment conditions | weight |
|---|---:|---|---:|
| $C_2$ | 1 | one pure pair, all others balanced | $L^{B'-z'}/\binom{z'+2}{2}$ |
| $C_1$ | 0 | one pure pair, one moment of imbalance $-1$ and vector degree $h\ge1$, others balanced, $z'=0$ | $L^{B'}/((B'-1)h)$ |
| $C_0$ | 0 | one moment of imbalance $+1$ and vector degree at least two, others balanced, $z'=0$ | $L^{B'}$ |

Write $\|\,\cdot\,\|$ for the input norm and $\|\,\cdot\,\|_*$ for the weighted sum on the observed coefficients. The first moments are counted separately because a derivative of $Z$ can remove a factor without a loss. In $C_1$ the size and number of possible donors appear in the denominator because the recovery formula divides by both.

**Lemma 2.** Except when $(r,t,p)=(1,0,0)$,
$$
                          \|H\|\le30\|\mathcal A H\|_* .              \tag{7}
$$

**Proof.** When $t>0$, (5) gives precisely $2tH$ in the observed part. For $t=0$ decompose $H$ into $H_{\ge2},H_1,H_0$ by $z$, and write $c_j$ for the observed norm on $C_j$. We recall the recovery operations to track their exact costs.

In a term without losses a pure pair must come from the receiver. In $C_2$ both derivatives act on $Z$ and nothing else joins the receiver. Changing the pure pair back to two first moments recovers every input with $z\ge2$ multiplied by $-\binom z2$. Since $B'=B-1$ and $z'=z-2$, the weight in $C_2$ gives $\|H_{\ge2}\|\le c_2$.

For $C_1$ one derivative acts on the only $Z$ and one vector letter moves from a higher moment. The second derivative would supply $w_i$ and spoil purity. The donating moment of original vector degree $h+1$ is recognized by its imbalance $-1$. The coefficient is $-1/3$ by (4). To see the inverse, write $H_1=\langle Z,F\rangle$ and for fixed auxiliary and scalar powers in the donor put
$$
              Q(X)=\sum_{|\beta|=h+1}
                    X^\beta\frac{\partial F}{\partial [X^\beta b^\gamma w^j]} .
$$
Read the pure pair as letters of $W$ and the remaining donor vector letters as $X$. The observed expression is $-B(W,X)/3$ where $B(W,X)=W\cdot dQ(X)[W]$. Euler gives
$$
        h Q(X)=\left.\nabla_W B(W,X)\right|_{W=X}
                             -\frac1{h+1}\nabla_X\big(B(X,X)\big).
$$
Thus the unweighted recovery costs at most $3(2+(h+2)/(h+1))/h\le12/h$. Restoring the first and donating moments and summing gives each input multiplied by the number of higher moments $B'-1$. This is positive since the only possibility with $z=1$ and no higher moment is the exception in the lemma. Divide by $B'-1$. Now $B'=B$ and the input weight is $L^B$, giving $\|H_1\|\le12c_1$.

The $H_0$ term on $C_0$ is $-2D_0H_0$. Restoring one scalar letter to the positively imbalanced moment gives $-2rH_0$, accounting for the factor $r$ in (6). The other contributions come from exactly one or two first moments, all differentiated. With $s$ moves the receiver has imbalance $1+s$ after the prefactor. All $s$ moving labels must join it. Their one cycle with the receiver costs $s!$ in the signed expansion. The derivative including the prefactor has absolute coefficient one. The weight ratio is at most $L^{-s}$ before other exclusions, since $B'\le B-z+1-s$. Each additional exclusion identifying a higher moment with the receiver costs another $1/L$. Thus the ratio on either input part is at most
$$
          (1+1/L)^n\sum_{s=0}^n\binom ns L^{-s}
                          \frac{2s!}{(2+s)!}
                          \le(1+1/L)^{2n}<3 .
$$
It follows that $2\|H_0\|\le c_0+3\|H_1\|+3\|H_{\ge2}\|$. This gives (7). $\square$

## 4. Counting the error

**Lemma 3.** Put $x=n^2/(a-n)$. Under $a\ge8192 n^2$ we have
$$
                      \|(\mathcal A_a-\mathcal A)H\|_*
                                      \le244x\|H\| .                 \tag{8}
$$

We prove this per monomial. In what follows $j=1,2$ is the derivative order and $k$ is the number of derivatives falling on first moments. The other $j-k$ derivatives require losses. In the signed permutations on the receiver and $q$ specified labels let $u$ be the reduction in number of blocks from identifying entries along cycles. Initially there are $B-k+1+v$ labels counting the receiver. If the receiver block is nonempty after all identifications, then
$$
                B'\le B-k+1+v-u,\qquad z'\ge z-k .                  \tag{9}
$$
Further identifications from independent exclusions decrease the first bound by one each. Untouched first moments are free factors.

Before identification the receiver has $k+s$ vector letters. The losses can leave at most $e-(j-k)-v$ auxiliary or scalar letters there, and the prefactor can leave at most $j-1$ more. The receiver imbalance is at least $q+1-e$. It is at least $q+2-e$ in $C_2$, where the prefactor supplies $\xi$. Each specified label has imbalance at least $-1$ and the other higher moments have nonnegative imbalance. Hence each unit of decrease in the receiver imbalance needs at least one identification counted in $u$.

### 4.1. Nonempty receiver except for a pure pair in $C_1$

In $C_0$ and $C_2$ we need $u\ge q-e$. This also suffices as a lower bound in $C_1$ when the receiver is not the pure pair, since its final imbalance is then at most zero. At $t>0$ we need $u\ge q+1-e$.

For $t=0$, by (6) and (9), the weight ratio is bounded above by
$$
        L^{e-s}\frac{L}{W_z}
          \begin{cases}
                 1/\binom{z'+2}{2}&\text{in } C_2,\\
                 1 &\text{in } C_0,C_1 .
          \end{cases}                                               \tag{10}
$$
In $C_0,C_1$ we used $z=k$. At $t>0$ the bound is $L^{e-s-k}$. Each extra independent exclusion that identifies a label with the receiver improves these bounds by $1/L$.

For $e\ge1$ the cost of choosing the losses, their terms and the derivatives, including the prefactor and the part of the weight beyond $L^{e-s}$, is at most
$$
                             8e^2\binom ne 2^e .                     \tag{11}
$$
Here are details.

* There are at most $\binom ne$ ways to choose the loss factors, with two terms per loss. We have $\alpha\le11/20$.
* For $t=0,z>0$ the factor $L/W_z$ is one. The first derivative requires $z=k=1$ on the observed outputs of power zero. For the second derivative the cost of choosing $k=0,1,2$ differentiated first moments in order is bounded by $1,2,2$ respectively after the division in $C_2$, since $z'\ge z-k$. These bounds also hold without that division at $z=k$. The two prefactors together therefore give a total derivative cost at most $1+2\alpha(e(e-1)+4e+2)\le8e^2$.
* For $t=0,z=0$ designate the scalar loss hit by the first derivative. This replaces $\binom ne$ by at most $r\binom{n-1}{e-1}$. Multiplying by $L/r$ and allowing the second derivative and its prefactors costs at most $2e(1+2\alpha(e-1))$ times the original binomial.
* For $t>0$, $L^{-k}$ pays for choosing first moments since $n/L=1/2$. The remaining cost is at most $(e+1/2)+2(e+1/2)^2\le6e^2$.

There are at most $(q+1)!$ signed permutations. Together with the factorial in (4) this costs
$$
       \frac{(q+1)!}{(2+q-e)!}
                  \le(e-1)!\binom{s+e+1}{e-1},                      \tag{12}
$$
because $v\le e$. When $e=1$ this ratio equals one. Moves and independent exclusions each sum to at most $(1+1/L)^n$ by (10) and the extra $1/L$ per exclusion. Thus at $e=1$ the total ratio is at most
$$
                        2\cdot 8\cdot n\cdot 2\cdot L\cdot 3/a
                                      \le192x .                      \tag{13}
$$
For $e\ge2$ bound the binomial in (12) by $2^{s+e+1}$. The factor $2^s$ is absorbed by the move sum $(1+2/L)^n<3$ and the exclusions cost less than two. Using $\binom ne (e-1)!\le n^e/e$ and $(a)_e\ge (a-n)^e$, the bound at that $e$ is
$$
       \frac{2\cdot8 e^2\binom ne 2^e L^e\cdot6(e-1)!\,2^{e+1}}
                     {(a)_e}\le192 e(8x)^e .                        \tag{14}
$$

### 4.2. The receiver is the pure pair in $C_1$

This is the case where the denominator $(B'-1)h$ matters. Purity rules out the prefactor $w_i$ of the second derivative, so $j=1$ and $k=z=0$ or $1$. All losses except a differentiated loss must supply separate labels. Hence $v=e-1+k$.

The moment of imbalance $-1$ must contain a moved donor. Indeed it contains a vector letter by our restriction on outputs. A separate scalar or auxiliary label cannot be identified with an unmoved higher moment away from the receiver, because those moments are only excluded from the receiver. Thus $s\ge1$. The receiver starts with $k+s$ vector letters. If it starts with one, the only possibility is $k=0,s=1$. To get a second letter it would have to absorb the sole moving donor, since every unmoved higher moment has at least two letters. This would leave no donor for the deficient moment. Consequently
$$
                   s=2-k,\qquad q=e+1 .
$$
No other label joins the receiver, even by an independent exclusion. Its two letters are already present and it must remain pure.

Let $J=B-z$ be the number of higher moments and $d_1,\ldots,d_J$ their vector degrees, all at least two. At least $J-s$ of these moments survive separately, and there is also the deficient moment. Hence $B'-1\ge J-s+1\ge J/2$. If donor $l$ contributes to that deficient moment then $h\ge d_l-1$. For each fixed identification pattern we may bound the sum over move choices, including the weight divisor, by
$$
 \sum_{\substack{S\subseteq [J]\\ |S|=s}}
       \left(\prod_{i\in S}d_i\right)
               \sum_{l\in S}\frac{2}{J(d_l-1)}
                         \le \frac{4n^{s-1}}{(s-1)!}.                 \tag{15}
$$
For this inequality use $d_l/(d_l-1)\le2$ and sum the other $s-1$ choices using $\sum d_i\le n$. Equivalently one can fix the moving set first and bound every identification by the displayed sum over $l$ before multiplying by the number of permutations.

The weight ratio without the divisor is bounded by $L^e(L/W_z)L^{1-s}$ by (9) with $v=e-1+k$. For $k=1$ the derivative is forced, $s=1$, and (15) costs at most four. For $k=0$ the choice of the differentiated scalar with $L/W_z$ costs at most $2e$ times the loss binomial as in Section 4.1. Here $s=2$ and $L^{1-s}$ times (15) is at most two. In either case the combined cost is at most $4e$ beyond $\binom ne 2^e L^e$. Using $q=e+1$ in (4) the norm ratio at each $e\ge1$ is at most
$$
      \frac{2\cdot4e\binom ne 2^e L^e (e+2)!}{6(a)_e}
                        \le\frac43 e(e+1)(e+2)(4x)^e .               \tag{16}
$$
This is $32x$ at $e=1$.

### 4.3. Empty receiver and the leading multiplier

If the receiver block stays empty, $s=k=0$ and every loss has to be differentiated or supply a separate label. No such separate label is possible in the observations, since its block would contain no vector letter. Thus $e=j$. The first derivative gives the $d/a$ multiple of (5). At $t>0$ only the first term of (5) is observed and the error is at most $2t/a$. At $t=0$ only inputs without $Z$ can contribute here and the weight $r$ gives an error at most $2/a$.

For two derivatives with an empty receiver the prefactor must supply $\xi$. The multiplier before the derivatives and prefactor is $2d/(a)_2=2/a$. At $t>0$ both derivatives must hit $M_i$ factors to give $\xi^{t-1}$. The cost including the preceding first derivative error is at most $2t^2/a$. At $t=0$ there are at most $r(r-1)$ ordered choices of two scalar letters, and the output weight is at most $L^{B-z}$ while the input weight is at least $rL^{B-z}$. Thus the two errors together are bounded by $2n^2/a$ for either value range of $t$.

For $e=0$ the only change from the leading operator is in $\alpha$. There is no such contribution to the observation for $t>0$. At $t=0$ the second derivative terms at the leading multiplier have norm ratio at most one on $C_2$, zero on $C_1$, and at most three on $C_0$, as in Lemma 2. The relative change $2\alpha-1\le 2/a$ therefore costs at most $8/a$.

### 4.4. Total

For $e\ge2$ the sum of (14) and (16) is at most $1024 e(8x)^e$, since $(e+1)(e+2)/2^e$ is decreasing there. We have $x\le1/8191$. The series satisfies
$$
       1024\sum_{e\ge2} e(8x)^e
            =1024(8x)^2\frac{2-8x}{(1-8x)^2}\le17x .
$$
The nonempty terms of order $e=1$ cost at most $(192+32)x$ by (13), (16). Section 4.3 costs at most $3x$ since $n\ge3$. This proves (8). $\square$

## 5. The order-one exception and conclusion

If $\mathcal A_a H=0$, Lemmas 2 and 3 give
$$
                     \|H\|\le30\cdot244x\|H\|
                           \le\frac{7320}{8191}\|H\| .
$$
Thus every nonexceptional input is excluded. At $r=1$ it remains possible in (3) that $t=p=0$. The corresponding first derivative on the original slots has just the residual type $(a+1,a^{m-1},0)$ by [the one-dimensional highest space calculation](../first-and-third/Proof.md#2-the-residual-first-derivative). The [argument retaining the cubic term](../first-and-third/Proof.md#3-keeping-both-orders) now applies. In detail, the only conclusion needed from Lemma 2 of that paper is the residual type just obtained. Sections 3 to 5 there use $a\ge7$, the kernel equations, and the highest weight conditions. They exclude that type as a nonzero first derivative. This step has no dependence on the old fourth-power bound.

We have therefore excluded every possible odd order $r\le R$ under (1). This proves Theorem 1. The constant 8192 is sufficient for the error estimate. No claim of optimality is made.
