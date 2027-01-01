# A partial product test with many rows

Work over the complex numbers. Put $b=a+d\ge a$, $n\ge3$ and $q=d+n$. We study restriction of degree-$a$ polynomials on degree-$b$ forms to forms with $q$ linear factors. This is a partial product assertion. It does not imply canonical injectivity on the fully split locus for these parameters.

## 1. Criterion

Let $\lambda$ be a partition of $ab$. Fix nonnegative integers $D,R$, and a positive integer $M$. Write
$$
 \begin{split}
 t&=\sum_{j>3}\lambda_j,\qquad
 T=\sum_{4\le j\le 3+R}\lambda_j,\qquad \theta=t-T,\\
 m&=n+16M+D,\qquad K=a-n-16M,\qquad L=\max(1,\ell(\lambda)-3).
 \end{split}
$$
**Theorem.** This restriction is injective on the whole type $\lambda$ if the following inequalities hold.
$$
 \begin{gathered}
 a\ge8n+16D+128M,\qquad b\ge2m^2,\qquad t\le Ma,\\
 \theta+\left\lfloor T/(D+1)\right\rfloor+(m-1)\binom{D+R}R<a,
 \end{gathered}\tag{1}
$$
$$
 t<\max\left\{4K+1,\
      \frac b{b-K}+3b\sum_{j=b-K+1}^b\frac1j,\
      \prod_{j=b-K}^{b-1}\left(1+\frac{1+3/L}j\right)\right\}.    \tag{2}
$$
The last condition can instead be replaced by $\lambda_4\le K$.

## 2. Finding a repeated ternary argument

Suppose a nonzero highest vector $P$ lies in the kernel. Use $U$ for the first three coordinates and $Z$ for the remainder in the space of linear factors. Expand on inputs
$$
                  \sum_\kappa z^\kappa H_\kappa,\qquad
                  H_\kappa\in\operatorname{Sym}^{b-|\kappa|} U,
$$
where $z^\kappa$ is a monomial in the basis of $Z$, including the constant.

Some nonzero multihomogeneous coefficient in the $H_\kappa$ uses only $|\kappa|\le K$. Indeed, (2) and [the profile lemma](Cap.md) on the polarization evaluated at pure powers give a nonzero component with the corresponding per-slot $Z$-degrees bounded by $K$. Each monomial in the transverse coordinates of these pure powers tests a polarization of one of the indicated coefficients.

Alternatively, under $\lambda_4\le K$, the per-slot bound follows directly. A component with fixed separate $Z$-degrees in the polarized equation is still highest for the $Z$ coordinates, of weight $(\lambda_4,\lambda_5,\ldots)$. Each slot with degree $k$ contributes a symmetric power $\operatorname{Sym}^k Z$ in the polynomial alphabet of transverse letters. By Pieri, $k$ cannot exceed the number $\lambda_4$ of columns. Equivalently one can fill that argument by a pure power and change its direction within the $Z$ alphabet. The resulting nonzero weight space in the generated representation needs a single letter of weight at least $k$.

In the chosen coefficient there are $a$ slots counted with multiplicity. At most $\theta$ use a transverse letter outside the first $R$. Among the slots supported entirely in the first $R$, at most $\lfloor T/(D+1)\rfloor$ have degree greater than $D$ in $Z$. The rest belong to at most $\binom{D+R}R$ monomial types. By (1) one type occurs at least $m$ times.

Keep $m$ copies of this single argument $H$ repeated, of ternary degree $b-k_0$ with $0\le k_0\le D$. Polarize every other slot, including all further copies of this type. The resulting nonzero polynomial $F(H;T_1,\ldots,T_{a-m})$ has degree $m$ in $H$ and is linear in each $T_i$, of form degree $b-k_i$, $0\le k_i\le K$. It vanishes whenever all arguments share $q$ linear factors in $U$. For fixed factors this is a linear condition on each argument, preserved under coefficient extraction and polarization.

## 3. Scheduling

Apply [the scheduling rules](Several.md#2-scheduling-rules). The slot tests there need only the active form degrees and the total number of arguments. We check the endpoint separately because $H$ here need not have degree $b$.

Put $J=\lfloor a/8\rfloor$. Place first all slots with $k_i>J$, padding this initial group to at least $2M$ slots with arbitrary further ones if necessary. Its size $w$ is at most $8M-1$ since $8M(J+1)>Ma\ge t$. Use increments two. For each position $i\le w$ we have
$$
              a-i-(n+k_i+i-2)\ge 16M+2-2i>0
$$
by the cap.

Next place $J$ slots with $k_i\le2M$. There are enough since $m\le a/8$, $w\le a/16$ and at most $Ma/(2M+1)<a/2$ slots have $k_i>2M$. Place the remaining slots in decreasing order of $k_i$. Use increments one everywhere after the initial group. The inequality $d+i>k_i$ then holds, first since $i>2M$ and later since $i>J$.

Throughout the $2J$ positions following the initial group we have
$$
            r_i=a-i\ge a-2J-8M,\qquad
            h_i=n+k_i+w-2\le n+J+8M.
$$
Thus $r_i\ge3h_i+1$ since $a-5J\ge3a/8\ge3n+48M$. At every later position, $k_i\le8M-1$ by the decreasing order and $8M(J+1)>t$. Consequently $h_i\le n+16M-4$ and $r_i\ge m\ge h_i+1$. If $r_i\le3h_i$ then
$$
     p_i-2=b-r_i+n+w-2\ge b-2n-48M
            \ge\binom{2(n+16M)-6}{2}
            \ge\binom{2h_i+2}{2}.
$$
This verifies all increment-one steps. All required common factors fit the remaining form degrees. Indeed $b-k_i-p_{i-1}$ is $r_i-h_i$ at an increment two and $r_i-h_i-1$ at an increment one, both nonnegative. Earlier stages need no more labels.

The final label count is $b-m+n+w=(b-k_0)-m+(n+w+k_0)$. Here $n+w+k_0\le m$ and $b-k_0\ge(n+w+k_0+1)^2-3$. Thus [the ternary theorem](Proof.md#4-successively-freeing-arguments) applies at degree $m$ on forms of degree $b-k_0$. This forces $F=0$, a contradiction.

## 4. Two consequences

**Logarithmic total tail with any number of rows.** Let $R$ be fixed and $0<\epsilon<1$. Suppose $d+n=a^{o(1)}$ and
$$
                  t\le(3-\epsilon)a\log a,\qquad
                  \theta\le(1-\epsilon)a .
$$
Then the restriction is injective on type $\lambda$ for all sufficiently large $a$. Choose $M=\lceil3\log a\rceil$ and $D=\lceil4M/\epsilon\rceil$. The first part of (1) follows from $m=a^{o(1)}$. The second uses $\lfloor T/(D+1)\rfloor\le\epsilon a/4$ and $(m-1)\binom{D+R}R=a^{o(1)}$. Finally $b-K=d+n+16M=a^{o(1)}$ makes the harmonic sum in (2) equal to $(1+o(1))\log a$.

**A power bound at fixed height.** Let $R\ge1$ be fixed with $\ell(\lambda)\le R+3$, and put $X=a^{1/(R+1)}$. For all sufficiently large $a$ we may take
$$
        d,n\le X/1000,\qquad
        t\le aX/1000.
$$
In particular at height four the allowance for $\lambda_4$ is of order $a^{3/2}$ with gaps and an extra factor count of order $\sqrt a$.

Take $M=\lceil X/1000\rceil$ and $D=4M$. Then $m\le0.022X$ eventually, giving the size bounds. Also $\theta=0$, $T/(D+1)\le a/4$ and
$$
         \frac{(m-1)\binom{D+R}R}{a}
                 \le 0.022\frac{0.004^R}{R!}+o(1).
$$

For (2), the last product is bounded below by a positive constant depending only on $R$ times
$$
            \left(\frac b{b-K}\right)^{1+3/R}
                   \gg_R (a/X)^{1+3/R}
                   = X^{R+3}.
$$
Indeed replace $L$ by $R$ and sum $\log(1+c/j)=c/j+O_R(j^{-2})$ for $c=1+3/R$. This suffices since $aX=X^{R+2}$.
