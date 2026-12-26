# The interval from one below to three above

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending. Work in characteristic zero.

## 1. Result

Let $1\le a\le b$ and $\lambda\vdash ab$. Write
$$
                   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros to $a$ parts when necessary. Longer partitions have $S=0$ by Pieri.

**Theorem 1.** For every fixed nonnegative integer $r$ there are $\eta>0$ and $a_0$, depending only on $r$, such that
$$
           \boxed{\quad a\ge a_0,\qquad
                  \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-1,b+3])
                                 \le\eta a\quad\Longrightarrow\quad S\le T .\quad}
$$
The constants are nonexplicit. This permits all short-row configurations. The unrestricted conjecture remains open here.

In the remaining case the initial row space has dimension four. The two commuting sectors carry vectors and dual vectors up to determinant, so pairing them gives a polynomial algebra of row determinants. There is an exact count constraint. Every such determinant uses **two** sites, and it is important that the equations can be solved with this same ratio in every denominator. We give a [normalization using only pairings](Equations.md) and keep a large row representation through [polarization](#3-independent-polarization).

## 2. One omitted row

Negating the conclusion gives a sequence of failures with $a\to\infty$ and displayed cost $o(a)$. By the [two-short-row comparison](../two-short/Proof.md#1-result) and its consequence we may assume $b=a+1$ is even, $\delta=\lambda_a\le2$ and the cost through $a-1$ is $o(a)$.

Use the reference $p=b-1=a$. Write $\alpha,\beta$ for the counted excess and deficit partitions relative to $p$. Let $\alpha'=(\gamma,\sigma)$ with the first four entries $\gamma$ padded by zeros if necessary. Then
$$
          H=|\sigma|=o(a),\qquad E=|\beta|=o(a),\qquad
                         |\gamma|+H-E=2a-\delta .                            \tag{1}
$$
Pass to a subsequence with $\gamma/a\to\tau$. If $\tau_1=1$, the total deficit from $b$ in the counted rows is $o(a)$ and the [interval starting at the rectangle](../adjacent-window/Proof.md) applies. If $\tau_4=0$, the excess above $b+2$ is $o(a)$ and the [upper offset two](../upper-two/Proof.md) applies. Thus $1>\tau_1\ge\tau_4>0$.

Use the [signed model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) on $a,b$ sites. Put $U=\mathbb C^4$, $D=\det U$, $F=\mathbb C^2$ and use later alphabets $V,W$ of dimensions $\ell(\sigma),\ell(\beta)$. The spaces on a site are
$$
           \operatorname{Sym}^{i-u-d}G\otimes
                  \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^u W ,
       \qquad (G,d)=(\mathbb C,1),\ (F,0),\qquad
                         \text{parity }1+i\bmod2.
$$
Omit negative powers. The core labels are $a-\delta$ and $\mu=(a,a-\delta)$, and the other labels are $\gamma,\sigma,\beta$. The length test holds because $\delta<p$ eventually and $\ell(\alpha)+\ell(\beta)\le a-1$.

Write $B=\bigwedge^3 U=D\otimes U^*$. Pure sites use no later letters. The commuting pure source has one copy of $U$ and one of $B$, in core degrees zero and two. The exterior pure source has one copy of $\bigwedge^2 U$ and one of $D$. Let $e,g$ count these exterior factors, with $0\le e\le6$ and $0\le g\le1$. Fix also the number $s$ and total initial row degree $y$ of the nonpure sites. Both are $o(a)$, since each such site uses a later letter and at most four initial positions. Retain the free space $R$ on those sites with the prescribed later highest types, tensored with $\bigwedge^e(\bigwedge^2 U)\otimes D^g$, with its full row action. The commuting counts $N,M$ on $U,B$ satisfy
$$
              N+M=a-s-e-g,\qquad N+3M=|\gamma|-y-2e-4g .
$$
Hence $N/a,M/a\to1/2$.

## 3. Independent polarization

For $z,q\ge0$ let $H_{z,q}\subset\operatorname{Sym}^z U\otimes\operatorname{Sym}^q B$ be the highest summand of row weight $(z+q,q,q,0)$. By Pieri,
$$
        \operatorname{Sym}^N U\otimes\operatorname{Sym}^M B
           =\bigoplus_{j=0}^{\min(N,M)} D^j\otimes H_{N-j,M-j}.
$$
Indeed $\operatorname{Sym}^M B$ has weight $(M,M,M,0)$ and the horizontal strip can only extend the first and fourth rows. Let $L$ be the maximum over $s,y,e,g,j$ of
$$
        \dim\operatorname{Hom}_{\mathrm{GL}(U)}
                    (\mathbf S_\gamma U,\ D^j\otimes H_{z,q}\otimes R),
                          \qquad z=N-j,\quad q=M-j .                         \tag{2}
$$
Dropping the remaining equations gives $S\le C a^3 L$, as $s,y,j$ each have $O(a)$ choices. Fix a maximizing term with $L>0$. Only $o(a)$ row boxes come from $R$, so containment gives
$$
      j/a\to\theta=\tau_4>0,\qquad z/a,\ q/a\to1/2-\theta,\qquad
                 \tau=(1-\theta,1/2,1/2,\theta).
$$

The target commuting pure sites are $F\otimes U$ and $G_3\otimes B$ with $G_3=\operatorname{Sym}^3 F$. Pairing the row factors gives the generators
$$
                           P\otimes D,\qquad P=F\otimes G_3 .
$$
At a point of the dual commuting space there are two covectors $a_i$ and four vectors $b_j$ with a dual volume factor, after choosing a basis on the core. The entries $a_i(b_j)$ are independent polynomial variables, since the four vectors can be a basis and the two covectors arbitrary. Write $\mathcal P$ for the algebra on the eight pairings. Each generator has core degree four, two sites and one row determinant.

**Polarization lemma.** The natural map
$$
     \operatorname{Sym}^z F\otimes\operatorname{Sym}^q G_3\otimes H_{z,q}
          \longrightarrow
          \operatorname{Sym}^z(F\otimes U)\otimes\operatorname{Sym}^q(G_3\otimes B)
                                                                            \tag{3}
$$
is injective over $\mathcal P$. In other words its basis images are linearly independent over the fraction field of $\mathcal P$.

To see this, specialize at a point where $a:F\to U^*$ has rank two and $b:G_3\to B^*$ has rank four. Restricting the row polynomials $H_{z,q}$ along these maps surjects onto the dual of the first two factors in (3). Here is a proof by duality. The dual of this restriction consists of embedding
$$
      \operatorname{Sym}^z(\operatorname{im}a)\otimes\operatorname{Sym}^q B^*
            \ \subseteq\ \operatorname{Sym}^z U^*\otimes\operatorname{Sym}^q B^*
$$
and passing to the quotient dual to $H_{z,q}$. The kernel of the quotient is the image of multiplication by the row pairing of bidegree $(1,1)$ on the dual spaces, with the corresponding determinant character. In bases adapted to $B=D\otimes U^*$ the multiplier is $\sum_{i=1}^4 x_i y_i$ after choosing a volume. Indeed this multiplication is injective, and Pieri lists precisely the duals of the terms with $j\ge1$ in its image. When $zq=0$ the kernel is zero. The pairing has positive degree in the variables of a complement to $\operatorname{im}a$ in $U^*$ by nondegeneracy. Every nonzero multiple therefore also has positive degree in those variables, considering highest degree in the complement. This proves injectivity on the displayed subspace, hence the restriction assertion.

Evaluate (3) on the whole $\mathrm{SL}(U)$ orbit of the chosen point. The row factor is irreducible on this group. A kernel would contain a copy $c\otimes H_{z,q}$ for some nonzero $c$ in the first two factors. Evaluation at the point already excludes this by surjectivity. The pairing coefficients are constant on the orbit, and range densely as the chosen point varies. A polynomial relation over $\mathcal P$ must thus vanish coefficientwise. This proves the lemma.

## 4. The core and the prescribed degrees

The first two factors of (3) contain a subrepresentation
$$
                      (\det F)^w\otimes\operatorname{Sym}^\epsilon F ,
                  \qquad 2w+\epsilon=z+3q,\qquad \epsilon=o(a).
$$
In fact $\operatorname{Sym}^2 G_3$ contains $(\det F)^2\otimes\operatorname{Sym}^2 F$. In binary monomials a highest vector is the product of $X^3$ and $XY^2$ minus the square of $X^2Y$. Its powers, and one extra $X^3$ for odd $q$, are nonzero in the polynomial algebra on $G_3$. They give highest weight difference $u=q+2(q\bmod 2)$ in degree $q$. Tensor with $\operatorname{Sym}^z F$ and choose the smallest difference $\epsilon=|z-u|$ by the binary Clebsch–Gordan formula.

By [the equation construction](Equations.md) the free $R$ embeds in the projected solutions with additional row twist $D^\chi$ and site count
$$
                b_0=s+e+g+2\chi+1,\qquad \chi=O(1+H+E).
$$
It is independent over the full pure commuting field. Its core degree $m_0=y+2e+4g+4\chi+H-E$ is $o(a)$. Take the $L$ highest vectors of (2) after stripping the determinant $D^j$. Embed their $R$ factors and insert their $H_{z,q}$ factors into (3) at a fixed nonzero vector of the core subrepresentation above. The products are independent over the pairing field, first by extracting the embedded residual coefficients over the full commuting field, then by (3). Their common row highest label is $\gamma-((j-\chi)^4)$.

Use the module generated by the core span of these products over $\mathcal P$ inside the projection. Twist by $(\det F)^{-w}$. The generating span is now polynomial of degree $m_0+\epsilon=o(a)$. Indeed multiplication in the projection is equivariant, so before twisting the core span is contained in the image of a polynomial representation of degree $m_0$ tensored with copies of the chosen subrepresentation. This argument allows the embedding of $R$ itself to use a fixed core basis. The resulting module is torsion-free over $\mathcal P$ and has finite-dimensional components.

The desired core label after twisting is $\nu=\mu-(w,w)$ with
$$
 \nu/a\longrightarrow (2\theta,2\theta),\qquad
                     |\nu|=m_0+\epsilon+4(j-\chi) .                          \tag{4}
$$
This follows from (1) and the row degree in (2). Thus exactly $j-\chi$ pairing factors are required. They restore the row label and give precisely
$$
                   b_0+z+q+2(j-\chi)=a+1=b
$$
sites. In particular the site count here is imposed by the construction, even though the core and row degrees alone do not determine it on the original free algebra.

## 5. Interpolation

Apply [regular moment interpolation](../odd-support/Interpolation.md) for the single group $\mathrm{GL}(F)$ on $P$. By Clebsch–Gordan,
$$
                 P=\operatorname{Sym}^4 F\oplus
                         ((\det F)\otimes\operatorname{Sym}^2 F) .
$$
The kernel is the scalar fourth roots of unity, and (4) gives the correct character on the generating span. On the quartic take the two pure fourth powers with equal squared coefficients $\theta/2$ on the unit monomials. Its moment is $(2\theta,2\theta)$. There is no infinitesimal stabilizer by comparison of mixed and pure powers. The norm squared is the core trace divided by four. For a nonscalar finite-order matrix any one eigenspace misses at least two monomials on quartics and one on quadratics, by disjoint consecutive pairs. The total loss is greater than the conjugacy class dimension two. These conditions give the regular preimage and generic avoidance needed in the interpolation proof.

Multiply by all polynomials of degree $\lfloor\epsilon_0 a\rfloor$ in the eight pairing variables for sufficiently small fixed $\epsilon_0>0$. The resulting span has dimension at least $c L a^7$ by field independence. In the [evaluation and Cauchy count](../odd-support/Interpolation.md#4-rounding-the-limiting-label-and-counting-copies), only a single matrix degree is needed. At fixed core degree $m'=O(a)$ the sum of squared dimensions of possible types is $\binom{m'+3}3$, by matrix Cauchy. Thus interpolation gives at least $c' L a^4$ copies at $\nu$, with $c'>0$. Restoring the twist and lifting the projection gives solutions of the right count and labels, the addition equations combining the two row blocks. This contradicts $S>T$ since $S\le C a^3 L$. The theorem follows. $\square$

## 6. A family using both endpoints

For $v\ge3$, set $b=4v$, $a=b-1$ and
$$
                \lambda=((b+3)^v,(b+2)^v,b^{v-2},(b-1)^v,0).
$$
The area is $ab$ and the length including zero is $a$. Each of the excess above $b+2$ and the deficit below $b$ in the counted rows equals $v$. With $p=a$ the initial label is
$$
                           \gamma=(3v-2,2v,2v,v).
$$
There are no later letters. We claim
$$
                 1\le S\le C,\qquad T/S\ge c a^4
$$
with absolute positive constants, the ratio bound for sufficiently large $v$. [Section 7](#7-exact-source-in-the-family) refines the source statement to $S=2$.

To give a source, use all six exterior entries on $\bigwedge^2 U$ and the one top entry on $D$. Multiply by commuting factors with counts $N=2v-5$, $M=2v-3$ on $U,B$. This uses $a$ sites. Apply the product of the four odd contractions on the single core letter against $U$. The core degree drops from $2M+6+3=a+4$ to $a$. Anticommutation gives actual solutions. The net row determinant shift from the exterior product and the contractions is $3+1-1=3$.

The projection to exterior order three is injective on these commuting inputs. Indeed all contractions must remove exterior factors there. Their matrix on the exterior entries has rank four over the commuting field. In dual notation for the two commuting coefficients $\alpha\in U^*$ and $\xi\in\bigwedge^3 U^*$ it is the map
$$
               c\longmapsto(c\wedge\alpha,c\wedge\xi).
$$
It is injective when $\alpha\wedge\xi\ne0$, since the first component has kernel the line of $\alpha$. Thus the top exterior product contracts to a nonzero coefficient vector. Choosing $j=v-3$ in Section 3 gives exactly the required $\gamma$ after the determinant shift, proving $S>0$.

For the source upper bound in Section 3 there are now only boundedly many choices. The exterior degrees are bounded, and $j$ differs from $\gamma_4$ by at most the number of exterior row boxes. Each multiplicity in (2) is bounded too, since the remaining factors have bounded degree and repeated addition of a single box gives at most four choices at each step. Hence $S\le C$ uniformly. The target estimate of Section 5 applies directly since $\theta=1/4$ and $L\ge1$, proving the claim.

## 7. Exact source in the family

In fact **$S=2$ for every $v\ge2$** with the same parameters. We give a second calculation which does not use the contraction product in Section 6.

Use the [mixed character identity](../mixed-center/Mixed.md) at reference $p=a$, transposing the excess alphabet before evaluating on four letters. The original length test is satisfied. There is just one deficit of length $a$. The relation factor after transposition contributes $(-1)^r\operatorname{Sym}^r U$ with core degree $r$. With the notation of Section 2 and no later letters the required counts are
$$
                      2M=a-e-3g-r,\qquad N=a-e-g-M .
$$
By the decomposition in Section 3 start with the label
$$
                   \xi=(N+M-j,M,M,j)+(g^4),\qquad 0\le j\le\min(N,M).
$$
Multiply first by $\bigwedge^e(\bigwedge^2 U)$ and then by a horizontal strip of size $r$. Write $\nu$ for the intermediate label. Each of its parts increases from $\xi$ by at most $\min(e,3)$. Indeed the exterior factor lies in a product of $e$ copies of $\bigwedge^2 U$, and all its weights count incidences in simple graphs on four vertices, of maximum degree at most three. Equivalently for the latter bound use exterior duality into $(\det U)^3$ times the dual of the complementary exterior power, followed by reverse Pieri.

Since $\nu_2\ge\gamma_3=2v$ by horizontal interlacing, we have
$$
             r\le 2\min(e,3)-1-e-g\le2 .
$$
Also $\gamma_1\ge\xi_1$ and $\gamma_4\ge\xi_4$, so $1-e\le j-v\le-g$. This leaves $1\le e\le5$. The following table gives all nonzero contributions before the factor $(-1)^r$. Each listed difference contributes one. All have $g=0$.

| $e$ | $r$ | $j-v$ |
| --- | --- | --- |
| 1 | 0 | $0$ |
| 2 | 1 | $-1,0$ |
| 3 | 0 | $-2,-1,0$ |
| 3 | 2 | $-1$ |
| 4 | 1 | $-2,-1$ |
| 5 | 0 | $-2$ |

Here are reproducible details of the finite calculation. Add the incidence degrees of each simple graph with $e$ edges to $\xi+(3,2,1,0)$. Discard ties, sort in decreasing order with permutation sign, subtract $(3,2,1,0)$ and test horizontal interlacing against $\gamma$. This is the Weyl numerator rule, since the graph weights give precisely the exterior character and the weight multiset is symmetric. Sum the signs for each entry of the table. The [enumeration](family.py) checks $2\le v\le16$.

These checks suffice. For fixed $e,g,r,j-v$ in the bounds above, $M,N$ equal $2v$ plus constants and $v-4\le j\le v$, with $0\le j\le\min(N,M)$ automatic at $v\ge16$. The first, middle two and last shifted parts to sort lie respectively in
$$
                  [3v-3,3v+5],\qquad [2v-5,2v+5],\qquad [v-4,v+3].
$$
Indeed $\xi_1=3v-1-e-(j-v)$ with $1-e\le j-v\le0$, $M+g=2v-(1+e+g+r)/2$ and $\xi_4=j+g$. Hence the three groups cannot cross. After subtracting the staircase, all interlacing comparisons between different slopes are automatic for $v\ge16$, and comparisons between equal slopes are independent of $v$. This proves the table for all $v$. The result is $5-4+1=2$.
