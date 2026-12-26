# Using the linear and cubic coefficients together

Use the notation of [the comparison](Proof.md#3-the-two-parities). We give the changes to the [higher exterior power construction](../two-sided-window/Lift.md), with the same later alphabets $V,W$, row space $U$ of dimension $k$, and core $F$ of dimension $f$. At target core degree $q$ before twisting write
$$
         \nabla(q)=\dim\operatorname{Sym}^q F-
                        \dim\operatorname{Sym}^{q-1}\mathbb C^{f-1}.
$$
This is always positive for $q\ge0$. It is $f-1$ at one, $(f^2-f+2)/2$ at two and at least $f$ for $q\ge2$.

## 1. The order and the intermediate sectors

As in [the leading module](../two-sided-window/Lift.md#1-the-last-contractions), save the $kf$ contractions $B_U$ for last. Impose the others on inputs of order at least $Q$ in the pure exterior variables, apply the product of the last contractions and project to order $Q-kf$. Here $Q$ is the length of the reserved list below. This gives a torsion-free module over the pure initial commuting ring, with equivariant lifts.

For $2\le h\le k-2$ use size $h$ of core degree $q=h-d=2$ or three, with exactly the [rank and list choices](../two-sided-window/Lift.md#2-a-common-choice-of-coordinates) there. At degree $q-1$ we need $f$ positions for the deficit replacements per later deficit index. We have $\binom kh\nabla(q-1)\ge k(f-1)\ge f$, including $q=2$. At degree $q+1$ there are at least $f$ per initial subset for the later row contractions. At degree $q$ the numbers of subsets of sizes $h-1,h+1$ are each at least $k$, and $\nabla(q)>0$ also suffices at the mixed position. Thus the [five preliminary systems](../two-sided-window/Lift.md#3-normalization-modulo-the-list) leave enough copies with the correct initial degree.

## 2. The two upper endpoints

Suppose $h=k$ or $k-1$, $m=h-2$, $f\ge5$. Use simultaneously a linear and a cubic form with alternating coefficients
$$
             u(X)=\sum_{i=1}^f X_i A_i,\quad A_i\in\bigwedge^m U^*,
             \qquad v(X)\in\operatorname{Sym}^3 F^*\otimes\bigwedge^h U^*.
$$
The final contractions now use **both** maps
$$
           a(X)=\sum X_i a_i\longmapsto
                 \big(a(X)\wedge u(X),\ a(X)\wedge v(X)\big),
                       \qquad a_i\in U^*.                                  \tag{3}
$$
At $h=k$ the second term vanishes. We require injectivity of (3) and of the constant map $a\mapsto(a\wedge A_i)_i$.

* When $h=k$, $k$ is even by [the old row moment](Geometry.md#3-the-upper-endpoints). Each $A_i$ can be dual to a nonsingular alternating bivector times a volume form. Wedging a covector with $A_i$ corresponds to contracting it against the bivector. Hence the $X_i^2$ coefficients alone give injectivity.
* When $h=k-1,k\ge5$, $m=k-3$. For fixed nonzero $a$, the equation $a\wedge A_i=0$ has codimension $\binom{k-1}3>k-1$ for $k\ge6$. Thus each $A_i$ can again give injectivity. At $k=5$ the codimension equals four. Use a rank-four two-form, for instance $e_1\wedge e_2+e_3\wedge e_4$ in a covector basis. On the first four covectors wedging with this form is an isomorphism onto their third exterior power and the fifth gives an independent image. Again use the square coefficients in (3).
* At $k=4,h=3$ choose $A_1,A_2$ independent. This suffices for the constant map. In the kernel of the first component in (3), comparing the first two square terms and their mixed term gives $a_i=cA_i$ for $i=1,2$ with the same scalar $c$. The mixed terms with these two indices give $a_i=cA_i$ for all $i$. Choose $v$ with $u\wedge v\ne0$, possible using $A_1$ and the coefficient of $X_1^3$. This kills the last scalar.

Require also that the cubic coefficients have injective joint contraction on $U$, and that directional differentiation of $v$ is injective on $F$. The former uses one volume form for $h=k$, or two independent $(k-1)$-forms for $h=k-1$, whose contraction kernels are distinct lines. For the latter one coefficient form on the core can be a sum of pure cubes. All requirements are nonempty open conditions on the joint affine space and thus hold together.

Reserve all pure exterior entries or omit one of size $m-1=d$, which has core degree zero. In particular all pure entries of size $h-1=m+1$ are reserved. No omitted entry is used by (3), whose columns are of sizes $m+1$ and, when available, $h+1$. The two choices of list are therefore compatible with one fixed $kf$ minor.

## 3. Solving and restoring the equations

At either upper endpoint use this table, in order, modulo the reserved list. We write only the noncore letters at each site. All systems are repeated on each copy of the later indices.

| Operator | Site | Target core degree | Rank per copy |
| --- | --- | --- | --- |
| Addition $D_V$ | $VU^{h-1}$ | $3$ | $k$ |
| Contraction $B_V$ | $VU^h$ | $4$ | $f$ |
| Replacement $A_W$ | $WU^h$ | $2$ | $f$ |
| Contraction $C_{W,U}$ | $WU^{m+1}$ | $1$ | $k$ |
| Contraction $C_{W,V}$ | $WVU^h$ | $3$ | $1$ |

These ranks follow respectively from joint contraction on the cubic coefficients, multiplication of $v$ by a linear form, directional differentiation of $v$, the constant wedge map from $u$ and a nonzero coefficient of $v$. The first and fourth rows each have $\binom{k}{h-1}\ge k$ initial subsets, and the other rows use $\nabla(q)\ge f$ for $q\ge2$. This leaves all old residual copies. Choose identical positions on repeated later indices.

On the first pivots $B_V$ gives pure exterior entries of size $h-1$ and on the third pivots $C_{W,U}$ gives the same size. Both vanish in the quotient. Earlier pivots are fixed by subsequent steps. Thus the ordered substitutions of [the earlier construction](../two-sided-window/Lift.md#3-normalization-modulo-the-list) apply. Use the current values at the central systems. All inverse minors use only one of the two commuting sectors at a time, with bounded denominator cost per letter.

In either the intermediate or endpoint case embed free residuals of dimension $N$ in the remaining copies, multiply within untouched sites by one core letter, pull back and clear homogeneous denominators. Multiply by the reserved list, apply the $kf$ contractions and project. Extracting the complementary list to the chosen minor at the chosen point and setting preliminary pivots to zero recovers the inputs times a common nonzero scalar, by [the coefficient test](../two-sided-window/Lift.md#4-independence-and-parity). A term of higher exterior order cannot contribute to this coefficient. This proves independence over the commuting field.

At the endpoints the two sizes $m,h$ differ by two, so every clearing factor has even initial degree minus $h$ times its site count. The optional omission changes the parity by one, just as in the intermediate case. Thus the desired character in (2) can be prescribed. Restoring the twist and taking the group span gives a homogeneous representation of degree $o(a)$ containing the independent vectors. $\square$
