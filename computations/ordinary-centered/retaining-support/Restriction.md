# Restriction without losing a support level

For $m$ labels let $V_m$ be the sum-zero representation and use the dual coordinate covectors on it. For a partition $\nu$ of width $q$ and length $l$, let $F_f(m)\subset S_\nu V_m^*$ be the span of the images of tensors on at most $f$ coordinate labels, formed before centering. Use the same convention for products of exterior powers, with no Cartan projection in that case.

**Lemma.** Suppose $l\le N-1$ and $0\le f$ with $f+q<N$. Then there is an $\mathfrak S_N$-equivariant injection
$$
       S_\nu V_{N+1}^*/F_f(N+1)\ \longrightarrow\
       \bigoplus_{r=0}^q \operatorname{Sym}^r V_N
                              \otimes\big(S_\nu V_N^*/F_f(N)\big).    \tag{1}
$$
Here $\mathfrak S_N$ fixes the extra label on the left. The same support bound on both sides is important.

## 1. A first bound on the kernel

Write $W=V_N^*$ and $W^+=V_{N+1}^*=W\oplus\mathbb C w$, with $w$ the extra coordinate. The embedding takes the $j$th covector $x_j$ of $W$ to the corresponding coordinate of $W^+$ plus $w/N$. Let $\phi_y$ fix $W$ and send $w$ to $y\in W$. Consider
$$
                          C\longmapsto S_\nu(\phi_y)C .
$$
It is polynomial of degree at most $q$ and is injective before taking any output quotient, by [the new-direction argument](../growing-row-sum/Proof.md#3-restricting-a-new-direction). Indeed the $l$ rows of a generic flag of covectors are independent on $W$, so varying $y$ realizes every choice in the extra column.

Use the descending filtration of $S_\nu W^+$ by minimum degree $r$ in $w$. Let $L_r$ be the homogeneous degree-$r$ space and $B_r\subset L_r$ the set of degree-$r$ parts of elements of $F_f(N+1)$ of minimum degree at least $r$. The graded pieces of the input quotient are $L_r/B_r$. For each $r$ we will show
$$
      C_r\in L_r,\qquad S_\nu(\phi_y)C_r\in F_f(N)
                   \text{ for all }y\quad\Longrightarrow\quad C_r\in B_r.   \tag{2}
$$
At $r=0$ this follows by lifting a raw expression on at most $f$ old labels to the same coordinate labels on $W^+$. Its constant term is the required one. Higher powers of $w$ can arise in this lift, which is the reason for using associated quotients.

Let $r>0$ and assume the hypotheses of (2). Choose a $\operatorname{GL}(W)$-equivariant left inverse of the unrestricted substitution on $L_r$ by complete reducibility. For a subspace $W'\subset W$, this inverse maps $\operatorname{Sym}^r W^*\otimes S_\nu W'$ into $S_\nu(W'\oplus\mathbb C w)$. Indeed scale a complement of $W'$ while fixing $W'$ and $w$. All weights on the specified input of the inverse are nonpositive, and on its output they are nonnegative. Thus its output has weight zero, as asserted. Apply this to the spans of at most $f$ coordinate covectors in $W$. It follows that $C_r$ has a representative using at most $f$ old coordinate labels in addition to $w$.

## 2. One extra label

Include $C_r$ in the tensor product of the exterior columns of heights $h_j=\nu'_j$. For each subset $S$ of $r$ columns, consider the part using $w$ in precisely those columns, and strip the factors $w$ on the left. Write $C_S$ for the resulting tensor on $W$ in degrees $h_j-\mathbf1_{j\in S}$. It has a representative supported on at most $f$ labels by Section 1.

We claim $C_S$ has a representative supported on at most $f-1$ labels when $f\ge1$. At $f=0$ the original unrestricted substitution is already injective and (2) holds. Use the [dual exterior support lemma](../simultaneous-powers/Support.md) with $f+q<N$. For a label set $D$ let $\Delta_D$ be the wedge of differences of its coordinate vectors from a common base point in $D$, in some fixed order. It suffices to check that $C_S$ vanishes on all tuples of $\Delta_{D_j}$ of the corresponding degrees with union size at least $f+q$.

A union larger than $f+q$ gives zero automatically. Indeed in each slot a raw coordinate tensor evaluated on a difference wedge uses all but one of the labels of that slot in any nonzero term. The total support of a nonzero raw term would exceed $f$.

For union size exactly $f+q$, choose a label $i$ outside the union. Evaluate $S_\nu(\phi_{x_i})C_r$ on the tuple obtained by adding $i$ to $D_j$ for $j\in S$ before forming the differences. This has union size $f+q+1$ and hence gives zero by the hypothesis of (2). But the $r$ factors $x_i$ can be used only in the $r$ enlarged slots, once in each. In those slots contraction by $x_i$ on $\Delta_{D_j\cup\{i\}}$ returns $\pm\Delta_{D_j}$, using a base point in $D_j$. The evaluation is therefore precisely the desired one up to sign. This proves the claim.

Lift the representatives of $C_S$ on at most $f-1$ old labels to the original coordinates of $W^+$, and reinsert $w$ in the indicated slots. They use at most $f$ labels altogether. In their sum, degree $r$ is precisely $C_r$ and all lower degrees vanish. Project to the Schur summand. The projection preserves raw support bounds and all degrees in the splitting $W^+=W\oplus\mathbb C w$, and fixes $C_r$. This proves (2).

Finally take an equivariant complement to $B_r$ in $L_r$ for each $r$. By (2) the projected substitution is injective on that complement. Its degree-$r$ image has the prescribed scalar factor $\operatorname{Sym}^r W^*$. Finite group representations in characteristic zero split, so summing over the associated quotients gives (1). $\square$
