# Removing a marked site from an ordinary Foulkes increment

Work over $\mathbb C$. We give an exact extension test on a marked site of the source and calculate the first correction to its unrestricted dimension. The last section exhibits a dimension obstruction to a stronger restriction in the other orientation. The unrestricted ordinary comparison remains open.

## 1. The restriction theorem

Write $\lambda=(A,B,\nu)\vdash ab$, $a\ge4$, $b\ge1$, $\ell(\lambda)\le a$, and put
$$
 p=|\nu|,\qquad q=\nu_1,\qquad m=A-B,\qquad x=B-b.
$$
Use zero for absent parts. Put
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],
 \qquad J^S=S_b-S_{b-1},\qquad J^T=T_b-T_{b-1}.
$$
In these differences $B,\nu$ stay fixed, the first part decreases by $a$ and an illegal label gives zero. The multiplicities refer to highest vectors in the two algebras
$$
 \mathcal S_b=\operatorname{Sym}^a(\operatorname{Sym}^b V),\qquad
 \mathcal T_b=\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
Take the ordered letters of $V$ to be $X,y,Z$, with $Z$ a sufficiently large transverse alphabet. The first algebra uses $a$ vector arguments, called sites, of equal degree $b$, with multiplication at each site. The second is an ordinary polynomial algebra on degree-$a$ forms.

Let $\mathcal I_n(x,\nu)$ consist of polynomials in $n$ sites $(s_i,w_i)$, with one scalar $s_i$ and one transverse vector $w_i$ per site. Require invariance under permutations of sites and simultaneous translation by a common pair, degree $x$ in the scalars and highest type $\nu$ in the transverse letters. Use $I_n(x,\nu)$ for the dimension and zero for $x<0$. There is no cap on a site's degree in this definition.

**Theorem 1.** Write $n=a-1$. There is an injection from the source increment space into $\mathcal I_n(x,\nu)$. Its image satisfies the following three conditions. When $m\ge a-1$ they are sufficient.

1. The degree at each site is at most $b$.
2. In $f(s,w+s v)$, where the $i$th shift is $s_i v$, the degree in the vector $v$ is at most $b$.
3. Write $f_b(t,u;s,w)$ for the homogeneous degree-$b$ part at one site, now called $(t,u)$. Here $(s,w)$ denotes the other $n-1$ sites. The following polynomial must be even under $v\mapsto-v$.
$$
                     f_b(1,v;\ s,w+s v/2).                       \tag{1}
$$

In particular $J^S=0$ if $B<b$. When $q\le b$ the second condition is automatic. For $m\ge a-1$ and $x+q<b$ we have
$$
                          J^S=I_n(x,\nu).                          \tag{2}
$$
We give the boundary formula in Section 3. The tests work on the actual polynomial, including when more than two sites have maximal degree.

## 2. Proof of the restriction theorem

The common highest generator of degree one is $Q=\prod_i X_i$ in $\mathcal S$ and $Q=[X^a]$ in $\mathcal T$. The highest subspace at $\lambda$ modulo its multiples of $Q$ has dimension $J^S$ or $J^T$, respectively. Indeed a highest multiple of $Q$ has a highest multiplier by cancellation in a domain.

When $m\ge a-1$, every highest class of that weight in the algebra modulo $Q$ has a highest lift. Take the raising operators into the first letter and keep their cohomology at type $(B,\nu)$ in the remaining letters. In the exact sequence of multiplication by $Q$ only first cohomology in degree $b-1$ could obstruct the lift. It vanishes by [the first cohomology bound](../polarized-quotient/Comparison.md#3-lifting-the-equations), since
$$
                (B+p)+B\le a(b-1)+1.
$$
That bound applies to either orientation after homogenizing all sites, with total degree $a(b-1)$. Taking highest vectors for the remaining letters is exact on the corresponding polynomial representations by complete reducibility.

Restrict a representative in the source to $X_1=0$. The kernel consists precisely of multiples of $Q$, since symmetry implies divisibility by all $X_i$. On the dense patch $y_1=c\ne0$, $X_i\ne0$ for $i\ge2$, the shear $Z\mapsto Z-yZ_1/c$ gives the formula
$$
 c^b\left(\prod_{i=2}^a X_i^b\right)
     f\left(\left(\frac{y_i}{X_i},
              \frac{Z_i-y_i Z_1/c}{X_i}\right)_{i=2}^a\right).       \tag{3}
$$
Thus $f$ is read off with the marked site equal to $(0,1,0)$ and the other sites equal to $(1,s_i,w_i)$. Its scalar degree is $B-b$, and the shears into $X$ give simultaneous translation invariance. Conversely (3) gives a polynomial exactly under conditions 1 and 2. To see necessity, first set $Z_1=0$ to test individual degrees, then set the other $X_i=1$ to test the pole in $c$. Sufficiency follows because the shift is linear at every remaining site. Formula (3) is invariant under the shears into $X$ and from $Z$ into $y$. In particular a shift of $y$ by a multiple of $X$ induces a common translation in both remaining coordinates. Highest type in $Z$ and the torus weights follow from the formula.

Permute (3) to prescribe the restrictions on all $X_i=0$. These restrictions come from a single class modulo $Q$ exactly when they agree in pairs. Indeed prescribe the coefficient of any monomial missing $X_i$ from that restriction. If it misses several such variables, agreement in pairs makes the prescription unambiguous. The prescription respects symmetry, and the resulting class is highest since the union is stable under the raising operators and the restrictions are highest there.

On the intersection $X_1=X_2=0$ use the marked site $(0,1,0)$, the other site $(0,t,u)$ and the remaining sites $(1,s_i,w_i)$. It suffices to test here with $t\ne0$, by homogeneity, the transverse shear and density. Comparison of the two prescriptions gives
$$
 f_b(t,u;s,w)=t^b f_b(1,-u/t;\ s,w-s u/t).
$$
Dividing by $t^b$, setting $v=u/t$, and translating the remaining $w$'s by $s v/2$ proves (1). The lift just proved finishes the characterization.

Finally the degree of $v$ in condition 2 is at most $q$, by horizontal Pieri on the $v$ factor. The same bound holds for the transverse degree of a single site. Thus $x+q<b$ makes the first two conditions automatic and the third vacuous. This proves (2). $\square$

## 3. The first boundary

Write $E_r$ for the sum-zero representation of the symmetric group on $r$ letters, with $E_0=0$. Put
$$
 C_r(\theta)=\dim\operatorname{Hom}_{\mathfrak S_r}
                     (\operatorname{sgn},\mathbf S_\theta E_r).
$$
At $r=0$ this is one for the empty partition and zero otherwise. Define the integers $R_r(\theta)$ by $R_{-1}=0$ and
$$
 R_r=C_r-R_{r-1}-{\bf1}_{r\ge2,\ \theta=(1^{r-1})}.               \tag{4}
$$
The term for a column matters in the recursion even when the final value of $r$ is larger than that column.

**Theorem 2.** Suppose $B+q=2b$, equivalently $x+q=b$. Then $x\ge0$ since $B\ge q$. Put $\tau=(\nu_2,\nu_3,\ldots)$ and let
$$
 \theta=(q-\nu_{n-1},\ldots,q-\nu_1),
$$
dropping zero parts. The codimension of the space given by conditions 1–3 inside $\mathcal I_n(x,\nu)$ is
$$
 \boxed{\quad
 c=\begin{cases}
       0,&q\text{ even},\\
       I_{n-1}(0,\tau),&q\text{ odd and }x>0,\\
       R_{n-1}(\theta),&q\text{ odd and }x=0.
    \end{cases}\quad}                                           \tag{5}
$$
In particular $J^S=I_n(x,\nu)-c$ for $m\ge a-1$, and the right side is an upper bound otherwise.

**Proof.** Only condition 3 can matter. The term of degree $b$ at a given site uses all $x$ scalar letters and $q$ transverse letters at that site. Thus it has the form $t^x P(u;w)$ with $P$ homogeneous of degree $q$ in $u$. Substituting $w+s v/2$ for $w$ with $u=v$ adds only terms of $v$-degree greater than $q$, which vanish by Pieri. Condition 3 is automatic for even $q$ and requires the top projection to vanish for odd $q$.

It remains to compute its rank for odd $q$. Give $E_n$ its real Euclidean metric and complexify, and put $l_i=e_i-\mathbf1/n$, $H_i=E_n\cap e_i^\perp$. Thus $E_n=\mathbb C l_i\oplus H_i$ and $H_i$ is the centered space on the other $n-1$ sites. By separating the means and using Cauchy's formula, our space identifies with
$$
         \left(\operatorname{Sym}^x E_n\otimes
                          \mathbf S_\nu E_n\right)^{\mathfrak S_n}.
$$
The projection reads the term using $l_i$ with weights $x$ and $q$ in the two factors. Indeed varying just the $i$th original input varies its centered component along $l_i$, and the projection onto $H_i$ centers the complementary inputs. The top component in the second factor is $l_i^q\otimes\mathbf S_\tau H_i$ by branching. Removing a horizontal strip of length $q$ removes one box per column.

More explicitly use the equivariant identification
$$
               \mathbf S_\nu E_n =
            (\det E_n)^q\otimes\mathbf S_\theta E_n^* .
$$
Under it that top component is precisely the determinant twist of $\mathbf S_\theta H_i^*$, extended by zero in the $l_i$ direction. Take invariant Hermitian products induced from the ones on the centered spaces. Up to invertible identifications the adjoint of the coefficient projection is inclusion of the stabilizer invariants followed by permutation averaging. Its domain has dimension $I_{n-1}(0,\tau)=C_{n-1}(\theta)$. The determinant twist restricts to sign.

For $x\ge1$ this adjoint is injective. Write a relation resulting from averaging as
$$
                           \sum_i l_i^x\otimes T_i=0,              \tag{6}
$$
where the $T_i$ are translates in the twisted spaces just described. For $x\ge2$ the powers $l_i^x$ are independent. Their normalized Gram matrix has diagonal one and all other entries $(-1/(n-1))^x$, so it is nonsingular for $n\ge3$. For $x=1$ the only scalar relation is the sum, so all $T_i$ are equal. If $\theta\ne\varnothing$ their common intersection is zero. In a tensor realization each covariant tensor would vanish on insertion of $l_i$ into its first slot for every $i$, and these vectors span. When $\theta$ is empty the stabilizer acts by sign and has no fixed vectors since $n-1\ge2$. This proves the second line of (5).

For $x=0$ the adjoint is, after removing the determinant lines, alternating extension from the $n-1$ complementary sites to $n$ sites. In the polynomial realization it inserts the constant $1$ as a new factor and alternates over all sites. Centering the $n-1$ complementary inputs is consistent with this description because the polynomial is invariant under common translation. Its rank is $R_{n-1}(\theta)$ by the lemma below. $\square$

## 4. Alternating extension

**Lemma.** On translation-invariant alternating polynomials on $r$ sites the operation of adjoining one constant site and alternating has rank $R_r(\theta)$ on highest vectors of type $\theta$.

Let $W$ be an alphabet containing enough letters for $\theta$, $P=\operatorname{Sym}W$, $M_r=\bigwedge^r P$, and $d:M_r\to M_{r+1}$ be exterior multiplication by $1\in P$. This complex is exact by splitting $P=\mathbb C1\oplus P_{>0}$. Set $U_r=\ker(d:M_r\to M_{r+1})$. Thus $U_1=\mathbb C1$ and
$$
        0\longrightarrow U_r\longrightarrow M_r
                 \xrightarrow{\ d\ } U_{r+1}\longrightarrow0
$$
is exact. Common translations commute with $d$.

Write $H^k$ for cohomology of the simultaneous derivatives, with cochains $M\otimes\bigwedge^k W$ and the usual exterior differential. For $r\ge1$, split off the vector mean of the sites. Permutations fix it, and $M_r$ is the product of the centered alternating space and the polynomial ring on the mean. Therefore $H^k(M_r)=0$ for $k>0$ by polynomial de Rham exactness, or by contraction with the Euler field on the mean. The degree-zero cohomology has multiplicities $C_r$ by Cauchy's formula.

At $r=0,1$ the complex of translation invariants is exact. At $r\ge2$ its cohomology is
$$
 H^0(U_r)/d H^0(M_{r-1})\simeq H^1(U_{r-1})
               \simeq H^{r-1}(U_1)=\bigwedge^{r-1} W
$$
by the long exact sequences. Subtracting the dimensions of the incoming image and this cohomology from the dimension of the invariant space gives exactly (4). $\square$

For example $a=6$, $b=7$, $\lambda=(21,7,7,7)$ has $\theta=(7,7)$. The unrestricted dimension and the dimension at one marked site are both two, but the correction is only one. Thus $J^S=1$.

## 5. The gap correction and the entire row B equal to b

Let $D_f$ be the dimension given by conditions 1–3 in Theorem 1. For all first gaps one has
$$
            J^S=D_f-[s_{(B-1,A-a+1,\nu)}]h_a[h_{b-1}].           \tag{7}
$$
Indeed use the long exact sequence on strictly upper triangular Lie algebra cohomology for multiplication by $Q$. By the full flag version of [Kostant's theorem, §4.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11), degree one in an irreducible of highest weight $\gamma$ contributes the weights $s_i(\gamma+\delta)-\delta$ once each, for simple transpositions $s_i$ and $\delta=(\dim V-1,\ldots,0)$. In degree $b$ this cohomology vanishes at the dominant output label. In degree $b-1$ at $(A-a,B,\nu)$ the only possible transposition is the first one, giving exactly the term in (7). The corresponding rule in $\mathcal T$ uses $h_{b-1}[h_a]$. In particular a smaller gap need not cause any loss.

For $B=b$ the answer can be stated without any plethysm correction. Let
$$
                  \sigma=(b-\nu_{a-2},\ldots,b-\nu_1).
$$
Drop zeros. Then
$$
 J^S=\begin{cases}
      I_{a-1}(0,\nu),&b\text{ even},\\
      R_{a-1}(\sigma),&b\text{ odd}.
     \end{cases}                                                \tag{8}
$$
To see this, dehomogenize the original $a$ sites with $X_i=1$. As in [the centered model](../polarized-quotient/Comparison.md#1-two-increasing-bounds), the raising conditions into $X$ give translation invariance. The type in the other letters is $\rho=(b,\nu)$. Every such centered invariant satisfies the cap $b$ by Pieri, and the kernel of projection to degree $b$ at a chosen site consists exactly of those with cap $b-1$. The difference $J^S$ is the rank of this projection, including when the smaller shape is illegal.

Repeat the top projection of Section 3 with $a$ sites, no scalar factor, and transverse type $\rho$. Complementing it inside $b^{a-1}$ gives $\sigma$. For odd $b$ we just proved (8) by alternating extension. For even $b$ the adjoint inserts the constant in an ordinary symmetric algebra. This is injective since the algebra is a domain. Its domain dimension before complementation is $I_{a-1}(0,\nu)$.

In particular if $q<b$ then $\sigma$ has length $a-2$. In the odd case $C_{a-2}(\sigma)=0$, so the incoming rank in (4) vanishes. The only possible loss from $I_{a-1}(0,\nu)$ is then one, occurring exactly for odd $b$ and $\nu=((b-1)^{a-2})$. If $q=b$ the correction term of (7) is always zero, since its first row is shorter than $q$.

## 6. A dimension obstruction on the other side

Suppose $x\ge0$. Let $\mathcal I_{r,c}(x,\nu)$ denote the space of Section 1 with the extra requirement of degree at most $c$ at each site. In the target orientation differentiate once in $y$ at each of the $b$ sites and set all $X_i=1$. This defines a map
$$
         \{\text{highest vectors in }\mathcal T_b
             \text{ of weight }\lambda\}/
             \{\text{highest multiples of }Q\}
                    \ \longrightarrow\ \mathcal I_{b,a-1}(x,\nu).
$$
Indeed the derivatives commute with the shears into $X$ and the transverse raises, preserve permutation symmetry in product, and annihilate every multiple of $[X^a]$. The dimensions on the right are
$$
   \dim\mathcal I_{r,c}(x,\nu)=
    \sum_{\rho/\nu\text{ horizontal of size }x}
       [s_{(rc-x-p,\rho)}]h_r[h_c]
$$
by homogenization with $X$, followed by branching off the scalar $y$. Illegal labels again count as zero.

If $x+q<b$, $\mathcal I_{a-1,b}(x,\nu)$ is unrestricted. Thus the ordinary conjecture for $(a-1,b)$, when $b\ge a$, would give
$$
 J^S\le I_{a-1}(x,\nu)\le\dim\mathcal I_{b,a-1}(x,\nu).
$$
Surjectivity of the displayed derivative would finish the increment comparison. This is too strong even for $b>a$ and $m\ge a-1$.

| $a,b$ | $\lambda$ | $J^S$ | $\dim\mathcal I_{b,a-1}(x,\nu)$ | $J^T$ |
|---|---|---:|---:|---:|
| $5,5$ | $(13,6,3,3)$ | 1 | 2 | 1 |
| $5,6$ | $(14,8,3,3,2)$ | 0 | 4 | 3 |
| $6,6$ | $(18,7,4,3,2,2)$ | 1 | 5 | 2 |
| $6,7$ | $(22,10,3,3,2,2)$ | 1 | 16 | 15 |

The [calculation](obstruction.py) uses the Pieri sum above and integer Schur multiplicities by the Newton recurrence. All four labels have $J^T\ge J^S$. The dimension loss concerns only the proposed surjection.
