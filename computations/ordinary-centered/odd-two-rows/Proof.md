# An odd-height comparison from the first two rows of a complement

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

**Theorem (proposed).** Suppose $a$ is odd, $b=a+g$ with $g\ge1$, and $\lambda\vdash ab$ has exactly $a$ parts. Write
$$
   q=\lambda_2=a+s,\qquad s\ge2,\qquad H=s-1,\qquad
   P=\sum_{i=2}^a(\lambda_i-a)_+,\qquad U=P+s-a.
$$
A sufficient condition for the ordinary comparison
$$
        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
is
$$
                         3P+s\le3a-7.                               \tag{1}
$$
More generally, let
$$
    S=\sum_{i=2}^a(\lambda_i-a-1)_+,\qquad
    T=\#\{2\le i\le a:\lambda_i\le a\},\qquad
    C=\#\{2\le i\le a:\lambda_i>a+1\}.
$$
The comparison holds if $U\le0$, or if
$$
                   T>S,\qquad T>2U+3+C .                            \tag{2}
$$
At $g=1$ one can allow $T=S$ in (2). Here $h_i$ is a complete homogeneous symmetric function.

The criterion imposes no further condition on the first or last part and no separate lower bound on $a$. For instance, at $\lambda_3\le a$ we obtain
$$
                  a+2\le\lambda_2\le a+\lfloor(3a-7)/4\rfloor .
$$
The earlier unconditional criterion $P+s\le a$ gives $\lambda_2\le a+\lfloor a/2\rfloor$ in this setting. The two bounds are used together.

For a family on the boundary of (1), take $m\ge3$, $a=4m+1$, $s=3m-1$ and
$$
                    \lambda=(q+ag+U-1,\ q,\ a^{a-4},\ 7,\ 1),
                    \qquad U=2m-3.
$$
Indeed the tail has $P=s$, the two last rows have total deficit $2a-8$ from $a$, and summing the parts gives $ab$. We have $3P+s=3a-7$ and $P+s>a$. Both extra conditions in the [earlier tail-excess theorem](../tail-excess/Proof.md#1-results) fail, since $\lambda_1-q=ag+U-1$ and $a-2U=7$.

We have $P=a-1-T+S$. Put $\Delta=T-S$, so $U=H-\Delta$. Condition (1) is equivalent to $2H>3U+4$. For $U>0$ this implies $\Delta>0$ and gives (2) since $S\ge H+C-1$. For $U\le0$ the comparison follows from [Comparing ordinary multiplicities with at most two added sites](../two-added-sites/Proof.md), abbreviated TS. We therefore assume $U>0$ and (2), allowing $\Delta=0$ only for $g=1$.

The new estimate uses the two largest rows of a complementary label to count both the low sites and the smallest active sites. It works at positive active surplus, where earlier arguments used a further lower bound on that surplus, and at zero surplus when the last part is small. A separate argument at zero surplus uses a Vandermonde degree bound and tests with two added sites.

## 2. The comparison spaces

We recall the reduction from [A coefficient comparison for every positive gap](../centered-coefficients/Proof.md), abbreviated CC, and TS, Sections 2–3. Put
$$
 B=ag-(\lambda_1-q),\qquad L=a-B,\qquad l=s+L,\qquad
 \rho=(q-\lambda_a,\ldots,q-\lambda_2),\qquad h=\max(0,s-g).
$$
We have $|\rho|=as-B$, $\ell(\rho)\le a-2$ and $\rho_1<q$. The source is the ordinary multiplicity of highest type $\rho$ in the simultaneous derivative kernel on $a$ sites with threshold $h$. The site character is $\epsilon=\operatorname{sgn}^q$. Derivatives that would lower a site's degree below threshold are discarded. Write $J_i$ for the highest space of type $(q^i,\rho)$ with threshold $s$ on $a+i$ sites and the same character. The target is $J_g$.

In the transposed description the letters span a space of dimension $q$, a site of size $r$ gives an exterior power with symbols $u_I$ of parity $q+r$, and distinct sites multiply in the free supercommutative algebra. Write $Z$ for the full symbol of size $q$. By [One excess box, Sections B–D](../one-over/Proof.md#b-the-derivative-complex), $\partial_Z:J_{i+1}\to J_i$ is onto, with the determinant twist suppressed, whenever $ai-B\ge0$. The ordinary label has length strictly less than the site count. In those degrees every joint invariant lifts from the unrestricted kernel, a fact also used for dual tests in Section 5.

Filter as in CC, Section 2 by the least number $j$ of low sites and then the greatest total low degree at that count. A low site has degree $d_i$ in $[h,s-1]$. Call these sites markers. The remaining $k=a-j$ sites are active. Put
$$
     r_i=s-d_i,\quad R=\sum_{i=1}^j r_i,\quad D=R-j,\quad
                      n=a-R=k-D.
$$
Each leading term is in the product of the marker space and the active simultaneous kernel of threshold $s$. The sum of the resulting highest multiplicities bounds the source from above. The active surplus is $R-B$. We will supply all these bounds simultaneously.

* If $j=0$, we need $B\le0$ and use the surjection to $J_0$.
* If $j>0$ and $R>B$, the active ordinary labels have length at most $k-1$. Thus $k\ge2$. For every ordinary marker label $\gamma$, the column calculation of TS, Section 3 gives
$$
                   n\ge\Delta+1,\qquad \gamma_1\le s+n-1-\Delta.     \tag{3}
$$
Indeed $\gamma'_i\ge\rho'_i-(k-1)$, so the first $H$ columns leave at most $S-D$ boxes in subsequent columns. Also $\gamma'_s\ge T-k+1$. For $\gamma_1\ge s$ count the union of column $s$ and the first row past $H$. This gives both inequalities. In the adjacent case $D=0$ and $n=k\ge2$ even at $\Delta=0$. In every case with a positive contribution here $L>n\ge2$, so $J_1$ can be used.
* If $j>0$ and $R=B$, then $B>0$ and all active sites have size $s$. The combined bound is the entire ordinary highest space $\mathcal C$ of type $\rho$ and character $\epsilon$ on $a$ sites with individual degrees in $[h,s]$. Indeed the minimum active sites are automatically in the active kernel and fixing all degrees gives the required character on each group.
* Negative surplus contributes nothing.

For $g=1$ we may assume $\lambda_a=1$ by the [two-column theorem](../four-slot-transfer/Four.md#1-statements). Thus $B>0$ always gives $\lambda_a\le B$ in the remaining adjacent case.

## 3. Counting two rows at once

All input letters in the transposed model lie among the first $q-1$ since the weight is $\rho'$. Split their space as $A\oplus V$, of dimensions $s$ and $a-1$ in that order. A small active site has size $s$. For the moment suppose all other active sites have size $s+1$. Let $w$ count those large sites, $p=k-w$ the small sites, and $d$ the total number of missing $A$ letters in the large sites. Allow $w=0$.

Take a nonzero part of a highest input of type $\rho'$ with these parameters, fixing also the numbers of sites of each pair of $A,V$ degrees in each group. These projections commute with $GL(A)\times GL(V)$, so the two separate highest types are preserved. We call the marker and small sites together the residual sites. Suppose every $V$-label on the residual sites has at most $F$ boxes outside its first column. We prove
$$
                         T\le2w+3+C+U-d+F .                         \tag{4}
$$

Replace every $\bigwedge^i A$ by $\det A\otimes\bigwedge^{s-i}A^*$. After removing $a$ determinants the label on $A^*$ is
$$
     \nu=(a-\rho'_s,\ldots,a-\rho'_1),\qquad
     \nu_1+\nu_2=a-T+1+C,
$$
since $\rho'_s=T$ and $\rho'_H=a-1-C$. Let $M$ be the total number of $V$ letters in the markers and $h_0$ the number of markers of size $H$ contained in $A$. At most $D$ markers have smaller size, so $h_0\ge j-D-M$. These $h_0$ sites give $\operatorname{Sym}^{h_0}A^*$, since their site parity $q+H$ is even.

Write $t$ for the number of small sites with exactly one $V$ letter. A small site has odd parity, so at most one can have no $V$ letter. The number of $A$ letters in the whole input is
$$
               \sum_{i=1}^{s}\rho'_i=H(a-1)-S+T=Ha-U .
$$
Thus there are $k-D+U-d$ residual $V$ letters and $k-D+U-d-M$ of them are on small sites. This yields
$$
          t\ge 2p-2-(k-D+U-d-M),\qquad
          t+h_0\ge a-2w-2-U+d .                                    \tag{5}
$$

The $t$ indicated sites give $\bigwedge^t(A^*\otimes V)$. By exterior Cauchy their labels are $\tau$ on $A^*$ and $\tau'$ on $V$. By Littlewood–Richardson, $\tau'$ is contained in a residual $V$-label. Thus $\tau_1\ge t-F$, taking first part zero on the empty label. Any label $\kappa$ in the tensor product of $\mathbf S_\tau A^*$ with $\operatorname{Sym}^{h_0} A^*$ satisfies
$$
      \sum_{i\ge3}\kappa_i\le\sum_{i\ge2}\tau_i
$$
by horizontal Pieri. All remaining factors are polynomial in $A^*$ after determinant removal, so $\kappa\subseteq\nu$. Consequently
$$
       a-T+1+C=\nu_1+\nu_2\ge\tau_1+h_0\ge a-2w-2-U+d-F .
$$
This proves (4). The hypothesis on $F$ can be verified after fixing a monomial of the large symbols. Indeed a forbidden isotypic projection acts just on the residual factors and vanishes coefficient by coefficient. For the $A^*$ count we use the entire equivariantly projected tensor, keeping the large factors as well.

## 4. Applying the count

**Zero surplus with $\lambda_a\le B$.** Here $R=B>0$ and $w=d=0$. All $V$ positions are residual. Their type $(\rho'_{s+1},\ldots,\rho'_{q-1})$ has area $a-B+U$ and length $a-\lambda_a$, since $T>0$. Take $F=U-B+\lambda_a$ in (4), giving
$$
                      T\le 2U+3+C+\lambda_a-B ,
$$
contrary to (2). Hence $\mathcal C=0$ in this case.

**Positive surplus.** For $j>0$ use the insertions of CC, Sections 3–5, in $J_1$. Their coefficient tests use $n\ge2$ and $\gamma_1<s+n$ in (3), with zero-degree markers allowed as in TS. Strictly positive active surplus suffices to solve the successive contraction equations. The marked site containing the last letter has size at most $q-R$, with a strict decrease at each positive correction order. At the maximum every other insertion site has size $s$. No output uses a full symbol, so we can include the $j=0$ contribution independently via $\partial_Z$.

In a relation use the smallest $R$ and then the largest $j$ there. Read the marked site at size $q-R$. Fix the monomial of all large active sites, here meaning sites of any size $>s$. By the joint coefficient tests of CC, Section 6 the residual coefficient vanishes upon projection to every quotient of dimension $q-R-1$. Its labels on $A\oplus V$ therefore have length at least $q-R=s+n$. Every residual $V$-label has length at least $n$ by Littlewood–Richardson. As in Section 3 the number of residual $V$ letters is $n+U-d$, independently of the larger sizes. Thus $d\le U<s$ and we can use $F=U-d$.

At maximal $d$ all large sites have size $s+1$, by the common-letter contraction of CC, Section 7. Indeed a letter of $A$ common to all large sites exists, and its contraction in a larger donor would leave a unique large site missing that letter, giving an uncanceled term. Thus $w=R-B>0$.

If any large site contains all of $A$, fix the deficient large factors in that component. The odd case of CC, Section 7 gives a content eigenvalue at least $s-d$ by polarizing one full large site. The upper bound is $F+1=U-d+1$, strictly smaller when $\Delta>0$. The presence of a full large symbol in the chosen component is all this step requires. At $\Delta=0$ use [the equality argument](../tail-excess/Proof.md#odd-a) instead. In detail, keep all the full large sites in the symmetric power. The maximal content forces every residual $V$ position into a small symbol with just one $V$ letter. Their number is then at most $p=k-w$. This contradicts the length bound $n=k$ since $g=1$ here and $w>0$. The use of $w>d$ in the cited argument to obtain a full large symbol is unnecessary once one exists.

Therefore all large sites at maximal $d$ are deficient, giving $d\ge w$. Apply (4) to a nonzero equivariant component there. It gives
$$
                       T\le 2U+3+C-2(d-w)\le 2U+3+C ,
$$
again impossible. This proves independence for all the positive-surplus inputs.

We have proved the comparison unless $g\ge2$ and $0<B<\lambda_a$. If the source upper bound is zero, the comparison is immediate without any surjection. Otherwise the preceding uses of $J_1$ have $L\ge0$ as required.

## 5. A sharper one-site test at zero surplus

Suppose $g\ge2$ and $0<B<\lambda_a$. Now $L\ge1$ and $\rho_1<l$. Each positive-surplus contribution in $J_1$ uses only sites of size strictly less than $l$. For the insertions this follows from $q-R<l$, also at each correction. For the active factors it follows because all inputs in every correction still have joint weight $\rho'$, so at most the first $\rho_1$ odd letters are available. For $f\in\mathcal C$ write
$$
        f(Y)=\sum_{\mathbf r} f_{\mathbf r}(Y),\qquad
        \deg_{Y_i} f_{\mathbf r}=d_i=s-r_i,\quad
        0\le r_i\le s-h,\qquad \sum_i r_i=B .
$$

A test is a polynomial of the required ordinary highest type and site character, with all sites of size at least $s$, paired with the invariant space by the factorial pairing. It is the zero functional on $J_w$ precisely when its restriction to the sum-zero site hyperplane is zero. Indeed threshold projection is orthogonal and every vector of the desired type lifts from unrestricted invariants. Orthogonal projection to those invariants subtracts the site mean and commutes with highest conditions and the site character. We may equivalently take conjugate duals throughout.

**Degree lemma.** Let $F$ be a nonzero polynomial in $a$ columns of dimension $a-2$.
Suppose there is a polynomial identity
$$
      \left(-\sum_i t_i\right)^N F(Z)+\sum_i t_i^N G_i(Z)=0
        \qquad\text{whenever}\qquad \sum_i t_i Z_i=0,              \tag{6}
$$
where $2\le N\le a-1$. It suffices for the identity to hold at generic
points. If $d$ is the least individual column degree of any nonzero
multihomogeneous component of $F$, then
$$
                             d\ge\binom N2.                       \tag{7}
$$

Choose a column $j$ attaining $d$ and fix the others generically, with
dependence vector $\kappa$ having all entries and their sum nonzero. This is possible on a dense open set.
Set $t_j=-1$, $t_i=c_i$ for the other positions and
$Z_j=w=\sum_{i\ne j} c_i Z_i$. The homogeneous part of degree $d+1$
in $c$ has the form
$$
       -N\left(\sum c_i\right)F_d(w)+W(w)+\sum_i c_i^N V_i(w)=0,
                                                                    \tag{8}
$$
where $F_d$ is nonzero and the $V_i$ have degree $d+1-N$. At least
one $V_i(w)$ is nonzero as a polynomial in $c$. Otherwise differentiating
in direction $\kappa$, which preserves $w$, gives a contradiction.

Differentiating (8) in this direction in orders $2,\ldots,N$ and
putting $v_i=c_i/\kappa_i$ gives
$$
            \sum_i v_i^r\kappa_i^N V_i(w)=0,\qquad 0\le r\le N-2.
$$
Fix an index $i$ with $V_i(w)\ne0$ as a polynomial. If the other $v$'s
have at most $N-2$ distinct values and $v_i$ is different from all of
them, grouping equal values and using the Vandermonde determinant
forces $V_i(w)=0$. This remains true for every $v_i$ by polynomiality.

In $b\ge m$ variables any nonzero polynomial vanishing when the
variables have at most $m-1$ distinct values has degree at least
$\binom m2$. Indeed, if a restriction obtained by identifying two
variables is nonzero, reduce $b$ by one. If every such restriction
is zero, the polynomial is divisible by every pairwise difference
and hence by the full Vandermonde. At $b=m$ the latter case always
holds. The case $m=1$ is immediate. Apply this fact to the other
$a-2$ variables, with $v_i$ treated as a parameter and $m=N-1$.
It gives $d+1-N\ge\binom{N-1}2$, proving (7).

**Application.** For $f\in\mathcal C$ use the character projection on all $a+1$ sites of
$$
        x_0^l\sum_{\mathbf r} x^{\mathbf r}
                  f_{\mathbf r}\left((y_i-x_i y_0/x_0)_{i=1}^a\right).
$$
By TS, Section 4 this is polynomial and highest of type $(q,\rho)$, since $\rho_1<l$. It has a site of size $l$ and hence annihilates all previously supplied vectors in $J_1$. Denote the kernel of the resulting map to $J_1^*$ by $K$.

For $f\in K$ put $x_i=t_i$, $y_i=t_i Z_i$ for $i>0$, $y_0=0$, $x_0=-\sum_{i>0}t_i$, $\sum_{i>0}t_i Z_i=0$. After dividing by $\prod_{i=0}^a x_i^s$ for generic $t$, the coset expansion gives (6) with $N=L$ and $F=f$. In fact the term distinguished at $i>0$ is $(-1)^q t_i^L$ times $f$ evaluated at the columns translated by $-Z_i$, with $-Z_i$ in position $i$. For $L\ge2$ equation (7) applies, and for $L=1$ its bound is automatic. Thus any $f\in K$ is supported on profiles with
$$
                    r_i\le M=s-\binom L2.                           \tag{9}
$$
When $M\le0$ we are done since $B>0$. Assume henceforth $M>0$.

## 6. Two added sites

From (2) and $S\ge H$ we get
$$
      s=U+\Delta+1,\qquad
      a\ge T+C+1\ge\max(U+2\Delta+2,\ 2U+7).
$$
In particular $a>s+2$, using the first bound at $\Delta\ge2$ and the second otherwise.

Label the new sites $0,*$. The first two letter rows give columns $X_i=(x_i,z_i)^t$ and brackets $[ik]=\det(X_i,X_k)$. Let $Y_i$ be the column in the next $a-2$ letter rows. Put
$$
         \widehat Y_i=Y_i-
          \frac{[i*]}{[0*]}Y_0-\frac{[0i]}{[0*]}Y_* .
$$
Use splittings $\mathbf r=\boldsymbol\alpha+\boldsymbol\beta$ of nonnegative integers with constant totals $|\boldsymbol\alpha|=A_0$, $|\boldsymbol\beta|=B-A_0$. In each case below take a permutation-equivariant family of such splittings. For $f\in\mathcal C$ take the character projection on all $a+2$ sites of
$$
        [0*]^l\sum_{\mathbf r}\sum_{\text{splittings}}
           \left(\prod_{i=1}^a [i*]^{\alpha_i}[0i]^{\beta_i}\right)
                     f_{\mathbf r}(\widehat Y_1,\ldots,\widehat Y_a).
                                                                    \tag{10}
$$
The shifts preserve highest conditions in the lower rows and make the expression invariant under addition of either of the first two rows to any lower row. The brackets give first-two-row weight $(q,q)$. All denominators clear. Indeed a highest polynomial of type $\rho$ is spanned by products of $\rho_1$ initial minors, by matrix Cauchy and changing columns in a highest vector. Each shifted minor is the corresponding bordered minor divided by $[0*]$ by the Schur complement. Use $\rho_1<l$. In particular (10) is highest of type $(q,q,\rho)$, and its old sites have degree $s$, with new sites of degrees $l+B-A_0,l+A_0$. These are all at least $s$. The old sites already have character $\epsilon$ since we sum all allowable splittings.

**If $L\le\Delta+1$.** By (3) there are no positive-surplus terms, since they require $n<L$. We have $B=a-L\ge s$. Equality would force $L=\Delta+1$ and $a=U+2\Delta+2$, whence $U\le2\Delta-5$. But then $s\le3\Delta-4\le\binom{\Delta+1}2$, contrary to $M>0$. Thus $B\ge s+1$.

Use (10) on the entire $\mathcal C$ with all allocations
such that $\beta$ consists of two ones in distinct positive positions
of $\mathbf r$, and $\alpha=\mathbf r-\beta$. These allocations exist
since $r_i\le s<B$. The total of $\alpha$ is $B-2$. Here
the distinguished bracket has power $l$, so $\rho_1\le l$ suffices for
polynomiality. The two new site degrees are $l+2,l+B-2$.

On the centered slice take
$$
   X_0=(1,0)^t,\quad X_*=(0,1)^t,\quad Y_0=Y_*=0,\qquad
   X_i=t_i(1,1)^t,\quad Y_i=t_i Z_i,\quad
   \sum_i t_i=-1,\quad\sum_i t_i Z_i=0.
$$
Divide by $\prod_{i=1}^a t_i^s$ for generic $t$. The intended distinguished pair in either order gives the same sign since swapping contributes $(-1)^{l+B+q}=1$ with the character included. Their sum
is $F(Z)=\sum_{\mathbf r} c_{\mathbf r}f_{\mathbf r}(Z)$ with
positive scalar coefficients, including the allocation count.
Thus $F\ne0$ whenever the input is nonzero.

Pairs with both distinguished sites old vanish as in TS, Section 5,
since $q-2s=a-s>0$. If exactly one distinguished site is old,
it cannot occupy the $0$ role. The spread $\beta$ would force an
old-old bracket. Thus the old site $p$ occupies the $*$ role and
all of $\alpha$ must be assigned to the position now filled by
the remaining new site. For instance with the $0$ role unchanged,
the two distinguished columns are $0,p$, and $*$ occupies the former
position $p$. The distinguished bracket is $t_p$, the concentrated
bracket is $-t_p$, and the shifted columns are
$$
        t_i(Z_i-Z_p)\quad(i\ne p),\qquad -Z_p\quad(i=p).
$$
The other orientation differs only by scalar signs. The exponents
off $p$ all total $s$ at each position, whereas the power at $p$ is
$l+B-2$. After division the contribution is $t_p^{a-2}G_p(Z)$.

If the class vanished this would give (6) with $N=a-2$, by homogenizing
the constraint $\sum_i t_i=-1$. But $d\le s-1$ since $B>0$, and
$N>s$ since $a>s+2$ above. Thus (7) is impossible. The direct injection follows.

## 7. Testing modulo the full-site image

Finally take $L\ge\Delta+2$, so $L\ge3$. Here the two kinds of contribution may coexist. As $\Delta\le L-2$ and $U\ge\binom L2-\Delta$, we have
$$
 \begin{split}
      B-s&\ge U+6-L-\Delta
                    \ge (L^2-7L+20)/2\ge4,\\
      B-2M&\ge 5-L-2\Delta+2\binom L2
                    \ge L^2-4L+9\ge6 .
 \end{split}
$$
Use (10) for $f\in K$ with all splittings having $A_0=\lfloor B/2\rfloor$. Every profile admits such a splitting, and by (9) all of them satisfy
$$
              \alpha_i\le A_0-3,\qquad \beta_i\le B-A_0-3.           \tag{11}
$$

On the centered hyperplane specialize
$$
      X_0=(1,0)^t,\quad X_*=(0,1)^t,\qquad
      \sum_i x_i=\sum_i z_i=-1,\qquad
      Y_0=Y_*=0,\quad \sum_i Y_i=0
$$
with sums on the old sites. Take a mixed derivative, once in an arbitrary zero-sum direction of the old $x$ coordinates and once in an arbitrary zero-sum direction of the old $z$ coordinates. Evaluate at $x=z=t$ with $\sum_i t_i=-1$.

This kills the entire image of the dual of $\partial_Z$. Indeed that image is represented by ordinary highest polynomials of type $(q,q,\rho)$ supported on profiles with some site of size $q$. In odd letters the transpose of $\partial_Z$ inserts a full symbol in the pairing, and undoing odd evaluation gives precisely this support property since polarization and threshold projections respect profiles. Equivalently these functionals extend by complete reducibility from the subspace of profiles with a full site. Restriction to the centered hyperplane tests the resulting dual classes as in Section 5.

Write any such highest polynomial as a sum of products of $q$ initial minors of heights at least two, choosing the required individual site degrees by taking weight components. If the full site is $0$, each minor involves $0$, so expansion there leaves a polynomial independent of $x$. For the full site $*$ it is independent of $z$. If a full site is old, the degrees at $0,*$ sum to at most $2s+L$, since all other sites have degree at least $s$ and the surplus away from a full site is $L$. At least $q-2s-L=B-s\ge3$ minors therefore omit both $0,*$. Each vanishes on the diagonal $x=z$, killing the mixed derivative of their product.

### Terms with old distinguished sites

In (10) a term with one distinguished site old, say $p$, and the other among $0,*$, vanishes to order at least three on $x=z$. For generic $t$ the distinguished bracket is nonzero. The brackets between $p$ and other old sites occur with total exponent at least three, since at most one entry in the corresponding color in (11) is allocated to the remaining new site. Hence the stated order.

If both distinguished sites are old, say $p,k$, restrict to a generic line transversal to the diagonal. The distinguished bracket vanishes to order one and every other bracket between old sites to order at least one. Let positions $i,j$ in the old list of (10) now be occupied by $0,*$. The shifts of columns at old sites stay bounded along the line, since their numerators vanish too. The shifts at the two new sites have at worst simple poles. By the individual degrees in $f_{\mathbf r}$, the vanishing order is therefore at least
$$
                  l+B-r_i-r_j-d_i-d_j=q-2s=a-s\ge3 .
$$
The polynomiality of (10) makes this generic line test sufficient for vanishing of the mixed derivative everywhere.

### Recovering the input

Only the terms distinguished at $0,*$ remain. The identity term on our slice is
$$
               \sum_{\mathbf r} f_{\mathbf r}(Y)
                       \sum_{\text{(11)}} x^{\boldsymbol\alpha}
                                            z^{\boldsymbol\beta} .
$$
Swapping $0,*$ adds the same expression with $x,z$ exchanged, up to the same positive multiplicity. Indeed the distinguished bracket gives $(-1)^l$, the remaining brackets $(-1)^B$, and the character $(-1)^q$, with product one. The old character also reinforces. Each nonzero $f_{\mathbf r}$ stays nonzero on $\sum_iY_i=0$. A generic tuple of $a$ columns in dimension $a-2$ has a dependence with all coefficients nonzero, and rescaling by them preserves nonvanishing by separate homogeneity.

Suppose the mixed derivatives were all zero. They are homogeneous of degree $B-2$ in $t$, so they would vanish identically even without $\sum_i t_i=-1$. Choose a nonzero component attaining the largest exponent $r_i$ among all nonzero components and all indices, and fix that $i$. A splitting (11) has positive entries $\alpha_j>0$ and $\beta_k>0$ with $j,k\ne i$, possibly $j=k$. Differentiate in directions $e_j-e_i$ and $e_k-e_i$. Every contribution differentiating at $i$ has strictly smaller $t_i$ degree. In the coefficient of $t^{\mathbf r-e_j-e_k}$ only this same profile can therefore occur, and it contributes a positive multiple of $f_{\mathbf r}(Y)$ from $\partial_{x_j}\partial_{z_k}$. This is impossible.

Thus (10) gives $\dim K$ independent functionals on $J_2$ modulo the image of $J_1^*$ under the dual of $\partial_Z$. Section 5 supplied $\dim\mathcal C-\dim K$ independent functionals in $J_1^*$ annihilating all the positive-surplus contributions of Section 4. Since $\partial_Z$ is surjective, these dimensions add, and lifting to $J_g$ proves the theorem. $\square$

For (1) alone Section 7 can be omitted. Indeed $2H>3U+4$ gives $U\le2\Delta-5$, hence $s\le3\Delta-4\le\binom{\Delta+1}2$. Thus whenever $M>0$ we have $L\le\Delta$ and Section 6 suffices.
