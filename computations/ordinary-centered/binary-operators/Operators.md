# Natural maps between the binary families in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent review is pending.

## 1. A classification

In the [comparison for consecutive drops](../binary-ties/Ties.md#3-restrictions-and-natural-maps), binary weight gives a lower bound on the change of offset across a map between two layers. We determine the full space of such maps, including an upper bound, a parameter equality for the operators above the lower bound, and the greatest order of divisibility of their outputs. The question concerns the individual layers of the [proposed filtration](../binary-syzygies/Syzygies.md#2-the-input-and-the-finite-comparison). The existence of that filtration in general remains open.

Fix integers $a\ge1$ and $p$. At $s\ge0$, $c\ge a$, write
$$
 j=s-M,\qquad P=p+2w,\qquad D=Mc-P .
$$
Use the [polynomial realization](../binary-triples/Triples.md#2-families-of-binary-representations) of $\mathcal L_k(M,w)$ with $k,M\ge1$. It consists of polynomials in binary columns $X,Y_1,\ldots,Y_j$ of degrees $D,c,\ldots,c$, alternating in the $Y_i$ and divisible by $\prod_i[X,Y_i]^k$, where brackets are determinants. A negative number of arguments or an impossible degree gives zero. With $U_n$ the binary polynomials of degree $n$, the representation for $j\ge0$ is
$$
          U_{D-kj}\otimes\bigwedge^j U_{c-k}.                                  \tag{1}
$$
Take negative subscripts to mean zero and the zeroth exterior power to be the ground field.

A map is $\mathrm{SL}_2$-equivariant at every $s,c$ and commutes with two operations.

* Multiplication by any symmetric multilinear coefficient on $s$ columns, evaluated on $M$ copies of $X$ followed by the $Y_i$, raises $c$ by one.
* Contraction by any functional on $U_c$ in the last free column lowers $s$ by one. It is zero at $j=0$.

We use no factorial in deletion from an alternating tensor. Fixed changes to the contraction signs can be absorbed into the component maps along $s$. We do not require the two operations to commute with each other.

**Theorem 1.** Suppose $M>k$, $M+\delta\ge1$ and $k'\ge1$. Consider
$$
                 \mathcal L_k(M,w)\longrightarrow
                        \mathcal L_{k'}(M+\delta,w+e).                         \tag{2}
$$
If $\delta<0$ the only map is zero. Otherwise put
$$
                  r=e-k\delta-\binom{\delta}{2}.
$$
The space of maps is one-dimensional exactly when
$$
 \begin{gathered}
       0\le r\le\delta,\qquad k'\le k+\delta-r,\\
       r=0\qquad\text{or}\qquad
       \boxed{P=M(k+\delta-1)-k\delta-r+1}.                                 \tag{3}
 \end{gathered}
$$
It is zero in every other case. With fixed finite multiplicity spaces each allowed operator carries an arbitrary constant matrix.

For example, when $\delta=1$, the usual bracket restriction at $e=k$ reaches order $k+1$. The only other possibility has
$$
                    e=k+1,\qquad P=k(M-1),\qquad k'\le k.                       \tag{4}
$$
In particular no excess operator reaches order $k+1$ in this case, even at the exceptional value of $P$. We calculate the kernel and cokernel at (4) in Section 5.

## 2. The first possible target and the coefficient action

Above $s=M+\delta$, contraction by all functionals detects an output. This gives the assertion for $\delta<0$ by induction from $s=M$, where all source contractions vanish. For $\delta\ge0$ it proves that the component at $s=M+\delta$ determines the whole map at fixed $c$.

At this first target index divide the input by
$$
           \prod_{i=1}^{\delta}[X,Y_i]^k\prod_{1\le i<l\le\delta}[Y_i,Y_l].
                                                                                \tag{5}
$$
The second product divides by alternation and homogeneity, since equal proportional columns force vanishing. All displayed bracket factors with different pairs are relatively prime to each other. The residual polynomial $f$ is symmetric in the free columns and has degrees
$$
        A=Mc-P-k\delta,\qquad C=c-k-\delta+1
$$
in $X$ and each $Y_i$, respectively. The output degree is $N=A+\delta C-2r$.

Use the product of first coordinates as the transition $c\to c+1$. The source after (5) has direct limit
$$
                R=\mathbb C[x,y_1,\ldots,y_\delta]^{\mathfrak S_\delta}
                  =\mathbb C[x,E_1,\ldots,E_\delta],
$$
where $X=(1,x)$, $Y_i=(1,y_i)$ and $E_i$ are the elementary symmetric functions in the $y$ variables. Indeed every such polynomial homogenizes for large $c$, and the transitions are injective. Target evaluation at the column $(1,0)$ defines a single functional on $R$.

On this chart the symmetric multilinear coefficients have basis the elementary symmetric functions in the list of $M$ copies of $x$ and the $\delta$ values $y_i$, including the constant. Every positive elementary symmetric function in that list acts by zero after target evaluation. Since the action is available on every input at sufficiently large $c$, the functional kills the ideal $I$ they generate. We have
$$
 \begin{aligned}
       R/I&=\mathbb C[x]/(x^{\delta+1}),\\
       E_i&=(-1)^i\binom{M+i-1}{i}x^i,\qquad 1\le i\le\delta.                  \tag{6}
 \end{aligned}
$$
Indeed in the quotient $(1+tx)^M\sum_{i=0}^{\delta} E_i t^i=1$, with $E_0=1$. Solving through degree $\delta$ gives the substitutions. The next coefficient is a nonzero multiple of $x^{\delta+1}$, and higher ones impose no further relations.

The diagonal torus selects total affine degree $r$ since the source degree after (5) is $A+\delta C$ and the target degree is $N$. Thus the only candidate, up to a scalar, is
$$
                       \ell_r(f)=[x^r]\, (f\bmod I),\qquad 0\le r\le\delta.       \tag{7}
$$
Equivariance determines the image at every nonzero target column from its value at $(1,0)$. This gives uniqueness, including the independence of the scalar from $c$.

## 3. Equivariance and construction

The unipotent subgroup fixing the column $(1,0)$ acts on the affine expression for $f$ by the infinitesimal operator
$$
          A x+C\sum_i y_i-x^2\partial_x-\sum_i y_i^2\partial_{y_i}.
$$
The derivation preserves $I$ because the total power sums $M x^h+\sum_i y_i^h$ for $h\ge1$ also generate $I$ by Newton's identities, and the derivation sends each to $-h$ times the next. Thus the operator on (6) is
$$
       (A-MC)x-x^2\partial_x,\qquad A-MC=M(k+\delta-1)-k\delta-P.              \tag{8}
$$
For $r=0$ the functional kills this operator. For $r>0$ it does so exactly when $A-MC=r-1$, by applying the operator to $x^{r-1}$ at sufficiently large $c$. This proves the parameter equality in (3).

Conversely under these conditions the functional is fixed by the unipotent subgroup and has the required torus character at each $c$. To get the output at a nonzero column $Z$, choose a determinant-one matrix with first column $Z$ and apply (7) to $f$ with that matrix acting on every column. Changing the second column is unipotent and leaves the value unchanged. The value scales with degree $N$ in $Z$. Choosing the second column regularly on each of the two coordinate charts shows that the expression belongs to the intersection of the polynomial rings localized at the two individual coordinates. This intersection is the polynomial ring. In particular the expression vanishes if $N<0$. The construction is equivariant, and nonzero for large $c$ by using $f=x^r$ on the chart.

At $j>\delta$ apply exactly this construction to $X,Y_1,\ldots,Y_\delta$, retaining the other free columns as polynomial parameters. Divide only by (5). The result is alternating in the remaining columns, and this formula is forced by contracting all of them. It commutes with last-column contraction, including at the first target index where both composites are zero. For coefficient multiplication, at $Z=(1,0)$ any symmetric multilinear coefficient with the remaining columns fixed reduces modulo $I$ to its value on $M+\delta$ copies of $(1,0)$ and those remaining columns. This follows by expanding it in the elementary functions of the first $M+\delta$ arguments. Equivariance gives the same identity at every $Z$.

## 4. The precise order and the first restrictions

For a remaining column $(1,u)$ the residual input after (5) is divisible by
$$
        (u-x)^k\prod_{i=1}^{\delta}(u-y_i)
          =\sum_{h=0}^{\delta}\binom{M-k+h-1}{h}x^h u^{k+\delta-h}
                          \quad\bmod I .                                     \tag{9}
$$
The identity follows from (6) and the binomial series for $(1-x/u)^{k-M}$. After dividing by this factor the residual polynomial is still symmetric in the first $\delta$ free arguments. Extraction at $r$ proves divisibility by $u^{k+\delta-r}$ on the chart. By equivariance and homogeneity this proves divisibility by the corresponding bracket power. It holds simultaneously for all remaining columns by relative primality.

For sharpness use $j=\delta+1$ and the product in (5) extended to all free arguments. Supply the necessary first coordinate powers for homogeneity, which is possible for large $c$. At $Z=(1,0)$ formula (7) now gives precisely the $h=r$ coefficient in (9). It is nonzero since $M>k$. This proves Theorem 1. $\square$

Write $\partial_i$ for division by $[X,Y_1]^i$ followed by $Y_1=X$, zero if there is no free argument. It maps order $i$ to order $i+1$ with changes $(1,i)$ in $(M,w)$. The operator of Theorem 1 begins with the $\delta-r$ successive restrictions
$$
                       \partial_k,\ldots,\partial_{k+\delta-r-1}.              \tag{10}
$$
In fact for $r<\delta$, imposing $y_1=x$ on the divided polynomial in (5) gives the divided polynomial for the next problem. The brackets with $Y_1$ have simply raised the remaining orders by one. Its quotient now has $M+1$ copies of $x$ and $\delta-1$ free variables. Including the extra $x$ among the original $y$ variables gives exactly (6) modulo $x^\delta$. Thus (7) is unchanged. The new excess is still $r$, and $A-MC$ in (8) is unchanged if a further unipotent test is needed. This proves the factorization also with additional free variables. In particular at $r=0$ the operator is just (10) followed by inclusion into the requested order.

## 5. The first exceptional operator

For kernel and cokernel computations assume that each restriction used below has the exact sequence
$$
 0\to\mathcal L_{i+1}(m,u)\to\mathcal L_i(m,u)
       \xrightarrow{\partial_i}\mathcal L_{i+1}(m+1,u+i)\to0 .                 \tag{11}
$$
This is a condition only for this part of the argument. For instance it suffices at each use that $c\ge i+1$ and $mc-p-2u-(i+1)(c-i)\ge-1$ for all $c\ge a$. Indeed the kernel in the exterior evaluation sequence on the projective line has line degree $mc-p-2u-(i+1)j$ when nonzero, hence has no first cohomology. The last exterior order $j=c-i+1$ has zero kernel bundle. See [the restriction sequence](../binary-triples/Triples.md#2-families-of-binary-representations).

**Proposition 2.** Set $P=k(M-1)$, $M>k$, and denote by $D_1$ the nonzero map
$$
                   \mathcal L_k(M,w)\longrightarrow
                                   \mathcal L_k(M+1,w+k+1) .
$$
Assume (11) for the restrictions in the proof, as holds for example when $M\ge k+2$ and $a\ge k+3$. Then $\ker D_1$ and $\operatorname{coker}D_1$ have the following filtrations, displayed from subobject to quotient.
$$
\begin{array}{c|cc}
         &\text{subobject}&\text{quotient}\\ \hline
 \ker D_1 &\mathcal L_{k+2}(M,w)&\mathcal L_{k+3}(M+1,w+k)\\
 \operatorname{coker}D_1
  &\mathcal L_{k+3}(M+3,w+3k+4)&\mathcal L_{k+2}(M+3,w+3k+2).
\end{array}                                                                    \tag{12}
$$
No splitting is asserted. For the sufficient bounds just given, the uses of (11) have the following parameters. In the last column $n=c-k$ and the entry is the minimum kernel line degree $mc-p-2u-(i+1)(c-i)$.
$$
 \begin{array}{c|c|c|l}
 m&u-w&i&\text{degree}\\ \hline
 M&0&k,k+1&(M-i-1)n+k+(i+1)(i-k)\\
 M+1&k&k+1,k+2&(M-i)n+(i+1)(i-k)\\
 M+1&k+1&k,k+1&(M-i)n-2+(i+1)(i-k)\\
 M+2&2k+1&k+1&(M-k)n-k-2+(k+2)\\
 M+2&2k+2&k+2&(M-k-1)n-k-4+2(k+3).
 \end{array}
$$
All are nonnegative in that range.

**Proof.** Write $S_i=\mathcal L_i(M,w)$ and $T_i=\mathcal L_i(M+1,w+k+1)$. The normalization (7) divides by the $k$th power of the first bracket, substitutes $y=-Mx$ modulo $x^2$, and takes the coefficient of $x$. On $S_{k+1}$ the extra factor $y-x$ becomes $-(M+1)x$. Thus this restriction is $-(M+1)\partial_{k+1}$ followed by inclusion, with kernel $S_{k+2}$ and image $T_{k+2}$. It remains to compute the map
$$
       H=S_k/S_{k+1}=\mathcal L_{k+1}(M+1,w+k)
                       \longrightarrow T_k/T_{k+2}.                           \tag{13}
$$
Its kernel is $\ker D_1/S_{k+2}$ and its cokernel is the original cokernel.

First project (13) to $T_k/T_{k+1}=\mathcal L_{k+1}(M+2,w+2k+1)$. The only possible arrow is a scalar times $\partial_{k+1}$ followed by inclusion. It is nonzero. With two free arguments take on the affine chart the input
$$
                  (y-x)^k(u-x)^k(u-y) f(x,y,u),
$$
homogenized at sufficiently large $c$ with $f$ symmetric in $y,u$. For $f=1$, the operator gives $(M-k)u^k$ at the output $(1,0)$. This has nonzero projection. By (11) the projected kernel is
$$
                      H'=\mathcal L_{k+2}(M+1,w+k)
$$
and the projected cokernel is $\mathcal L_{k+2}(M+3,w+3k+2)$.

The remaining arrow is
$$
             H'\longrightarrow T_{k+1}/T_{k+2}
                                  =\mathcal L_{k+2}(M+2,w+2k+2).              \tag{14}
$$
To get a class in $H'$ use
$$
                              f=y+u-2x .
$$
Indeed after the first source restriction $y=x$ it gives $u-x$, as required. The coefficient of $u^{k+1}$ after taking $[x]$ is $(M-k)-(M+2)=-(k+2)$. It is nonzero. Therefore (14) is a nonzero scalar times $\partial_{k+2}$ followed by inclusion. The use of Theorem 1 here and in the preceding paragraph needs a minor boundary observation if the new source multiplicity of $X$ is at most the new order. For a map with $\delta=1$ and $r=0$, uniqueness and the formula by restriction require only $m\ge1$, by Sections 2 and 3 and (10). Sharpness in (9) is unnecessary for these two arrows.

The kernel in (14) is $\mathcal L_{k+3}(M+1,w+k)$ and its cokernel is $\mathcal L_{k+3}(M+3,w+3k+4)$ by (11). The cokernel of (13) contains the latter as a subobject with quotient the projected cokernel. Together these give (12). $\square$

For $k'<k$ an inclusion into a lower order appends the corresponding quotient filtration from (11). For arbitrary $\delta$ and $r=1$, (10) reduces the calculation to Proposition 2 whenever the restrictions are surjective. The kernel of each preceding restriction is added successively by taking preimages. At $r=0$ only (11) and inclusion are required. Splitting constant matrices gives the same rules on their nonzero rank blocks and leaves the unused source and target copies unchanged.

These computations are for individual arrows. They give no automatic splitting for successive extensions, and no general assertion about the filtrations of kernels of arbitrary maps between filtered objects. That distinction matters in applying the [sign identity](../binary-syzygies/Syzygies.md#6-the-sign-of-the-full-sums) to the ordinary comparison.

## 6. A composition criterion

**Theorem 3.** Take two composable nonzero maps of individual families, each without multiplicity spaces, starting with $M>k$. Their composite is nonzero if and only if (3) allows a map from the first source to the last target.

In particular, suppose three single families occur successively in a complex, the first and third admit a nonzero map in that direction, and the two arrows are natural. Then at least one arrow must be zero. With constant multiplicity spaces, the product of the two matrices must vanish. For a direct sum of intermediate families one must instead take the sum of the products with their composition scalars.

**Proof.** Write $d,f$ for the two site increments, $r_1,r_2$ for the excesses, $i$ for the intermediate order and $K=k+d$. By (3) we have $i\le K-r_1$, so $M+d>i$ and the theorem applies again. The excess from the first source to the last target is
$$
                    r=r_1+r_2-(K-i)f .                                       \tag{15}
$$
Necessity is clear. Assume the endpoint map is allowed. If $f=0$ the second map is inclusion up to a nonzero scalar. Henceforth $f>0$.

If $r>0$ and $r_1>0$, the two equalities for $P$ in (3) imply
$$
                    r-r_1=(M-k)f>0 .
$$
But (15) gives $r-r_1\le f-r_1 f\le0$. Therefore $r_1=0$ when $r>0$. In this case (15) and $r_2\le f$ force $i=K$. The first map is the sequence of initial restrictions in (10) for the endpoint map, and the remaining operator is exactly the second map up to scalar. This proves the assertion for $r>0$.

Let $r=0$. Use the product of all brackets in (5) for $d+f$ free arguments with the necessary first-coordinate powers at large $c$. Normalize both maps by (7). Evaluate the first output at $(1,z)$ and leave the other $f$ columns at $(1,u_j)$. After division by the factors for the second map, the resulting polynomial is
$$
       \sum_{\substack{h_1+\cdots+h_f=r_1\\ h_j\ge0}}
                   \prod_{j=1}^f \binom{M-k+h_j-1}{h_j}
                                      (u_j-z)^{K-i-h_j}.                      \tag{16}
$$
Indeed, translate the first $d+1$ arguments by $z$ in the construction of Section 3 and use (9) with $u_j-z$ in place of $u$. The mutual brackets of the $f$ remaining columns cancel in the second division. All exponents are nonnegative since $K-i\ge r_1$, and the degree in (16) is $f(K-i)-r_1=r_2$.

In the second quotient (6), with $m=M+d$, the power sums satisfy
$$
               \sum_{j=1}^{f}(u_j-z)^l=(m+f)(-z)^l,\qquad l\ge1 ,
$$
by expanding and using $\sum u_j^t=-mz^t$ for $t>0$. For a monomial in the $u_j-z$ of degree $r_2$ with $b$ positive exponents, the average over all permutations of the $f$ variables consequently has class
$$
                    \frac{(m+f)_{\underline b}}{f_{\underline b}}(-z)^{r_2},
             \qquad n_{\underline b}=n(n-1)\cdots(n-b+1).                     \tag{17}
$$
To see this, write the sum over ordered distinct indices by inclusion-exclusion on coincidences. It is a polynomial in positive power sums, so it gives the same answer as taking $m+f$ entries all equal to $-z$. Divide by the original number $f_{\underline b}$ of choices. Only symmetric averages are evaluated in the quotient.

The polynomial (16) is symmetric and has positive coefficients in the variables $u_j-z$. Averaging each monomial as in (17) shows that the coefficient of $z^{r_2}$ after reduction is nonzero with sign $(-1)^{r_2}$. There is no truncation loss since $r_2\le f$. This proves sufficiency. $\square$

For example, an excess-one operator (4) followed by $\partial_k$ has nonzero composite. Up to inclusion it is a scalar times the two successive ordinary restrictions $\partial_{k+1}\partial_k$, with scalar $M-k$ in the chosen normalization. In contrast, two consecutive order-$k$ restrictions, each followed by inclusion back to order $k$, have zero composite by (15). This is the vanishing that leaves the matrices unrestricted at the [first differential within a shear row](../binary-triples/Triples.md#4-the-filtered-outer-cohomology).

Here is a zero composite with positive endpoint excess. Take $k=i=1$, $M=4$ and $P=3$. The first operator has $d=r_1=1$ and $e_1=2$. The intermediate parameters are $M'=5$ and $P'=7$. They allow $f=r_2=2$ at $e_2=5$, with final order one. The endpoint excess is one, but (3) at $\delta=3$ would require $P=9$. Thus the composite vanishes even though both individual operators exist.

The criterion controls maps on single families and on actual direct sums. Applying it to successive subquotients of a nonsplit filtration would require a separate argument that the arrows in question descend to those subquotients.
