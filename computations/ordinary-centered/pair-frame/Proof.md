# Filling the three-column case with a frame of pair variables

Research draft of 25 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of the argument and its inputs are pending. Work over $\mathbb C$.

## 1. Ordinary comparisons

Fix $r\ge2$, $g\ge1$. Put $b=a+g$, $d=r+g$ and take the lower reference width
$$
                     c=b+r-2=a+d-2\qquad\text{even}.
$$
For $\lambda\vdash ab$ write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Longer partitions than $a$ have $S=0$. Otherwise pad to $a$ rows. Write $\delta$ for the last $r$ rows, $\Delta=|\delta|$, and use the following sums through row $a-r$.
$$
      E=\sum (c-\lambda_i)_+,\quad J=\sum(\lambda_i-c)_+,\quad
      H=\sum(\lambda_i-c-3)_+,\quad h=\#\{i:\lambda_i>c\}.
$$

**Theorem 1.** For some $\eta>0$ and all sufficiently large $a$ with the indicated parity,
$$
                  E+\Delta+H\le\eta a\quad\Longrightarrow\quad S\le T.
                                                                    \tag{1}
$$
If also $a-h\ge\kappa a$ for a fixed $\kappa>0$, one can choose $\eta,C>0$ giving $T\ge C a^5 S$ under (1). The constants and onset can depend on $r,g$ and in the latter statement on $\kappa$.

**Theorem 2.** If $d\ge5$ then for some $\eta>0$ and all sufficiently large $a$ with the indicated parity,
$$
      \boxed{\qquad\sum_{i\le a-r}(b+r-2-\lambda_i)_+
                            +\sum_{i>a-r}\lambda_i\le\eta a
                      \quad\Longrightarrow\quad S\le T .\qquad}     \tag{2}
$$
In particular at fixed gap and with the last $r$ rows empty, there is no upper condition on the other rows. This includes gap one for $r\ge4$ at even $b+r-2$. The constants are nonexplicit.

Indeed, suppose (2) fails on a sequence with $a\to\infty$ and $E+\Delta=o(a)$, as obtained by choosing allowances $1/j$ and onsets $j$. On a subsequence either $H=o(a)$ and Theorem 1 applies, or $H\ge\kappa a$ for some $\kappa>0$ and [the pair filtration comparison](../pair-compression/Proof.md#1-two-criteria) applies. This proves Theorem 2 given Theorem 1. There is no claim here of uniformity in the gap for (2). The unrestricted conjecture remains open.

The [earlier method](../pair-compression/Pairs.md) combines pairs to save sites, with an exception when the two-forms all lie in the exterior square of a three-space. Wedge products of two such forms vanish. We will use the pairs themselves as the three forms for core interpolation. Their entries can support multiplication in a suitable leading component of the solution space.

## 2. Only three rows of the transposed excess are large

To prove (1) exclude failures with $E+\Delta+H=o(a)$. Along a subsequence with $a-h=o(a)$ the deficit at $c+1$ through row $a-r$ is $E+(a-r-h)=o(a)$, so [the higher odd-width theorem](../wide-sites/Proof.md#1-results) applies. We may assume $a-h\ge\kappa a$ for some $\kappa>0$. We will get the proposed gain along every such sequence. To prove uniform constants for the gain one can likewise assume failures with $S>0$, $E+\Delta+H=o(a)$ and $T/(a^5S)\to0$.

The last $r$ rows are below $c$ eventually. Let $\alpha,\beta$ be the positive excesses and deficits through row $a-r$, in decreasing order. Set $\tau=\alpha'$. We have
$$
          J+\Delta=2a+r(d-2)+E,\qquad \tau_1=h,\qquad
                     \tau_3\ge J-H-2h\ge2\kappa a-o(a).
$$
Write $Y=U\oplus V$ with dimensions $3,\ell(\tau)-3$ and write $W$ for the deficit alphabet of dimension $\ell(\beta)$. Set $\sigma=(\tau_4,\tau_5,\ldots)$, $|\sigma|=H$, and $\gamma=(\tau_1,\tau_2,\tau_3)$.

Use [the even transposed model](../pair-compression/Proof.md#2-reduction-and-model) in core dimension $t=r,d$ at $a,b$ sites respectively. The identity of multiplicities holds also in the two smaller target dimensions, since its proof only needs nonnegative site difference $t-2$ and the alphabet length condition. Put $F_t=\mathbb C^t$. The sites now have the form
$$
  \operatorname{Sym}^{t-2+i+v-j}F_t\otimes
        \bigwedge^i U\otimes\bigwedge^v V\otimes\operatorname{Sym}^jW,
        \qquad i\le3,\quad\text{parity }i+v\bmod2,                 \tag{3}
$$
in nonnegative degrees. We impose the following equations.
* $A$ replaces deficit letters by core letters. $D$ replaces later letters of $V$ by letters of $U$.
* $B_U,B_V$ contract core letters against the indicated row block. $C_U,C_V$ contract deficit letters against the indicated row block.

All contractions are odd derivations. Take highest types $\gamma,\sigma,\beta$ on $U,V,W$, tensor with the untouched auxiliary $\mathbb S_\delta F_t$ and impose core special linear invariance. These conditions give $S,T$. The $D$ equations combine the first two highest conditions into the prescribed type $\tau$.

Call sites with $v=j=0$ pure. Pure pairs ($i=2$) are commuting variables
$$
               q\in\operatorname{Sym}^t F_t\otimes\bigwedge^2 U,
                     \qquad P_t=\binom{2t-1}{t}
$$
with $P_t$ core coordinates per row. All other sites are called residual. For a product on $n$ sites define its difference to be its $U$ degree minus $2n$. Pair variables contribute zero. The required differences in the source and target are respectively
$$
       R_a=J-H-2a=r(d-2)+E-\Delta-H,\qquad
       R_b=R_a-2g=(r-2)d+E-\Delta-H .                              \tag{4}
$$

At most $E+H$ sites are nonpure. Pure triples are odd, so in dimension $t$ there are at most $Q_t=\binom{2t}{t+1}$ in a nonzero monomial. On the source, with $n_i$ counting all sites of $U$ degree $i$, we have
$$
               R_a=n_3-n_1-2n_0,\qquad n_3\le Q_r+E+H .
$$
Thus the residual site count and its total core and alphabet degrees, including the auxiliary, are $O_{r,g}(M)$ with $M=1+E+H+\Delta=o(a)$.

**A gap observation.** The same count for positive $S$ gives $r(d-2)\le Q_r+\Delta+2H$ whenever the model applies. Consequently if $H+\Delta$ is bounded, (1) even holds with constants independent of $g$ for a fixed such bound, since there are only finitely many possible gaps at positive source. For this observation if $\tau$ has fewer than three parts we can enlarge the row alphabet with zero highest entries. The condition $\delta_1<c$ holds for large $a$ by bounded $\Delta$.

## 3. Counting the residual vectors

Give each pure empty site degree two and each pure single site degree one in a separate grading. Give all other sites degree zero. Call this degree the order. The auxiliary has order zero. Use the decreasing filtration by order at least $w$.

Let $N$ be the maximum of the following dimensions over residual counts $n$ and orders $w$ on the source. Take the free residual products of difference $R_a$ with highest types $\sigma,\beta$ on $V,W$, and tensor with the auxiliary. Drop all equations and conditions on $U$ and the core. We include just $n\le a$. Then
$$
                           S\le C_1 a^{3(P_r-1)+2} N .              \tag{5}
$$
Indeed at most $(a+1)(2a+1)$ pairs of counts and orders occur. In any fixed $U$ weight of the residual space the required three pair counts are uniquely determined, since the three weights of $\bigwedge^2U$ are linearly independent. Each count allows $O(a^{P_r-1})$ monomials. Neither the auxiliary nor the pairs affect $V,W$.

Choose maximizing $n,w$ and put $F=F_d$. The [normalization lemma](Slice.md#1-the-assertion) embeds the $N$ vectors into a space $\mathcal L$ of leading components of genuine target solutions. They are all at order $w+2g$, difference $R_b$ and the prescribed $V,W$ highest types. They have common site count $O_{r,g}(M)$ and core and alphabet degrees $O_{r,g}(M)$. They are independent after setting the pure pair coordinates to a chosen frame $q^0$. The space $\mathcal L$ is stable under the core and $U$ groups and multiplication by arbitrary polynomials in $q$. The lift to actual solutions can be made equivariant in each degree. This module property is required because the $B_U$ contractions need not kill the pair variables themselves.

## 4. Obtaining the first three row lengths

Choose the tuple of the three degree-$d$ forms $q^0$ as in [the normalization lemma](Slice.md#2-pivots-at-a-frame), spanning a balanced plane with projective stabilizer the center. Write $m$ for the common $U$ degree of the $N$ leading components from Section 3. We first turn all of them into vectors of type $\det_U^m$ at the cost of $m$ extra pairs.

Fix a volume element on $U$ and identify a covector on $\bigwedge^2U$ with the vector $z$ giving that covector by $v\wedge w\mapsto\det(z,v,w)$. Choose three combinations of core coordinates of $q$ so the resulting three vectors at $q^0$ are the basis vectors of $U$. Write $Z(q)$ for the matrix of those columns. For a polynomial $f$ of $U$ degree $m$, apply the polynomial representation matrix of $Z(q)$ to $f$, using the group action on the whole expression including any $q$ variables, then inserting the polynomial entries of $Z(q)$ as coefficients. This lies in $\mathcal L$ since the coefficients of a polynomial group action lie in the span of the translates and $\mathcal L$ is a module. The specialization at $q^0$ is unchanged. Under $G\in\mathrm{GL}(U)$ the coefficient matrix becomes $\det(G)G^{-1}Z(q)$ by the volume identity. Acting on the translated vector as well therefore gives exactly $\det(G)^m$. This proves the assertion without a square root or parity choice.

Put $N_U=|\gamma|=J-H$, $p=(N_U-3m)/2$. This is integral since $m\equiv R_b\equiv N_U\bmod2$. The required additional row label on the pair alphabet is
$$
            \rho_i=p+m-\gamma_{4-i},\qquad 1\le i\le3 .
$$
Indeed $|\rho|=p$ and $\bigwedge^2U\simeq\det(U)\otimes U^*$. Use the ordered pair rows $12,13,23$, so upper triangular additions on $U$ induce upper triangular additions on them. A highest polynomial in these three rows of type $\rho$ contributes weight $(p-\rho_3,p-\rho_2,p-\rho_1)$ on $U$. Thus the full weight is $\gamma$. Crucially
$$
                  \rho_3=(N_U-m)/2-h\ge\kappa a-o(a).              \tag{6}
$$

## 5. Core invariants and multiplicity

The pair alphabet has three rows of forms of degree $d$ in dimension $d$. We use [the plane interpolation and filling argument](../linear-sites/Proof.md#5-averaging-with-prescribed-values) with three rows. It applies to $\mathcal L$ by its polynomial module property, as follows.

For heights one and two choose nonzero core special linear invariant highest polynomials on the first rows of the pair frame of weights $(w_0^i)$, $i=1,2$, with common positive $w_0$. These exist by balanced planes and separation from zero as in the cited argument. Divide $\rho_i-\rho_{i+1}$ by $w_0$ for $i=1,2$. First multiply by initial minors to the remainder powers, choosing the minors nonzero at the frame. The core degree is still $O(M)$ and is divisible by $d$. In fact at any site count $n'$ of difference $R_b$ it equals
$$
           (d-2)n'+2n'+R_b+H-E+\Delta=d(n'+r-2).
$$

Multiply by a polynomial on the three-row maximal minors of degree $l=O(M)$ in these minors and project to core invariants, preserving the simultaneous evaluations at $q^0$. For detail, the core span $V_0$ at this stage has trivial center and degree $O(M)$. On the closed Plücker orbit with stabilizer the center, extend the equivariant function taking the frame wedge to any prescribed vector of $V_0$. Products of $d$ entries of a core matrix descend to the orbit and admit fixed polynomial extensions, so the degree cost is $O(M)$. Homogenize to common sufficiently large $l=O(M)$ with invariant polynomials taking value one on the wedge, possible since their degrees have greatest common divisor one by the projective stabilizer. Compact averaging and multiplication into $\mathcal L$ give the desired vectors. One can take the span of just the vectors of the current highest types, since the core commutes with those actions. Each maximal minor contributes one to each pair-row weight.

Now the resulting list is independent over the fraction field in the pair entries by a nonzero coefficient minor at $q^0$ in the remaining free variables. Multiply by the two chosen invariants to the quotient powers, completing the successive differences. Finally fill the rectangle of width $\rho_3-l\asymp a$. The [count of independent rectangular invariants](../linear-sites/Proof.md#6-counting-the-independent-copies) provides at least
$$
                   c_2 a^{3(P_d-3)-(d^2-1)}
$$
independent multipliers, by the dimension of the three-plane Grassmannian minus the core group dimension. By field independence we retain all products.

The $D$ equations and the separate highest types give precisely the full row type $\tau$. The difference $R_b$ forces the final count to be $b$. Lift the leading vectors to genuine solutions in those types and core invariants by the equivariant splitting in [the normalization lemma](Slice.md#4-return-to-the-full-kernels). Hence
$$
                T\ge c_2 a^{3(P_d-3)-(d^2-1)}N .
$$
The difference from the exponent in (5) is $3(P_d-P_r)-d^2-7\ge5$. At $d=3,r=2$ this is $21-9-7=5$. Thereafter the successive differences $P_d-P_{d-1}$ grow by a factor above three, by $P_d=(4-2/d)P_{d-1}$. This proves the gain with fixed positive constant along the sequence, contradicting either type of failure. Theorems 1 and 2 follow. $\square$

## 6. A positive family at gap one

For $u\ge3$ put
$$
       a=6u,\qquad b=a+1,\qquad r=3,\qquad c=a+2,\qquad m=4u+2,
                \qquad\lambda=((c+3)^m,c^{a-3-m},0^3).
$$
Then $\lambda\vdash ab$, $E=H=\Delta=0$ and $\tau=(m^3)$. Here $d=4$. The deficit measured at $c+1$ in the first $a-3$ rows is $2u-5$. We claim
$$
                      T\ge C a^{54} S>0
$$
for a fixed positive $C$ and all sufficiently large $u$.

All pure triples are odd. In source dimension three there are 15 such variables, one for each ternary quartic. Take their full exterior product and apply all nine $B_U$ contractions. There are no later or deficit equations. This is invariant under the core special linear group, since the full exterior power and product of contractions transform by characters. Its row weight is $\det_U^{12}$ as the triples contribute 15 determinant factors and the nine contractions subtract three. On setting the empty and single variables to zero, only the terms hitting nine different triples survive. They are the nine-row minors of the contraction matrix times the complementary sixfold wedges, up to signs. Some such minor is nonzero by the rank condition on three ternary cubics in [the pivot proof](Slice.md#2-pivots-at-a-frame). Thus the leading component is nonzero.

Use the module property of [the product of contractions](Slice.md#4-return-to-the-full-kernels) in order zero. Multiply the leading component by a core invariant on the maximal minors of the source pairs of degree $2u-5$ in those minors. Such an invariant exists for every sufficiently large $u$ by [the three-plane argument](../linear-sites/Proof.md#5-averaging-with-prescribed-values) in dimension three. It adds $3(2u-5)$ sites and row weight $\det_U^{2(2u-5)}$. The final count is $6u$, the weight is $\det_U^m$ and the product remains nonzero by the free basis over the pair ring. Equivariant lifting proves $S>0$.

Here the residual dimensions and the number of counts and orders on the source are bounded, so $S\le C' a^{3(P_3-1)}=C'a^{27}$. On the target Section 5 gives $T\ge c_2 a^{3(P_4-3)-15}N\ge c_2 a^{81}$. This proves the claim.

## 7. A necessary inequality and a positivity criterion

Switching to the odd width $c+3$ gives a separate count and, at equality, an exact formula. The first assertion allows arbitrary gap.

**Proposition 3.** Use even $c=b+r-2$ and $\delta_1<c+3$. Put $Q_r=\binom{2r}{r+1}$. Then
$$
        S>0\quad\Longrightarrow\quad
                       r(d+1)\le Q_r+\Delta+2H .                  \tag{7}
$$
There is no smallness hypothesis on $E$. Moreover at fixed $r,g$ with $E=H=\Delta=0$ there is a constant $C_{r,g}$ such that, whenever $a-r-h\ge C_{r,g}$,
$$
                 S>0\quad\Longleftrightarrow\quad
                         r(d+1)\le Q_r .                          \tag{8}
$$
In this latter range $T>0$ regardless of the right side of (8).

**Necessity.** At reference width $c+3$ the site action is alternating. Let $\zeta$ be the positive deficits through row $a-r$ at this new width, in decreasing order. Their sum is
$$
             B=3(a-r)-J+E+H=a-r(d+1)+\Delta+H .
$$
The positive excess through the same rows is now just $H$. Use [the odd mixed model before transposition](../linear-sites/Proof.md#2-the-transposed-model) with site difference $r+1$ in place of $r-1$. Each site without deficit or excess letters has core space $\operatorname{Sym}^{r+1}\mathbb C^r$ of dimension $Q_r$. At most $Q_r$ such sites can occur in an exterior product. At most $B+H$ other sites are possible. Hence $a\le Q_r+B+H$, proving (7).

**Sufficiency.** For $S$ under the right side of (8) use $t=r$, $n=a$ and $R=r(d-2)$, so $t\ge3$. For $T$ use $t=d$, $n=b$ and $R=(r-2)d$. In the latter case $R+3t=(r+1)d\le d^2\le Q_d$ for $d\ge3$ by the binomial formula. In both cases
$$
              J=2n+R,\qquad R+3t\le Q_t,\qquad t\mid R .
$$
There are no deficit or later letters and no auxiliary. We have three excess columns since $2h<J$ and $H=0$. Choose a frame in dimension $t$ as in [Section 2 of the normalization proof](Slice.md#2-pivots-at-a-frame). Use $3t$ pivot triples and any $R$ distinct additional basis triples. Multiply them and apply all $3t$ contractions. In order zero the resulting element has nonzero evaluation at the chosen pairs by the pivot determinant, setting the pivot triples to zero. Its row character is $\det_U^{R+2t}$. Its core degree $(t+1)(R+3t)-3t$ is divisible by $t$. The [leading module argument](Slice.md#4-return-to-the-full-kernels) applies directly.

There are $p=n-R-3t$ sites to fill with pairs. The needed pair label has parts
$$
              p+(R+2t)-\tau_{4-i}=a-r-\tau_{4-i},
                  \qquad i=1,2,3 .
$$
Its smallest part is $a-r-h$. The initial vector already has the stated determinant character, so use Section 5 directly in dimension $t$. The costs of the two remainders and the interpolation degree are bounded in terms of $r,g$, independently of the differences of the three parts. Every sufficiently large remaining rectangle is available. Thus a fixed sufficiently large $C_{r,g}$ suffices for nonvanishing in each case. This proves (8) and the positive-target statement. $\square$

In particular for $r=2$ and $b$ even, if both bottom rows are empty and $\lambda_1\le b+3$, the source vanishes by (7), without a condition on the other deficits. At $r=3$ with three empty rows and $H=0$, a positive source requires $g=1$. The family in Section 6 attains equality in (7).

## 8. Exact formula at equality

Suppose $\delta_1<c+3$, $H=0$ and $r(d+1)=Q_r+\Delta$. Keep $\zeta$ from Section 7. Then $B=|\zeta|=a-Q_r$ and
$$
        S=\dim\left(
          \mathbb S_{\zeta'}(\operatorname{Sym}^r\mathbb C^r)
                    \otimes\mathbb S_\delta\mathbb C^r
                       \right)^{\mathrm{SL}_r}.                   \tag{9}
$$
Indeed equality forces the top wedge of the pure space together with precisely $B$ sites having one deficit letter each. In the untransposed model these other sites constitute
$\bigwedge^B(\operatorname{Sym}^r\mathbb C^r\otimes W')$, where $W'$ is the new deficit alphabet. Every replacement to the core vanishes because the pure wedge is full. There are no contractions since no excess letters occur. The top wedge has trivial special linear action. Exterior Cauchy on the remaining sites gives (9) on taking the type $\zeta$. In particular $\zeta_1>P_r$ forces $S=0$.

For Section 6 the new label is $\zeta=(3^{\,2u-5})$, hence
$$
 S=\dim\left(\mathbb S_{((2u-5)^3)}
                    (\operatorname{Sym}^3\mathbb C^3)\right)^{\mathrm{SL}_3}.
$$
This identity holds already at $u=3$. The [finite calculation](equality.py) by symmetric and exterior Jacobi–Trudi formulas and Weyl alternation gives $S=1,5,28,190$ at $u=3,4,5,6$, respectively. At $u=3$ direct extraction from the exterior power at width $c+3$ gives the same value.
