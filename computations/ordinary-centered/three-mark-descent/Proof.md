# The full insertion image for three symmetric marks

Research draft, 28 December 2026. Work in characteristic zero. The proof uses two finite linear algebra calculations. Independent review and formal verification are pending.

## 1. A change at three insertions

In the [marked exterior construction](../marked-wedge/Proof.md#1-the-image-question) put
$$
     s\ge4,\qquad d\ge3,\qquad h\ge3,\qquad n=s+d,\quad c=h+d,\quad N=s+c.
$$
Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $G(j,k)=\operatorname{Sym}^k U_j$. Let
$$
 K_{s,c}=\bigoplus_{\substack{A+B=sc-3\\A\ge B\ge3}}
            U_{A-B}^{\oplus [s_{(A,B,3)}]h_s[h_c]} .
$$
We always mean the realization by the shear equations with three **symmetric** marks. It lies in
$$
             \mathcal E_s=\bigwedge^s U_{N+2}\otimes G(s-3,3).
$$
With bracket the binary determinant and $v_1,v_2,v_3$ the marks, insert $d$ new exterior variables $x$ by wedging forms $f(x)\prod_{j=1}^3[x,v_j]$, $f\in U_{N-1}$. This gives
$$
         D_d:\bigwedge^d U_{N-1}\otimes K_{s,c}
                                  \longrightarrow \mathcal E_n .
$$

**Theorem 1.** For the parameters above,
$$
                     \boxed{\qquad K_{n,h}\ \subseteq\ \operatorname{im} D_d .
                                     \qquad}                                  \tag{1}
$$
If $s=4$ and $h\ge4$, the span of products of $K_{4,h}$ with $d$ pure binary sites is strictly smaller than this intersection. On the highest weight $nh-11$ the two multiplicities are one for pure products and two for the intersection, corresponding to $(nh-7,4,3)$ in ordinary notation.

For one insertion the [previous image theorem](../marked-wedge/Proof.md) gives exactly the pure products on every tail. It also gives only the pure products at every gap if one requires separate divisibilities on the input. Thus cancellations between different inserted subsets can genuinely enlarge the intersection.

At $s=h=a$, $n=c=b$, (1) means the span over all choices of exterior coefficients contains the whole ordinary target of third row three. At $(a,b)=(4,7)$ the partition $(21,4,3)$ has source multiplicity one, target multiplicity two. The assertion concerns a span. It does not select an equivariant injection of the ordinary source, and the unrestricted Foulkes conjecture remains open here. The [ordinary comparison for this tail](../super-characters/Three.md) has a separate character proof.

## 2. A smaller set of equations

Use $n$ sites with binary variables $X_i$ and one transverse variable $z_i$ per site. Take polynomials symmetric in the sites, homogeneous of degree $h$ at each, of total transverse degree three, and invariant under $z_i\mapsto z_i+L(X_i)$ for every binary linear form $L$. By the [parabolic slice](../marked-line/Marked-line.md#1-the-parabolic-slice) this realizes $K_{n,h}$. Write the polynomial as
$$
                          \sum_{i,j,k} g_{ijk}\,z_i z_j z_k
$$
with the coefficients symmetric in the three indices. Scalar normalizations are fixed by summing over ordered triples. The shear equations are $\sum_k X_k g_{ijk}=0$ for fixed $i,j$.

For $i,j,k$ distinct, record the common coefficient function
$$
                   g(X_i,X_j,X_k;\ U),\qquad U=(X_t)_{t\notin\{i,j,k\}}.
$$
It is symmetric separately in the three occupied sites of binary degree $h-1$ and the $e=n-3$ pure sites of degree $h$.

**Lemma 2.** The distinct-site coefficient identifies $K_{n,h}$ with the kernel of the following map on $G(h-1,3)\otimes G(h,n-3)$,
$$
          g\longmapsto\sum_{j=1}^{n-2}
              [X,Y_j]\,g(X,X,Y_j;\,Y_{\widehat j}).                          \tag{2}
$$
The target of this map is $U_{2h-1}\otimes G(h,n-2)$.

**Proof.** For $i\ne j$ the shear equation determines $g_{iij}$ and $g_{ijj}$ on the distinct-point locus. For example
$$
                [X_i,X_j]g_{iij}=-\sum_{k\ne i,j}[X_k,X_j]g_{ijk}.
$$
Polynomiality is exactly the vanishing of the right side at $X_i=X_j$ by homogeneity and irreducibility of the bracket. This is (2). For each $i$ we then have
$$
       \sum_{j\ne i}[X_i,X_j]g_{iij}=-\sum_{j,k\ne i,\ j\ne k}[X_k,X_j]g_{ijk}=0 .
$$
Thus $\sum_{j\ne i} X_j g_{iij}$ is a polynomial multiple of $X_i$, since its two coordinates satisfy the proportionality relation and the coordinates of $X_i$ are relatively prime. The negative of the multiplier gives $g_{iii}$. These solutions respect the degrees and symmetries by uniqueness on the distinct-point locus. This proves the lemma. The reconstruction over rational functions also proves that two rational shear families agreeing at distinct triples agree everywhere they are defined. $\square$

## 3. Detecting inclusion by exterior multiplication

Let $Q=(X_1,X_2,X_3)$ denote three occupied variables and set
$$
     B_Q(u)=\prod_{i=1}^3[X_i,u],\qquad
     \Delta_e(U)=\prod_{i<j}[u_i,u_j].
$$
On the distinct-site coefficient use the injective transform
$$
             \mathcal A(g)=g(Q;U)\Delta_e(U)\prod_{i=1}^e B_Q(u_i).          \tag{3}
$$
For $n$ sites of degree $h$ this lies in
$G(N-4,3)\otimes\bigwedge^{n-3}U_{N-1}$, since $N=n+h$. The corresponding transform at $s$ sites of degree $c$ uses the same two binary degrees and exterior index $s-3$.

For auxiliary variables $R$ of length $d$, divide the exterior input by $\Delta_d(R)$. It becomes a symmetric family of degree $s+h$ in each auxiliary slot. For a fixed distinct triple, the rational coefficient of the image is, up to a common nonzero scalar,
$$
  \sum_{\substack{J\subseteq\{1,\dots,n-3\}\\|J|=d}}
      \frac{g(Q;U_{\bar J};U_J)}
           {\displaystyle\prod_{j\in J} B_Q(u_j)
            \prod_{i\notin J,\,j\in J}[u_i,u_j]}.                             \tag{4}
$$
Here the input coefficient uses the third group of variables as its auxiliary parameters. This follows by [exterior insertion on assignments](../marked-wedge/Proof.md#2-an-insertion-formula). After (3), the shuffle in (4) is exactly exterior multiplication on the pure slots, using the original alternating auxiliary input. All coefficients satisfy the rational shear equations by interpolation. Thus membership for a genuine target can be tested by comparing (3) with the span of the wedges on transformed source coefficients, by Lemma 2. Equality of the assignment coefficients determines the original alternating polynomial by interpolation in the marks.

## 4. Two finite checks

**Lemma 3.** At $(s,d,h)=(4,3,3)$ the inclusion (1) holds. For $4\le h\le7$ we have
$$
      K_{7,h}= G(h,3)\cdot K_{4,h}
                      +\operatorname{Sym}^{h-3}(U_7)\,K_{7,3}.               \tag{5}
$$
The dot is addition of pure sites in the outer symmetric algebra. In the second term each $U_7$ acts by multiplication by a symmetric multilinear binary form on the seven sites.

**Proof by exact matrices.** Use the affine chart $(1,x)$. A basis before imposing (2) is indexed by nondecreasing triples $R$ of exponents from $0$ through $h-1$ and nondecreasing lists $I$ of length $n-3$ from $0$ through $h$. Use unnormalized sums over all permutations in each list, counting repeats. Group by total affine exponent $w$. For each permutation $(a,b,c)$ of $R$, the matrix of (2) has one positive contribution to the row $(a+b,I\cup\{c+1\})$ and one negative to $(a+b+1,I\cup\{c\})$. Multisets in a row are sorted. This accounts for the sum over the distinguished slot of $Y$, with the remaining slots permuted.

For (3), the Vandermonde on $e$ variables times the symmetric sum indexed by $I$ gives the sum over its permutations of wedges with $0,1,\ldots,e-1$ added to the successive exponents. Multiply each wedge by $B_Q$ in every slot, adding a sign on each reordering, and use (3) on the target as well. It suffices to retain one coefficient for each orbit of exponents of $Q$. If $J$ is an increasing auxiliary index set of length $d$ from $0,\ldots,N-1$, the source exponent required at target exponent $w$ is
$$
                    w+\binom d2+sd-\sum_{j\in J}j .
$$
Indeed the bracket degrees in (4) subtract $sd$, and division by the auxiliary Vandermonde subtracts $\binom d2$.

At $h=3$, $s=4$, $d=3$, append the transformed target columns after all the indicated wedges. In [certificate.py](certificate.py) exact column elimination retains the integer linear combination at every step. Each appended column has a relation with nonzero coefficient on itself using only preceding columns, checked again against the original matrix. Here are the [ranks](certificate.txt).

| $w$ | Wedge columns | Rank before and after appending | Target columns |
|---|---:|---:|---:|
| 4 | 591 | 514 | 1 |
| 5 | 686 | 588 | 2 |
| 6 | 769 | 657 | 5 |
| 7 | 834 | 703 | 6 |
| 8 | 875 | 737 | 8 |
| 9 | 890 | 745 | 8 |

The lower exponents in the target have dimension zero. Reflection about nine accounts for all 52 target dimensions. This proves the first assertion over the rationals.

For (5) work in the untransformed coordinates of Lemma 2. Pure products append the triple of pure exponents to $I$ and sort. A basis of symmetric multilinear factors is given by the coefficients of $\prod_{i=1}^7(1+t x_i)$. Its coefficient of $t^j$ increments $j$ different exponents among the seven and sums over those choices, sorting inside each of the two groups. All columns are therefore integral elements of the right side of (5). It suffices to take the central weight $w=\lfloor(7h-3)/2\rfloor$. Every binary summand has the same parity and includes that weight. The [ranks](ranks.txt) in [ranks.py](ranks.py) give the following lower bounds, using reduction modulo $1{,}000{,}003$.

| $h$ | $w$ | Pure products | Both types | Target dimension at $w$ |
|---|---:|---:|---:|---:|
| 4 | 12 | 33 | 49 | 49 |
| 5 | 16 | 156 | 172 | 172 |
| 6 | 19 | 444 | 460 | 460 |
| 7 | 23 | 1044 | 1060 | 1060 |

For the last column one can take the characteristic-zero cycle counts from [full.py](../marked-line/full.py) as in the program. Alternatively the [three-row calculation](../super-characters/Three.md#1-exact-difference) takes the central weight minus the weight at second exponent two of
$$
                G(h,4)G(h-1,3)-[2h]G(h,5),
$$
where $[2h]=U_{2h-1}$ and the total binary degree for centering is $7h-3$. The subtraction telescopes the binary highest multiplicities from second exponent three through the center. This gives the same dimensions. The ranks reach these upper bounds and prove (5). $\square$

## 5. Propagating the inclusion

We record the multiplication rules directly. For an element of $\operatorname{im} D_d$ which is already in $K_{n,h}$ one can perform any of the following operations.

1. **Increase $h$ by one.** Multiply by the same binary linear form at every site. In (4) multiply the input at every old and auxiliary site by this form. The auxiliary degree $s+h$ increases by one, as required. By polarization the possible symmetric multilinear factors span $U_n$.
2. **Increase $s$ by one.** Multiply in the outer symmetric algebra by a pure binary form $f$ of degree $h$. Add an old site $u$ to the input, with factor $f(u)\prod_{r\in R}[u,r]$, and symmetrize the old sites. This raises the degree at the new site to $c$ and every auxiliary degree by one. The new cross factors in (4) cancel. The resulting sum is the pure product, up to a nonzero scalar.
3. **Increase $d$ by one.** Again multiply by a pure $f$ of degree $h$. Add an auxiliary root $r$ to the input family after auxiliary Vandermonde division. Multiply by $f(r)\prod_{i=1}^s[X_i,r]$ and symmetrize all auxiliary sites. This gives degree $s+h$ at $r$ and raises $c$ by one. The factors involving $r$ in (4) cancel, giving the pure product. In both product rules the outer symmetrization sums over each possible distinguished pure slot with the same multiplicity.

In addition, the pure products $G(h,d)\cdot K_{s,h}$ always occur. Multiply an element of $K_{s,h}$ by $\prod_{i,r}[X_i,r]$ and a symmetric auxiliary form of degree $h$ in each root. All denominators of (4) cancel.

By Lemma 3 and the first rule this proves (1) with $s=4,d=3$ through $h=7$. To go higher we claim
$$
                     K_{7,h}=U_7 K_{7,h-1}\qquad(h\ge8).                     \tag{6}
$$
By the flag minor construction of highest vectors, followed by binary translates, the space is spanned by site averages of products of three determinants of height three times binary polynomials. Indeed there are exactly three columns reaching the third row. Let $\epsilon_i$ count the determinants using site $i$. The remaining binary degrees $b_i=h-\epsilon_i$, sorted increasingly, satisfy $b_i\ge i$. Each is at least five. A failure at six would require six sites of incidence at least three, and at seven it would require seven sites of incidence at least two, both impossible since $\sum\epsilon_i=9$.

For these degrees multiplication of the binary polynomials of degrees $b_i-1$ by symmetric multilinear forms surjects onto those of degrees $b_i$. Its dual, up to normalization, takes one letter from each site in order into a common receiver. Immediately before transfer $i$ the receiver has degree $i-1<b_i$. The raising and lowering operations exchanging that site with the receiver satisfy the $\mathfrak{sl}_2$ relations, so this transfer is injective by the weight strings. The composite is injective. Restoring the determinants and averaging proves (6).

Finally, for all $n\ge7$ and $h\ge3$,
$$
                         K_{n,h}=G(h,n-7)\cdot K_{7,h}.                     \tag{7}
$$
Use the same three determinants. We may arrange that each uses site one. If a determinant omits that site it occurs in at most two other determinants, so there is a free binary linear factor there in each expanded monomial. Multiply the missing determinant by this linear factor and expand the zero determinant formed by adjoining site one and duplicating its binary linear row. This writes the product as a sum in which that determinant now uses site one. The other determinants are unchanged. Repetition gives the claim. The three supports now have union of size at most $1+3\cdot2=7$. Enlarge it to seven sites, split off the pure factors and average in the two groups before full averaging. This proves (7).

Starting with the seven-site inclusion at degree $h$, use the second rule $s-4$ times and the third $d-3$ times. Equation (7) gives (1).

## 6. Strict enlargement

The weight spaces of $K_{n,h}$ at affine exponents three and four have dimensions zero and two for $n\ge5,h\ge4$, and zero and one for $n=4,h\ge4$. We verify this using the three-row character.

Let $a_i$ be the Gaussian coefficient at index $i$ from the top in $G(h,n-3)G(h-1,3)$ and let $b_i$ be that in $G(h,n-2)$. For $j=3,4$ the highest multiplicity at second exponent $j$ is
$$
                       a_j-a_{j-1}-b_{j+1}.
$$
In fact $[2h]G(h,n-2)$ starts one step earlier and its first difference removes the factor $[2h]$ in this range. By dominance there are no earlier highest weights. With $\delta=1$ if $h\ge5$ and zero otherwise, the required coefficients are

| $n$ | $a_2$ | $a_3$ | $a_4$ | $b_4$ | $b_5$ |
|---|---:|---:|---:|---:|---:|
| $4$ | 4 | 7 | $10+\delta$ | 3 | $2+\delta$ |
| $5$ | 5 | 9 | $15+\delta$ | 4 | $4+\delta$ |
| $6$ | 5 | 10 | $17+\delta$ | 5 | $5+\delta$ |
| $\ge7$ | 5 | 10 | $18+\delta$ | 5 | $6+\delta$ |

These are obtained by counting partitions through size five inside the indicated rectangles. The entries stabilize since capacities above the index being counted impose no restriction.

At $s=4$ the pure product of weight exponent four can therefore use only the one-dimensional coefficient of $K_{4,h}$ at that exponent and exponent zero on all pure factors. It is nonzero since the outer symmetric algebra is a domain. This gives precisely one copy. The target has two copies, both reached by (1). For $h=4$, applying the first line also in degree $4+d$ gives source multiplicity one for every $d\ge3$. This proves strict enlargement and the example in Section 1. $\square$
