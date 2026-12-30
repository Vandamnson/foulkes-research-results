# Repairing the adjacent kernel by one exchange

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Statement

Over $\mathbb C$, let $a=b-1$, where $b\ge4$ is even. On a symmetric input $F$ with $a$ slots of degree $b$, name an empty slot $u$ and use the other $a$ labels for the input. Put $E_{ij}=v_i\cdot\partial_{v_j}$ and
$$
 M_u F=\left(\prod_{j\ne u}E_{uj}\right) F,\qquad
 M=\sum_u M_u,\qquad
 N=\sum_u\sum_{j\ne u}E_{uj}E_{ju}M_u .
$$
In $N$ we exchange one letter between the receiver and an old slot **before** summing the receivers. Both maps are $\mathrm{GL}(V)$-equivariant from $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$. Our $M$ is $b$ times the averaged transfer in [the planar kernel paper](../planar-kernel/Proof.md), abbreviated PK.

**Theorem.** On the isotypic component of type
$$
                         \lambda=(2b,b^{a-2},0),
$$
the single map $M+\tau N$ is injective for all but finitely many scalars $\tau$. Every transcendental $\tau$ works simultaneously for this family over all even $b\ge4$. More precisely, $N$ induces an injection
$$
      \ker M\big|_\lambda \ \longrightarrow\
      \operatorname{coker} M\big|_\lambda .
$$

The [ordinary inequality for these types](../one-deficit/Comparison.md) was already known in this project. The result here concerns an explicit map. For a pair of maps, trivial intersection of the kernels would not by itself imply the theorem. The key is to test the image of the missing copy against **the entire image of the first map**.

If $\dim V<b-2$ there is no such type. Otherwise PK gives exactly one copy in the kernel, with highest vector
$$
             F_0=\sum_i x_i^bD_i^b,
$$
where $x_i$ is the first coordinate and $D_i$ is the signed cofactor of label $i$ on the first $b-2$ rows of the old matrix. We will prove $N F_0\notin\operatorname{im} M$.

## 2. The exchange on a plane

On the output matrix write the complementary minors of the first $b-2$ rows as $[z_i,z_j]$ with $z_i$ planar columns and the bracket the planar determinant. Use the sign of the list starting $i,j$ and then the remaining labels in order. Put
$$
 w_i=x_i z_i,\quad h_{ij}=[w_i,w_j],\quad
 H_i=\prod_{k\ne i} h_{ki},\quad P=\prod_i x_i,\quad c=b\,b!/2 .
$$
We have $\sum_i w_i=0$. By PK §1 one may work on the full-rank open set where the $x_i$ are nonzero. Centered planar tuples of rank two can all be tested up to change of planar basis, by taking the first row to be all ones and completing a basis of the annihilator. Every formula in brackets here transforms by the same determinant character.

For each $u$,
$$
                 P M_uF_0=c L_u,\qquad L_u=\sum_{i\ne u}h_{ui}H_i .
                                                                    \tag{1}
$$
Indeed replace $v_j$ by $v_j+s_jv_u$ for $j\ne u$ and take the coefficient of the product of the $s_j$. The summand at $i$ has factors
$$
  (x_i+s_i x_u)^b
  \left([z_u,z_i]-\sum_{j\ne u,i}s_j[z_j,z_i]\right)^b
$$
up to a harmless cofactor sign. The $s_i$ must come from the first factor. The second supplies $b-2$ distinct derivatives, giving $b!/2$ and positive sign. Multiplication by $P$ gives (1). In particular $\sum_u L_u=0$.

Write
$$
 K=\sum_{i,u,l\ {\rm distinct}} h_{ui}^2 h_{lu}\!
                      \prod_{k\notin\{i,u,l\}}h_{ki}.
$$
We claim that
$$
                           P N F_0=-c(b-1)K.                         \tag{2}
$$

For $u\ne j$ let $\delta=\partial_{w_u}-\partial_{w_j}$. Under $E_{ju}$, the infinitesimal changes of the planar columns are given by the opposite transpose action on the kernel of the matrix. Equivalently this follows by replacing a column in the complementary minors. The changes of $x_u,z_j$ are $x_j,-z_u$, with the other variables unchanged. Thus
$$
 E_{ju}(P^{-1}L)=P^{-1}(x_j/x_u)(w_u\cdot\delta-1)L .
$$
The prefactor on the right is killed by $E_{uj}$. The outer differentiation on the remaining function is $-(x_u/x_j)w_j\cdot\delta$. Its term differentiating $w_u$ cancels the contribution from $-1$. We obtain
$$
 P E_{uj}E_{ju}(P^{-1}L)=
 -[ts]L(\ldots,w_u+t w_u+s w_j,\ldots,w_j-t w_u-s w_j,\ldots).
$$
All the changes preserve the centering constraint.

Fix $i$. For $j\ne i,u$ the only changing factors of $h_{ui}H_i$ are $h_{ui}^2h_{ji}$. Writing $h=h_{ui},\,k=h_{ji}$, these become $(h+t h+s k)^2(k-t h-s k)$. The negative mixed coefficient is $(4h-2k)hk$. Summing the resulting $(4h_{ui}-2h_{ji})H_i$ over ordered $u,j$ different from $i$ gives zero.

For $j=i$, write $R_l=h_{lu}/h_{li}$ for $l\ne i,u$. The multiplier of $h_{ui}H_i$ becomes
$$
                         (1+t-s)^2\prod_{l\ne i,u}(1-s-tR_l).
$$
The negative mixed coefficient is $(b-1)(2-\sum_lR_l)$. The constant contribution vanishes on summing over $u$. The other terms give exactly (2), with all apparent denominators canceled.

### 2.1. The new output is nonzero

Suppose $b\ge6$. Take $z_1=e_2,\ z_3=e_1+e_2$ and all other $z_i=e_1$. Put
$$
   x_1=x_2=A,\quad x_3=-A,\quad x_j=B c_j\quad (4\le j\le b)
$$
where the $c_j$ are nonzero reals of sum zero. These data are centered after multiplying columns by $x_i$. In $K/P$ each term is
$$
             x_i^{b-2}x_u^2 [z_u,z_i]^2[z_l,z_u]
                         \prod_{k\notin\{i,u,l\}}[z_k,z_i].
$$
The coefficient of $A^{b-2}B^2$ is $-2\sum_{j\ge4} c_j^2$. Indeed $u\ge4$, and $(i,l)$ must be $(1,3)$ or $(3,1)$, each contributing with sign minus. For $b=4$ the explicit test in Section 4 suffices.

## 3. Separating the two images

Use the bilinear factorial pairing on planar polynomials. A product of triangles
$$
       [w_s-w_r,w_t-w_r]
$$
is invariant under simultaneous translation, so pairs to zero with the ideal of the two coordinates of $\sum_i w_i$. Thus it tests identities on the centered plane. We use products of $b$ triangles.

**Lemma.** If $b\ge6$, any such product with four copies of the same triangle pairs to zero with $K$.

Expand each triangle as a sum of three brackets. In a term pairing nontrivially with $K$ the degrees must be $b-1$ at a label $i$, three at another, and one at each remaining label. Every bracket contains at most one occurrence of $i$. Thus $i$ belongs to the repeated triangle, and all but one of the $b$ brackets contain $i$. The $b-3$ labels outside the repeated triangle have only $b-4$ factors available. To cover them all, the exceptional bracket must join two of them, and all $b-3$ must occur exactly once. Swapping those two labels negates the product of brackets and fixes $K$, which is symmetric. Its pairing is therefore zero. This proves the lemma.

For clarity we specify exactly which part of the earlier kernel proof we need. In the notation of PK §1, the planar function $P M F_f$ is
$$
        \Phi(f)=\sum_r\left(\prod_{i\ne r} w_i\cdot\partial_{w_i}\right)
             f\left(\left([w_i,\sum_{j\ne r}w_j]\right)_{i\ne r}\right).
$$
Here $F_f=f((x_iD_i)_i)$ runs through the source highest space for symmetric $f$ of degree $b$ on the centered hyperplane in $b-1$ variables. The differentiations precede restriction. Any preimage of $NF_0$ can be taken in this highest space by complete reducibility.

For **even $b\ge10$**, vanishing of the pairings of $\Phi(f)$ against products with a fourfold triangle already implies $\Phi(f)=0$ on the centered plane. This follows from the proof of PK.

* The [splitting relation](../planar-kernel/Proof.md#22-the-splitting-relation) uses two groups of four identical triangles.
* For $b\ge30$, the [first triangle identity](../planar-kernel/Proof.md#4-a-triangle-identity) uses $s+1\ge4$ copies. The [second triangle identity](../planar-kernel/Proof.md#7-a-second-triangle-test-for-odd-support) uses $\ell+1\ge4$ copies. All subsequent deductions in PK §§3–9 use only these identities, the splitting relation and the choice of representative. They give $F_f\in\mathbb C F_0$.
* For $10\le b\le28$, [the rank certificate](../planar-kernel/Proof.md#10-finite-ranks-through-degree-28) uses the splitting relation and rows with four identical triangles. The special small graphs there occur only at $b=6,8$. The ranks leave exactly the relation and the power sum before passing to the centered quotient.

Thus if $\Phi(f)$ were a nonzero scalar multiple of $K$ on centered tuples, the lemma would force $\Phi(f)=0$, contradicting Section 2.1. This proves separation for $b\ge10$.

## 4. The three small sizes

The power sums $p_2,\ldots,p_{b-1}$ freely generate the symmetric ring on the centered hyperplane. In degree $b$ we may replace $p_2^{b/2}$ by $p_b$ in the monomial basis. Indeed the relation
$$
       0=e_b=[z^b]\exp\left(\sum_{j\ge2}(-1)^{j-1}p_jz^j/j\right)
$$
has both coefficients nonzero. The column $p_b$ maps to zero. For the other columns the [integer certificate](small.py) evaluates $\Phi$ by extracting the product of square-zero variables $s_i$ for $i\ne r$ in each summand, substituting $(1+s_i)w_i$ before computing the brackets. It appends $K$ in place of the zero column. The resulting square matrices have sizes $1,3,6$ for $b=4,6,8$ with respective [nonzero determinants](small.txt). They directly prove separation in these cases.

## 5. A single map

In the source highest space take a basis $F_0,F_1,\ldots,F_{d-1}$. By PK the $MF_j$ for $j\ge1$ are independent. The coefficient of $\tau$ in the exterior product of the $d$ columns of $M+\tau N$ is
$$
                       NF_0\wedge MF_1\wedge\cdots\wedge MF_{d-1}\ne0 .
$$
A maximal minor is therefore a nonzero polynomial of degree at most $d$. The maps and highest spaces are defined over $\mathbb Q$ and the formulas use only the first $b-2$ coordinates. This proves the assertions on $\tau$.

There is also an explicit integer choice requiring no search. Let $d$ be the number of partitions of $b$ into parts between $2$ and $b-1$, the source multiplicity. Put
$$
              W=b(1+a)(ab)^{a+2}a^b((a-1)!)^b,\qquad
              \tau_b=1+d!\,W^d .
$$
Use the power-sum basis from Section 4, with $p_b$ first, in every degree under consideration. Each input polynomial in the matrix entries has sum of absolute coefficients at most $a^b((a-1)!)^b$, by expansion of the power sums and minors. Each transfer increases this norm by a factor at most $ab$, the total degree. Thus each column of the pencil, counting powers of $\tau$ too, has norm at most $W$. Use ordinary monomial coordinates on the output. Some $d$-row minor has a nonzero linear coefficient by the exterior product argument. Its absolute value is at most $d!\,W^d$, and the constant coefficient vanishes. Dividing out one factor $\tau$ gives an integer polynomial with nonzero constant term strictly smaller in absolute value than $\tau_b$. Such a polynomial cannot have $\tau_b$ as a root.

The obstruction for $M$ has been removed on the stated type. This does not prove that the pencil works on all other types or settle the unrestricted Foulkes conjecture.
