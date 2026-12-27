# Evaluating symmetric powers at the first coordinates

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. The arguments here and the earlier drafts they use await independent review and formal verification.

## 1. Result

For $1\le a\le b$, $\lambda\vdash ab$, put
$$
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
    M=\sum_i(\lambda_i-b)_+,\qquad d=b-a+1.
$$

**Theorem.** For all sufficiently large $b$ of either parity, uniformly in $a$,
$$
       \boxed{\quad M\le\left(\frac54+\frac1{4000}\right)b
                     \quad\Longrightarrow\quad S\le T .\quad}                 \tag{1}
$$
For $a<b$ explicit sufficient widths are $b\ge10^{12}d^4$ at odd width and $b\ge10^{17}d^6$ at even width. The passage to all gaps uses asymptotic interpolation, with no numerical onset independent of the gap. The [even-width estimate](../even-saving/Proof.md) still has a larger limiting coefficient there. The unrestricted conjecture remains open in this work.

We use [the two-column construction](../uniform-quarter/Proof.md), here called the previous proof. There are two changes. A highest vector can be recovered by evaluating two symmetric powers at their first coordinates. The remaining factors then give a bound on the **sum** of the tail lengths by exterior Cauchy. This permits a smaller set of auxiliary degrees in the construction of the target. All references to numbered equations of the previous proof refer to that file.

At odd width assume $a<b$, length at most $a$ and $e=\lambda_a<13(d-1)$, padding by zeros. Put $g=\sum_{i<a}(b-\lambda_i)_+$ and $c=b+1$. Write $\ell,r$ for the numbers of the first $a-1$ parts strictly below and strictly above $c$ respectively. Put
$$
 D=2g+d-e-\ell,\quad J=D+\ell-r,\quad f=b-d-\ell-r,\quad
                       E=20000d^4+224d\sqrt{2D}.
$$
We may assume $S>0$, hence $D\ge0$ and $J\ge D/2$ by [the source count](../uniform-quarter/Proof.md#2-reduction-and-source-counts).

**Finite criterion.** Write $\mathsf p$ for the partition function, with $\mathsf p(0)=1$. If
$$
 \begin{aligned}
       g&\ge23J+23D+E+13d,\\
       b&\ge3g+10J+2D+f+E+13d+6,
 \end{aligned}                                                               \tag{2}
$$
then, setting $Q=g-21J-23D-E-13d\ge2J$, one has
$$
                        T\ \ge\ \mathsf p(\lceil Q/(4d)\rceil)\,S .             \tag{3}
$$

## 2. An injective evaluation

Use the highest space on $U=\mathbb Cw\oplus W,V=\mathbb Cx\oplus Y$ after removing the two designated columns of the source, just before dropping the first-letter raising conditions in [Section 2 of the previous proof](../uniform-quarter/Proof.md#2-reduction-and-source-counts). Fix a pattern of types $(s,t,i,j)$, where $i,j\in\{0,1\}$ designate the two removed column letters and the local ordinary bidegree is $(s-i,t-j)$. The alphabet shapes are $\tau=(G,\alpha)$ and $\chi=(P,\beta)$. Choose $u=\dim U=1+\ell(\alpha)$, $v=\dim V=1+\ell(\beta)$.

There are $n_1,n_2$ sites of types $(2,1,1,1)$ and $(1,2,1,1)$ respectively. The pattern space is
$$
           \operatorname{Sym}^{n_1}U\otimes\operatorname{Sym}^{n_2}V\otimes R ,
$$
where $R$ uses all other sites with their prescribed symmetries. Evaluate the first two factors at $w^*,x^*$, giving a vector of $R$.

**Lemma.** This evaluation is injective on the joint kernel of the raisings $W\to w$, $Y\to x$.

Indeed let $F$ be in the kernel. Then $F$ is fixed under the product of the shears adding arbitrary first-coordinate multiples to the tail letters. For such a shear $A$ on $U$ and $B$ on $V$ we have
$$
  F(w^*,x^*)=R(A,B)F(w^*\circ A,x^*\circ B).
$$
Here $R(A,B)$ acts on the last factor and is invertible. If the evaluation is zero, $F$ vanishes on all pairs of covectors taking value one on $w,x$ respectively. Bihomogeneity gives vanishing on a dense open set and hence everywhere. This proves the lemma.

On the highest space the output has tail highest types $\alpha,\beta$ and scalar degrees $G-n_1,P-n_2$. Its residual monomials determine $n_1,n_2$ by subtracting the scalar degrees from $G,P$. The remaining types determine the full pattern with those two powers restored. Thus there is no loss when all evaluations are placed in a single formal algebra. We can use the whole tail highest space at these degrees as an upper bound. Further splitting by the residual tuples of the previous proof respects the tail groups.

### Sizes and lengths

Keep $k_0,n,m=k_0-\ell,y=g-n,B=\sum(t-2)_+$ from that proof, where $k_0$ counts all sites and $n$ counts the $(2,1)$ sites. By its estimates on $c_1=n-n_1,c_2=k_0-n-n_2$ and $H_1,H_2$ we now have
$$
 \begin{aligned}
    k_1&=c_1+c_2\le J,\qquad
       H_1=g-n_1\le J,\qquad H_2=g+\ell-r+d-e-n_2\le2J ,\\
    |\alpha|+|\beta|&\le H_1+H_2\le2J .
 \end{aligned}                                                                \tag{4}
$$

Among these $k_1$ residual sites single out the two types
$$
                         (2,1,1,0),\qquad(1,2,1,0)
$$
with counts $h,l$. There are $z=k_1-h-l\le D$ other sites. Indeed at most $m$ sites miss the positive designated letter. Of those having it, outside the two frequent bidegrees at most $y$ nonlow sites have $s\ge2$ and at most $B$ have $t\ge3$. Thus $z\le m+y+B\le D$.

The selected two types give
$$
       \bigwedge^h(U\otimes V)\otimes
                  \bigwedge^l(\operatorname{Sym}^2 V).
$$
Both have odd generators. By exterior Cauchy the first gives pairs of conjugate partitions whose lengths sum to at most $h+1$, since a first row and column meet in a box when $h>0$. The second has length at most $l$ by Pieri. Each other site adds at most one to each length, by embedding the relevant symmetry space in its ordered tensor product. Restricting to $W,Y$ cannot increase lengths by the branching rule. Therefore
$$
        \ell(\alpha)+\ell(\beta)\le h+1+l+2z\le J+D+1,\qquad
                             u+v\le J+D+3 .                                   \tag{5}
$$
This holds on every retained pattern supporting the original highest types, so it is available even when the tail highest space is enlarged after evaluation. The same argument with a separate count in each alphabet gives $u,v\le J+1$.

## 3. Changing the target degrees

Use [the target model](../uniform-quarter/Proof.md#3-target-equations-and-the-order-of-the-construction) at $b+2$ with core $H$ of dimension $d$, two exterior letters $Z$, and the original $U,V$. We use exactly the even equations, odd product, coefficient symmetries and residue construction of [Sections 3 through 6](../uniform-quarter/Proof.md#4-the-initial-polynomials) with the following changes. Bidegree always counts ordinary $U,V$ letters, excluding the core and $Z$.

1. In (10) of the previous proof replace both shifts of $13$ by $5$. This leaves the core degree $d+t-s$ and the exterior mask $(1-j,i)$ unchanged. A residual single, having $i=j$, must have negative degree at least six after the shift. Indeed negative degree five would require the removed type $(2,1,1,1)$.
2. Keep the first and fourth sets of odd factors and the vector $v_*$. For each of the two output pairs $(s,t)=(4,4),(4,5)$ take a full product over a basis $n$ of $V$ of
$$
                    [F\,z_1 z_2\,w^s x^t n] .
$$
For each of $(s,t)=(3,5),(5,5)$ take a full product over a basis $p$ of $U$ of
$$
                         [F\,w^s p\, x^t].
$$
All these core degrees are $d+t-s$, lying between $d$ and $d+2$. Thus the excess sum over $d+2$ in the core construction stays bounded by $B$. The basis products still supply the two extra determinant powers in both alphabets.
3. At the residue slot of core degree $r_0<d$ use $(d+5-r_0,5)$. Use the same extra degree-$d$ slots at $(4,4)$ for the count adjustment. Put the differential slots $G_0$ at $(0,0)$, with a single $Z$ position in group one just as before. The core construction uses the same degrees and the same determinant powers. There are at most $J$ slots of core degree one at $d=2$ by (4), so the previous count becomes
$$
                        N_G\le 2B+J/2+100d+16d\sqrt{2B}.                       \tag{6}
$$
4. Fill the two single-position groups using binary forms at $(3,3),(3,4)$ respectively. These use the degree-$2d$ invariants on forms of core degrees $d,d+1$. The same specialization to a pure binary power at the Fermat functional works for both. Supply the highest difference $f$ using the binary form at $(0,0)$ evaluated on $z_1$. Keep all three leftover constructions with the same independent $L$ entries as in the previous proof.
5. Keep the adjustment of [Section 5](../uniform-quarter/Proof.md#5-padding-and-the-even-equations), using $M_4,M_5$ in place of $M_5,M_6$ at $d=2$. Every changed bidegree with unchanged core degree adds or removes equally many $U,V$ letters. Where the core degree changes in a basis product, the core tensor is formed with the new degrees before choosing the residue. The same site deficit and determinant character give even $b-n_0$ and $a_0\equiv b_0\pmod d$ in the previous notation. Each pair of $L$ entries adds $2d$ to the degree difference, and the $4d$-site adjustment with $d$ core entries adds $4d^2-d$. Thus the same choice of pair count, adjustment count and final sum residue works.

### Recovery at the new degrees

All initial sites have both degrees at least three except for the ground singles at $(0,0)$. The latter are killed by all even equations and the minimum odd count prevents any odd operation from acting on them. The proof of [the even equations lemma](../uniform-quarter/Equations.md) therefore applies with these additional coefficients, even when they use the same entries as the ground multipliers. In the [three successive counts](../uniform-quarter/Proof.md#6-recovery) they contribute no mixed degree or tail degree. Hence we again read the zero orders on initial products.

Here are the details of the simultaneous specialization.

* Kill the untouched odd inputs of the first three groups. None collides with a residual. The $V$ inputs have positive degree four. The $U$ inputs have bidegrees $(4,5),(6,5)$ and exterior degree zero. A residual of exterior degree zero with negative degree five would have $i=0,j=1,t=1$, so its positive degree would be seven. The first and fourth sets have positive degree at most four and the same distinct large negative indices as before.
* The first block is unchanged. The two $V$ outputs at $(4,4),(4,5)$ have two independent $Z$ vectors times arbitrary core functionals, keeping only the negative first letter. Their additional factors in the $x$ block are $5,6$. Core replacement on the same inputs can have off-diagonal entries, which do not affect the block triangular determinant. The $U$ outputs at $(3,5),(5,5)$ have additional factors $4,6$ in the $w$ block. No residual single has such a small negative degree.
* The extra slots at $(4,4)$ use the same functional as the corresponding $V$ output. Choose the two $V$ vectors to have nonzero $z_1$ components, for example $(1,2),(1,3)$. Group one then reads the extra slots against the same core functional up to a nonzero scalar. This specialization is allowed by the core nonvanishing proof, which even permits a common functional across all ordinary slots of each core degree. The coefficient of the $G_0$ slots reads against the independent functional on ground entries with $z_1$. The polynomial supplying the highest difference uses the same functional, and their product stays nonzero in the polynomial ring.
* The row-index binary forms have their own bidegrees, and their specializations are independent of the preceding tests. All $L$ pools stay as in the previous proof. For $d\ge3$ the $M$ entries have core degree one, strictly below every shifted residual. At $d=2$ the three $M$ indices are $3,4,5$, safe by negative degree. The entry $M_5$ can also occur as the residue slot when $r_0=1$. Its $z_1$ functional is freely variable, and multiplying by the adjustment determinant on $M_4,M_5$ preserves nonvanishing as a polynomial in these same entries. The $M_3$ entry used by $v_*$ is separate.

Thus we can read the residual formal variables on the same arrays across all input multisets. Their shifted degrees, tail exponents and exterior mask recover their original types. The two removed symmetric powers are determined as in Section 2. The core and row coefficients, and the zero-order multipliers, can be cancelled within each multiset. This proves recovery, with the independent choices in (3) justified below.

## 4. Counts

Let $n_0,R,S_0$ be the initial site count and ordinary degrees after adjustments as in the previous proof, with $R$ now denoting a number. We claim
$$
                    \max(R,S_0)\le 20J+23D+E.                                \tag{7}
$$

* The shifted sites cost at most $5J+2J=7J$ in each alphabet. The two basis products together cost at most $11(u+v)\le11J+11D+33$ in each by (5).
* At most $z\le D$ residual sites are singles. The core and row coefficients therefore cost at most
$$
             7d^2+4(D+N_G+d)+648d^2 .
$$
Indeed the ground degrees cost zero in both alphabets. The residue and extra slots cost at most $d(d+5)$. The three sets of leftover $L$ entries have fewer than $6d$ sites costing at most $108d$ each.
* The first and fourth groups, the vector $v_*$ and the congruence adjustments cost at most $18590d^4+(171+2096)d^2$ by the [same count](../uniform-quarter/Proof.md#costs).

Now use (6), $B\le D$, and $18590d^4+2922d^2+404d+33\le20000d^4$ for $d\ge2$. This proves (7).

The remaining scalar degrees $a_0=g-R+2u$, $b_0=g+\ell-r+d-e-S_0+2v$ satisfy $a_0\ge|\alpha|$ and $b_0\ge Q\ge|\beta|$ by (2), (4), (7) and $|\ell-r|\le J$. A replacement into the first letter on a full basis wedge still gives zero, so the two orders required in the even equations lemma are at most $|\alpha|,|\beta|$. Use the [joint negative projection](../uniform-quarter/Equations.md#4-independent-negative-factors) with $b_0$ sites. The total need including the three even reserves and both first-letter factors is at most
$$
 \begin{aligned}
  n_0+2R+12d+2a_0+b_0
      &\le 3g+9J+13d+6+(n_0-S_0)\\
      &\le 3g+9J+13d+6+N_G+f \le b .
 \end{aligned}
$$
Here $4u+2v\le8J+6$ follows from (4), and only the ground singles can decrease $S_0$ relative to $n_0$. In the last inequality use (6) and (2). The unused count is a multiple of $4d$, permitting ground padding. The characters and final highest types are exactly those of [Section 5 of the previous proof](../uniform-quarter/Proof.md#5-padding-and-the-even-equations).

There are $\mathsf p(b_0/(4d))\ge\mathsf p(\lceil Q/(4d)\rceil)$ independent choices on each input multiset. Within the multiset the other recovered coefficients, including those involving the same ground entries as the projection, are fixed nonzero factors in a polynomial ring. Cancelling them first leaves the scalar independence of those choices for each formal monomial. This proves (3).

## 5. Passage to the uniform bound

Assume $M\le1.25025b$ and $a<b$, since equality is automatic at $a=b$. For positive source use [disjoint transfer](../disjoint-transfer/Surplus.md) to take $e<13(d-1)$, so $g\le0.25025b+13d$.

For odd $b\ge10^{12}d^4$, write $\Delta=4g-b\le0.001b+52d$. We have $g<0.251b$, $d/b\le10^{-12}$ and $\sqrt{dg}/b\le2\cdot10^{-7}$. If either of [the two list estimates](../uniform-quarter/Counts.md) applies, the comparison holds. Otherwise (A) gives
$$
             D<2\Delta+40\sqrt{dg}+60d<0.00201b,\qquad g>0.2499b.
$$
Failure of (B) forces $r>g$ since otherwise $b<3g+(7/2)D+24\sqrt{dg}+91d$. As $J=\Delta-D+f+3d-2e$, this gives
$$
 \begin{aligned}
      f&<(9/2)D+24\sqrt{dg}+89d<0.0091b,\\
      J&<\Delta+(7/2)D+24\sqrt{dg}+92d<0.0081b .
 \end{aligned}
$$
We have $E/b<0.00001$ by $d/\sqrt b\le10^{-6}/d$ and $2D/b<0.005$. Thus
$$
 \begin{aligned}
       (23J+23D+E+13d)/b&<0.233,\\
       (3g+10J+2D+f+E+13d+6)/b&<0.848 .
 \end{aligned}
$$
This proves (2) in this last branch. Moreover $Q/b>0.2499-0.233>1/64$ there, giving the lower bound $\mathsf p(\lceil b/(256d)\rceil)S$ for $T$ in this branch.

For even $b\ge10^{17}d^6$ the [even criterion](../even-saving/Proof.md#1-results) applies since $g\le0.2503b$, $\lceil8M^{2/3}\rceil\le11b^{2/3}$ and
$$
                  (75/19)\,0.2503+2816/400000+13\cdot10^{-12}<1 .
$$
For the uniform conclusion the two thresholds hold eventually if $b-a<b^{1/8}$. At larger gaps apply the [same interpolation argument](../uniform-quarter/Proof.md#7-numerical-deduction), using only $M\le2b$. This proves (1). $\square$

## 6. A positive family approaching 1.252

Use the [construction from the last section of the previous proof](../uniform-quarter/Proof.md#8-a-family-with-positive-source-outside-1) with the following new parameters. For $d\ge2$ and integral $k\ge300d^4$ put
$$
 b=1000k+1,\quad a=b-d+1,\quad e=0,\quad g=252k,\quad
 p=g+d,\quad \ell=g+p,\quad J=8k+3d-1,\quad r=\ell-J.
$$
Then $\ell+r=b-d$ and $2J\le g$. For every $\mu\vdash J$ take $\tau=(g-J,\mu)$, $\sigma=(1^\ell)+\tau$ and $\theta=(p+1,1^{p-1})\cup\tau^{\mathsf T}$, where the union merges the lists of parts. Form $\lambda$ from $c+\theta_i$, then $c-\sigma_i$ with $i$ decreasing, then a final zero. These are partitions of $ab$ with $D=f=0$. The same determinant and length argument gives $S=1$ since it uses only the sizes, the maximal length and this union of two diagrams.

The two differences in (2), left side minus right side, are
$$
       68k-82d+23-20000d^4,\qquad 164k-43d+5-20000d^4
$$
and both are positive. We have $Q=84k-76d+21-20000d^4\ge16k$. Thus
$$
                 S=1,\qquad T\ge\mathsf p(\lceil4k/d\rceil),
                \qquad M/b=1+\frac{252k}{1000k+1}.
$$
The larger allowance in this family uses its shape.
