# The loss on symmetric sites

Use [the notation of the main proof](Proof.md). Take $b\ge21g+4$ even, $\delta=0$, $g\ge1$. Suppose $r\le \lfloor(b+g)/2\rfloor$ so $N=b-r\ge N_0\ge10g+2$. We prove that the kernel of the map from the square has multiplicity $L_{\alpha,\gamma}$ at the specified excess type.

## 1. Coefficients supported at a site

By [the projection theorem](Projection.md) each element of the kernel has a unique expansion on general $X$ into the terms (2) of the main draft. To extract $\eta_i$, take the $i$th summand, set $Y_i=1$ and restrict the $Z$ arguments to $Z_{\cdot i}=0$. The answer is independent of the remaining choice of $Y$ in $L=\ker X$. It is a highest polynomial of type $\gamma$ in the $Z$ rows restricted to $L\cap\{Y_i=0\}$.

The summands vary regularly on the open set where $X$ retains rank $r$ after deletion of any $2s+3$ columns. Indeed any $2s+3$ coordinate restrictions are then independent. The [separation argument](Projection.md#1-high-powers) gives directness throughout this set, since each summand has the factor $\ell_i(Y)^{b-s}$. In local frames one can solve by a nonvanishing maximal minor, and the identity extends by density. The choice $Y_i=1$ can also be made regularly in a neighborhood of every point of this open set.

As in [the case of a hook](../hook-projection/Proof.md#4-why-no-kernel-survives), consider the variety
$$
        Z_{\cdot i}=0,\qquad X_{\widehat i} Z_{\widehat i}^{\mathsf T}=0
$$
with $X_i$ free, using hats for deletion. Over full rank of $X_{\widehat i}$ this is a vector bundle. Dropping that rank by $h\ge1$ has codimension $h(N-1+h-p)\ge N-p\ge2$ in the variety by the rank formula, allowing for $hp$ extra free entries on the $Z$ side. Full rank is dense by varying $X_{\widehat i}$ with the other array fixed. This reduced complete intersection is normal by Serre's criterion, since it is smooth on the bundle. The complement of the deletion condition on the bundle has codimension at least $N-2s-2\ge2$. Thus each $\eta_i$ extends to a regular function, represented by a polynomial in $X,Z_{\widehat i}$.

Scale $X_k$ by $c_k$ and the entries in column $k$ of the positive arguments by $c_k^{-1}$. Uniqueness and (2) of the main draft show that $\eta_i$ transforms by $c_i^b$. At other columns it is balanced. Also it is invariant under simultaneous permutations of the other sites. Therefore the coefficients are determined by $\eta_1$, in the tensor product of $\operatorname{Sym}^b V$ on the free column with the balanced symmetric quotient on $b-1$ sites of positive label $\gamma$. The argument commutes with the excess row group.

## 2. Realizing all such coefficients

Conversely take any coefficient in this tensor product. Transport it to each $i$ by site permutations and sum (2) of the main draft. Here are details ensuring that this construction is polynomial and well defined. Choose a representative with the indicated weights and highest conditions by complete reducibility, and invariant on the other sites by averaging. In each $Z$ highest product there are $s$ initial-row determinants. Substituting $Z-Z_{\cdot i}Y/Y_i$ in any one determinant uses the correction at most once because the correction has rank one. The factor $Y_i^b$ clears the denominators. On the open set $Y_i\ne0$ the substituted array satisfies the deleted equations and is unchanged by adding multiples of $Y$ to the $Z$ rows. The highest and weight conditions thus hold, and by density they hold in the quotient, independently of the representative. Site permutation symmetry and balanced degrees follow from the formula. The restriction to a general fiber belongs to the kernel, by (2) of the main draft. The coefficients extracted in Section 1 are the given inputs by directness on that fiber. General fibers determine the coefficients by density and reducedness of the deleted incidence variety. Thus we have the full kernel character.

On the $b-1$ remaining sites, we need total degree $g$ on each side. Since $b-1\ge g$, the number of nonempty balanced sites is unrestricted in this degree. The uncontracted character is the symmetric algebra on $\sum_{l\ge1} h_l(V)h_l(W)$ through this degree. The mixed relation factor removes exactly the $l=1$ term. Tensoring with the free-column factor and extracting the specified types gives $L_{\alpha,\gamma}$ as claimed. $\square$
