# Orders of coincidence growing with the width

Research draft of 27 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending. We work over $\mathbb C$.

## 1. A fourth-power bound

Keep the [two-operator lift and notation](../fixed-order/Proof.md#1-a-constraint-on-the-kernel) for ordinary Foulkes multiplicities at $b=a+1$. Take $\lambda$ of size $a(a+1)$ with exactly $a$ parts and $\lambda_a=1$, and put
$$
       \mu=\lambda-(1^a),\qquad
       g=\sum_{j<a}(a+1-\lambda_j)_+ .
$$
After removing one determinant the source is $X=\bigwedge^a\operatorname{Sym}^a V$ at weight $\mu$, with $\dim V=a-1$. For a vector in $X$, its order is the first nonzero power of $\epsilon$ when its first two arguments become $x+\epsilon z/2,x-\epsilon z/2$. Write $X_{\ge r}$ for the corresponding filtration including zero. For clarity, the lift is
$$
 \mathcal L=\pi(D+\mathrm i B),\qquad
 D=\prod_{j=1}^a E_{u v_j},\qquad
 B=D+\sum_i s_{u v_i}\prod_{j\ne i} E_{u v_j}.
$$
Here $E_{uv}=u\cdot\partial_v$, $s$ interchanges arguments and $\pi$ quotients by pairings of $u$ with vector-valued polynomials alternating in all $a+1$ arguments of degree $a-1$ at each. Use $[\mu]$ for highest vectors of weight $\mu$.

**Theorem 1.** If a nonzero vector in $\ker\mathcal L[\mu]$ has order $r\ge3$, then
$$
                           \boxed{\ a< 2^{17}(r+g)^4.\ }              \tag{1}
$$
In particular let $R$ be any odd integer at least three such that $2^{17}(R+g)^4\le a$. Then
$$
       \ker\mathcal L[\mu]\cap X_{\ge3}[\mu]\subseteq X_{\ge R+2}[\mu].
$$
If $\mu_1\le 2a-2$ the intersection on the left is the entire kernel by Pieri. In that case the rank is at least $\dim(X/X_{\ge R+2})[\mu]$, giving a lower bound on the ordinary target multiplicity. All orders are odd by alternation.

For instance, choose $a$ odd, $r\ge3$ odd and $a\ge 2^{17}r^4$. At
$$
           \lambda=(2a-r+1,a+r+1,(a+1)^{a-3},1)
$$
the rank is at least the number of partitions of $r$ by the [cofactor family](../fixed-order/Proof.md#7-a-family-below-the-first-row-cutoff). The order can now be taken proportional to $a^{1/4}$ with a sufficiently small constant. The [finite cubic calculation](../fixed-order/Proof.md#6-a-finite-certificate-for-order-three) has much smaller thresholds at that order.

The estimate concerns the map. The [ordinary inequality](../first-coordinates/Proof.md) was already obtained asymptotically for a wider range of these shapes. This proof leaves open the larger orders satisfying (1), order one, and the general conjecture.

## 2. Coefficients as independent variables

We recall the input from [the fixed-order calculation, Sections 2 to 4](../fixed-order/Proof.md#2-the-polynomial-to-be-tested). Suppose $a\ge 2^{17}(r+g)^4$. A loss at order $r$ requires a nonzero formal polynomial $H$ satisfying the test below for some
$$
        0\le t\le r,\quad 0\le p\le g,\quad n=r+p,\quad P=n-t .
$$
In that reduction $t$ is the last row of a residual type and $p$ its total deficit from $a$ in the preceding $m=a-2$ rows. The formal vector degree is $P$. For even $a$ alternation already excludes the expression since $m>P+1$. Take odd $a$ below, set $d=a-1$ and $L=2n$.

At $d$ sites take column vectors $X_j$, auxiliary rows $b_j$, scalars $w_j$ and an additional scalar $\xi$. Impose
$$
                      \sum X_j=0,\qquad \sum X_j b_j=0 .              \tag{2}
$$
A moment is the sum of a nonconstant monomial over the sites, written
$$
      [X^\beta b^\gamma w^e]=\sum_j X_j^\beta b_j^\gamma w_j^e,\qquad
         \omega=|\beta|-|\gamma|-e .
$$
We call $\omega$ its imbalance. In particular $Z=[Xw]$ is a vector of balanced moments. The input $H$ uses $Z$ and the balanced moments of vector degree at least two. Its degrees in $X,b,w$ are $P,p,r-t$, respectively. We speak of the factors of an input monomial as its moments, counting repetitions. A moment of vector degree at least two is called a higher moment.

All moments except those set to zero in (2) may be treated as independent in total degree at most $2n$. Here independence means the monomials in those moment symbols of total coordinate degree at most $2n$ are linearly independent on (2). Before restriction this follows by ordering the orbit sums of monomials by the number of occupied sites. A product of sums has a nonzero distinct-site term with the indicated list of factors and other terms have fewer sites. Such products span the invariants as well, since $d\ge2n$.

For the restriction, the ideal in (2) is radical. Eliminate the last $X$ and use $b_j-b_d$ for $j<d$ to obtain the entries of the product of two matrices with inner dimension $m$. If the numbers of vector and auxiliary coordinates are $k,q$, then $k+q\le m$ here. As in the [matrix quotient calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), give the factors in position $j$ of row $i$ and column $h$ weights $4ij-j^2$ and $4(h-1)j-j^2$. Refining total degree by weight and then a monomial order, the leading product occurs at $j=i+h-1$. These products are pairwise coprime and squarefree, hence give a Gröbner basis with radical initial ideal. A polynomial vanishing on (2) therefore belongs to the displayed ideal. For an invariant polynomial average its coefficients in a homogeneous ideal expression over site permutations. The preceding triangular basis now shows that every term in the formal moment expression has a factor from (2). This proves the assertion. Powers of $\xi$ are kept separately.

## 3. The exact operator

For a receiving site $i$, let $u_j$ with $j\ne i$ be indeterminates. Put
$$
 T=1-\sum_{j\ne i}u_j,\quad M_i=\xi T+w_i-\sum_{j\ne i}u_j w_j,
 \qquad N_i=b_i-\sum_{j\ne i}u_j b_j .
$$
Let $K_i$ be the coefficient of $\prod_{j\ne i}u_j$ in
$$
      T^{a-n}M_i^t
           H\left((X_j+u_jX_i,\ b_jT-N_i,\ (\xi+w_j)T-M_i)_{j\ne i}\right)
$$
divided by $(-1)^m a!/2$. In this substitution use exactly $TZ$ for the first moments. The test which must vanish is
$$
         \mathcal A_a H=\sum_i
             (\partial_{w_i}-\alpha(\xi+w_i)\partial_{w_i}^2)K_i,
                      \qquad \alpha=\frac{a-r+2}{2(a-r+1)}.         \tag{3}
$$
All terms have coordinate degree at most $2n$ if the large power of $T$ is ignored, since the $u$'s disappear on extraction. This uses $P\le n$. No differentiation acts on the prefactor $\xi+w_i$.

Each of the $t$ factors $M_i$ has main term $\xi T$. Every scalar or auxiliary letter of a higher moment has main term $w_j T$ or $b_j T$. Count a loss for each choice of a different term in these factors, including a differentiated one. Thus a loss contributes either a letter of $i$, or a sum of terms $u_j w_j$ or $u_j b_j$ over $j\ne i$, or a derivative of an explicit scalar at $i$. Derivatives of $TZ$ cost no loss and replace $Z$ by $X_i$. The initial number of available $T$ factors is $a$.

A term with $e$ losses and $q$ specified distinct $u$ labels outside $T$ has normalized multiplier
$$
                   \frac{2(-1)^q}{(a)_e(2+q-e)!},                   \tag{4}
$$
where $(a)_e$ is falling. The value is zero for $e>q+2$. Indeed we need $m-q$ further distinct labels from $T^{a-e}$. Two selections of the same $u$ outside $T$ contribute zero.

## 4. The part of the operator to invert

Expand the site sums in moments, deleting the moments in (2). The limiting operator $\mathcal A$ has the following formal description, equivalent to [the earlier limit formula](../fixed-order/Proof.md#4-an-explicit-limit-of-the-equations).

* Keep the terms with no losses, using $1/2$ for $\alpha$. In these terms the derivatives act on $Z$ only. Each differentiated $Z$ gives one $X_i$. For each higher moment choose its label $j\ne i$ and possibly move one of its vector letters to $i$ via $u_jX_i$. The moving labels must be distinct. With $q$ moves multiply by $2(-1)^q/(2+q)!$ and keep the factor $\xi^t$.
* Add
$$
                       2t\xi^{t-1}H-2\xi^t D_0 H,                    \tag{5}
$$
where $D_0$ differentiates each higher moment by the common shift of its $w$'s, keeping $Z$ fixed. At $t=0$ omit the first term.

To see the second rule directly, in the formal expansion an unrestricted site without any letters gives the scalar $d$. The only way this can happen at one loss is for the receiving site to be empty, with the derivative taken on a single scalar outside $Z$, no moves and no identifications with other sites. The exact contribution is $d/a$ times (5). Section 5 bounds all other terms.

Use the sum of absolute coefficients with weight $L^B$ on a monomial containing $B$ moment factors. Powers of $\xi$ carry weight one. For $t\ge1$ observe only the coefficient of $\xi^{t-1}$ with all moments balanced. For $t=0$ observe the following three disjoint sets of coefficients. Use the same weights, multiplied by $L$ on the first set only.

| set | power of $\xi$ | moments |
|---|---:|---|
| $C_2$ | 1 | one pure $[X_i X_j]$ in coordinate notation, all other moments balanced |
| $C_1$ | 0 | one pure moment of vector degree two, one moment of imbalance $-1$, all others balanced, no $Z$ |
| $C_0$ | 0 | one moment of imbalance $+1$ and vector degree at least two, all others balanced, no $Z$ |

A pure moment here uses two vector letters and no scalar or auxiliary letter. In the first row $i,j$ index coordinates of a single column. Write $\|\,\cdot\,\|_{\rm obs}$ for the resulting sum, and $\|\,\cdot\,\|$ for the input norm.

**Lemma 2.** For every formal input,
$$
                         \|H\|\le30\|\mathcal A H\|_{\rm obs}.         \tag{6}
$$

**Proof.** For $t\ge1$ the observation is exactly $2tH$. Suppose $t=0$. Split $H$ by the number of $Z$ factors into $H_{\ge2},H_1,H_0$. Write $c_j$ for the observed norm in $C_j$.

A pure moment of vector degree two in a term without losses can come only from the receiver. Every other site used by a higher moment still has scalar or auxiliary letters. For $C_2$ we must take two derivatives and no moves. No other factor can join the receiver. We get minus one half the second derivative in $Z$ contracted with the matrix of pure quadratic moments. Replacing the pure moment by the two corresponding $Z$'s recovers each input monomial with multiplier $-\binom{s}{2}$ if it has $s$ such factors. The extra weight in $C_2$ pays for the increase of one in the number of factors. Thus $\|H_{\ge2}\|\le c_2$.

For $C_1$ a second derivative with prefactor $w_i$ would spoil purity. There is one derivative and precisely one move, with multiplier $-1/3$. No other label can be identified with the receiver in this coefficient. The higher moment donating one vector letter is distinguished by imbalance $-1$. Thus only $H_1$ enters. Write $H_1=\langle Z,F\rangle$. For fixed auxiliary and scalar powers in the donating moment, encode the vector derivatives of $F$ by
$$
          R(X)=\sum_{|\beta|=k}X^\beta
                    \frac{\partial F}{\partial [X^\beta b^\gamma w^h]},
                          \qquad k=|\gamma|+h\ge2 .
$$
Here $R$ has coefficients in the other balanced moments. Reading the two pure letters as a vector variable $W$ and the remaining donor vector letters as $X$, the observed expression is $-B(W,X)/3$ with
$$
                            B(W,X)=W\cdot dR(X)[W].
$$
Both the pure and the deficient moment are uniquely identified. The balanced moments remain formal coefficients. Recover $R$ by
$$
   (k-1)R(X)=
        \left.\nabla_W B(W,X)\right|_{W=X}
                    -\frac1k\nabla_X\big(B(X,X)\big).
$$
Indeed $B(X,X)=k X\cdot R(X)$. In the unweighted coefficient norm of the displayed variables the recovery costs at most $(2+(k+1)/k)/(k-1)\le4$. Restoring the donating moment and the first moment $Z$ preserves the number of factors. Summing the restored contributions over the donor types multiplies an input monomial by its number of higher moments, which is positive since $r\ge3$. Divide by that number. This gives $\|H_1\|\le12c_1$.

For $C_0$ the term from $H_0$ is $-2D_0H_0$. Adding a scalar letter to the distinguished moment recovers $-2rH_0$, since the scalar degree is $r$. To estimate the other contributions, only monomials with exactly one or two $Z$'s can occur. All of them must be differentiated. The first derivative or the second derivative with prefactor $-w_i/2$ has coefficient of absolute value one after accounting for both derivative orders of the two $Z$'s.

With $q$ moves, the receiver has imbalance $1+q$ and each moving label has imbalance $-1$. Thus in the expansion of the distinct-label sum into moments, all moving labels must join the receiver. The signed inclusion-exclusion coefficient has absolute value $q!$ for that single block. For clarity, the distinct sum on $q+1$ labels is obtained by summing over permutations with their signs, identifying labels along cycles. For a prescribed tuple of values the total sign is one for distinct values and zero otherwise, by the signed sum in its stabilizer. The other higher moments have labels restricted only to differ from the receiver. Their exclusions cost a factor at most $(1+1/L)^n$ in norm, since each identification removes one moment. Including (4), the norm ratio for $s=1,2$ first moments is at most
$$
          L^{1-s}(1+1/L)^n
            \sum_{q=0}^n\binom nq L^{-q}\frac{2q!}{(q+2)!}
                      \ \le\ 8L^{1-s}.                             \tag{7}
$$
Here $(1+1/L)^n<2$. Hence
$$
         2r\|H_0\|\le c_0+8\|H_1\|+(8/L)\|H_{\ge2}\|.
$$
In particular $\|H\|\le(1+8/(2rL))c_2+(12+96/(2r))c_1+c_0/(2r)$. This gives (6) since $r\ge3$. $\square$

## 5. Controlling the terms with lost factors

**Lemma 3.** For $a\ge2^{17} n^4$ we have
$$
             \|(\mathcal A_a-\mathcal A)H\|_{\rm obs}
                         \le \frac{4096 n^4}{a}\|H\| .              \tag{8}
$$

**Proof.** Work on one input monomial with $B$ factors. We use (4) and the signed permutation expansion of distinct labels in Section 4. Before identifications, each higher moment has a label different from the receiver. If one of its vector letters moves, that label is among the specified $u$ labels. All other higher moments can be summed independently with just the receiver excluded. In particular, if two independent labels happen to take the same site value, their contribution is already included in their product of sums. There is no extra distinctness constraint.

### 5.1. A receiver with letters after identification

Let $j=1$ or $2$ be the derivative order, with $k$ derivatives acting on $Z$. Let $e$ be the number of losses, so $j-k\le e$. Suppose $s$ vector letters move, and $v$ losses choose a separate $u$ label. Thus $q=s+v$. There are at most $n/2$ moves, since each uses a different higher moment, and $q+1\le 2n=L$.

The receiver has $k+s$ vector letters. At most $e-(j-k)-v$ letters from losses can remain there, and the prefactor contributes at most $j-1$ further scalar letters. Thus before identifications its imbalance is at least
$$
                        s+v+1-e=q+1-e .
$$
For $C_2$ the prefactor must supply $\xi$, so the lower bound there is $q+2-e$. Every specified label has imbalance at least $-1$, since it either lost one vector letter or holds one separate scalar or auxiliary letter. Every other label has imbalance at least zero. In every observation a moment has imbalance at most two.

Let $u$ be the decrease in number of blocks in the signed permutation on the receiver and the $q$ specified labels, from singletons to cycles. To contribute we must have $u\ge q-1-e$, and $u\ge q-e$ for $C_2$. Indeed only a specified label joined to the receiver can lower its imbalance and every such joining costs one block. Before identifications there are $B-k+1+v$ factors counting the receiver. A moving donor still has a vector letter because its vector degree was at least two. All factors except possibly the receiver are nonempty. If the final receiver block is nonempty, the weight ratio including the extra factor $L$ on $C_2$ is at most
$$
                           L^{2-k+e-s}.                              \tag{9}
$$
Each additional exclusion among the other higher moments gives a further factor $1/L$ when it identifies a label with the receiver. This statement still bounds the nonempty terms if the receiver only acquired letters from such an identification, since we included it in the initial count. The sum over those choices therefore costs at most $(1+1/L)^n<2$.

There are at most $(q+1)!$ signed permutations. For $e\ge1$,
$$
                \frac{(q+1)!}{(2+q-e)!}\le L^{e-1},                 \tag{10}
$$
omitting zero terms. For $e=0$ the ratio is at most one. The sum over move choices with their $L^{-s}$ from (9) is at most $(1+1/L)^n<2$, by choosing among at most $n$ vector letters.

There are at most $\binom ne 2^e$ choices of lost factors and of their two terms before differentiation. For a given $j,k$, the derivatives give at most $\binom jk n^k e^{j-k}$ choices, including their order. The prefactor for $j=2$ has at most two terms of absolute coefficient at most one. Thus after the $L^{-k}$ in (9) the sum over derivatives costs at most
$$
                (e+1/2)+2(e+1/2)^2\le6e^2\quad(e\ge1).
$$
The factor two of (4), the two bounds of two for moves and exclusions, and (9), (10) give the following total norm ratio for $e\ge1$ with nonempty receiver:
$$
 \begin{aligned}
 \sum_{e=1}^n
       \frac{48 e^2\binom ne 2^e L^{2+e}L^{e-1}}{(a)_e}
    &\le 48 L\sum_{e\ge1} e^2(16n^3/a)^e\\
    &\le 3072 n^4/a .                                               \tag{11}
 \end{aligned}
$$
We used $(a)_e\ge(a/2)^e$ and $\sum_{e\ge1}e^2 x^e\le 2x$ for $0\le x\le1/16$. For $e=0$ the only error is replacing $\alpha$ by $1/2$, of size at most $1/a$. Only two derivatives on $Z$ occur in this error. Using (9), the same move and exclusion bounds, and $2(n/L)^2\le1$ gives at most $8L^2/a$.

### 5.2. A receiver left empty

Here $k=s=0$. The derivatives act on loss factors, and $v\le e-j$. No nonempty label joins the receiver. It contributes a scalar $d$ and the weight ratio is at most $d L^{e-1}$, including the possible extra $L$ for $C_2$ where $j=2$. The signed permutations number at most $(v+1)!\le e!$. At $e=1$ we have exactly the $d/a$ multiple of (5) already noted. The difference from (5) costs at most $2n/a$, since $t$ plus the number of scalar letters available to $D_0$ is at most $r$.

At $e\ge2$ use the bound $3e^2$ for the derivative choices and prefactors. Allow a factor two for exclusions, and bound the factorial in the denominator of (4) by one from below. Since $\binom ne e!\le n^e$, the total is at most
$$
        \frac{12a}{L}\sum_{e\ge2} e^2(8n^2/a)^e
                               \le 2304 n^3/a .                      \tag{12}
$$
Here $\sum_{e\ge2}e^2 x^e\le6x^2$ on the same interval. These series bounds follow from $\sum_{e\ge1}e^2 x^e=x(1+x)/(1-x)^3$. Both arguments lie in that interval under the hypothesis on $a$.

Adding (11), (12), $8L^2/a$ and $2n/a$ gives (8) for $n\ge3$. $\square$

## 6. Conclusion

If $\mathcal A_a H=0$, Lemmas 2 and 3 give
$$
               \|H\|\le\frac{30\cdot4096 n^4}{a}\|H\|
                                \le\frac{30}{32}\|H\|.
$$
So $H=0$. This contradicts the required nonzero expression from Section 2 and proves Theorem 1. The factor $2^{17}$ is a sufficient constant from the norm estimates. Even with this bound the orders covered can be much smaller than the full range through $a-1$.
