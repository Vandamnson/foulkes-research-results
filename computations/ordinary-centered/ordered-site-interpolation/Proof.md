# Recovering a permutation character after ordering sites

Research draft, 1 January 2027. Work over the complex numbers. Independent review and formal verification are pending.

## 1. The comparison

On $n\sim a$ sites use positive letters $X$ and negative letters $Y$ with the site action defining on $X$ and contragredient on $Y$. We use [mixed harmonic multiplicities](../harmonic-restoration/Proof.md#1-statement) $H_n^\epsilon(\rho,\tau;d)$. These count row highest vectors of types $\rho,\tau$ at signed degree $d$ at each site, with trivial or sign character $\epsilon$ on the sites and killed by all contractions
$$
                    \sum_{l=1}^n\partial_{X_{il}}\partial_{Y_{jl}} .
$$
Write $H_{n;s}^\epsilon$ for the same dimension with the permutation character required only on the last $n-s$ sites. The first $s$ sites are called ordered. All degrees, including $d$, are integers. The norm is from the factorial monomial inner product.

Fix $\kappa\ge0,\ \eta>0$ with $\kappa+6\eta<1$. Choose a fixed integer $H>1+1/\eta$. Assume that
$$
 \begin{gathered}
       1\le s\le a^\kappa,\quad 1\le j\le a^\eta,\qquad
          L=\lceil a^\eta\rceil,\quad D=a^{\kappa+6\eta},\\
 |\rho|+|\tau|\le a^{1+o(1)},\qquad
           n-\ell(\rho)-\ell(\tau)\ge a^{1-o(1)},\qquad
                           |\rho|-|\tau|=nd .
 \end{gathered}                                                       \tag{1}
$$
Take $j$ within the negative row alphabet, enlarging by zeros if needed, and use at least $H$ positive rows. Let $\alpha,\beta$ be partitions with
$$
 \alpha\supseteq\rho,\qquad \beta\supseteq\tau,\qquad
 \alpha_i-\rho_i\ge D\quad(i\le H),\qquad
                         \beta_j-\tau_j\ge D.                          \tag{2}
$$

**Theorem.** For all sufficiently large $a$, if $H_{n;s}^\epsilon(\rho,\tau;d)>0$, there are partitions $A\subseteq\alpha,\ B\subseteq\beta$ with
$$
 \begin{split}
      |A|-|\rho|&=|B|-|\tau|=2sL,\\
      H_n^\epsilon(A,B;d)
             &\ge \exp(-a^{\kappa+4\eta})\,H_{n;s}^\epsilon(\rho,\tau;d).
 \end{split}                                                         \tag{3}
$$
In addition $A_{>H}=\rho_{>H}$, and
$$
                     \tau_i\ge B_i\ge\tau_{i+1}\quad(i>j).
$$
The upper margins in (2) for $A_i,\ B_j$ are at least $D/2$. In particular, the only extra deletions below the selected rows can form at most one horizontal strip. There is no lower bound on the gaps immediately above or below the $j$-th negative part.

A use of this result is to recover symmetry following a [bound on occupations](../site-occupation-bounds/Proof.md#1-a-small-number-of-ordered-sites). It trades ordering for a change of the two partitions. Applying it to the ordinary Foulkes comparison requires room for the changes, as well as a multiplicity gain that covers the cost. The unrestricted conjecture remains open here.

## 2. Making room at the ordered sites

Write $F$ for the starting highest space and $M=|\rho|+|\tau|$. Use ranks $\max(H,\ell(\rho))$ and $\max(j,\ell(\tau))$. For every site $l$ let $K_l$ count the two degrees added together. Pair each ordered site $o$ with a different receiving site $r$ chosen from the last $n-s$. On unit vectors of $F$ the expectation of the sum of $K_r$ over the chosen receivers is at most $sM/(n-s)$ by the permutation character.

Apply the [two-site transfer](Pairs.md#1-statement) in every pair with step $L$. Keep a separate two-dimensional record of the output at each pair. In output $0$ prescribe an increase $k_l=L$ of the negative degree at each site of the pair. In output $1$ prescribe $k_o=0,\ k_r=2L$. These increases will give signed degree $d-L$ at all $2s$ sites. Record spaces have trivial row and site action on the unpaired sites.

The product of the transfers is isometric. Since the other pairs act isometrically, (1) of the two-site estimate shows that, in the resulting vector and averaging over the records, the expected sum of $K_l$ over the sites with $k_l>0$ is at most
$$
       C(L+1)^2\log^2(2+M)\,s(1+M/(n-s))
                            \le a^{\kappa+2\eta+o(1)}.                 \tag{4}
$$
All row equations and all contractions still vanish. The character on the last $n-2s$ sites is unchanged.

## 3. A shift with a two-dimensional record

Put $y=Y_j$. For every prescribed increase $k=k_l>0$ choose real unit vectors $v_t$ in a plane, for integers $t\ge0$, with consecutive inner products
$$
                   \langle v_{t-1},v_t\rangle=\sqrt{t/(t+k)}
                  \qquad(t\ge1).
$$
They exist by successive rotations. Use the isometry on normalized monomials
$$
                         U|t\rangle=|t+k\rangle\otimes v_t
$$
in the $y$ letter, with a separate record per site. Take the identity at $k=0$. With derivatives and multiplications acting only in the polynomial factor,
$$
        U^*\partial_y U=\partial_y,\qquad U^* y U=y .
$$
For both operators the squared norm discarded on compression is exactly $k$ times the input squared norm. Indeed their original squared norms at $t$ are $t,t+1$, and after the shift they are $t+k,t+k+1$. These forms are diagonal in $t$.

Apply all the shifts in each record of Section 2. The resulting space $G$, including the records, has dimension $\dim F$. All vectors have the same row weights $\rho$ and $w=\tau+K e_j$ where $K=2sL$ and $e_j$ is the unit vector. They are highest on $X$ and on the $Y$ alphabet with $y$ deleted, in its original order. All contractions with a negative letter other than $y$ vanish. For each sum of one-site operators the components discarded by compression at distinct sites are orthogonal, since they leave the image of the isometry in just one factor. Its compressed value here is the corresponding original operator. In particular it vanishes for all positive roots and contractions under consideration.

For the contractions involving $y$, sum the discarded squared norms over the positive letters. At a site this costs $k_l$ times its positive degree. A raise from $y$ into the earlier letters costs in total $k_l$ times their degree plus $k_l(j-1)$, and the raises from later letters into $y$ cost $k_l$ times the later degree. Thus (4) bounds the sum of the expectations on each unit vector of $G$ by
$$
 \mathbb E\left[
    \sum_{i,l}\left|\sum_p\partial_{X_{ip}}\partial_{Y_{lp}}\right|^2
                     +\sum_{i<l} E_{il}^* E_{il}\right]
                    \le a^{\kappa+3\eta+o(1)} .                       \tag{5}
$$
Here $E_{il}$ on $Y$ moves letter $l$ to $i$, and $|T|^2$ for an operator means $T^*T$. This step uses no bound on any individual monomial.

## 4. Projecting without crossing a tight boundary

Use the [contraction and row Casimir formulas](../harmonic-restoration/Cross.md#2-site-types-and-the-contraction-casimir). Each nonharmonic component costs at least $n+2-\max(H,\ell(\rho))-\max(j,\ell(\tau))\ge a^{1-o(1)}$ in (5), so harmonic projection retains squared norm $1-o(1)$. It commutes with the row operations, signed degrees and site permutations. Use the same bound (5) for the row terms on the projected vectors before renormalization.

We record a consequence for any full alphabet or final segment containing $y$. Its weight $w'$ is a partition $v$ with $K$ added at one coordinate. On a type $\gamma$ of this segment at this weight, the sum of squared positive roots within the segment is the scalar
$$
             \tfrac12\|\gamma-w'\|_2^2+
                 \sum_{i=1}^{r-1}(w'_i-w'_{i+1}+1)e_i,\qquad
                e_i=\sum_{l\le i}(\gamma_l-w'_l)\ge0,                \tag{6}
$$
where $r$ is the segment length. This follows by expanding half the difference of the Casimirs evaluated at $\gamma,w'$. The prefix inequalities follow from dominance over the sorted weight. Only the term just before the changed coordinate can have a negative coefficient, and its contribution is bounded below by $-K\sqrt j\|\gamma-w'\|_2$. Hence a scalar at most $R=a^{\kappa+4\eta}$ implies
$$
           \|\gamma-w'\|_2\le 2K\sqrt j+\sqrt{2R},
       \qquad \|\gamma-v\|_\infty=o(D/j).                              \tag{7}
$$
The last estimate uses $K=2sL$ and (1).

Choose $0\le l<j$ with a separating interval of length $D/(4j)$ between consecutive parts $\tau_l,\tau_{l+1}$ within
$$
                         [\beta_j-D/2,\ \beta_j-D/4],
$$
using $\tau_0=+\infty$. Indeed at most $j-1$ parts lie inside, and $\tau_j\le\beta_j-D$. In particular $\tau_{l+1}\le\beta_j-D/4$.

Use the nested decompositions for the full negative alphabet and the two segments ending and starting at this cut. Keep the full and final-segment scalars in (6) at most $R$, and the sum of the squared raises across the cut at most $R$. For $l=0$ use only the full scalar. These operators commute, since at fixed weights they are linear combinations of the nested Casimirs and weight terms. Each has expectation bounded by (5). Thus their joint good projection after harmonic projection has rank at least $\dim F/2$ by Markov's inequality on unit vectors.

The first segment is highest with type $\tau_{\le l}$ on the original projected space. On a good component the first part of the final segment type is at most $\tau_{l+1}+o(D/j)$ by (7). If $l>0$ the [crossing estimate](../harmonic-restoration/Cross.md#3-finding-good-site-types) now costs at least $D/(5j)$ for each box of excess at the first segment. Since $R=o(D/j)$ there is zero excess. Thus the full negative type $B$ has first $l$ rows exactly $\tau_{\le l}$. Rows $l<i\le j$ satisfy $B_i\le \tau_i+o(D/j)\le\beta_j$ by the full estimate (7), and $B_j\le\beta_j-D/2$.

Now retain **whole** full negative types with a good component. This only increases the projected rank and preserves the highest conditions on the alphabet obtained by deleting $y$, since full type projections commute with that subgroup. Interlacing with its unchanged type gives
$$
                          \tau_i\ge B_i\ge\tau_{i+1}\qquad(i>j).
$$
This proves $B\subseteq\beta$.

There are at most $\exp(a^{\kappa+2.5\eta+o(1)})$ possible full types here. Indeed record the first $j$ entries and then the removed cells in the tail, whose number is $e_j\le\sqrt j(2K\sqrt j+\sqrt{2R})$ from (7) applied to (6) in the full alphabet, using $e_j=0$ if $j$ is its length. The bound follows since the sizes are polynomial. Restriction to the alphabet missing $y$ is multiplicity free, and the positive type remains $\rho$ with its highest condition. The combined dimension of the records is at most $2^{3s}$. Consequently for some $B$ one obtains a harmonic highest space $F_1$ of types $\rho,B$ at signed degree $d-L$ on the first $2s$ sites and $d$ on the remainder, with the required character on the latter, of dimension
$$
                         \dim F_1\ge \exp(-a^{\kappa+3\eta})\dim F .
$$
This dimension count uses that the row group action commutes with the site conditions, so each copy of a row type contains its full highest line.

## 5. Interpolation at the sites

Multiply a vector in $F_1$ by an arbitrary product of homogeneous polynomials of degree $L$ in the first $H$ positive letters, one factor on each of the first $2s$ sites. Project to the required permutation character on all $n$ sites, then project to harmonic polynomials. This restores signed degree $d$ everywhere. The family of these maps is jointly injective.

To prove injectivity, evaluate on the full-rank locus
$$
                              X Y^{\mathsf t}=0 .
$$
Row ranks fit by (1). This locus is one orbit of the general linear group on sites. A nonzero harmonic highest polynomial in the two row types cannot vanish identically on it. Indeed on the highest space of fixed types before imposing site conditions the harmonic representation is the irreducible Cartan summand by [mixed Cauchy and the contraction Casimir](../harmonic-restoration/Cross.md#2-site-types-and-the-contraction-casimir). A product of highest minors on disjoint sets of positive and negative sites is harmonic and nonzero on a coordinate point of this orbit. Thus restriction has zero kernel on that highest space. Also the orthogonal complement of harmonic polynomials vanishes on this locus, since it is the sum of images of the contraction adjoints, which multiply by the entries of $XY^{\mathsf t}$.

At a generic point the $n$ evaluations on the degree-$L$ forms in the first $H$ positive coordinates are independent. The dimension $\binom{L+H-1}{H-1}$ exceeds $n$ by the choice of $H$. The pure powers span the dual, so one can choose $n$ independent evaluations, and independence is open. The positive matrix may be taken generic and completed to full ranks in the annihilator. Hence for a given nonzero $f\in F_1$ we can choose such a point with $f\ne0$ by irreducibility. At that point choose each multiplier with value one at its specified site and zero at all other sites. The character projection leaves just the permutations fixing the first $2s$ sites individually. Their terms agree because $f$ already has the character on the remaining sites. Harmonic projection leaves the value unchanged. This gives joint injectivity, including for the sign character.

It is enough to record $\binom{L+H-1}{H-1}^{2s}$ choices of product on a basis. Their images remain highest on $Y$ of type $B$. On $X$ the images are still highest after the first $H$ rows and killed by raises from those rows to the first $H$. Decompose on the first $H$ letters. A highest vector there is then full highest, so every type $A$ has $A_{>H}=\rho_{>H}$. Also $A\supseteq\rho$ and $|A|-|\rho|=K$ by Pieri, since the product uses $K$ extra letters. Hence $A\subseteq\alpha$ with the claimed margins. Counting the high types and their dimensions costs a polynomial for fixed $H$ by the dimension formula. Including the multiplier choices, the further logarithmic cost is $O_H((1+s)\log a)$. This proves (3). $\square$
