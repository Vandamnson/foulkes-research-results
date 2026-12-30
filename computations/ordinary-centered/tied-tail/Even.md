# Even adjacent width with any number of tied rows

This is the even part of the [tied-row argument](Proof.md). It uses [One excess box](../one-over/Proof.md), Sections A–D, abbreviated OE.

**Proposed theorem.** Let $b=a+1$ be even with $b\ge4$, and let $\lambda\vdash ab$ have length $a$ and second part $q=b+1$. Then the ordinary Foulkes comparison holds. No restriction on $\lambda_3$ or the first excess is needed.

The main observation is that in even width the doubleton variables in the odd model are exterior. Multiplication by the leading profile, with its marker, is injective through the entire needed site range. We establish that statement separately.

## 1. The exterior doubleton lemma

Let $H$ have dimension $n$, with basis $e_i$. Denote the anticommuting generators of $\Lambda(\Lambda^2H)$ by $X_{il}=e_i\wedge e_l$, so $X_{li}=-X_{il}$, $X_{ii}=0$. Use also the exterior algebra of $H^\vee$, with generators $Y_l=e_l^*$. Take the ordinary tensor product of the two exterior algebras. Thus the $X$ commute with the $Y$, and
$$
                      Z_i=\sum_l X_{il} Y_l
$$
commute among themselves. The tuple defines a general-linear equivariant map $H\to \Lambda^2H\otimes H^\vee$. Put
$$
 \Phi_{j,p}:S^j H\otimes\Lambda^p(\Lambda^2H)
       \to\Lambda^{p+j}(\Lambda^2H)\otimes\Lambda^j H^\vee,
 \qquad
 e_{i_1}\cdots e_{i_j}\otimes f\longmapsto Z_{i_1}\cdots Z_{i_j} f .
$$

**Lemma.** This map is injective if $p+j\le n-1$.

*Proof.* The case $j=0$ is immediate. For $j=1$ use the orthonormal exterior monomial bases. If $C_{il}$ denotes left exterior multiplication by $X_{il}$, anticommutation with its adjoints gives
$$
  (\Phi_{1,p}^*\Phi_{1,p})_{ir}
       =\sum_l C_{il}^* C_{rl}
       =(n-1)\delta_{ir}-E_{ri}.
$$
Indeed $\sum_l C_{rl}C_{il}^*$ is replacement of $i$ by $r$ on $\Lambda^p(\Lambda^2H)$. Consequently the Gram operator is $(n-1)I-\sum E_{ir}\otimes E_{ri}$. On the Pieri summand obtained by adding a box to a type $\nu$ in the second factor, the sum acts by the content of that box. This follows by expanding the quadratic Casimir $\sum E_{ir}E_{ri}$ on the tensor product and using its eigenvalue $\sum \nu_i(\nu_i+n+1-2i)$, obtained directly on the highest vector. Every weight in the second factor uses any given letter at most $p$ times. Hence $\nu_1\le p$ and the content is at most $p\le n-2$. This proves strict positivity.

For $j\ge2$ write $H=U\oplus\mathbb C x$, with $x$ the last basis element. Given an input $f$ denote by $f_U$ its projection to $U$ in both factors. Inspect the coefficient in $\Phi_{j,p}(f)$ where $Y_x$ occurs and the only exterior generator incident with $x$ is $X_{ix}$, for $i\in U$. Put $Y_x$ and $X_{ix}$ first in their respective exterior factors. The result after stripping those generators is exactly
$$
                       \Phi_{j-1,p}^{\,U}(\partial_i f_U).             \tag{1}
$$

Here $\partial_i$ differentiates in the symmetric factor. Indeed $Y_x$ forces the pair $X_{ix}Y_x$ from a marker $e_i$. Thus no $x$ can occur anywhere in the input, since an $x$ marker would require another incident generator too. Moving the selected pair past any preceding pairs gives two equal signs. Summing its possible positions gives exactly the ordinary derivative.

If the output vanishes, induction on $j$ applies since $p+j-1\le\dim U-1$. Thus all derivatives in (1) vanish and $f_U=0$. This holds for every hyperplane quotient, leaving at most constituents of length $n$: a highest vector of shorter length uses only the first $n-1$ indices and survives the corresponding projection.

But $\Lambda^p(\Lambda^2 H)$ has length at most $p+1$. Indeed transposing its polynomial functor gives $\Lambda^p(S^2 H)$, because interchanging two blocks of size two is an even permutation. There every letter occurs at most $p+1$ times, as only one of the distinct symmetric pairs can be the square of that letter. Transpose back, using OE §C in large enough rank. Horizontal Pieri with $S^j H$ raises length by at most one, and $p+2\le n-1$ since $j\ge2$. This leaves no kernel. $\square$

## 2. The source filtration

By [two full columns](../four-slot-transfer/Four.md#1-statements), assume $\lambda_a=1$. In OE §§A–C take $q=b+1$, thresholds one and two, and the common alternating site character. The complemented source label is $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$, the target $(q,\rho)$. Put $e=\lambda_1-q$. Since $\rho_1=b$ and $|\rho|=a+e$, we have $1\le\ell(\rho)\le e$. The case $e=1$ would require $\rho=(b)$. In one ordinary letter the alternating source requires $a$ distinct positive site degrees summing to $b=a+1$, impossible since $a\ge3$. Thus take $e\ge2$.

Filter the source joint kernel by its least number $j$ of singleton sites. The term at zero embeds into the joint kernel at threshold two and is supplied by the top derivative $\partial_Z$ on the target as in OE §D. For $j>0$ put $k=a-j$. The leading contribution embeds before transposition into
$$
                    \bigwedge^j V\otimes H(A_{k,2}),
$$
with active letter degree $k+e$, since the derivatives preserving the singleton count are precisely those on the remaining sites with threshold two. Thus $k\le e$. Also $k\ge2$, since at $k=0$ positive active degree is impossible and at $k=1$ a single-site invariant must have degree two.

Evaluate in odd letters $E$ of dimension $q$, with $H$ the span of the first $b$ letters. The sites now have parity equal to size plus one modulo two, so the doubletons form $\Lambda(\Lambda^2 E)$. An arbitrary highest input $f_j$ of type $\rho'$ has marker $S^j E$. Choose linearly and equivariantly on the required types a primitive $g_j$ with marker $S^{j-1}E$ such that
$$
                       D_i g_j=\delta_i f_j ,
$$
where $D_i$ acts on the active sites and $\delta_i$ differentiates in the symmetric marker. The right side gives a closed cochain. For $e>k$ there is no first cohomology at degree $k+e+1$ by OE §B. For $e=k$ the only possible obstruction before transposition has a factor $\bigwedge^{k+1}V$ in the last column of the double complex there. Thus even after tensoring with the auxiliary marker all its types have length at least $k+1$, whereas $\ell(\rho)\le e=k$. This proves existence also at equality. Both $f_j,g_j$ use only $H$, since $\rho'_q=0$.

## 3. Coupled insertions

On $j+1$ ordinary sites indexed by $0,\ldots,j$ take
$$
 \begin{aligned}
 G&=\sum_{\nu=0}^j\left(j x_\nu-\sum_{i\ne\nu}x_i\right)^b,\\
 T&=\det(x,y_1,\ldots,y_j)G,\qquad
 B=\det(1,x,y_1,\ldots,y_{j-1})G .
 \end{aligned}
$$
The ordinary types are $(q,1^j)$ and $(q,1^{j-1})$, both with alternating site character. The $y_j$ derivative of $T$ is $\pm B$ and all first derivatives are centered. The collected derivative lies in the letter tensor product with the copy generated by $B$. Indeed the other removable-box type has full length $j+1$ and cannot occur in the centered polynomials on $j+1$ sites. The surviving Pieri embedding is unique up to scalar and the displayed simultaneous derivative specifies its multiplicity line.

Project to threshold two and use odd evaluation. As in OE §D one may normalize the resulting maps on $\det E$ times $S^j E,S^{j-1}E$ by
$$
           D_iT_j=B_j\delta_i,\qquad D_i B_j=0 ,
$$
allowing $B_j=0$ if the child projects to zero. Use the invariant output
$$
           T_j[f_j]-(-1)^{|B_j|}B_j[g_j],                             \tag{2}
$$
where brackets denote multiplying the image of the marker with the active coefficient on the right, and $|B_j|$ is site-algebra parity. The signed product rule gives joint invariance, and the type is $\rho'+(1^q)$ by equivariance. The output belongs to $\ker\partial_Z$, since each template has total degree at most $q+j$ and any $j$ of its sites require $2j$ letters. The coefficients have no last letter.

Use the last letter to mark a site. The largest possible marked size in $T_j$ is $q-j$, attained only with all its remaining sites doubletons. For $B_j$ the largest size is at most $q-j-1$. The top profile of $T_j$ does occur. At ordinary site zero take $x_0^{q-j}$ and at each other site take $y_{i,i}x_i$. The determinant supplies $x_0$ and all those $y$ entries. The coefficient in $G$ for the remaining $x$ exponents $(b-j,1^j)$ divided by the positive multinomial is
$$
                          (-j)^{b-j}-j^2 .
$$
It is nonzero since $b-j=k+1\ge3$, and when $j=1$ that exponent is odd.

This profile survives transposition by naturality. In the image of the highest marker all letters other than the first occur once. Permuting these acts by their sign on the highest line, so the last letter can be placed at the large site while retaining nonvanishing. In particular the restriction to markers on $H$ is nonzero.

## 4. Independence

Identifying the marked coordinates at size $q-j$ with $\bigwedge^{q-j-1}H$ and removing the determinant twist gives $\bigwedge^j H^\vee$. The top profile just proved nonzero thus gives a map
$$
                  S^j H\to\Lambda^j(\Lambda^2 H)\otimes
                                           \bigwedge^j H^\vee .
$$
Up to a nonzero scalar this is $\Phi_{j,0}$ of §1. Indeed, after moving dual factors across the Hom space, tensor-power equivariance gives linear combinations of the usual contractions. On a pure marker power $v^j$ two copies of $v$ cannot contract into the same alternating pair. Thus each of the $j$ pairs gets exactly one copy and the other indices alternate. This is precisely $(\sum v_i Z_i)^j$. The top profile fixes the scalar to be nonzero. Multiplication with a coefficient at doubleton degree $p$ gives $\Phi_{j,p}$ up to that scalar, with all remaining symbols carried as spectators.

In a relation between (2) for different $j$, take the least $j$ with nonzero $f_j$. At marked size $q-j$ only its $T_j$ term contributes. Separate the monomials of all old symbols of size at least three and take each doubleton degree $p$ separately. Since $p\le k=a-j=b-1-j$, the lemma forces each coefficient of $f_j$ to vanish. This contradicts its choice. Thus all positive-$j$ contributions are independent in $\ker\partial_Z$. Adding the zero-singleton term by rank–nullity proves the proposed theorem. $\square$
