# Boundary calculations at odd width

This is part of the [tied-row argument](Proof.md), using [OE, Sections A–B](../one-over/Proof.md#b-the-derivative-complex). Write $b=a+1$, $q=b+1$, $e=\lambda_1-q$ and $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$. Here $b$ is odd, $\lambda_2=q$, and $\ell(\lambda)=a$.

## Small widths

When $b=3$ the conditions are incompatible with the size $ab$. When $b=5$ the check in [ordinary.py](ordinary.py) covers all fifteen admissible partitions. It uses the ordinary weight recurrence of [OE Section 8](../one-over/Proof.md#8-removing-the-first-row-restriction) with all ties included. For site count $n$, site degree $d$ and weight $v$ one has
$$
     n W(n,d;v)=\sum_{i=1}^n\sum_{|z|=d}W(n-i,d;v-iz),
$$
summing over nonnegative vectors $z$ and using weight zero only at site count zero, with negative entries always giving zero multiplicity. This is Newton's identity. Weyl alternation recovers the Schur coefficient. The [record](ordinary.txt) includes adjacent widths four and six as overlaps with the even proof.

Henceforth $b\ge7$ and $\lambda_a=1$, so $\rho_1=b$ and $|\rho|=b-1+e$.

## Excess one

Here $\rho=(b)$. In one ordinary letter the only threshold-one site monomial at site count $a$ and degree $b$ is $[x^2][x]^{a-1}$. Its derivative is $2[x]^a\ne0$, so the source multiplicity is zero. Brackets denote a single site.

## Excess two

Here $\rho=(b,1)$ and the target label is $\theta=(b+1,b,1)$. We bound the two ordinary joint kernels directly.

The source has two profiles with one copy of $\rho$ each, by horizontal Pieri, from the spaces
$$
           S^3V\otimes S^{a-1}V,\qquad
           S^2(S^2V)\otimes S^{a-2}V .
$$
In the second use $S^2(S^2V)=S^4V\oplus\mathbf S_{(2,2)}V$. The first line differentiates nontrivially. Indeed
$$
           [x]^{a-2}\big([x][x^2y]-[y][x^3]\big)
$$
is highest and its simultaneous $y$ derivative is $[x]^{a-1}[x^2]$. The source kernel therefore has multiplicity at most one.

The target has two profiles
$$
     S^4 V\otimes S^{b-1}(S^2 V),\qquad
     S^2(S^3 V)\otimes S^{b-2}(S^2 V).
$$
Recall that $S^t(S^2 V)$ has every even-row partition of $2t$ once. This follows by diagonalizing a generic symmetric matrix by upper unitriangular column operations and the corresponding row operations. A highest vector is determined by its value on diagonal matrices, where each index occurs in pairs and each weight has one monomial. Products of leading principal determinants give every such dominant weight. In addition $S^2(S^3V)=S^6 V\oplus\mathbf S_{(4,2)}V$ by the two-row Pieri decomposition of $S^3V\otimes S^3V$ with tensor exchange acting by $(-1)^i$ on $(6-i,i)$, as seen from the $i$th power of a binary bracket times the residual first-letter powers.

The first target profile contributes one copy via $(b+1,b-3)$. In the second, $S^6V$ contributes one via $(b+1,b-5)$. The $\mathbf S_{(4,2)}V$ term contributes at least two via $(b-1,b-3)$. Indeed the skew shape $\theta/(b-1,b-3)$ has row lengths $2,3,1$ with a single overlap between the first two rows. The two Littlewood–Richardson words $112211$ and $112112$, read right to left from the top row down, both work. Thus the target space before differentiation has multiplicity at least four.

Its derivative codomain is
$$
        V\otimes S^3 V\otimes S^{b-1}(S^2V).
$$
By removing a box from $\theta$ we obtain $(b,b,1)$, $(b+1,b-1,1)$ or $(b+1,b)$. Horizontal Pieri for $S^3$ and even rows gives respectively zero, two and one possibilities. The middle shape allows $(b-1,b-1)$ and $(b+1,b-3)$, the last only $(b+1,b-3)$. Therefore the target joint kernel has multiplicity at least $4-3=1$. Both required lengths lie in the range of OE Section B, proving the comparison. $\square$

## Two special labels at excess three

For $b=7,9$ and $\rho=(b,2)$, [excess.py](excess.py) computes both joint-kernel multiplicities directly in ordinary letters. At a label of length $r<n$ on $n$ sites of threshold $t$, the Euler characteristic is the joint-kernel character in $r$ letters. Indeed the only possible contributions to positive derivative cohomology come in OE §B from the final column with a wedge of degree $>n$, zero in rank $r$. Thus multiply the site character by $\prod_{i=1}^r(1-x_i)$ and take the Schur coefficient by Weyl alternation. The site weight counts satisfy
$$
 nW(n,t;v)=\sum_{i=1}^n\ \sum_{z\ge0,\ |z|\ge t} W(n-i,t;v-iz),
$$
with zero at negative entries and $W(0,t;v)=\mathbf1_{v=0}$, by Newton's recurrence. The answers for $\rho=(b,2)$ and $(q,\rho)$ are $(2,8)$ at $b=7$ and $(2,10)$ at $b=9$. See the [output](excess.txt), which also tests nearby labels.
