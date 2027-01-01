# The last power at excess two

This draft handles the largest scalar exponent when $B+q=2a+2$. It uses the direct marked decomposition of [Cap](Cap.md), the exterior lifting lemma of [Support](../simultaneous-powers/Support.md), and the transverse filtration of [Powers](../simultaneous-powers/Powers.md). All vector spaces are over $\mathbb C$. Independent review is pending.

Put
$$
 a=q+K-1,\quad n=a+1=q+K,\quad N=n-2=q+K-2,\quad
 M=N-q=K-2,\quad B=a+K+1 .
$$
Assume $K\ge3$ and $q\ge2$. In particular $N\ge3$. The singleton count is $p=B-q=2K$. Write $\nu$ for the transverse partition of width $q$, and put $c_j=1+\nu'_j$ for its enlarged column sizes. Write $U_N$ for the full permutation space on $N$ labels with coordinate basis, $V_N$ for its sum-zero subspace, and
$$
           D_N=S_\nu V_N^*/F_M(N)
$$
for the transverse quotient above $M$ labels. We use $F_M$ on different label sets as in [Charge](../simultaneous-powers/Charge.md). For a module $D$ of $\mathfrak S_N$ let
$$
                  I(j;D)=\dim(\operatorname{Sym}^j V_N^*
                                     \otimes D)^{\mathfrak S_N}.
$$

**Proposition.** The contribution at $t=d=e=K$ to the defect is at most
$$
  \dim F_M(N+1)^{\mathfrak S_N}
                + I(0;D_N) + I(2;D_N).                            \tag{1}
$$
The subgroup in the first term fixes one of the $N+1$ labels. This term corresponds exactly to the ideal of $K$th powers in degree $K$ tensored with support at most $M$. Both remaining terms use only the high transverse quotient at $N$ labels.

## 1. The pair coefficient and its ambiguity

Use the first scalar factorization
$$
           G=\sum_z G_z,\qquad
           G_z=\ell_z(y)^K\sum_{A=0}^K \ell_z(y)^A R_{z,K-A},
$$
where $R_{z,K-A}$ uses the projection of the short variable $y$ along $v_z$ onto $H_z=\ker\ell_z$. Use the full space of marked families satisfying the degree condition and the vanishing of their sum on the covering test, or the subspace whose sum comes from a defect functional. The latter surjects on the actual defect functionals by [Cap](Cap.md). We may impose the determinant exchanges on the individual terms and may allow all such families in taking an upper bound. Any subspace of this space of families whose sum is zero can therefore be discarded from the dimension bound. This is useful because the splitting into distinguished labels need not be unique.

At $t=d=K$ the leading coefficient on $H_z$ is
$$
                      R_{z,K}=\sum_{i\ne z}\ell_i^K C_{zi}.
$$
These powers are independent. The $C_{zi}$ are unique and equivariant in the two labels. Fix $z,i$ and write $O=\Omega\setminus\{z,i\}$, $W=H_z\cap H_i=V_N$. The tensor $C=C_{zi}$ belongs to $(S_\nu H_z^*)^{\mathfrak S_O}$. We regard it as a tensor on the $q$ exterior powers of degrees $c_j-1$. Write $\widehat C$ for the result of wedging $\ell_z$ on the left in every slot. The full-support test gives
$$
              (\widehat C+(zi)\widehat C)(D)=0
                          \qquad\text{if }\bigcup_j D_j=\Omega .    \tag{2}
$$
Indeed no short derivatives are needed. Reduce the scalar identity modulo powers of exponent $K+1$ at $z,i$ and exponent $K$ elsewhere. Only the terms at this pair survive after factoring $\ell_z^K\ell_i^K$. The product survives by the binary strings of [Powers](../simultaneous-powers/Powers.md), since $(n-2)(K-1)\ge2K$.

If $q$ is odd, every coefficient with $\ell_i$ in all the slots of $C$ is a removable ambiguity. Indeed $\widehat C$ then contains $\ell_z\wedge\ell_i$ in every slot, with remaining arguments in exterior powers of $W$. The transposition interchanges the two contraction covectors and fixes $W$ pointwise, so $(zi)\widehat C=-\widehat C$. The family
$$
           G_z^{\mathrm{amb}}=\sum_{i\ne z}
                    \ell_z(y)^K\ell_i(y)^K\widehat C_{zi}
$$
sums to zero. It realizes exactly the indicated leading coefficient. Every long column contains both covectors, so the short exchange holds separately. Wedging the common initial covector $\ell_z$ onto the transverse Cartan tensor preserves the long-column Cartan relations. On any column transfer, the extra covector either moves to a column already containing it, giving zero, or the transfer reduces to a transverse one. This is an allowed family with $q+K=n$ occurrences of the marked site.

## 2. The first two charges

Project $C$ onto $F_M(N+1)$ along a complement respecting the descending filtration by the number of occurrences of $\ell_i$. In addition, restrict all transverse arguments to $W$ and reduce modulo $F_M(N)$. These maps have total target dimension the first two terms of (1).

Use a complement as in [Powers, Section 5](../simultaneous-powers/Powers.md), splitting the quotient by $F_M(N+1)$ compatibly with the descending filtration. Averaging gives $\mathfrak S_O$-equivariance. The kernel of both charges has minimum number of occurrences of $\ell_i$ at least one. Indeed a raw expression supported on at most $M$ labels on $W$ lifts to one with the same bound on $H_z$, so one can first subtract such an expression and use that the restriction kernel is the positive part of the $\ell_i$ filtration. The section respecting the filtration gives the assertion for $C$ itself.

Write $w=\ell_i|_{H_z}$ and split
$$
 H_z=W\oplus\mathbb C b,\qquad b=e_i-\mathbf1_O/N .
$$
Then $w(b)=1$, and complementary covectors on $W$ extend by killing $b$. The filtration is exactly that by minimum degree in $w$. Write $C_r$ for the leading homogeneous part of degree $r\ge1$. For a set $S\subseteq\{1,\ldots,q\}$ of size $r$ let $R_S$ be the component after removing one $w$ on the left in each slot in $S$. It acts on exterior powers of $W$ of degrees $d_j=c_j-1-\mathbf1_{j\in S}$. In counting associated quotients we may ignore $r=q$ when $q$ is odd by Section 1.

## 3. The outside coordinates

On the raw exterior powers of $U_N$ use the commuting operators $\partial_j$ of contraction by the all-ones covector in slot $j$. Write $\pi$ for the projection onto $W$ along the all-ones vector on $O$, also on exterior powers, and $\pi_j$ for this projection in slot $j$.

Define an array $\Phi$ of the $R_S$ on coordinate wedges $Z$ in degrees $d_j+1$, by
$$
                        \Phi_S(Z)=R_S\left(\prod_j\partial_j Z\right)
                       \quad\text{when the union of }Z\text{ is }O ,
$$
and zero on all other raw coordinate tuples. This array detects the associated piece of the kernel of Section 2. Indeed if every $\Phi_S$ vanishes then [Support](../simultaneous-powers/Support.md) at $M+q=N$ gives each $R_S$ a representative supported on at most $M-1$ outside labels. Lifting such a representative to $H_z$ using the outside coordinates and restoring the copies of $w$ yields support at most $M$ and recovers the specified component at degree $r$, modulo higher powers of $w$. Apply the transverse Cartan projection if needed: it preserves degrees in $w$, all supports before centering, and the original leading component. This increases the minimum degree modulo $F_M(N+1)$, impossible in the chosen complement for a nonzero associated class.

The following two statements follow from (2).

* If $r$ is even, $\Phi=0$.
* If $r$ is odd and $r<q$, then $\Phi_S(Z)=0$ whenever some slot outside $S$ has no private outside label. A private label occurs in that slot and no other.

To prove them, for each active slot in a chosen set $T$ prefix an outside coordinate wedge on $E\subseteq O$ by either $v_i$ or $v_z$. Denote these choices by $\epsilon=1,-1$ respectively. In the other slots use only outside labels. If $\Delta_E$ denotes the contraction of the raw coordinate wedge by the all-ones covector, the outside-only slots after contraction by $\ell_z$ give $-\Delta_E/n$. In an active slot the result is
$$
               \frac1n\left(\epsilon b\wedge\Delta_E
                       +\frac{N-n\epsilon}{2}\,\pi(e_E)\right),   \tag{3}
$$
where $e_E$ is the outside coordinate wedge. In fact for $h\in E$ one has $\pi(e_E)=\pi(e_h)\wedge\Delta_E$. The two inserted vectors after taking differences give $b-\pi(e_h)$ and $-b+(n-1)\pi(e_h)$ respectively. The formula also holds for $E$ empty, using $\Delta_\varnothing=0$ and $\pi(e_\varnothing)=1$.

For even $r\ge2$ use $T=S$ and any choice of signs containing both signs. Use the outside sets of $Z$, covering $O$. All terms except the one with $b$ in every active slot vanish by minimality of $r$. The transposition reverses all signs and hence gives the same value. This proves the first statement.

For odd $r<q$, fix $j\notin S$ and use $T=S\cup\{j\}$ with any nonconstant signs. Let $Y$ denote an outside coordinate tuple covering $O$ with slot sizes $c_s-\mathbf1_{s\in T}$. After (3) the only possible contributions use every active $b$ or omit exactly one. The term in the sum with reversed signs cancels the odd products of signs. Dividing by the common nonzero scalar times the product of all signs gives
$$
  2 R_T\left(\prod_s\partial_sY\right)
       -n\sum_{v\in T} R_{T\setminus\{v\}}
                   \left(\pi_v\prod_{s\ne v}\partial_s Y\right)=0. \tag{4}
$$
Here $R_T$ denotes the analogous component of $C$ of degree $r+1$, with zero understood for unavailable slots. The coefficient $-n$ comes from the term $-n\epsilon/2$ in (3) twice. This identity holds by linearity on all outside tensors supported on all $N$ labels.

If $Z$ has no private label in slot $j$, then $Y=\partial_j Z$ is such a tensor. Since $\partial_j^2=0$, only $v=j$ remains in (4), and $\pi_j\partial_j=\partial_j$. Hence $\Phi_S(Z)=0$, proving the second statement.

## 4. Keeping track of the column symmetries

Put $g=\mathbb C^q$, with its ordered basis indexed by slots. Realize the tensor product of the exterior powers of any space $L$ as a weight space in $\bigwedge(L\otimes g)$, ordering slots consecutively. By exterior Cauchy decomposition the transverse Cartan condition on $C$ is exactly the highest condition of type $\nu'$ for $\mathrm{GL}(g)$. Indeed the corresponding column weight is $\nu'$, and the highest space in the exterior Cauchy decomposition is the unique copy of $S_\nu L$. Taking the component of degree $r$ in $w$ commutes with the column action.

In this notation the test defining $\Phi$ consists of wedging once in every slot by the same outside all-ones covector, and projecting to full outside support, with the marker $w$ kept separately. Thus up to the fixed signs for ordering exterior generators, this gives a highest tensor of type $\nu'+(1^q)$. Indeed the product of the inserted generators transforms by the determinant and the support projection commutes with column transformations.

Crucially, the vanishing with a missing private label holds on the entire column orbit. The lift $C\mapsto\widehat C$ is obtained by wedging the common $\ell_z$ in every slot and hence also respects column changes up to the determinant. The covering equation (2) means precisely that after pulling the covectors back to the raw $n$-site coordinates by the centering map, the projection of $\widehat C+(zi)\widehat C$ to full support is zero. This condition is stable under every column transformation, since it uses only the total occurrences of each site. Minimum degree in $w$ is preserved as well. Thus one can apply (3) and (4) to each weight component after the transformation, using the slot sizes of that component. These arguments permit transverse slots of size zero, as noted after (3).

Separate the full-support invariant tensor according to the number $h$ of outside labels occurring exactly once. The remaining $N-h$ outside labels have degree at least two. Invariance under permutations of the singleton labels forces their $h$ slot indices to alternate, because their exterior generators each have odd degree. In particular a nonzero coordinate has at most one private label in each slot and $h\le q$. With $\mathcal B_j$ denoting the space of exterior tensors on $j$ labels of degrees at least two at each, invariant under their permutations, the resulting column module is
$$
              \bigwedge^r g\otimes\bigwedge^h g\otimes\mathcal B_{N-h}.
$$
For clarity one can choose the $h$ singleton labels first and then recover the full orbit by averaging. Factoring the exterior algebra by labels identifies the singleton part with the alternating tensors on $g^{\otimes h}$, and the marker part with $\bigwedge^r g$. No normalization changes dimensions.

Every nonzero coordinate of the first two factors together must use every slot, by Section 3. This holds for the whole column orbit. The largest stable subspace of $\bigwedge^r g\otimes\bigwedge^h g$ with that property is
$$
                     \det(g)\otimes\bigwedge^{r+h-q}g,             \tag{5}
$$
interpreted as zero for a negative exponent. Indeed by vertical Pieri the constituents have shapes $(2^v,1^{r+h-2v})$. Any constituent of length less than $q$ has a highest vector omitting the last slot. The unique constituent of length $q$, if present, is (5), and all its weights use every slot. To apply this statement with the third factor present, take the span of all slices against linear forms on $\mathcal B_{N-h}$ of the entire orbit of the tensor. This span is stable and has the required property.

Remove the determinant in (5), compensating for the shift from the all-ones insertions. We have bounded the contribution for each $r,h$ by the highest multiplicity of type $\nu'$ in
$$
                     \bigwedge^{r+h-q}g\otimes\mathcal B_{N-h}.     \tag{6}
$$
Here $1\le r<q$. The space (6) is a raw invariant exterior component on $N-1$ labels, with
$$
               H_0=N-h\ \text{labels of degree at least two},
           \qquad H_1=r+h-q\ \text{labels of degree one}.
$$
In fact $H_0+H_1=N-q+r\le N-1$ and the other labels are unused. Distinct $r,h$ give distinct components. In all cases
$$
                     H_0\ge M,\qquad H_0+H_1>M .                  \tag{7}
$$
Taking the highest type $\nu'$ again realizes the Cartan copy $S_\nu$ on the raw permutation space.

## 5. Comparison with the high transverse quotient

Identify $V_N^*$ with the permutation space on the first $N-1$ coordinate labels by writing the last coordinate covector as minus the sum of the others. This is equivariant under $\mathfrak S_{N-1}$. In this realization the direct sum of the components (7) does not meet $F_M(N)^{\mathfrak S_{N-1}}$ except at zero. We give the argument before taking the Cartan condition.

Call the last label distinguished. Invariant raw tensors of support at most $M$ are spanned after centering by orbit sums without any singleton among the other labels. Indeed if one of the other labels occurs just once, fix the remaining used labels and sum this one over all unused nondistinguished labels. By the sum relation this is minus the sum over the distinguished and already used labels. The resulting terms use strictly fewer nondistinguished labels without increasing full support. Averaging gives the assertion by induction.

Consider first the generators with distinguished degree $v>0$. They have at most $M-1$ nondistinguished labels of degree at least two. After replacing the distinguished coordinate by minus the sum of the others, the term with the largest possible number $v$ of singleton labels uses $v$ distinct fresh labels. These are available since
$$
                     (M-1)+v\le(M-1)+q=N-1 .
$$
This part is injective on the space of generators of given $v$. Indeed it simply replaces the distinguished exterior factor $\bigwedge^v g$ by the corresponding alternating singleton factor. On basis wedges it assigns the $v$ ordered slots to distinct fresh labels and sums the injections, with nonzero common factor up to sign. Conversely the singleton slots determine the distinguished wedge, and the high labels are unchanged. A generator with no distinguished occurrence has at most $M$ high labels and no singletons. Thus a nonzero linear combination with largest distinguished degree $v>0$ has a nonzero component with $v$ singleton labels and fewer than $M$ high labels. If no positive distinguished degree occurs, the support is at most $M$. Both alternatives are outside (7), proving the claimed disjointness.

The remaining contribution therefore injects, as a dimension estimate, into $D_N^{\mathfrak S_{N-1}}$. By restriction and induction of the trivial module,
$$
          \dim D_N^{\mathfrak S_{N-1}}
                = I(0;D_N)+ I(1;D_N)\le I(2;D_N).
$$
For the last inequality use that $\operatorname{Sym}^2 V_N^*$ contains the permutation module $\mathbf1\oplus V_N^*$, since the squares of the $N$ coordinate covectors are independent on the sum-zero hyperplane for $N\ge3$. Adding Section 2 proves (1). $\square$
