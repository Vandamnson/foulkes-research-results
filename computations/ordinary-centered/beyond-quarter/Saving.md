# A saving on lists of shorter length

Use the notation of [the main proof](Proof.md#1-result). At odd width, for fixed $d\ge2$, the comparison holds for $D\ge0$ under
$$
                b\ge 4g-D/4+C_d(1+\sqrt g)                                    \tag{1}
$$
for some constant $C_d$. This is a modification of [the pencil lift](../pencil-lift/Proof.md). We give the new group construction, the changes to the assembly, and the estimates. All references to its sections below refer to that proof.

## 1. A group of type (2,2)

Work in the symmetric target at $c=b+1$ of [Section 2](../pencil-lift/Proof.md#2-the-spaces-and-the-counts) with core $H$ of dimension $d$. The reading rule kills brackets with positive smaller letters but no negative letters, and brackets of smaller bidegree $(1,1)$. Measure the mixed negative degree as the sum of negative degrees on sites with a smaller positive letter. We use the highest possible such degree after reading.

Take $m$ positions of type $(2,2)$, $4d\mid m$, $m>0$. Each has a first letter $z$ in a common alternating column, a repeated positive letter $w$, and a symmetric pair $x,x'$ of negative letters. Put $K=H+\mathbb Cw$. A lift will use $2m+2l$ sites where $l=2\lceil(d+1)/2\rceil$, with the same $H$ character exponent. It will be killed by all the equations. At mixed negative degree $2m$ and mixed site count $m$, after the reading rule and substitution of a formal variable times an arbitrary functional on the core degree for each mixed type, it recovers the desired formal product with its alternation times a common nonzero polynomial.

Use $F\in\operatorname{Sym}^d K$ and $R\in\operatorname{Sym}^{d+1} K$. For each position take
$$
          [F][R z x x']-[R x][F z x']-[R x'][F z x].                          \tag{2}
$$
Contractions between first-column letters and negatives cancel by the two subtractions. Multiply, alternate in $z$, and polarize in the $m$ copies each of $F$ and $R$.

For the coefficient tensor take two copies of the [complementary word system](../even-quarter/Core.md#2-a-supply-of-invariant-factors) at degree $d$ on $m$ slots each, using products of blocks of $2d$ slots. Each system has $m$ determinants of size $d$, with each slot used $d$ times, and is nonzero on equal functionals. This includes $d=2$ since $2^{d-1}\ge d$. Enlarge the first system to determinants on $K$ by appending a different slot of the second system to each determinant. Use the first slots for $F$, the second for $R$, symmetrizing separately. The second system retains its original determinants on $H$. The result is killed by $w\to H$, of $w$ degree $m$ and $H$ exponent $2m$. Every second slot has at most one $w$. When the first slots are evaluated on a common ground functional $G$ vanishing on terms with $w$, every second slot must use one $w$. Evaluating those slots on $w$ times the core factors by a common functional $P$ gives the product of the two nonzero invariant polynomials in $G,P$ up to a common nonzero scalar.

Impose the contractions from $K$ by the [dual construction on the orbit span](../pencil-lift/Pencil.md#the-core-contractions-with-a-nontrivial-coefficient-space) on $l$ sites, then raise $z$ to $H$ by the [dummy shear](../pencil-lift/Pencil.md#4-raising-and-recovery) on $l$ more. These steps preserve the other equations and add $2l$ to the character. The single alternating column suffices for the last step.

**Reading the output.** For this construction retain first the greatest mixed negative degree, then the **least number of mixed sites** at that degree. Every positive-order shear term is killed. Otherwise all $m$ brackets with a $z$ are present and must have negative degree to survive. Thus there are at least $m$ mixed sites. With just $m$ at mixed negative degree $2m$, those $m$ brackets must carry two negative letters apiece, since none can carry more than two. Every subtracted term of (2) has one such bracket with at most one negative letter. Every positive-order dual term on the product of the first summands differentiates at least one of those $m$ brackets. This leaves only the initial product times the two ground multipliers. All $F$ slots must now be free of $w$, so the coefficient calculation applies. We obtain exactly the required polynomial and formal product. This argument allows exchanges of letters between slots after polarization and allows the dual operation to produce extra mixed sites.

Polarize $w$ into the smaller alphabet at the end. This extends the assertion to an arbitrary symmetric tensor on the extra positions. The construction is equivariant on these inputs, the first-column positions and all the negative letters.

## 2. Selecting and assembling the groups

Use the mixed lists and symbols in [Sections 2 and 3](../pencil-lift/Proof.md#2-the-spaces-and-the-counts), writing $x=k-\ell$, $x_m=k_m-\ell$, $y=g-n$, $B=\sum(t_i-2)_+$, $D=2x+y+B$. Let $a_2,a_3$ count sites of types $(2,2),(3,2)$. Let $v=|\theta|$, $v_p$ the negative degree on pure sites, and $L_0=\sum_i\min(s_i,t_i)$. Write $w_0$ for the number of sites with $s_i=t_i+1$.

On any contributing mixed list the first positive column uses $\ell$ distinct sites. Outside it at most $x_m$ mixed sites occur. For each of the types $(2,1)$ and $(2,2)$ separately, mark extra positions at sites meeting that column. Decompose their tensors by the [long row and short column argument](../pencil-lift/Proof.md#3-choosing-groups-before-adjoining-pure-sites) with threshold $4d+\lceil\sqrt{dg}\rceil$. Group the long symmetric rows in multiples of $4d$, paying for leftovers separately. Write $m_1,m_2$ for the numbers grouped, $m=m_1+m_2$. There are $O_d(1+\sqrt g)$ groups. Each has the internal first-column alternation upon expanding the original column. There are at most
$$
                  W=y+x_m-a_2+O_d(1+\sqrt g)                                  \tag{3}
$$
alternating columns needed on the ungrouped sites. Indeed among $g$ positions outside the first column at least $n+a_2-x_m$ were marked. Each of the two decompositions adds at most the threshold in short columns and fewer than $4d$ individual positions per long row. This also pays for the remaining first column and rounding. The choices are made using the mixed list alone. Use the same [direct summands and sections](../pencil-lift/Proof.md#direct-summands-for-recovery) on this spanning family before adjoining the pure lists.

For the first type use the original [pencil groups](../pencil-lift/Pencil.md), for the second use Section 1 above. Including the separate corrections on the groups, the cost is $2m+O_d(1+\sqrt g)$ sites of even total, with character exponent smaller by $m_1/d$. The remaining list has $k'=k-m$ sites of core degrees $p_i=d+t_i-s_i$. They satisfy
$$
          \sum p_i+e=d(k'+1)+m_1 .
$$
For an even $d$ the [coefficient construction of Section 4](../pencil-lift/Proof.md#4-the-character-in-the-remaining-slots) needs a number $N_0$ of ground sites at most
$$
                    4d+2(w_0-m_1)+m_1 .
$$
For an odd $d$, if $u'$ remaining sites have $t_i>s_i$, the same construction before its last estimate gives
$$
                    N_0\le 7d+m_1+k'-2u' .
$$
Indeed the residue in that proof is less than $2d$, and only the total core-degree surplus $m_1$ enters the derivative count. In both cases the character exponent is even. Padding by an even number at least $d$ is possible.

Reserve $O_d(1)$ sites for the other core contractions and at most $W+O_d(1)$ for raising, as in [Section 5](../pencil-lift/Proof.md#5-site-counts), both even. With these reserves and the groups removed, it suffices that the remaining site count $n_*$ satisfy
$$
 \begin{aligned}
       n_*&\ge k'+N_0+d,\\
       n_*&\ge k_m-m+v_p+\max(2d-1,L_0-m_1-2m_2).
 \end{aligned}                                                                 \tag{4}
$$
Parity permits the padding, since $n_*$ is odd and $m_1/d$ is even. The second line retains all pure sites and removes just the grouped contraction counts. It gives the pure projection and polarizations of [Section 6](../pencil-lift/Proof.md#6-completing-the-lift). Its core and raising corrections now give the full equations.

For recovery take the greatest original mixed negative degree in a putative relation and at that degree the least original number of mixed sites. The original pencil groups read exactly as before. In the ungrouped part the surviving positive-order dual corrections strictly lower mixed negative degree, because the pure projection was performed first. All positive-order polarization and dummy corrections there disappear under the killing rule. Thus with mixed degree unchanged this part has exactly its original mixed count. Our second type of group never increases mixed negative degree, and at equality cannot decrease the mixed count. Consequently at the chosen two counts every such group is in the component proved in Section 1. The original [recovery by direct summands](../pencil-lift/Proof.md#why-the-groups-do-not-lose-dimensions) now applies without any other change. Indeed the formal mixed lists separate, the sections give the prescribed summands, and within each the common nonzero coefficient factors cancel before using injectivity of the pure projection on the remaining pure sites.

## 3. The count

Put $W_0=y+x_m-a_2$. In each requirement of (4) we add $2m+W_0$, allowing $O_d(1+\sqrt g)$ for the other costs. The following identities or bounds follow by counting the positive positions beyond one per mixed site.
$$
 \begin{aligned}
     k&=2g+d-e-x-y-B,\qquad v=3g+2d-2e-D,\\
     g-x_m&=\sum_{s_i>0}(s_i-1),\qquad
                 2w_0\le 2g-y-x_m,\\
     y&\le x_m+a_2+2a_3+3B .
 \end{aligned}
$$
Indeed each of the $n$ low sites uses one extra position and every other site counted by $w_0$ uses at least two. For $t_i\ge3$ we have $s_i-1\le t_i\le3(t_i-2)$. In particular
$$
                     D\le3x+a_2+2a_3+4B.                                      \tag{5}
$$

* At even $d$ the first demand after addition is bounded up to $O_d(1)$ by $k+2w_0+m_2+W_0\le4g-x-y-B+d$, using $m_2\le a_2$.
* At odd $d$ it is bounded up to $O_d(1)$ by $2m+2(k'-u')+m_1+W_0$. Since $k'-u'\le g-x_m-m$ and $m_1\le g-y$, this is at most $3g$.
* For the $2d-1$ term the cost up to $O_d(1)$ is at most $v+m+W_0\le v+g+x_m$ since $m\le n+a_2$. Here $k_m+v_p\le v$ and $x_m\le x\le D/2$.
* For the last term the cost is $k_m+v_p+L_0-m_2+W_0$. Use $v-v_p\ge2k_m-n$ and $L_0\le g+\ell-n-a_3$. The result is at most
$$
               v+g-x_m-a_3+W_0
                        \le 4g+2d-2x-B-a_2-a_3 .
$$
By (5) this saves at least $D/4$ up to $2d$.

As $D\le2g+d$, every demand is at most $4g-D/4+O_d(1+\sqrt g)$. This proves (1). $\square$
