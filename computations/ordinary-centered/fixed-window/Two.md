# Two deficit columns at the quadratic endpoint

This is the remaining equality case of [the main proof](Proof.md#4-all-equality-cases) with $s=2$, $p$ odd, $j=2$, after handling $j=0$ if available. Thus $f\ge4$, $g=1$ or $2$, and $m=2-g$. All dimensions except for the two later alphabets are fixed.

## 1. Moving to the two matrices

At the odd width $p'=p+2$ the counted rows have total absolute deviation $I+D=a+o(a)$, writing $I$ for the excess and $D$ for the deficit. The two leading deficit columns, divided by $a$, tend to
$$
                        1-\tau_2,\quad 1-\tau_1 .
$$
The remaining deficit columns have total size $o(a)$ by the original deficit bound. The leading excess columns tend to $\tau_3,\ldots,\tau_k$ with a remaining total of $o(a)$ after those columns. If $k=2$ then $\tau_1+\tau_2=1$ and $j=0$ applies. Thus $h=k-2\ge1$.

Take exactly the [two transpositions](../odd-dual/Proof.md#3-two-transpositions) with source shift $4-g$ and target shift $4$ at $p'$. Write $Z,U$ for the two initial deficit letters and the $h$ initial excess letters, with labels $\gamma',\nu'$ denoting the actual column lists just described (here the marks indicate the new reference). Write $W,V$ for the remaining deficit and excess spaces with labels $\omega,\sigma$, using ordinary deficit letters on $W$, so that $\omega$ is the transpose of the remaining deficit column list. Write $L=|\omega|$, $H=|\sigma|$. Use the core label $\mu'_v=(p'-\delta_v,\ldots,p'-\delta_1)$ with zeros added to $\delta$ as necessary, $v=t,f$. The core degree identities are
$$
                     (4-g)a+I-D+\Delta=tp',\qquad
                            4b+I-D+\Delta=fp' .
$$
The dimensions on $ZZ$, $Z$, empty and $U$ sites, in that order and per letter choice, are
$$
   (G_v,P_v,A_v,Q_v)=\big(\dim\operatorname{Sym}^{n+i}\mathbb C^v\big)_{i=-2,-1,0,1},
                        \qquad (v,n)=(t,4-g),(f,4).
$$
Use $\nabla X=X_f-X_t$. These letters are local to this proof.

Since the pure empties are exterior, all but $o(a)$ sites are singles, with total letter cost outside singles $o(a)$ by counting the excess over one letter per site. The singles on $Z,U$ are polynomial matrices. All remaining singles use $o(a)$ letters. Containment in the matrix Cauchy decomposition gives $2\le P_t$, $h\le Q_t$. The two matrix moments and the core moment on the source follow as in [the containment argument](../moment-padding/Proof.md#3-paying-for-the-bottom-in-fixed-dimension). They are all positive definite. The [extended padding lemma](Quadratic.md#1-the-padding-lemma-for-old-degree-two) at the last step gives the regular moment in the target with the $g$ unit core entries added. The two last old degrees are two and four.

## 2. Keeping the pure deficit pairs separate

Record the count $p_0$ of pure empties and $p_2$ of **pure $ZZ$ pairs** separately. Both are bounded in the source by exteriority. Leave all other pairs in the residual, omitting also the two polynomial matrices. Keep residual count and total $Z,U$ degrees, and later highest types $\omega,\sigma$. Let $N$ be the maximum free dimension for data occurring at the required weights. As in [the single-matrix estimate](Quadratic.md#5-equations-and-gains), a monomial on the two matrices and choices of the two exterior lists determine these data. Using the core type before forgetting constraints gives
$$
                         S\le C N a^{2P_t+hQ_t}.
$$
The residual defect (letter degree minus count) is $I+D-a+p_0-p_2$.

Use [the two-matrix chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) modulo the full empty list. The first two forms on $Z$ may now be cubics. To obtain rank $2f$ on the $ZZ$ pairs take $\sum x_i^3$ and $\sum x_i^2 x_{i+1}$ with cyclic indices. Modulo the pure squares the derivatives of the second are independent since the unordered cyclic edges are distinct. Thus their derivatives together are independent. Only full rank is needed on the $U$ matrix. With these choices the chart normalizes the two frames and sets the addition, replacement, contraction and central pivots to zero by the same ordered substitutions. Its proof uses independence of the two first rows, their joint derivative and the $ZZ$ derivative rank just checked.

No old pure $ZZ$ pair needs to embed. This gives the following list of sufficient inequalities, including the extra factors below.
$$
 \begin{gathered}
       \nabla P\ge 3,\quad \nabla Q\ge h,\quad
       G_f\ge2f+1,\quad 2\nabla G\ge f,\qquad
       2\nabla A\ge f,\qquad 2\nabla P\ge1 .
 \end{gathered}
$$
These follow from $G_f=\binom{f+1}2$, $f\ge4$ and the one-step ratio bounding each source dimension by a third of its target dimension. The counts are two and $h$ on later $W,V$ singles respectively, $2f$ on pure $ZZ$, $f$ per later $W$ on $ZW$, $f$ per excess letter on pairs with $Z$, two per excess letter on triples with both $Z$ letters, and one per later deficit and excess choice on mixed triples. This leaves one unused pure $ZZ$ pair and one unused $UZZ$ triple on a chosen $U$ letter. At all untouched types multiply core monomials inside the site by a fixed monomial of degree $g$.

Add defect $A_f-g-p_0+p_2\ge0$ in the chart. Use the commuting $UZZ$ triple to the required power for its even part and the extra exterior pair for its odd remainder. These multiplications are injective on the embedded residual. Pull back, clear common denominators in the two frames and insert the full exterior product of the $A_f$ empties. This restores defect $I+D-b$. In fact the row normalizations and the clearings involving only singles preserve defect, as in the cited chart. The number of letters and sites used is $o(a)$ since the systems are fixed and clearing costs are linear per input letter. At the chosen normalized frames evaluation on the free chart, extracting the full empty list, returns the embedded residual with the prescribed factors times a nonzero scalar.

## 3. Completing the exact labels

Solutions divisible by the full empty product at this defect and with these later types form a torsion-free module over the two single matrices. Indeed a replacement or contraction on such a multiplier produces an empty or zero, and the row additions from the initial to the later indices in the coordinate changes leave the initial generators fixed. The ambient algebra is free over the two matrices. The construction gives $N$ vectors independent over their joint field, lying in one homogeneous subrepresentation of combined degree $o(a)$. The normalizations within each frame use inverse pivot matrices and clearing by their determinants, so the total initial degrees of each color are fixed after clearing.

With $Z,U$ degrees $x,y$ the site count is $b+x+y+H+L-I-D$ and the core degree is
$$
                         e=4(b+x+y+H+L-I-D)+y+H-x-L .
$$
It follows that
$$
            |\mu'_f|-e=3(|\gamma'|-x)+5(|\nu'|-y).
$$
This is precisely the scalar condition on the core and the two row groups, whose kernel consists of $(z,z^{-3},z^{-5})$. The desired labels give $b$ sites.

Apply the [interpolation argument](Edges.md#1-interpolating-on-one-or-two-matrices) with three groups, in this trace hyperplane. A nonscalar projective core of finite order is excluded generically by its invariant $h$-plane in degree five, using $1\le h<Q_f$ and the [degree-four bound](Quadratic.md#4-finite-symmetries). Full row ranks leave only the kernel. For the extension-cost step a sequence of weights in $\{\pm1,\pm3,\pm5\}$ with sum zero splits into bounded-length zero-sum subsequences. In a minimal such sequence order each next term opposite to the current nonzero partial sum. All partial sums lie between $-5$ and $5$ with no repetitions before the last sum, proving the bound. The Cauchy loss uses all three matrix dimensions.

As in [the interior count](../odd-support/Proof.md#3-proof-of-proposition-2), multiply by the full spaces of polynomial degree $\lfloor\epsilon a\rfloor$ on both matrices. For sufficiently small fixed $\epsilon>0$ this yields
$$
                     T\ge c N a^{2P_f+hQ_f-2-f^2-4-h^2}.
$$
The later additions give the full required types after lifting. The gain is positive since $2\nabla P\ge 4\binom{f+2}3/3>f^2+6$ for $f\ge4$ and $\nabla Q\ge h$. This excludes the last equality case. $\square$
