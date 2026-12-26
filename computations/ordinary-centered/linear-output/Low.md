# Combining the two contributions at the lowest sizes

Companion to [the comparison](Proof.md). Let $U=\mathbb C^q$, $m\ge1$, $q\ge m+2$. In the notation of the [uniform minors lemma](../uniform-minors/Minors.md) write $x_S$ for a commuting size-$m$ variable on an increasing $m$-subset. In the output use $x_S$ also for the corresponding variable with one $Y$. Use $z_I$ for the exterior output variable of size $m-1$ with no core letters.

Multiply each of $l$ old size-$m$ factors by $Y$, adjoin $Y^{q-m+1}$ on the row volume, and apply all $q$ odd $Y$ contractions as in [the transfer](../exterior-minors/Proof.md#2-shifting-the-site-sizes). Keep the output with exactly $m$ factors of size $m-1$ and $l-m+1$ of size $m$. This defines a row-equivariant map
$$
  D:\operatorname{Sym}^l(\bigwedge^m U)
       \longrightarrow
       \bigwedge^m(\bigwedge^{m-1}U)\otimes
                       \operatorname{Sym}^{l-m+1}(\bigwedge^m U).
$$

**Lemma.** For $l\ge m^2+m-1$, $D$ is injective on the common kernel of the size-$(m+2)$ contraction minors. At $m=1$ the minors vanish identically, and the conclusion holds on the whole space.

## 1. A coefficient

Fix $P=\{1,\ldots,m\}$ and read the product of the $m$ exterior variables $z_{P\setminus\{j\}}$ in order of increasing $j$. Call the resulting differential operator $D_P$. If $s$ old sites are hit, the added site ends with size $s$, and every old hit creates a size-$(m-1)$ factor. Thus $s=m-1$ or $m$ here.

Up to a common nonzero scalar the coefficient is
$$
  D_P=m\,\partial_P^{m-1}+
           \sum_{|J|=m} x_J
                  \det\left(\partial_{i,P\setminus\{j\}}\right)_{i\in J,j\in P}
                        \Big/(-1)^{\binom m2}.                            \tag{1}
$$
The indices in each partial alternate. In particular the $J=P$ term is $x_P\partial_P^m$.

For $s=m$ the determinant follows by alternating the hit outputs in the [minor calculation](../exterior-minors/Proof.md#3-a-nonzero-derivative). Its prefactor is independent of $J$. Indeed, before multiplying the added factor into the other sites, separate the product of contractions between the added and old factors. Reordering the contractions to put the complement of $J$ on the added site gives the shuffle sign. Contracting the volume down to the ordered wedge on $J$ gives that same shuffle sign up to a sign depending only on the sizes. The graded crossing of an entire factor also depends only on the sizes. The diagonal signs at $J=P$ multiply to $(-1)^{\binom m2}$.

For $s=m-1$, the added factor must finish at one of the $m$ prescribed faces of $P$. The other $m-1$ faces can then only come from hits on $x_P$, since the row indices of these hits belong to the surviving face and the row added back to each prescribed face must be its missing index. Thus this contribution is a scalar times $\partial_P^{m-1}$. To compare signs and scalars, apply the two contributions to $x_P^l$. Apply the contractions outside $P$ first, changing the order only by an overall sign. They must all hit the added site, leaving another copy of $x_P$ with one $Y$. Acting on the resulting $l+1$ identical commuting factors gives the falling factorial $(l+1)_{\underline m}$. The part acting only on old factors gives $l_{\underline m}$. Their difference is $m\,l_{\underline{m-1}}$, which gives (1). The comparison of operators can be made at any $l\ge m$, as their coefficients come from the fixed product of derivations.

## 2. The smallest exponent

Let $r=|J\setminus P|$. The determinant in (1) uses exactly $m-r$ derivatives in $x_P$, since each row in $J\cap P$ can meet just the column omitting itself. At $r=1$ its normalized sign is positive. Indeed if $j$ is the missing index of $P$, moving the new last row into position $j$ contributes $(-1)^{m-j}$, and replacing the $j$th diagonal contraction by the one with the new last letter gives the same sign ratio.

Suppose a nonzero polynomial $f$ has least exponent $n$ of $x_P$ with $n\ge m-1$. Read degree $n-m+1$ in $x_P$ after applying (1). Terms with $r\ge2$ have too few derivatives in $x_P$ to contribute. For each monomial $x_P^n w$ of least exponent, $w$ independent of $x_P$, the coefficient on $x_P^{n-m+1}w$ is multiplied by
$$
  n_{\underline{m-1}}\left(m+(n-m+1)+
                     \sum_{|J\setminus P|=1}\deg_{x_J}w\right)>0 .
$$
Here the sum uses $m$-subsets $J$. Thus $D_P f\ne0$.

## 3. Applying the minor bound

A nonzero intersection of the two kernels would have a nonzero highest vector of a type $\xi$ by row equivariance. The [uniform bound](../uniform-minors/Minors.md) gives $\xi_m\ge l-m$ for $m\ge2$. For $m=1$ use $\xi=(l)$ directly. At most $m^2$ of the $ml$ row letters lie outside $P$. Every monomial of this highest vector has at least $l-m^2\ge m-1$ copies of $x_P$. Section 2 contradicts vanishing. This proves the lemma. $\square$

At $m=0$ there is a separate immediate version. The old degree-zero factor is one scalar generator. For zero hits the added site simply gives one further copy of that generator with a $Y$, up to a nonzero factorial. This map is injective.
