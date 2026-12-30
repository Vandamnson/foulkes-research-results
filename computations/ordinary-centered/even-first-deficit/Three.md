# Three added sites and two brackets on old columns

Use the notation of [the main argument](Proof.md) with $g\ge3$. Sections 1–4 assume $B\ge12$, so $a\ge12$ and $a-s\ge4$. If $L\ge s$ we have supplied the positive-surplus inputs and the projected critical space in $J_1$ and its dual. The remaining task is to bound the kernel of $A\mapsto A'$ by $\dim J_3-\dim J_1$. When $L\le s-1$ there are no positive-surplus inputs, and Section 4 finishes the direct comparison to $J_3$. Section 5 treats $7\le B\le11$ at $a\ge22$.

Suppose $A'=0$. Then $\rho_1=\ell+1$, and the nested Specht projection support lemma in [Support](Support.md) applies. Put
$$
 M=\left\lfloor\frac{2(B-6)}3\right\rfloor .
$$
As $3M+1\ge B$ at $B\ge12$, exactly the same capacity argument gives a nonzero profile with every $r_i\le M$ and some repeated slot, meaning $r_i\ge2$. We use only those profiles.

## 1. The three-site test

Take the new upper columns $X_1',X_2',X_3'$ and old upper columns $X_i$, all of height three. Let $D=\det(X_1',X_2',X_3')$, $[i]_u$ its determinant with column $u$ replaced by $X_i$, and $[ij3]=\det(X_i,X_j,X_3')$. Use lower columns $\widehat Y_i=Y_i-\sum_u ([i]_u/D) Y_u'$. Take a repeated center $i$ and leaves $j,k$ different from $i$, possibly equal to one another, with $\mathbf p=2e_i+e_j+e_k\le\mathbf r$. Choose nonnegative $b_u$ with sum $B-4$, $b_3\ge2$ and
$$
      \max(b_1,b_2,b_3-2)=\lceil (B-6)/3\rceil,
$$
by distributing $B-6$ as evenly as possible. Use all allocations $\sum_u\alpha_{mu}=r_m-p_m$, $\sum_m\alpha_{mu}=b_u$. Project the sum over profiles, centers, leaves and allocations of
$$
    D^{\ell+2}[ij3][ik3]\left(\prod_{m,u}[m]_u^{\alpha_{mu}}\right)
              f_{\mathbf r}(\widehat Y)
$$
to the full character. Every choice has positive coefficient before projection. There are enough tags off a repeated center because $M\le B-3$. This is polynomial by bordering the $\rho_1=\ell+1$ initial minors in each product of $f$. All upper row weights are $q$ and the type is $(q,q,q,\rho)$. The old degrees are $s$ and the new ones are $q-b_1-2,q-b_2-2,q-b_3$, all at least $s$ under $L\ge-1$.

## 2. Separation from the full-site image

Specialize $X'_u=e_u$, $Y'_u=0$, and impose $\sum_i X_i=(-1,-1,-1)^t$, $\sum_iY_i=0$. Take a mixed derivative once in each of the three upper rows, in arbitrary zero-sum directions over the old sites, then set all three old rows equal to $t$ with $\sum t_i=-1$.

The image in $J_3^*$ of the dual of $\partial_Z^2:J_3\to J_1$ vanishes under this test. The duals of two full-site derivatives have representatives supported on two full sites of size $q$, as in [the single-derivative argument](../odd-two-rows/Proof.md#7-testing-modulo-the-full-site-image). In odd letters the adjoint inserts two full symbols. Natural projection onto site profiles respects transposition back to ordinary letters. Such highest polynomials are spanned by products of $q$ initial minors of heights at least three, taken in the prescribed profiles. Any full site occurs in every minor. If one is new, expansion at that column removes dependence on one row, killing the mixed derivative. When both are old, the total degree at the three new labels is at most $3s+L$ since the remaining surplus is $L$. Each minor involving $v$ new labels vanishes to order at least $2-v$ since on the diagonal the upper three rows at old labels have rank one. Thus the order of the product is at least
$$
              2q-3s-L=a-s+B\ge4.
$$

For the three-site test itself consider a term with $v$ old labels among its three distinguished ones. When $v\ge2$ its degree at the three new labels is at most $(3-v)q+vs$, giving order at least $(v-1)q-vs\ge a-s\ge4$. When $v=1$, let the old label take distinguished role $u$. In comparison with the correct positions, the degree at new labels loses $q-b_u-2+2\mathbf 1_{u=3}$ and gains $s$. For a sharper count apply the same order bound only to the two special brackets and the $B-4$ single-tag brackets. Before filling the displaced slot with a new label, each single-tag bracket involving the displaced distinguished role gives at least one vanishing order. The two special brackets give at least two in total, or four if the displaced role is 3. Filling that old slot by the remaining new label loses at most $M$ incidences. Thus the order is at least
$$
       B-4-b_u+2+2\mathbf 1_{u=3}-M\ge4.
$$
All these counts are on polynomial minors, so simultaneous coincidences among the old sites pose no pole issue.

## 3. The wanted coefficient

Take first the identity orientation. The two special brackets involve only rows 1 and 2. Thus the derivative in row 3 hits a tag of color 3, and the two other derivatives must hit different special brackets to obtain a nonzero value on the diagonal. At each site $m$ vary row $u$ by $\varepsilon_u t_m v_m$ with the **same** direction in all three rows for the coefficient calculation. Each special bracket has linear part $t_i t_j (\varepsilon_1-\varepsilon_2)(v_i-v_j)$ or the corresponding expression with $k$. It follows that the trilinear coefficient of $\varepsilon_1\varepsilon_2\varepsilon_3$ is, up to a common nonzero factor, the sum of
$$
             t^{\mathbf r} f_{\mathbf r}(Y)\, Q_{\mathbf r}(v),
\quad
     Q_{\mathbf r}(v)=\sum (v_i-v_j)(v_i-v_k)\sum_m\alpha_{m3}v_m .
$$
The inner sum over choices and allocations has positive coefficients. Other orientations give the same value. Permuting the upper rows contributes sign to the power $q$, canceled by the site character, and the selected mixed coefficient uses all three rows symmetrically.

Choose a detected profile with $r_h$ largest over all detected profiles and positions. Then $r_h\ge2$. At $v_h=0$, $v_m=1$ otherwise, each summand of $Q_{\mathbf r}$ is nonnegative. Those with center $h$ and at least one color-3 tag away from $h$ are positive. Such an allocation exists because $B-r_h-2>0$ and $b_3>0$. Therefore some monomial $v_i v_j v_k$ with $i,j,k\ne h$ has nonzero coefficient in $Q_{\mathbf r}$.

To implement this with zero-sum directions differentiate in the three rows in directions $e_i-e_h,e_j-e_h,e_k-e_h$ and sum over their six orders. The common-direction calculation simply records the symmetric trilinear coefficients before subtracting $e_h$. In the homogeneous polynomial of degree $B-3$ in $t$ so obtained, the coefficient of $t^{\mathbf r-e_i-e_j-e_k}$ only involves derivatives away from $h$, because every derivative hitting $h$ reduces its degree below the chosen maximum. Thus only this profile contributes and the coefficient is a nonzero multiple of $f_{\mathbf r}(Y)$. It survives $\sum Y_i=0$ by generic rescaling, as in TS, and homogeneity removes $\sum t_i=-1$. Thus the mixed derivatives detect the whole kernel of $A\mapsto A'$, independently of the dual full-site image.

This proves the required critical comparison for $L\ge s$ whenever the positive contributions are independently supplied with the stated size bound. For $L\le s-1$ we need an independent diagonal test directly in $J_3^*$ to supplement this calculation. This is given next.

## 4. Completing $L\le s-1$ for $B\ge12$

In fact the same three-site test handles the entire small-$L$ range at $B\ge12$. To detect $A'$ directly in $J_3^*$, take the coefficient in
$$
  D^q A'\left(\left(\frac{\sum_{u=1}^3 c_u [i]_u}{D}\right)_{i=1}^a,\widehat Y\right)
$$
of a balanced triple of exponents of total $B$ differing by at most one, and project to the full site character. Polynomiality follows as for the one-site projection because on a generic rank-two triple of new upper columns, the adjugate matrix has rank one. The three new degrees are $q$ minus the respective balanced exponents, at least $s$ even at $L=-1$.

Use the centered diagonal in Section 2 and write $Y_i=t_i Z_i$ for old sites. Thus $\sum t_i=-1$ and $\sum t_i Z_i=0$. Divide by $\prod_i t_i^s$ at generic nonzero $t_i$. Terms with two or three foreign distinguished sites vanish by the degree bound of Section 2. With one foreign distinguished site $p$ in role $u$, both colors other than $u$ must be concentrated on the slot replaced by the remaining new label. Setting $Y_i=t_i Z_i$ gives shifted lower columns $t_i(Z_i-Z_p)$ and $-Z_p$ at the replaced position. After division by $\prod t_i^s$ the power at $p$ is $a$ minus the balanced exponent of color $u$. The two possible powers differ by at most one. Correct orientations contribute the same positive scalar times $A'(\mathbf1,Z)$. Define $F(Z)=A'(\mathbf1,Z)$. Distinct tag profiles give distinct multidegrees in $Z$, so $F$ is nonzero whenever $A'$ is. Set $N=a-\lceil B/3\rceil$ and let $v$ be the difference between the largest and smallest balanced exponents. Thus $v\in\{0,1\}$. If the functional vanishes, homogenizing with $-\sum t_i$ gives
$$
 (-\textstyle\sum t_i)^{N+v}F(Z)+\sum_i t_i^N
      \left((-\textstyle\sum t_i)^v G_i(Z)+t_i^v H_i(Z)\right)=0
                       \quad\text{when }\sum_i t_i Z_i=0.
$$
Here $N\ge7$ and $N\ge s$ by $B\le a+1$, $a\ge12$ and $a\ge2s$. The least column degree $d_0$ of a nonzero multihomogeneous term of $F$ is at most $s-1$ since $B>0$.

As in TS Section 4, fix all columns except a column $j$ attaining $d_0$, choosing generic columns with a dependence vector $\kappa$ having all entries and their sum nonzero. Set $t_j=-1$, $t_i=c_i$ otherwise and $Z_j=w=\sum c_i Z_i$. The directional derivative along $\kappa$ fixes $w$. Take degree $d_0+2$ in $c$ in the identity. The first term contributes a polynomial of degree at most two along $\kappa$, with quadratic term
$$
             \binom{N+v}{2}(\textstyle\sum c)^2 F_{d_0}(w).
$$
The $j$-term contributes degree at most one along $\kappa$. The other terms, indexed by $i$, are divisible individually by $c_i^N$. Three directional derivatives therefore leave a sum of zero with individual terms divisible by $c_i^{N-3}$. Since the total degree after differentiation is $d_0-1\le N-1<2(N-3)$, the supports are disjoint. Each third derivative vanishes. But each original $i$-term on a line parallel to $\kappa$ has a root of order at least $N$ when $c_i=0$, so it must vanish identically. Two directional derivatives now contradict $F_{d_0}\ne0$. This proves that the diagonal tests detect all of the projected space.

The cubic test of Sections 1–3 vanishes on this diagonal and detects the kernel. Combining these functionals gives all the required dimensions in the dual of $J_3$.

## 5. Fewer tags

Take $7\le B\le11$, $a\ge22$, $g\ge3$, $L\ge s$. In particular $N=a-\lceil B/3\rceil\ge s+7$.

Use the same projection and tests, with $M=B-3$ in the selection of repeated profiles. The capacity proof still works since $M\ge2$ and $3M+1\ge B$. Use the same balanced allocation as in Section 1. In particular $b_3>0$, and all new site sizes are at least $s$. The double-full-site test and the vanishing for two or three foreign distinguished sites work unchanged. The sole additional issue is to eliminate the terms with one foreign distinguished site.

On the centered diagonal put $Y_i=t_i Z_i$, so $\sum t_i Z_i=0$ and $\sum t_i=-1$. Take the mixed derivative in directions common to all three upper rows, with increment
$$
               \delta x_{ui}=\varepsilon_u t_i
                         \left(v_i+\sum_j t_jv_j\right).
$$
These directions have zero sum. The term $\sum_j t_jv_j$ is independent of the site $i$, so it cancels in each of the differences making up a special bracket in the quadratic part. Divide the coefficient of $\varepsilon_1\varepsilon_2\varepsilon_3$ by $\prod_i t_i^s$. The wanted term thus becomes a polynomial of degree at most one in $t$, with coefficients of degree at most $s$ in each column of $Z$. A term with one foreign distinguished site $p$ has the form
$$
               t_p^{N_p}G_p(t,Z,v),\qquad \deg_t G_p\le3 ,
$$
where $N_p$ is the excess over $s$ of that distinguished site's size. Indeed each old variable column has its own homogeneous degree, all old sites except $p$ have degree $s$, and after extracting these powers only the three increments can introduce $t$ dependence. The new site degrees give $N_p\in\{N,N+1\}$ with $N=a-\lceil B/3\rceil$.

Suppose that the test represented a class in the dual full-site image. By the mixed derivative vanishing there, homogenization to degree $N+4$ would give
$$
            (-\textstyle\sum t_i)^{N+3}F(t,Z,v)+
                      \sum_p t_p^{N_p} H_p(t,Z,v)=0
                             \quad\text{when }\sum t_i Z_i=0 ,
$$
where $F$ is linear homogeneous in $t$, each $H_p$ has $t$ degree at most four, and each column of $Z$ still has degree at most $s$ in $F$. Choose a slot $j$, specialize $t_j=-1$, $t_i=c_i$ otherwise and $Z_j=w=\sum c_iZ_i$. The dependence direction $\kappa$ of the other generic columns fixes $w$ and has nonzero sum as before. Thus $F$ becomes a polynomial $P(c)$ of total degree at most $s+1$ and of degree at most one along $\kappa$.

Differentiate five times in the direction $\kappa$. The term at $p=j$ disappears. Every other foreign term vanishes to order at least $N-5$ at $c=0$. The first term after differentiation has the form
$$
      (1-\textstyle\sum c_i)^{N-2}Q(c),\qquad
                              \deg Q\le s+1,
$$
since at most one derivative acts on $P$. As $N-5>s+1$, the unit at zero forces $Q=0$. The original first term restricted to each $\kappa$-line has degree at most four and a zero of multiplicity at least $N+3$. Therefore $P=0$. This proves that the wanted mixed derivative vanishes identically by itself on the centered diagonal.

The directions tested on this diagonal include every common zero-sum direction when the $t_i$ are nonzero. Every centered lower collection $Y$ there has the required form $Y_i=t_i Z_i$. Polarizing the common direction recovers exactly the sum over the six orders of the directions used in Section 3. The maximal-exponent argument applies unchanged, since $B-r_h-2\ge1$. This contradiction proves the extension.
