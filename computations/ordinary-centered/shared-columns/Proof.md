# Ordinary Foulkes near the maximal deficit length

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. The argument and its project inputs await independent review and formal verification.

## 1. Statements

Let $1\le a<b$, $b$ odd, $\lambda\vdash ab$. We may take length at most $a$ by Pieri, and pad by zeros. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad c=b+1,\quad d=b-a+1,\quad e=\lambda_a,\quad
                       g=\sum_{i<a}(b-\lambda_i)_+ .
$$
Among the first $a-1$ rows let $\sigma$ and $\theta$ be the positive deficits and excesses from $c$ respectively, sorted in decreasing order. Set
$$
         \ell=\ell(\sigma),\qquad r=\ell(\theta),\qquad
         D=2g+d-e-\ell .
$$
Thus $\ell+r\le a-1$. If $D<0$ the source vanishes by the [one-letter bound](../pencil-lift/Proof.md#2-the-spaces-and-the-counts).

**Theorem 1.** If $D=0$, write $\sigma=(1^\ell)+\tau$ with $|\tau|=g$. Put $p=g+d-e$. At every legal width, if $p<0$ then $S=0$, and otherwise
$$
       \boxed{\quad S=[\mathbf S_\theta X]\left(
           \mathbf S_{\tau^{\mathsf T}}X\otimes
                    \bigwedge^p(\operatorname{Sym}^2 X)\right),\qquad
                      \dim X=r .\quad}                                         \tag{1}
$$
Here $\tau^{\mathsf T}$ is the transpose partition. Brackets mean multiplicity. The empty partition and zeroth exterior power denote the trivial module. For $\tau=(g)$ this recovers [the hook formula](../hook-rank/Proof.md#2-the-exact-source).

**Theorem 2.** For $D\ge0$, at odd width the following suffices for the ordinary comparison.
$$
       \boxed{\quad b\ge\ell+\max(r,g)+7D+66d+2\lceil\sqrt g\rceil
                           \quad\Longrightarrow\quad S\le T .\quad}              \tag{2}
$$
In particular if $D,d=o(g)$ and $r\le g+o(g)$, any fixed $b/g\ge3+\delta$ with $\delta>0$ suffices eventually. For $r\ge g$ condition (2) asks for $7D+66d+2\lceil\sqrt g\rceil$ sites beyond $\ell+r$. There is no restriction to hooks. The [comparison for arbitrary labels at either parity](../pencil-lift/Proof.md) and this result leave the unrestricted conjecture open.

**Construction.** We extend the common determinant of the hook proof to the extra boxes of an arbitrary positive shape. The [group lemma](Exchange.md) treats long symmetric rows together using the same correction columns. Their interaction is an invertible sum of averages over subsets of positions. The other extra positions use one common form. Two contractions on them force proportional columns, so a single correction step handles all of them.

## 2. The exact source at maximal length

We recall the [one-letter model and limiting bound](../pencil-lift/Proof.md#2-the-spaces-and-the-counts). We have
$$
                      h=|\sigma|=g+\ell,\qquad
                      v=|\theta|=h+d-e .
$$
Use smaller positive letters $Z$ of dimension $\ell$ and negative letters $X$ of dimension $r$. The upper bound $A$ for $S$ counts highest types $\sigma,\theta$ in the polynomial algebra on formal one-site monomials $Y_{\eta,\nu}$ of bidegrees
$$
       (s,t)=(2,1)\quad\text{or}\quad t\ge2,\quad 0\le s\le t+1 .                \tag{3}
$$
Here a monomial means an element of the natural monomial basis of $\operatorname{Sym}^s Z\otimes\operatorname{Sym}^t X$. Each list of bidegrees is a multiset. Symmetry is imposed among factors of equal type. Call a factor mixed if $s>0$, pure otherwise.

For a list contributing to $A$ put $k$ equal to its length, $k_m$ its mixed count, $n$ the number of sites of type $(2,1)$ and $B=\sum_i(t_i-2)_+$. Put $x=k-\ell$, $x_m=k_m-\ell$, $y=g-n$. By Pieri $k_m\ge\ell$. Also $n\le h-k_m=g-x_m$. Thus these parameters are nonnegative, and $v=2k-n+B$ gives
$$
                         D=2x+y+B .                                            \tag{4}
$$
When $D=0$ there are exactly $g$ sites of type $(2,1)$ and $p=\ell-g$ sites of type $(1,2)$, with one position per site in the first positive column. This proves vanishing when $p<0$.

The first column gives a determinant on all $\ell$ sites. Removing it leaves an arbitrary multilinear tensor on the $g$ extra positive positions of type $\tau$. More explicitly, in the polynomial model on $\ell$ labelled covectors every highest tensor of type $\sigma$ is a sum of products of initial minors. All contain the full determinant. Division leaves column degrees one on the first $g$ sites and zero elsewhere. Conversely multiplying by that determinant is injective and restores the highest type. Hence the positive highest space as a permutation module on the two sets of sites is the Specht module of shape $\tau$ tensored by the sign on each set. Taking simultaneous invariants with the negative factors gives (1) for $A$ by Schur–Weyl duality and the sign twist.

It remains to realize the upper bound at the actual number of sites. Use the [source determinant for a hook](../hook-rank/Proof.md#a-determinant-on-the-original-sites), replacing the repeated first letter in its $g$ columns by arbitrary letters $y_i\in Z$. Explicitly, with core letter $u$ and $G=[u]$, take the determinant on rows $z=u,z_1,\ldots,z_\ell$ using these columns.
$$
 [z],\qquad
 G[z y_i x]-[y_i][uzx],\qquad
 G[u^2zxx']-[u^2x][uzx']-[u^2x'][uzx].                                        \tag{5}
$$
Use one column of the first kind, $g$ of the second and $p$ of the third. The contractions and the $Z$ to $u$ raising vanish by the same row subtraction, now barring each $y_i$ separately by $y_i-[y_i]u/G$. Indeed after the row subtraction on the slice $[z_i]=0$, first-type mixed entries contract to zero there, and for the last type the terms cancel modulo the $[z_i]$. Coefficients in the barred substitution are killed by the contractions. All corrections are in the same span of $r$ columns $[uzx]$. Divide by $G^{(\ell-r)_+}$, then pad by $G$ from at most $1+\ell+r$ sites to $a$. The core weight is $a+v-h=c-e$. Reading at $G=1$ with $[z_i]=[u^2x]=[uz_i x]=0$ recovers the original determinant times the extra-position tensor on formal generators. These operations intertwine the smaller letter groups. Taking the two highest spaces thus realizes $A$ and proves Theorem 1.

## 3. Which factors enter the shared determinant

To prove (2), take $e<13(d-1)$ by [disjoint transfer](../disjoint-transfer/Surplus.md). The target bracket model has $b$ sites of difference $d$, core $H$ of dimension $d$ and combined character $\det^{b+1}$ after adjoining $\operatorname{Sym}^e H$. The required equations and highest types are those of [the odd-width comparison](../pencil-lift/Proof.md#2-the-spaces-and-the-counts).

Represent the positive highest vectors in the limiting bound by tensors alternating in the columns of $\sigma$ on labelled positions, then symmetrized at the sites. Two letters from the first column cannot lie in the same site of a nonzero term. At least $\max(0,n-x_m)\ge g-D$ first-column sites have type $(2,1)$. At least
$$
               \ell-n-y-B \ \ge\ g+d-e-2D
$$
have type $(1,2)$. Indeed at most $B$ sites have $t\ge3$. Outside the $n$ sites of type $(2,1)$ at most $y$ mixed sites have $s\ge2$, by the count of extra positive positions $h-k_m$.

Choose
$$
 m=4d\left\lfloor\frac{\max(0,\min(g-D,g+d-e-2D))}{4d}\right\rfloor .            \tag{6}
$$
We may therefore select $m$ first-column sites of each type. Apply the [group lemma](Exchange.md) to the selected $2m$ sites. If $m=0$ omit this operation, using zero sites. Split the first-column alternation into the internal alternations on the two sets, summing over the ways of distributing the letters. The other $g$ positions can be expanded into tensors on the selected extra positions and the remaining ones. Apply the spanning assertion of the lemma on the selected extra positions. The remaining positive positions are alternating in at most $g-m+1$ columns, counting every position outside the original first column separately.

For clarity we specify how to use a spanning assertion with costs depending on the decomposition. Fix the entire mixed list, retaining the negative letters freely. Each pattern of selected positions, symmetries on their extras and the remaining first-column alternation gives a linear map to the mixed formal products after taking the positive highest projection. The images span that positive highest space by the preceding expansion. The maps are $GL(X)$ equivariant. As in the [direct summand argument](../pencil-lift/Proof.md#direct-summands-for-recovery), choose a direct sum decomposition of that space into submodules, each inside one image, and an equivariant section from each submodule to its pattern. This uses semisimplicity, adding successive complements of the intersection with the preceding sum. Make these choices **before** adjoining the pure lists. On each fixed summand the site count and recovery factor of the group lemma are then independent of the pure list. The final positive highest projection in the pattern map is applied only after lifting.

## 4. The remaining sites

Write $g'=g-m$, $\ell'=\ell-2m$. The remaining list has counts
$$
            k'=k-2m,\quad k_m'=k_m-2m,\quad n'=n-m,\quad
            h'=g'+\ell',\quad v'=g'+\ell'+d-e .
$$
In particular $k'_m\ge\ell'$, $x,y,B,D$ in (4) are unchanged, $k'\le2g'+d-e$ and $v'\le3g'+2d-2e$. The negative degree of the pure sites $v_p$ is unchanged. If $L'$ sums $\min(s_i,t_i)$ over the remaining list then
$$
                    k'_m+v_p\le v',\qquad k'_m+v_p+L'\le v'+g' .                  \tag{7}
$$
Indeed the mixed negative degree is at least $2k'_m-n'$ and $L'\le h'-n'$.

The site count remaining in the target is $b'=b-n_0$, odd, with required combined character $\det^{b'+1}$. We retain the entire auxiliary factor here. We claim it suffices that
$$
                          b'\ge5g'+8d+1-e .                                     \tag{8}
$$
Use the [staged lift](../staged-lift/Proof.md#3-assembling-the-core). We check the hypotheses as the remaining positive positions need not by themselves have highest label of length $\ell'$.

* The core degrees $d+t_i-s_i$ sum with $e$ to $d(k'+1)$. In odd dimension the first even character exponent constructed there is at most $2k'+3d-1\le4g'+5d-2e-1$. In even dimension at most $g'$ sites have $s_i=t_i+1$ since $h'-k'_m\le g'$. The exponent is at most $k'+1+4d+2g'-4\le4g'+5d-e-3$.
* Reserve $2\lceil d/2\rceil$ sites for core contractions and $2\lceil\max(d,g'+1)/2\rceil$ for raising. The latter suffices by the remaining alternations. The available even exponent is at least $4g'+6d-e$ by (8). This permits padding by a ground invariant. The number of sites before the two reserves is one less than this available exponent and dominates $k'_m+v_p+\max(2d-1,L')$ by (7).
* Thus the [pure projection and the existing ground sites](../staged-lift/Proof.md#4-using-the-existing-ground-factors) work on all the remaining terms. The projection is injective on the joint span before multiplication by the selected factors, since there are no initial pure singletons and at least $v_p+2d-1$ pure sites. The subsequent polarizations use at most $L'$ ground sites. The dual and raising steps have the two stated reserves. The operations respect the smaller letter groups. This application needs only the alternating-column bound on the remaining positives. In particular they can be taken in a space larger than $\ell'$.

Multiply the two outputs and take the final positive highest projection. The joint kernel is preserved under the separate smaller letter groups, and the equations are derivations. The negative highest space can be taken on the input since the construction is equivariant in those letters. The combined character exponent is $n_0+b'+1=b+1$.

### Recovery

Apply the killing rule and the mixed substitutions of [the group lemma](Exchange.md#5-the-exchange-operator), extending the latter to each further mixed type using a separate arbitrary core functional for that type. Keep all pure brackets, including any pure singletons from projection. The selected factors yield their original formal products times a fixed nonzero polynomial. On the remaining sites the [recovery calculation](../staged-lift/Proof.md#6-recovery-and-the-comparison) discards the dummy and the polarized corrections. Every surviving positive-order dual term strictly lowers the mixed negative degree because the pure projection was taken first.

In a putative relation take the greatest original mixed negative degree with nonzero coefficients. At this degree the mixed lists separate, and on each, the mixed formal products lie in the designated direct summands of Section 3. Indeed after the inverse of the exchange operator, the mixed reading followed by positive highest projection is precisely the pattern map applied to its section. The mixed readings commute with the pure projection on the other sites. The coefficients from the pure operation act in a separate space. One can now isolate a summand, cancel its common nonzero group polynomial and the two fixed ground factors from the remaining reserves, and use injectivity of the pure projection. At this step the number of projected sites is the same for every pure list in that summand. The original pure lists separate by their degrees. Substitution of arbitrary functionals on the occupied pure types recovers their formal factors times the nonzero polarized core coefficient, as in [the earlier independence argument](../staged-lift/Proof.md#independence-after-multiplication). Thus there is no relation and $T\ge A\ge S$ under (8).

### Numerical conclusion

We have $g'\le4d-1+\max(D,e-d+2D)\le16d+2D$. By (3) of the group lemma, the total cost sufficient for (8) is at most
$$
 \begin{aligned}
   2m+\max(r,m)+7d+2\lceil\sqrt m\rceil+5+5g'+8d+1-e
   &=\ell+\max(r,m)+D+3g'+14d+2\lceil\sqrt m\rceil+6\\
   &\le\ell+\max(r,g)+7D+66d+2\lceil\sqrt g\rceil .
 \end{aligned}
$$
This also bounds the cost when the selected group is empty. Theorem 2 follows. $\square$

## 5. An example for every partition of the extra boxes

Let $d\ge2$, $g\ge1$, $e=0$, $p=g+d$, $\ell=g+p$. Take any $\tau\vdash g$ and use componentwise addition in
$$
             \sigma=(1^\ell)+\tau,\qquad
             \theta=(p+1,1^{p-1})+\tau^{\mathsf T}.
$$
Here $r=p$. Let $b$ be the least odd integer at least $3g+68d+2\lceil\sqrt g\rceil$ and $a=b+1-d$. The labels fit in $a-1$ positions. Add the excesses at the top of $(c^{a-1})$, subtract the reversed deficits at the bottom and append zero. The difference $|\theta|-|\sigma|=d$ gives total size $ab$.

Equation (1) gives $S=1$. Indeed the maximum first-letter degree in $\bigwedge^p(\operatorname{Sym}^2 X)$ is $p+1$ and forces the wedge of $x_1x_i$ for $1\le i\le p$. Its line transforms by the determinant on the last $p-1$ letters. In $\mathbf S_{\tau^{\mathsf T}}X$ the maximal first-letter subspace is the Schur module for the remaining rows on the other letters, by branching. Thus at the required maximum first degree the remaining highest type occurs once, and raising to the first letter vanishes automatically. This proves the claim. Theorem 2 gives $T\ge1$. With $d=o(g)$, the moved mass $M=b+g$ has $M/b\to4/3$ from below, allowing all $\tau$, including arbitrarily many long columns.
