# The projection for an arbitrary tail

Fix $\gamma\vdash g$, $g\ge1$, $s=\gamma_1$, $p=\ell(\gamma)$. Let $b\ge21g+4$ be even, $N_0=b/2-\lfloor g/2\rfloor$ and $N=\dim U\ge N_0$. Thus $N_0\ge10g+2$. Take general $\ell_i\in U$ for $1\le i\le b$, and $D=\prod_i\ell_i$.

Use $A,Y,Z_1,\ldots,Z_p$ for arguments in $U^*$ and the highest polynomial model as in [the hook calculation](../hook-projection/Proof.md#2-a-projection-for-the-deficit-hook). Denote by $P_{D,m}$ the projection in [the main proof](Proof.md#2-the-intermediate-square). In particular the argument of the map is highest of shape $(m,\gamma)$ on the rows $Y,Z$. Multiplication by $D(A)$ is followed by projection onto highest type $(b,m,\gamma)$ in $A,Y,Z$. All these operations commute with simultaneous linear substitutions on the arguments, by matrix Cauchy.

**Projection theorem.** The map at $m=b-1$ is injective. At $m=b$ its kernel is the direct sum over $i$ of
$$
 \ell_i(Y)^b\,\eta_i\left(
            Z_\nu-\frac{\ell_i(Z_\nu)}{\ell_i(Y)}Y
                                   \ \bigg|\ 1\le\nu\le p\right),       \tag{1}
$$
where $\eta_i$ ranges over highest polynomials of type $\gamma$ on arguments in $\ker\ell_i\subset U^*$. Its dimension is $b\dim\mathbb S_\gamma\mathbb C^{N-1}$.

Every summand is forced. In coordinates starting with $\ell_i$, use only the other coordinates to express $\eta_i$ on $\ker\ell_i$. Its initial-row determinants acquire at most one denominator each, so the displayed polynomial has factor $\ell_i(Y)^{b-s}$. It is invariant under adding multiples of $Y$ to the $Z$ arguments and hence highest. Scaling the $\ell_i$ coordinate everywhere gives weight $b$ in (1). Multiplication by $D(A)$ adds at least one such letter. The target type has width $b$, so projection vanishes. Setting $\ell_i(Y)=1$ and $\ell_i(Z_\nu)=0$ recovers $\eta_i$.

## 1. High powers

For $u=s$ or $s+1$ consider the spaces
$$
                     \ell_i^{b-s}\operatorname{Sym}^u U .
$$
They form a direct sum whenever any $2(u+1)+1$ forms are independent. Indeed, for a chosen $i$, list every other index $u+1$ times by repeatedly reading a circle of $b-1$ indices. Break this list into groups of at most $2(u+1)$ consecutive indices. There are at most $\lceil(b-1)/2\rceil\le b-s$ groups, with no repetitions in any one. For each group choose a linear functional vanishing on its members and nonzero on $\ell_i$. Multiply these functionals, padding by further nonvanishing factors to degree $b-s$, to get $Q_i$. It vanishes to order at least $u+1$ at every other form.

The operator $Q_i(\partial_Y)$ kills all other summands. It is invertible from the $i$th summand onto $\operatorname{Sym}^u U$, using division by $\ell_i^{b-s}$ to identify the two spaces. Indeed, pairing with any homogeneous degree-$u$ test $R$ gives the pairing of the coefficient with the order-$u$ derivatives of $Q_iR$ at $\ell_i$, up to a fixed nonzero factor. If all those derivatives vanish then all lower derivatives vanish by homogeneity. Since $Q_i(\ell_i)\ne0$, $R$ vanishes to order $u+1$ at $\ell_i$, so $R=0$. Equal dimensions give the assertion. In particular (1) is direct for general tuples.

## 2. First variation at the smallest dimension

Take $N=N_0$, $f=2\lfloor g/2\rfloor$ and
$$
       d=(2^{N-f},3^f),\qquad D_0=x^d,\qquad
       D(\tau)=\prod_j (x_j^{d_j}+\tau x_{i(j)}^{d_j}),
$$
where $i(j)$ is the cyclic successor. There are $b$ linear factors over $\mathbb C$. Write $L_0,L_1$ for the constant and linear coefficients of $P_{D(\tau),b}$. The generic nullity is at most the dimension of
$$
                  \{F\in\ker L_0:L_1F\in\operatorname{im}L_0\}           \tag{2}
$$
by [elimination of a full-rank block](../hook-projection/Projection.md#2-a-first-variation-in-dimension-n_0).

By the [coalesced lemma](Words.md) the kernel of $L_0$ consists precisely of weights $h$ with some $d_j+h_j>b$. This $j$ is unique by $|h|=b+g$. Write
$$
                  h_j=b-u,\quad 0\le u<d_j,\quad v=h_{\widehat j},
                      \qquad |v|=g+u .
$$
Use the [determinant coordinates](Words.md#1-determinant-coordinates) $g_{\mathcal H}$ on this weight. They are indexed by $s$ column sets $H_l$ of lengths $1+\gamma'_l$. It suffices to use those in which $j$ occurs in every column set, since $h_j\ge s$. Delete $j$ from the sets to obtain $J_l$ and let $m=\sum_l\mathbf 1_{J_l}$. A nonzero coordinate requires $v\ge m$.

With $i=i(j)$ we claim that (2) implies
$$
               g_{\mathcal H}=0 \qquad\text{unless } v=m+u\varepsilon_i .       \tag{3}
$$
For $u=0$ this is automatic. Otherwise read the output weight with $j$ entry $b-u$ and outside entries $d_{\widehat j}+v+d_j\varepsilon_i$. An input centered elsewhere has $j$ entry in the variation at most $g+2+3+3<b-u$. A variation elsewhere at this same center would leave the $j$ entry above $b$. Thus the only possible variation replaces $x_j^{d_j}$ by $x_i^{d_j}$ on this weight. The only old weight that can contribute is $h+d_j(\varepsilon_i-\varepsilon_j)$.

Choose $s$ distinct tags outside $j,i$ where $v$ is zero, possible since $N\ge10g+2$ and $|\operatorname{supp}v|\le g+2$. Augment each $H_l$ by its own tag. In both inputs every added tag is forced to supply the $A$ entry of its determinant. Let $c$ be the outside first list with one removed from each tag and $w=v-m$. The two residual binary words are
$$
\begin{array}{c|c|c}
 & j & \text{outside }j\\ \hline
 \text{variation} &(0,b-s-u)&(c+d_j\varepsilon_i,w)\\
 \text{old} &(d_j,b-s-u-d_j)&(c,w+d_j\varepsilon_i).
\end{array}                                                          \tag{4}
$$
The variation coefficient is $g_{\mathcal H}$ times a signed product of positive tag exponents.

All $c_p\ge1$ and $u\le2$. The [two binary tests](../hook-projection/Projection.md#2-a-first-variation-in-dimension-n_0) apply with $b-s$ in place of $b-1$. For clarity, split the outside positions into two groups of at least two. On the variation multiply within groups and contract to order $u$. Both first sums are at least $u$, so this uses all second letters with just one nonzero term. Pair against $j$ by full contraction. If $w_i<u$, fix $q\ne i,j$ with $w_q>0$. Outside $i,j,q$ the lines agree. Split these positions into two nonempty groups and use order $u-w_i-w_q\le1$ to consume all their second letters. Apply order $w_i+w_q$ between the pure result and $i$. There are enough pure first letters since at least $N-3$ positions supplied them before contraction. This kills the variation and is nonzero on the old line. Multiply the remaining outside positions and pair against $j$ by full contraction. Thus the two projections are independent when $w_i<u$, proving (3).

**Counting the survivors.** For fixed $j,u$, the number of free coordinates in (3) is at most $\dim\mathbb S_\gamma\mathbb C^{N-1}$. It is important here to retain the relations among the column determinants. In the pairing, all surviving products have the same singleton factor $Y_j^{b-u-s}Y_i^u$. Up to column signs the other factors are
$$
    \prod_l [Y,Z]_{\{j\}\cup J_l}
      =Y_j^s \prod_l
               [\,Z-Z_{\cdot j}Y/Y_j\,]_{J_l}.
$$
On the right each minor uses the prescribed initial rows and the outside columns. Before substitution these products on $N-1$ columns span a single highest space of shape $\gamma$. Substitution and the common factors cannot increase its dimension. The factorial pairing with each full product reads its determinant coordinate times a nonzero factorial, with the weight automatically determined by the product. Hence the dimension bound applies across all $v$ for this $j,u$.

Summing over $j,u$ gives the upper bound $b\dim\mathbb S_\gamma\mathbb C^{N-1}$. The forced direct sum in (1) gives equality on general tuples by openness of a rank minor.

## 3. Extension to larger dimension

When $N>N_0$ fix a $(2s+3)$-plane $W\subset U^*$. Take a general tuple so that every $2s+3$ restrictions to $W$ are independent and the projection theorem at $m=b$ holds on a general $N_0$-plane $E$ containing $W$. The latter follows by first choosing one such plane and using surjectivity of restriction of tuples, then openness on the Grassmannian of such planes.

For each $i$ use $u=s$ in Section 1, choosing all directions of $Q_i$ in $W$. Apply $Q_i(\partial_Y)$ to a kernel polynomial and invert the coefficient operator of Section 1 to form a polynomial $P_i(Y,Z)$ of $Y$ degree $s$. This extraction commutes with restriction to $E$. Indeed differentiation takes place in $W$, and the invertible operator given by multiplication by $\ell_i^{b-s}$ followed by the differentiation intertwines restriction, hence so do the inverses.

On a general such $E$ the kernel polynomial equals $\sum_i \ell_i(Y)^{b-s}P_i(Y,Z)$ by Section 2. For each summand, (1) holds there with $\eta_i$ obtained by setting $Y=y_i\in W$ with $\ell_i(y_i)=1$ and restricting the $Z$ arguments to $\ker\ell_i$. All these polynomial identities extend to every such plane by density, clearing the denominators in (1). Any $p+1$ arguments and $W$ fit in an $N_0$-plane since $2s+3+p+1\le N_0$. This gives the identities globally, including the highest conditions on $\eta_i$.

## 4. The shorter first row

Suppose $F\in\ker P_{D,b-1}$. For every linear $v$, the polynomial $v(Y)F$ belongs to $\ker P_{D,b}$ by Pieri. Of the shapes obtained by removing one box from $(b,b,\gamma)$, only $(b,b-1,\gamma)$ can occur on multiplying type $(b-1,\gamma)$ by a row of size $b$. The others have second row $b$. Thus
$$
                 v(Y)F=\sum_i\ell_i(Y)^{b-s}P_i(v;Y,Z)
$$
with coefficients of $Y$ degree $s$, linear in $v$. Each $P_i$ is invariant under $Z_1\mapsto Z_1+cY$ by (1). Multiply by $w(Y)$ and interchange $v,w$. Section 1 with $u=s+1$ gives $wP_i(v)=vP_i(w)$ separately. Hence $P_i(v)=v(Y)R_i(Y,Z)$ with $R_i$ independent of $v$, by taking coordinate letters and using coprimality.

Now $R_i$ is invariant under the same shear but has $Y$ degree $s-1$ and $Z_1$ degree $s$. The transfer $Y\cdot\partial_{Z_1}$ is injective at these degrees, by the [two-slot norm identity](../four-slot-transfer/Four.md#2-the-sign-at-two-factors). Thus $R_i=0$ for every $i$ and $F=0$. This finishes the projection theorem. $\square$
