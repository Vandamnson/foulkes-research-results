# Free occupied-site modules for mixed tails

Research draft, 28 December 2026. We work over the complex numbers. The comparison uses finite exact computations. Independent review is pending.

## 1. Ordinary comparison

Let $\nu=(\sigma,2^w,1^f)$, where $\sigma$ has $v\ge1$ parts, all at least three. Set
$$
  q=\sigma_1,\quad e=|\sigma|-3v,\quad m=v+w+f,\quad L=m+2,\quad
  p=|\nu|=2m+v+e-f .
$$

**Theorem 1.** Let $b\ge a+2$ and $\lambda=(A,B,\nu)\vdash ab$ with $A\ge B\ge q$. Then
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]                   \tag{1}
$$
under any of the following hypotheses.

1. $\sigma=(3^v)$, $w,f\ge1$.
2. $\sigma=(4^e,3^{v-e})$ with $1\le e<v$, $2w>e$ and $2f>v+1$.
3. $\sigma$ is arbitrary, $2w>e$ and $f\ge v+e+q-3$.

For instance the third condition allows a single part $q\ge4$ followed by $\lfloor(q-3)/2\rfloor+1$ twos and $2q-5$ ones. There is no bound on $q$ or on either multiplicity from above. The first condition covers all tails of threes, twos and ones with each present. The [earlier even-gap argument](../third-width-transfer/Proof.md#1-ordinary-multiplicities) used generation in one degree. Here we obtain a decomposition into free summands, allowing both parities of every gap at least two. The adjacent gap is discussed in Section 6. The unrestricted conjecture remains open here.

Use binary special linear characters
$$
 U_j=\operatorname{Sym}^j\mathbb C^2,\quad
 [j]=U_{j-1}\ (j>0),\quad G(s,i)=\operatorname{Sym}^i U_s
$$
with negative symmetric powers zero. Call a character genuine when all irreducible multiplicities are nonnegative integers. Put
$$
 K_{n,c}=\sum_{\substack{A+B=nc-p\\A\ge B\ge q}}
               [s_{(A,B,\nu)}]h_n[h_c]\,U_{A-B}.
$$

**Theorem 2.** Under any of the three hypotheses there are genuine binary characters $M_{s,g}$ independent of $n,c$ such that, for $n\ge1$ and $c\ge q-1$,
$$
 K_{n,c}=
    \sum_{s=L}^{\min(p,n)}\sum_{g=2}^s
            M_{s,g}\,G(s,c-g)\,G(c,n-s).                                     \tag{2}
$$
More precisely, $M_{s,g}$ is the space of generators of degree $g$ of a free graded module on the binary form of degree $s$.

For $a<L$ the source of (1) vanishes by horizontal Pieri. Under $a\ge L$ the listed hypotheses imply $a\ge q-1$. Thus (2) applies on both sides. For $s>a$ only the target can contribute. For $s\le a$ put
$$
           x=a-s,\quad y=b-s,\quad t=s-g,\quad d=y-x.
$$
Then (1) asks for positivity of a sum of the factors $M_{s,g}$ times
$$
       D_{s,t}=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t).                            \tag{3}
$$
This vanishes at $t=0$ by the Gaussian product formula. For $t\ge2$ it is genuine by [the positive-twist theorem](../odd-exterior/Proof.md#1-the-comparison) since $s\ge t+2$. Section 5 handles $t=1$.

The proof of (2) uses two distinct Koszul complexes. The first separates pure sites from occupied ones. The second raises the binary degree on all the occupied sites simultaneously. We explain why the latter has zero positive homology on this module.

## 2. Separating the pure sites

Let $U=\mathbb C^2$ and take a transverse space $X$ of dimension $m$. In $\operatorname{Sym}^n(\operatorname{Sym}^c(U\oplus X))$ use the abelian Lie algebra $\mathfrak u=\operatorname{Hom}(X,U)$ of shears, replacing transverse letters by binary letters. In its cochain complex take the $\mathbf S_\nu X$ multiplicity. The shear kernel gives $K_{n,c}$ since a Levi highest vector there is a full highest vector. At $n<L$ it vanishes by Pieri. The shear cochain factor in degree $h$ is $\bigwedge^h(U^*\otimes X)$.

**Lemma 3.** For $c\ge q-1$ the transverse multiplicity just specified has no positive shear cohomology. The same holds at $c=2$ in family 2, and there even the shear kernel is zero.

**Proof.** At $n=0$ the exterior factor alone has transverse width at most two. For $n>0$ take an irreducible constituent of highest weight $\gamma$ in the symmetric power. It has $\ell(\gamma)\le n$ and $\gamma_1\ge c$. By [Kostant's theorem, Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13) the cohomology types are given by shuffles $\pi$ increasing separately on the first two and the remaining positions. The weight has entries $\gamma_{\pi(i)}+i-\pi(i)$ and the cohomological degree is the number of inversions.

If $\pi(1)>1$, the first transverse part is $\gamma_1+2$. This is impossible for $c\ge q-1$. Suppose $\pi(1)=1$, $\pi(2)=t+2$ with $t>0$. The shuffle then requires
$$
 \begin{gathered}
  1\le t\le m,\qquad \nu_{t+1}\le h_0\le\nu_t-1,\qquad \nu_{m+1}=0,\\
  \rho=(\nu_1-1,\ldots,\nu_t-1,h_0,\nu_{t+1},\ldots,\nu_m),\qquad
                      \gamma=(nc-|\rho|,\rho).
 \end{gathered}
$$
Delete zeros. A necessary condition for the multiplicity is
$$
                     |\rho|\ge 2\ell(\rho)+f(\rho),                           \tag{4}
$$
where $f(\rho)$ counts ones. Indeed dehomogenizing the first letter embeds the highest space into polynomials on $n$ centered points of type $\rho$. Such symmetric polynomials are generated by sums of single-site monomials of degrees at least two, by subtracting coincident indices in products of sums and setting the center to zero. The quadratic factors give only even row lengths by the symmetric-square identity. At least $\ell(\rho)$ factors are needed by Pieri, and the even subdiagram can use at most $\ell(\rho)-f(\rho)$ rows. Thus at least $f(\rho)$ higher-degree factors are needed. This is the [centered bound](../third-width-transfer/Proof.md#4-positive-shear-cohomology), using only the dehomogenization injection.

At $t=m$, (4) would require $e\ge2w$. Otherwise $\ell(\rho)=m+1$, the final $f$ ones are retained and $t\ge z$, where $z$ counts the largest parts of $\sigma$. Hence
$$
       |\rho|-2\ell(\rho)-f(\rho)\le v+e+q-3-z-2f<0
$$
in each family. In family 1 use $z=v$ and in family 2 use $z=e$.

For family 2 at $c=2$, a remaining shuffle would need $\pi(1)>1$ and $\gamma_1=2$, so $\gamma=(2^n)$ by size and length. The displacements $i-\pi(i)$ on the transverse positions are a block of twos, a block of ones, then zeros, with empty blocks allowed. A final one in $\nu$ requires displacement one there. A two in $\nu$ must then come from a zero entry of $\gamma$ with displacement two. This excludes an earlier three, which would require a positive entry with displacement one. Finally the shear kernel itself is zero at $c=2$ since only even row lengths occur in the algebra on a symmetric square. For this necessity, a nonzero triangular highest polynomial on symmetric matrices restricts nontrivially to the diagonal by triangular elimination on a dense open set, where its torus weight has all entries even. $\square$

Call a site pure if it uses no transverse letters. Let $P_{s,c}$ denote the image of $K_{s,c}$ on projecting to terms where all $s$ sites are occupied, meaning that each has positive transverse degree. The quotient by the ideal of pure sites in the outer algebra has degree-$s$ part
$$
    \operatorname{Sym}^s\left(
             \bigoplus_{r=1}^c U_{c-r}\otimes\operatorname{Sym}^r X\right).
                                                                            \tag{5}
$$
Use the induced shear action, setting to zero each term that would create a pure site. For $c\ge q-1$, the transverse $\nu$ multiplicity of its shear complex has cohomology concentrated in degree zero, equal to $P_{s,c}$. Moreover
$$
      K_{n,c}=\sum_{s=L}^{\min(n,p)} G(c,n-s) P_{s,c}.                         \tag{6}
$$

Indeed resolve the quotient by the outer Koszul complex with terms
$$
        \bigwedge^j U_c\otimes
            \operatorname{Sym}^{s-j}(\operatorname{Sym}^c(U\oplus X))
$$
in degree $-j$. Take shear cochains and the indicated transverse type. By Lemma 3 taking shear cohomology first leaves the single row $\bigwedge^j U_c\otimes K_{s-j,c}$. Taking Koszul cohomology first gives the shear complex of (5), in nonnegative degrees. Thus cohomology occurs only in degree zero and reduction from $K_{s,c}$ is onto there. Inverting the exterior series of the pure generators gives (6). The bounds on $s$ follow from Pieri and the occupancy condition. In family 2 at $c=2$ the same argument gives zero in all degrees. This last vanishing applies also to a tail obtained by deleting one four from family 2, since the shortened tail belongs to family 2 or family 1 and still contains threes, twos and ones.

## 3. A complex on the product of the binary lines

Fix $L\le s\le p$ and $Z=(\mathbf P(U^*))^s$. At site $i$ use the graded bundle with components $\mathcal O_i(-r)\otimes\operatorname{Sym}^r X$ for $r\ge1$. The shear action differentiates a transverse letter and multiplies by the corresponding binary linear section, projecting to zero when $r=1$. The maps commute since they are induced on the quotient by degree zero in the transverse variables. Take the tensor product over the $s$ sites and the associated shear cochains. Take the transverse type $\nu$. This is a bounded complex $\mathcal C^\bullet$ with cochain degrees $h\ge0$. More explicitly a term prior to extracting $\nu$ is
$$
    \mathcal O_Z(-r_1,\ldots,-r_s)\otimes
    \bigotimes_{i=1}^s \operatorname{Sym}^{r_i}X
      \otimes\bigwedge^h(U^*\otimes X),\qquad \sum_i r_i+h=p .                \tag{7}
$$
Each $r_i\le q$ by Pieri. Write $(c)$ for twist by $\mathcal O_Z(c,\ldots,c)$. Always take invariants for the symmetric group on sites when computing sections or hypercohomology. This is exact in characteristic zero. Permutations in sheaf cohomology include the Künneth signs.

**Lemma 4.** The invariant hypercohomology of $\mathcal C^\bullet(c)$ satisfies the following statements.

- For $c\ge1$ it is concentrated in total degree zero, where it identifies with $P_{s,c}$. It vanishes entirely at $c=1$.
- For $c\le0$ it vanishes below degree $s$. In degree $s$ it also vanishes at $c=0$.

Here the identification with $P_{s,c}$ is compatible with multiplication by symmetric multilinear binary forms.

**Proof.** Use [line cohomology](https://stacks.math.columbia.edu/tag/01XS) and the [Künneth formula](https://stacks.math.columbia.edu/tag/0BEC) in (7). For $c\ge q-1$ all nonzero groups are in sheaf degree zero. The invariant section complex is precisely that of (5), proving the assertion by Section 2. For $c\le0$ only sheaf degree $s$ is possible. For the other twists we give the details.

### 3.1. Arbitrary width in family 3

Suppose $c\ge1$ and some term survives. Let $k$ count sites with $r_i\ge c+2$, which contribute first cohomology. A site of degree $c+1$ is acyclic. Let $l$ count sites with $r_i=1$. Then
$$
               p\ge 2s-l+ck+h,\qquad
               m\le c+(s-l)+h .
$$
Indeed, on the $l$ sites the invariant part is $\operatorname{Sym}^l(U_{c-1}\otimes X)$, whose transverse partitions have at most $c$ rows by Cauchy. Each other site adds at most one row by Pieri, and the cochain factor adds at most $h$. Combining gives
$$
            c(1-k)\ge m+s-p\ge f-v-e+2\ge q-1 .                              \tag{8}
$$
Thus no term survives at $1\le c\le q-2$, and $P_{s,c}$ vanishes there since it is contained in the invariant sections of the term in degree zero. At $c=0$ survival requires $r_i\ge2$ for every site, impossible since $p\le2m+3-q<2s$.

### 3.2. The two smaller widths

For these counts apply the symmetric function involution to the transverse letters and then specialize to a space $E$ of dimension $q$. The desired type is $\mu=\nu'$. A site with degree $r$ now carries $\bigwedge^r E$. For sites of that degree with line cohomology in degree $\epsilon$, take the symmetric power on identical sites when $r+\epsilon$ is even and the exterior power when it is odd. Indeed the ordinary permutation sign from first cohomology is $(-1)^\epsilon$ on a transposition. A cycle of length $j$ in the outer symmetric power acquires the additional sign $(-1)^{r(j-1)}$ from the involution after the Adams operation, by the power-sum formula. Thus both signs are included. This use of characters does not change the cochain differential. We only apply it to the terms. Any further polynomial factor can only enlarge the diagram by containment.

At $c=1$ the only possible site degrees are $1,3,4$, omitting four in family 1. Single sites contribute $\bigwedge^l E$. The $j$ triples give $\operatorname{Sym}^j(\bigwedge^3 E)$, a determinant power if $q=3$, and $\mathbf S_{(j,j,j)}E$ if $q=4$ by duality. The $k$ quadruples give a power $\det^k E$ with a binary factor. Hence $j+k\le\mu_3=v$. Since $s\ge v+w+f+2\ge v+4$, this forces $l\ge4$. At width three this is impossible. At width four it requires $l=4,j+k=v$, and the determinant from the four singles would increase the third part above $v$. This proves the vanishing, including all cochain terms.

At $c=2$ in family 2 the sheaf cohomology in degree zero gives the acyclic complex of (5). There is no contribution from sites of degree three. A site of degree four gives first cohomology of $\mathcal O(-2)$, which is one-dimensional. Two or more such sites would require an exterior power of degree at least two of $\det E$, giving zero. A single such site leaves the shear complex of (5) on $s-1$ sites with the transverse type obtained by deleting one four. Indeed tensoring by the determinant adds one to each transposed part, and differentiation at this site would lead to a site of degree three with zero cohomology. Thus the remaining row of the sheaf cohomology spectral sequence is acyclic by Section 2. The original image $P_{s,2}$ also vanishes.

At $c=0$, degree $s$ in hypercohomology can only come from cochain degree zero and $r_i\ge2$ for every site. At width three let $l$ count the pairs and $j$ the triples. The pairs give $\bigwedge^l(\bigwedge^2 E)$ so $l\le3$. The triples contribute $\det^j E$ with a binary factor, so $j\le v$. This contradicts $s\ge v+4$.

At width four let $l,j,k$ count the pairs, triples and quadruples respectively. The pairs again give $\bigwedge^l(\bigwedge^2 E)$, so $l\le6$. The triples give
$$
                 \operatorname{Sym}^j(U_1\otimes\bigwedge^3 E).
$$
Every transverse summand has first and second parts $j,j$. In fact $\bigwedge^3 E=E^*\otimes\det E$ and the Cauchy indices have at most two parts. The quadruples multiply by $\det^k E$. Therefore
$$
                       m-f=\mu_2\ge j+k=s-l,\qquad l\ge f+2 .
$$
If $f\ge4$ this requires $l=6$, with the pair factor a determinant power. The first two parts of the result would be equal, contrary to $f>0$. If $f\le3$ then $v\le2f-2$, $e\le v-1$, so $v+e-f\le3f-5\le4$. Thus $2s\ge2m+4\ge p$, and only equality can contribute. This requires $f=3,v=4,e=3$ and every site a pair, impossible since $s>6$.

This proves Lemma 4. The identifications are induced by projection to occupied sites and ordinary multiplication on sections, hence have the asserted compatibility. $\square$

## 4. Freeness in the binary degree

Take $R_s=\operatorname{Sym}(U_s)$ acting on $P_s=\bigoplus_{c\ge1}P_{s,c}$. Indeed the symmetric multilinear binary forms are $U_s$ by restriction to the diagonal, and their products are independent as monomials in the coefficients of a factored binary form. Multiplication commutes with the shears and projection to occupied sites. As a linear system of sections of $\mathcal O_Z(1,\ldots,1)$ they have no base points. At a tuple of points choose a binary linear form nonzero at every point and multiply its values.

Fix any integer $g$. Tensor the exact Koszul complex of this linear system with $\mathcal C^\bullet(g)$. This remains exact in the Koszul direction by local splitting. Put its $j$th Koszul term in degree $-j$. Taking invariant hypercohomology in the other direction first gives
$$
 E_1^{-j,k}=\bigwedge^j U_s\ \mathbb H^k(Z,\mathcal C^\bullet(g-j))^{\mathfrak S_s}
                  \quad(0\le j\le s+1).
$$
It converges to zero. The row $k=0$ is the degree-$g$ Koszul complex for $P_s$ by Lemma 4, extending this module by zero in nonpositive degrees. All other rows have $k\ge s$.

On page two, that bottom row is $\operatorname{Tor}_j^{R_s}(P_s,\mathbb C)_g$. The only possible higher differential to it must start in column $-(s+1)$, row $s$, and end in column zero, since a differential on page $r$ has bidegree $(r,1-r)$. No higher differential leaves the bottom row. Thus all positive Tor vanishes. Furthermore, if $g>s$, even the incoming term in column $-(s+1)$ vanishes, since its twist is at least zero and Lemma 4 gives zero in degree $s$ at those twists.

Put $M_{s,g}=(P_s/R_{s,+}P_s)_g$. It follows that only $2\le g\le s$ can occur. Lift these spaces equivariantly. They generate by induction on degree. The kernel of the map from the resulting free module has zero quotient by $R_{s,+}$, by the vanishing of the first Tor and the choice of generators. The kernel is zero by induction again. Therefore
$$
                    P_{s,c}=\sum_{g=2}^s G(s,c-g)M_{s,g}.
$$
Together with (6) this proves Theorem 2. The argument yields actual free modules, including for site counts away from full height.

## 5. The first positive twist

It remains to justify (1) on the degree $g=s-1$ in (2). Even gaps follow by [symplectic transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). For odd $d\ge3$ put
$$
        R=x+y,\qquad B_i=G(i,R-i),\qquad Z_i=B_i-B_{i-1}.
$$
The [common-root expansion](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) at twist one gives
$$
    D_{s,1}=G(s-1,R+1)\,S,\qquad
    S=G(x+1,y-1)-G(y+1,x-1).
                                                                            \tag{9}
$$
This also follows by cancellation of Gaussian factorials. At $x=0$ it is genuine immediately. Otherwise $S=B_{x+1}-B_{x-1}=Z_x+Z_{x+1}$ with $x+1\le(R-1)/2$.

**Lemma 5.** If $s\ge6$ then (9) is genuine. For $s=5$ it becomes genuine after multiplication by $[r]$ for any $r\ge2$.

**Proof for $s\ge6$.** Set $n=s-1$, $Q=R+1$. At $R\ge259$ use the [long-string theorem](../long-strings/Proof.md) at Gaussian indices $n,Q$ separately on $Z_x$ and $Z_{x+1}$.

For $R\le257$ the following small test is part of the proof. At each odd $5\le R\le257$ and $1\le x\le(R-3)/2$, compute the irreducible multiplicities of $S$. For $S$ with a negative multiplicity, compute those of $[r]S$ for $1\le r\le (x+1)(R-x-1)+1$. The [calculation](transfer.py) by Gaussian recursion and Clebsch–Gordan gives the [following lists](transfer.txt) of failing lengths.

| Failing lengths | Pairs |
|---|---:|
| none | 7,859 |
| 1 | 141 |
| 1 and 3 | 127 |
| 1 and 5 | 1 |

All larger lengths work. Indeed $S$ has nonnegative weight coefficients by $[(R+1)/2] Z_i=[(R+1)/2-i]G(i,R+1-i)$ and weight subtraction, and at lengths exceeding the top weight each multiplicity of $[r]S$ is a single weight coefficient or zero.

Suppose $\max(n,Q)\ge25$. Both indices are at least five, so the [central concavity theorem](../binary-concavity/Proof.md) gives
$$
           c_{j+2}\big(G(n,Q)\big)\ge c_j\big(G(n,Q)\big)\qquad(j=0,2,4),
$$
where $c_j$ denotes the multiplicity at $U_j$. Here $nQ$ is even and $2j+4\le n+Q$. In order from $j=0,2,4$ pair every remaining copy of $U_j$ with one $U_{j+2}$, obtaining $[2]U_{j+1}$. At each step the higher index is still untouched. These pairs have genuine products with $S$ since $[2]S$ is genuine. Every remaining length exceeds five. When both indices are at most 24, [the same script](transfer.py) checks all 1,100 products directly by Gaussian coefficients, multiplication, and weight subtraction.

**Proof for $s=5$.** Here $n=4$. At $R\le257$ use the [earlier finite comparison](../two-column-splitting/Proof.md#6-uniform-verification-through-width-257) at $i=1$. For $r\ge2$ it proves that $[r]S$ is genuine or has only a missing trivial part covered by the invariant shift at four in its equation (12). That shift uses only that the larger binary degree in the Gaussian is at least four and the other is positive, so it applies to $G(Q,4)$.

At $R\ge259$, apply [Lemma 3 and (6) of the positive-twist proof](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices). They give $G(4,Q)Z_i\succeq0$ for $i\ge8$ and $B_7\succeq B_6\succeq B_5\succeq B_j$ for $j\le4$, with $\succeq$ denoting genuine difference. Indeed $Q+4\le31Q/20$. Thus $x+1\ge5$ is settled, including $x+1=8$ by using $Z_8$ and $Z_7$. At $x=2$, $B_3$ contains $B_1=U_{R-1}$ by counting partitions into twos and threes at deficit $R-4$ from the top of $G(3,R-3)$. The width bound is inactive there and consecutive subtraction removes the parts one. At $x=1,3$ use [the two small calculations at $i=1$](../odd-contractions/Proof.md#5-the-hook-and-the-third-exterior-index). They use $[r]$ with $r\ge2$ and the same invariant shift, which is again available at $G(Q,4)$. This proves Lemma 5. $\square$

In our three families the only possibility for $s=5$ is $\nu=(3,2,1)$. Then $K_{5,c}=P_{5,c}$, and
$$
           K_{5,2}=K_{5,3}=0,\qquad K_{5,4}=U_4+U_2 .
$$
The first equality at two follows from even row lengths. For the remaining two small characters [transfer.py](transfer.py) uses [the ordinary cycle formula](../common-roots/full.py). It expands $h_5[h_c]$ in cycle types, extracts the transverse coefficient by characters and removes the cross terms of the Weyl denominator by two vertical-strip subtractions. Thus $M_{5,4}=[5]+[3]$, sufficient by Lemma 5. This completes Theorem 1.

## 6. What remains at the adjacent gap

The free decomposition itself is independent of the gap. For $b=a+1$ the factor (3) at $t\ge1$ has the form
$$
     D_{s,t}=
        \frac{[t]\,[s+2x+1]!\,[s+x+t]!}
             {[s-1]!\,[x+1]!\,[x+t+1]!\,[s+x+1]!},
       \qquad [i]!=\prod_{j=1}^i[j].
$$
This follows by cancellation with $[s+x+1][x+t+1]-[s+x+t+1][x+1]=[s][t]$. The unweighted term at $(s,t,x)=(5,1,1)$ has trivial multiplicity $-1$. Thus simply taking the signs of all the unweighted terms is insufficient here. The ordinary comparison retains the spaces $M_{s,g}$ and sums the contributions.
