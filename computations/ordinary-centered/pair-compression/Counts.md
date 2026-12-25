# Saving sites at the lower reference width

Companion to [the main proof](Proof.md). We work in its model with $r\ge2$ fixed, $d\ge\max(5,r+1)$ fixed or tending to infinity with $d=O(\log a)$, $J=O(a)$, $E=o(a)$. We use $h=\tau_1$ and $H=\sum_{i>3}\tau_i$, with
$$
                           U=\max(0,\min(J-2h,H)).
$$
At a type $(i,j)$ in core dimension $t=r,d$ the core degree and dimension are
$$
     p_t=t-2+i-j,\qquad D_{t,i,j}=\binom{p_t+t-1}{t-1}.
$$
We use nonnegative degrees only. The alphabet factor is $Z_{ij}=\operatorname{Sym}^jW\otimes\bigwedge^iY$. A color is one core basis coordinate at a type. Empty variables are pure degree-zero sites. All other sites are residual. The parity is $i\bmod 2$.

Let $N$ be the free residual dimension on the source summed over counts up to $a$, keeping highest types $\tau,\beta$ and no auxiliary. The following result is about a rank after restricting coordinates in the target. Put $B_*=\lceil a^{3/4}\rceil$.

* For fixed $d$, set all pure powers of the core letters on pure residual sites to zero. At $(0,1)$ delete $x_i^{d-3}$ for each core letter $x_i$, and at $(1,1)$ delete $x_1^{d-2}$. All deletions leave the other alphabets free.
* For $d\to\infty$, delete the residual monomials using at most $d/4$ different core letters.

**Counting lemma.** At fixed $d$ for each fixed $\epsilon>0$, take the full span of core types of spread at most $\epsilon a$ in the target free residual space at the two highest types. For growing $d$ a uniform spread bound $o(a)$ suffices. In both cases impose the following conditions on the bidegrees and counts.
$$
 \begin{gathered}
    i\le\max(B_*,2E),\qquad i\le B_* \text{ at pure sites},\qquad
      p_r\ge0,\\
              n\le J/2-U/6+C_r(E+1) .                             \tag{1}
 \end{gathered}
$$
The dimension after restriction, summed over these residual counts $n$, is at least $c_0N$. Here $C_r$ depends only on $r$ and $c_0>0$ may also depend on $\epsilon,d$ in the fixed case.

## 1. Availability of colors

Write $D=D_{d,i,j}$, $p=p_d$. The old color count is at most $D/3$. Indeed using dimension $d-1$ and degree $p-1$ gives ratio
$$
         \frac{p(d-1)}{(p+d-1)(p+d-2)}\le 1/3
$$
by $4p(d-1)\le(p+d-1)^2$ and $p+d-1\ge5$. In the fixed case the pure and $(1,1)$ deletions leave room for all old colors. At $(0,1)$, $p=d-3\ge2$, so $D\ge\binom{d+1}2$ suffices. This includes $r=3$ where the old factor has degree zero. At $r=2$ there is no old $(0,1)$.

In growing dimension at least $0.3D$ colors are retained uniformly for large $d$. Indeed $p\ge d-r$, and expected support of a uniform degree-$p$ monomial is $dp/(p+d-1)$, by counting the monomials omitting one letter. This is at least $0.49d$ eventually. The old ratio tends uniformly to zero by the successive dimension ratios above. Also $D$ grows at least exponentially in $d$.

At the pure pair type let $A=D_{r,2,0}=\binom{2r-1}{r-1}$. We will use $7A-9$ extra colors at the pure type $i=4$. In fixed dimension these fit since
$$
           \binom{2d+1}{d-1}-d\ge\binom{2r+1}{r-1}+7A-9.           \tag{2}
$$
It suffices to check $r=d-1$ at each $d$. For $r=4$ this reads $325\ge84+236$. For $r\ge5$ the difference of the two binomials divided by $A$ is
$$
       \frac{4(2r+3)(2r+1)}{(r+2)(r+3)}
             -\frac{2r(2r+1)}{(r+1)(r+2)}\ \ge\ 15/2 .
$$
After clearing denominators the numerator with denominator $2(r+1)(r+2)(r+3)$ is $9x^3+113x^2+366x+64$ for the difference from $15/2$, with $x=r-5$. Since $A/2\ge r+1$ for $r\ge5$, (2) follows. The growing case follows from uniform growth at fixed $r$.

Choose also one even $k\ge6$ depending only on $r$, large enough that at pure type $i=k$ there are at least $D_{r,k,0}+D_1(D_1+4)$ retained colors, where $D_1=D_{r,1,0}$. This holds by polynomial growth in $k$ at the least allowed $d$ and monotonicity of the mixed monomial count.

## 2. Changing the free counts

First use [the pair filtration](Pairs.md#3-a-multiplicity-preserving-estimate) on the source pure pairs, with the above $A$. Embed its quotient factors back into the old pair colors. Use (2) to record the fourth powers on separate colors, taking account of all other factors by tensoring. In each resulting term, $m$ pure pairs remain and
$$
                    U\le J-2m+2C_A                                \tag{3}
$$
by (4) of that argument. This inequality concerns only the row type and the pair count. The original pair count is recovered from $m$ and the number of new fourth powers. Thus the sum over all layers and pair counts requires no loss.

Apply the [two other changes of counts](../packed-rows/Counts.md#2-recording-many-linear-sites). We detail the estimates here. The other alphabets and all factors from the pair filtration stay in place.

1. Separate the pure linear sites. By exterior Cauchy their label $\nu=(u_1,\ldots,u_{D_1})$ contributes $\mathbb S_{\nu'}Y$ with multiplicity at most $\prod(1+u_i)^{D_1}$. Use the highest constituent in the product of the $\bigwedge^{u_i}Y$. For $u_i=kq_i+t_i$, $0\le t_i<k$, exterior multiplication gives an equivariant inclusion of this wedge into $\operatorname{Sym}^{q_i}(\bigwedge^kY)\otimes\bigwedge^{t_i}Y$ by splitting the surjection in the other direction. The degree-$k$ pieces commute. Give each index its own $D_1+4$ colors at $k$ and a separate pure linear color for the remainder. This is possible by Section 1. Cauchy gives the first factor with multiplicity $\binom{q_i+D_1+3}{D_1+3}\ge c_r(1+u_i)^{D_1+3}$. The gain compared to the old multiplicity pays for summing over $\nu$, since the reciprocals $\prod_i(1+u_i)^{-3}$ are summable. Fewer than $kD_1$ pure linear sites remain.
2. On any list of $l$ old sites with $i>B_*$ and $j\le i/2$, use the [separate-color construction](../packed-rows/Counts.md#3-splitting-a-large-exterior-power). With $K=12r+24$, each site is split evenly in each letter count into $K\lceil i/B_*\rceil$ pieces. Each has $i'\le B_*$, $i'-j'\ge B_*/(9K)$ and $j'\le 2i'/3$ eventually. The product map on the $Z$ factors is onto by monomials, and an ordered tensor contains the old signed powers. For each piece take $\lfloor a^{r/2}\rfloor$ distinct colors, disjoint from all other pieces and unchanged variables of the same type. Indeed there are $O_r(a^{1/4})$ pieces in total, the available dimension is at least $c_r B_*^r$ by dimension $r+1$, and $r/2+1/4<3r/4$. At fixed $d$ the old-to-full ratio at these types tends to zero since $p\to\infty$. The degrees $i'$ exceed $k$ eventually. Compared to each old core dimension $O_r(a^{r-1})$ the gain per old site is at least $a^5$. The reciprocal gains pay for summing over at most $(C_r a^2)^l$ lists. An unchanged site with $i>B_*$ has $i<2j\le 2E$.

For each fixed linear label and list, all unchanged colors and all reserved sets are disjoint at a given type. Their product is the tensor product of the indicated free factors, using a fixed order on the exterior variables. The preceding bounds apply after taking both highest types, since all maps used in these comparisons respect both alphabets. One may sum the numerical bounds using the reciprocal gains without requiring simultaneous injections for different lists and linear labels.

These operations introduce no new pairs. Let $D_*=J-2m$. Every pure site outside the $m$ pairs and the bounded number of linear sites has degree $i\ge3$, hence $i\le3(i-2)$. Nonpure sites number at most $E$ and satisfy $i\le3(i-2)+6$. Consequently
$$
                 D_*\le 3(J-2n)+6E+4kD_1 .
$$
Together with (3) this proves (1). We have obtained a restricted free dimension of at least a constant times $N$, before any spread projection.

## 3. Keeping the rank at small spread

Use matrix Cauchy at each type and count as in [the spread argument](../packed-rows/Counts.md#5-small-spread-before-restriction). Use the whole available coordinate subspace of Section 1, so restrictions are Schur projections in distinct Cauchy summands. Arbitrary color sets used in Section 2 need no invariance. The two alphabet highest spaces appear as multiplicity factors.

In growing dimension apply [the compressed trace estimate](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction) simultaneously. Write $n_{ij}$ for the counts. We have
$$
   \sum n_{ij}p=O(da),\qquad
   \sum n_{ij}p(p+d)=O(d^2 a+J\max(B_*,2E))=o(a^2).
$$
The sum of $n_{ij}^2 p(p+d)$ divided termwise by the surviving dimensions is $o(a^2)$ by their exponential lower bound and $p\ge d-r$. The trace estimate therefore retains at least half the restricted rank at spread $o(a)$.

In fixed dimension use the same estimate on $p\ge I$ for a large constant $I$. There the surviving dimension is at least $D-d$. The mean Casimir is bounded by $o(a^2)+O_d(a^2/\binom{I+d-1}{d-1})$, by $\max p=o(a)$ and $\sum n_{ij}p=O_d(a)$. Choose $I$ so large that spread $\epsilon a/3$ retains half the restricted rank of this part. The remaining nonpure factors and pure linear factors have degree $O_{d,I,r}(E+1)=o(a)$.

For the finitely many remaining pure degrees we must allow **all** mixed monomials, in particular at $i=4$. Let $p\ge d$ and let $M$ be their span of dimension $D-d$. We claim there is a balanced plane of each dimension $1\le h\le D-d$ in the dual mixed space, with the metric from the full symmetric power.

Cyclic permutation of the $d$ letters gives full orbits on at least half the mixed monomials. Indeed the [short-period bound](../full-rows/Spread.md#2-fixed-dimension-and-bounded-pure-degrees) is
$$
     \lfloor d/2\rfloor
      \binom{\lfloor p/2\rfloor+\lfloor d/2\rfloor-1}{\lfloor d/2\rfloor-1}
            \le D/3 .
$$
Splitting the letters and degree into lower and upper halves gives the inequality since the complementary binomial is at least $3d/2$ for $p\ge d\ge5$. Also $D\ge3d$, giving the asserted count after removing the $d$ pure powers. For $h\le(D-d)/2$ reserve the full orbit of $(p-2,2,0,\ldots,0)$. Write $h=ud+v$ with $1\le v\le d$. Take $u$ other full orbits and $v$ orthonormal Fourier vectors on the reserved orbit. This plane is balanced by the equal diagonal traces and zero off-diagonal traces, since distinct reserved monomials differ by more than one replacement. The full mixed space itself is balanced by symmetry. For larger $h$ take orthogonal complements **inside the mixed space**, using additivity of the compressed trace and allowing the zero plane.

By [the balanced-plane criterion](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) each height thus admits a core invariant rectangular polynomial nonzero on a mixed frame. Take common degrees by powers. From each column count $b_h$ in the Cauchy label remove $w\lfloor(1-q)b_h/w\rfloor$ with common step $w$ and fixed small $q>0$. The [successive-difference proof](../full-rows/Spread.md#2-fixed-dimension-and-bounded-pure-degrees) now applies after restriction. Multiplication by the rectangular polynomials in the matrix domain stays injective on the mixed coordinates. The retained rank there is at least $q^{D(D-1)/2}$ times the full restricted dimension by Weyl dimension. The spread before restriction is at most $p(q n_{ij}+O_{d,I}(1))$ at that type. Choosing $q$ sufficiently small costs at most $\epsilon a/3$ over this finite set with a positive fixed dimension fraction. This proves the counting lemma. $\square$
