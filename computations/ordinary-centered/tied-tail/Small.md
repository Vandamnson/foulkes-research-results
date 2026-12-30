# Eliminating the first two marker spaces using the next marked size

This supplements the [tied-row argument](Proof.md). Write $b=2s+1$, $a=2s$, $q=b+1$, $E=H\oplus\mathbb C u$ where $\dim H=b$. Take $s\ge 3$. Use the templates for $j=1,2$ in [OE Section 7](../one-over/Proof.md#7-odd-width). For the elimination at $j=2$ assume that the largest marked coefficient at $j=3$ is $\wedge^3 X^\flat$ up to a nonzero scalar, or that this family is absent. These eliminations use no first-weight restriction. The main proof supplies the derivative properties and the general primitives.

Use the free old site algebra $A$ on $H$ with threshold two and parity equal to site size modulo two. Put
$$
 X=\sum_{i<l}u_{il}e_i^*\wedge e_l^*,\qquad
 \chi=\sum_{i<l<m}u_{ilm}e_i^*\wedge e_l^*\wedge e_m^* .
$$
The form and coefficient algebras use ordinary tensor product. Write $D_\alpha=\sum_i\alpha_iD_i$ for $\alpha=\sum_i\alpha_ie_i^*$. Thus $D_\alpha X=0$ and $D_\alpha\chi=\alpha\wedge X$. Fix a volume form $\Omega$ on $H$ and set
$$
             \iota_z\Omega=X^s,\qquad J\Omega=\chi\wedge X^{s-1}.
$$
Here $z\in H\otimes A$ and $J\in A$ each have site count $s$, and letter degrees $2s$ in $A$ for $z$ and $2s+1$ for $J$. Both, including the marker index for $z$, transform as $\det H$. We have $D_\alpha J=\alpha(z)$ by wedging $\alpha$ into $\iota_z\Omega$. Also $\iota_z X=0$ by Darboux form on a dense open set. The vector $z$ is primitive over the polynomial ring $P$ in the entries of $X$. For each entry there is a nonzero maximal Pfaffian omitting one of its indices, so a common divisor of the entries of $z$ has degree zero in each variable. Consequently if $X^\flat f=0$ for $f\in H\otimes A$, then $f=zF$ with a unique polynomial $F\in A$. Indeed $A$ is free over $P$, the kernel over its fraction field is the line spanned by $z$, and the coprime coordinates clear denominators on each free coefficient.

## A low-degree test

Suppose $G$ is an $A$-valued tensor of site count $n\le s-1$ with arbitrary fixed finite-dimensional tensor indices. Suppose
$$
              \chi(w,r,h)G(X_0)=0                                      \tag{A}
$$
for every rank-$2s-2$ skew form $X_0$ and every basis $w,r,h$ of its radical. Evaluation replaces the doubletons only. Then $G=0$.

Indeed separate the parts $G_p$ of doubleton degree $p$ by scaling $X_0$. If $X_0$ has rank $2p$, every three-plane in its radical is the radical of a nearby rank-$2s-2$ form in the limit. Keep that plane fixed and add a small nondegenerate form on a complementary even-dimensional subspace of the radical. Therefore (A) at $X_0$ holds for each basis triple in a basis of the $(2s+1-2p)$-dimensional radical. The corresponding $\binom{2s+1-2p}{3}$ symbols are independent exterior generators. An element killed by each is divisible by their exterior product, by expanding in a basis of exterior monomials. But
$$
           \binom{2s+1-2p}{3}>s-1-p\ge n-p .
$$
Hence $G_p(X_0)=0$. This holds at every skew form of rank at most $2p$ by closure. A sum of $p$ decomposable forms has rank at most $2p$, and these forms span the two-form space. Polarization proves $G_p=0$, including the constant case $p=0$.

## One marker

In any relation the coefficient at marked size $q-1$ is $X^\flat f_1=0$. By the preceding discussion $f_1=zF$. The active part of $f_1$ has $2s-1$ sites of degree $2s-1+e$, so $F$ has $s-1$ sites of degree $e-1$. Since the active derivatives kill $f_1$ and $z$, they kill $F$. On this subspace choose the primitive to be $g_1=JF$. It satisfies $D_\alpha g_1=\alpha(f_1)$, has the prescribed degree and site count, and is highest if $f_1$ is. Indeed $z,J$ both have determinant weight on $H$, and the map $F\mapsto zF$ is injective. No expression uses $u$, so highestness on $H$ suffices. Extend this linear choice to a section on a complementary space of highest inputs using the primitives provided in the main argument. The resulting $j=1$ output on this subspace is $(T[z]-BJ)F$ in OE's normalization, since $B$ is even.

At marked size $q-2$ this output has coefficient, up to a nonzero scalar,
$$
                \eta F=(\iota_z\chi-JX)F.                              \tag{B}
$$
In fact, at this size the old site of $T$ is a triple and that of $B$ a doubleton. The $(q-2,3)$ profile of the ordinary $T$ is nonzero, as seen from the coefficient of $x_0^{q-2}y_1x_1^2$ in $\det(x,y)(x_0-x_1)^{q-1}$. Its transpose gives $\iota_v\chi$ up to a nonzero scalar. This is the unique contraction of one marker into a three-form, and the marked restriction is nonzero by permuting the singly occurring indices to put $u$ at the large site. The $B$ term is a scalar multiple of $JX$. To fix the relative scalar, $T[z]-BJ$ is itself a joint invariant, with its $q-1$ coefficient already zero. Old derivatives of its $q-2$ coefficient must therefore vanish. Both $\iota_z\chi$ and $JX$ differentiate to $\alpha(z)X$, a nonzero polynomial family, proving (B).

For any rank-$2s$ form $X$, $\eta$ descends to the symplectic quotient by its radical. Write $\Lambda_X$ for contraction by the dual symplectic pairs on that quotient, with $\Lambda_X(X)=s$. Then
$$
           \Lambda_X(\iota_z\chi)=sJ,\qquad \Lambda_X\eta=0 .
$$
Indeed contracting $\chi X^{s-1}=J\Omega$ by $z$ gives $(\iota_z\chi)X^{s-1}=JX^s$. The claim follows from $\beta X^{s-1}=(\Lambda_X\beta/s)X^s$ in dimension $2s$, checked on a basis of pairs.

The only other possible term at marked size $q-2$ is a multiple of $C[f_2]$ where
$$
           C(v,w)=X(v,w)X-(\iota_v X)\wedge(\iota_wX).
$$
Here a nonzero scalar was absorbed. Since $\Lambda_X C(v,w)=(s-1)X(v,w)$, the relation implies $X(f_2)=0$, first for rank $2s$ and hence identically. Thus $C[f_2]=-(\wedge^2X^\flat)f_2$. Take $X_0$ of rank $2s-2$ with radical $W=\langle w,r,h\rangle$ and choose a complementary subspace. Use the associated dual coordinates to set
$$
            X(t)=X_0+t\,r^*\wedge h^*,\qquad
            X_0^{s-1}=\kappa\,\iota_h\iota_r\iota_w\Omega
$$
with $\kappa\ne0$. Then $z(t)=s\kappa t w$ and $J(0)=\kappa\chi(w,r,h)$. Consequently
$$
       \eta(r,h)=(s-1)\kappa t\,\chi(w,r,h)+O(t^2),\qquad
       C[f_2](r,h)=O(t^2).
$$
The latter is polynomial divisibility by $t^2$ since both $X(t)(-,r)$ and $X(t)(-,h)$ are divisible by $t$. The coefficient of $t$ in the relation gives (A) for $F$. This proves $F=0$, hence $f_1=g_1=0$.

## Two markers

Now $C[f_2]=0$. By [the projection test](Proof.md#4-independence) each part of $f_2$ at doubleton degree $p$ and a fixed monomial of other sites lies in the length-$b$ submodule of
$$
              \bigwedge^2 H\otimes S^p(\bigwedge^2 H).
$$
For $p\le 2s-2$ this submodule is precisely the image of
$$
       \det H\otimes H\otimes S^{p-s}(\bigwedge^2H)
                 \longrightarrow \bigwedge^2H\otimes S^p(\bigwedge^2H),
            \qquad F\longmapsto z\wedge F,                             \tag{C}
$$
where negative symmetric powers mean zero. The map is injective because $z\wedge F=0$ forces $F=zG$ by primitivity, impossible in degree $p-s<s$. For the dimension assertion, the Schur labels of $S^p(\bigwedge^2 H)$ are exactly the partitions $\mu$ with paired rows $\mu_{2i-1}=\mu_{2i}$, each once. For a direct proof, on $X_{12}\ne0$ add multiples of the first two basis vectors to every later vector to make all entries $X_{1i},X_{2i}$ zero for $i>2$. Such changes preserve a highest vector. Repeat with the subsequent pairs. On the dense open set where all leading even principal Pfaffians are nonzero, upper unitriangular changes make $X$ block diagonal with two-dimensional skew blocks. A highest weight on this slice must be paired and has just one possible monomial. Conversely products of leading principal Pfaffians realize every such dominant weight. For a vertical two-strip reaching length $b$, $\mu$ must therefore have length $b-1$. Add one box in row $b$ and the other in one of the earlier rows. Removing a column from the result leaves just an ordinary one-box addition to the paired partition $\mu-(1^{b-1})$. Conversely every such one-box addition is allowed before inserting the column, except potentially addition in row $b$. The latter would require $\mu-(1^{b-1})$ to have $b-1=2s$ positive parts, impossible since $p-s<s$. This proves the equality of multiplicities in (C).

Hence $f_2=z\wedge F$ with $F\in H\otimes A$ on $s-2$ sites. At size $q-3$ the $C$ template has old degrees two and three. Its marked coefficient on a marker $v\wedge w$ is a linear combination
$$
 M(v,w)=aX(v,w)\chi+d X\wedge\iota_w\iota_v\chi+
        c\big((\iota_vX)\wedge\iota_w\chi-(\iota_wX)\wedge\iota_v\chi\big).
$$
These are all contractions by tensor-power equivariance. Each marker contracts with either $X$ or $\chi$ and the three remaining indices alternate. The old derivative on this coefficient replaces $\chi$ by $\alpha\wedge X$. By joint invariance this balances the marked derivative on the coefficient one size larger, which is a nonzero scalar times $\alpha\wedge C(v,w)$. Under the complementary identification the marked derivative acts by exterior multiplication by $\alpha$, with a common sign. On substitution the expression above becomes
$$
 (a+d)X(v,w)\alpha\wedge X
 +(d-c)\big(\alpha(v)\iota_wX-\alpha(w)\iota_vX\big)\wedge X
 +2c\,\alpha\wedge\iota_vX\wedge\iota_wX .
$$
The three contractions are independent. Take a Darboux basis with radical, and let $v,w$ be independent vectors from distinct symplectic pairs. Taking $\alpha$ dual to the radical isolates the last coefficient, then taking $\alpha(v)=1,\alpha(w)=0$ tests the middle one. Finally use a symplectic pair for $v,w$. Comparing with $\alpha\wedge C(v,w)$ gives $d=c\ne0$. Thus
$$
              M(z,F)=c\big(X\wedge\iota_F\iota_z\chi
                       -(\iota_F X)\wedge\iota_z\chi\big).
$$
Here coefficient multiplication is ordered with template generators first and the active coefficients of $F$ last.

Use $X(t)$ as before and evaluate the relation at slots $r,h,Y$ with $Y$ in the chosen complement of $W$. The first term is divisible by $t^2$ since $\iota_z$ supplies one $t$ and $X$ on any two of the three slots supplies another. The second term has coefficient of $t$ equal, up to a nonzero scalar and the fixed multiplication order, to
$$
                   \chi(w,r,h)\,(X_0^\flat F(X_0))(Y).
$$
The $j=3$ leading map $(\wedge^3 X^\flat)f_3$ is divisible by $t^2$ there. The same displayed coefficient vanishes automatically on $Y\in W$. Thus (A) holds for $X^\flat F$ on $s-1$ sites, so $X^\flat F=0$. This forces $F=zG$ and hence $f_2=0$. $\square$
