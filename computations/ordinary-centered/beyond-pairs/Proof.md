# An obstruction to using only exterior pairs, and a construction beyond it

Research draft of 25 December 2026, developed with OpenAI Codex. This is a proposed proof awaiting independent mathematical review and formal verification. We work over $\mathbb C$. The obstruction below is to a restricted construction inside the target. The ordinary Foulkes conjecture remains open in this work.

## 1. One family

For $n\ge10$ put
$$
         a=300n-9,\qquad b=a+1,\qquad c=b+2,\qquad
         \lambda=((c+241)^n,(c+1)^{59n},c^{a-3-60n},0^3).
$$
The size is $ab$ since $(a-3)c+300n=ab$. Write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** The following hold for this family.

* $S>0$ for every $n\ge10$.
* In the transposed target model, the empty sites and pure pairs alone give no vector of the required row type, even before the core condition. In each nonzero component of an eligible highest vector, at least $4n$ first letters occur outside pairs. The required number of even sites of degree at least four grows at least linearly in $n$.
* For some $C>0$ and **every sufficiently large integer $n$**, we have $T\ge C n^5 S$. The proof gives a larger exponent. The constant and onset are nonexplicit.

The [band comparison](../all-pairs/Proof.md#1-a-band-of-row-lengths) used the entire exterior square to prescribe the large row differences. That step encounters a genuine representation constraint for larger row alphabets. Here four-letter sites supply the large differences and a separate space of higher exterior powers supplies the dimension gain. [Section 6](#6-arbitrarily-many-excess-columns) gives positive-source examples with an arbitrarily large fixed number of excess columns.

## 2. A necessary condition on the pairs

More generally fix an integral partition $\gamma$ of size $A$, of length $k$, and put
$$
       a=An-9,\qquad b=a+1,\qquad c=b+2,\qquad \tau=n\gamma,
       \qquad \alpha=\tau' .
$$
Use $n$ with $An$ even and $\ell(\alpha)=n\gamma_1\le a-3$. Take the row lengths $c+\alpha_i$ through row $a-3$, with missing excesses zero, and then three zeros. The area identity is as before. By [the transposed harmonic model](../all-pairs/Proof.md#2-counting-the-residual-sites), in core dimension $t=3,4$ the generators for the source and target are respectively
$$
                   \operatorname{Sym}^{t-1+i} F\otimes
                               \bigwedge^i U,\qquad 0\le i\le k,   \tag{1}
$$
where $F=\mathbb C^t$, $U=\mathbb C^k$. These have parity $i$ in the free supercommutative algebra. The degree counting generators is $a,b$ respectively. Take row highest type $\tau$, core special linear invariants and the joint kernel of the odd core contractions against rows. There are no deficit letters or auxiliary parts. The core scalar degree is $tc$ since $(t-1)$ times the site count plus $An$ equals $tc$. The original row-count requirement is $3+\ell(\alpha)\le a$ on the source and $4+\ell(\alpha)\le b$ on the target.

Set $B_t=\binom{2t}{t+1}$, the core dimension on pairs. In the free algebra, before imposing contractions, decompose by counts in each row degree $i$. This decomposition commutes with the row group. In any nonzero component of a highest vector of row type $\tau$, write $u$ for the total row degree outside pairs. Then
$$
                      \tau_1\le\sum_{j=2}^{1+B_t}\tau_j+u            \tag{2}
$$
with zeros appended. Indeed split off the first row letter $y$. Each pair containing $y$ contributes one of the other letters. Suppose there are $m$ such pairs. This further decomposition respects the group of the other letters and their highest weight $(\tau_2,\ldots)$. Cauchy on these $m$ pairs gives a partition of $m$ of length at most $B_t$. It is contained in the final type on the other letters by Pieri or Littlewood–Richardson. At most $u$ first letters are available elsewhere. This proves (2) for each component, even if the contractions mix them.

In Theorem 1, $\gamma=(60,1^{240})$ and $B_4=56$. Thus (2) forces $u\ge4n$. In fact $h_{\rm out}=\tau_1-m\ge4n$ first letters occur outside pairs. Each such letter needs a separate site. Odd sites containing the first letter supply at most
$$
           C_k=\sum_{\substack{1\le i\le k\\ i\ {\rm odd}}}
                     \binom{k-1}{i-1}\binom{i+6}3
$$
of them by the exterior rule. Thus at least $4n-C_k$ **even sites of degree at least four** are necessary in every surviving component. No correction involving just $o(n)$ letters outside pairs can close this gap.

## 3. Passing from even coordinates to solutions

Let $p$ denote the empty variables. The following observation allows us to count in the polynomial algebra on all even variables in (1). In a fixed site and row degree, evaluate on setting all odd variables equal to zero. This map on the joint kernel is equivariant for both general linear groups. Write $[f\,;\,v]$ for a site with symmetric product $f$ and exterior product $v$. Write $B_{i,j}$ for the contraction using the duals of the $i$th core and $j$th row letters.

Suppose in the localization in some empty coordinates we have odd elements $T_{i,j}$ of site degree zero, linear in the pure linear sites over functions of $p$, with
$$
                    B_{i,j}T_{u,v}=\delta_{iu}\delta_{jv}.
$$
Use the product of $1-T_{i,j}B_{i,j}$ over all $tk$ indices. Each factor projects onto its kernel since the contractions anticommute and square to zero. The factors commute by the displayed derivatives and odd signs. The result on an even polynomial evaluates back to that polynomial upon setting the odd variables to zero. Indeed for distinct indices the contractions can be moved past the other $T$ variables up to signs. In particular the product provides a harmonic preimage after clearing empty denominators. It preserves the row and site degrees.

For $t=3$, use $P_{il}=p(x_i x_l)$ and
$$
            T_{i,j}=\tfrac15\sum_{u,v=1}^3
                           (P^{-1})_{uv}[x_i x_u x_v\,;\,y_j] .
$$
Differentiation gives the required identity since the three positions contribute $3,1,1$ times the indicated delta. As in [the explicit source construction](../uniform-pairs/Proof.md#6-an-explicit-nonvanishing-result), the common factor $(\det P)^{3k}$ suffices to clear the product, at a cost of $9k$ sites. Thus all even polynomials divisible by that factor have preimages.

For general $t\ge2$ write $G_t=\binom{2t-2}{t-1}$. **Every even polynomial homogeneous of empty degree at least**
$$
                               G_t(2tk-1)+1                         \tag{3}
$$
has a preimage. To see this choose a nonzero vector $z\in F$, put $R_z=p(z^{t-1})$ and use
$$
           T_{i,j}=\partial_{z,x_i}
                         \frac{[z^t\,;\,y_j]}{tR_z} .
$$
Contracting the fraction by any core covector $\phi$ and the row $y_j$ gives $\phi(z)$, so the directional derivative gives the desired identity. Denominators divide $R_z^2$, and $R_z^{2tk}$ clears the product. Pure powers span the empty generator space. Choose $G_t$ such $R_z$ forming a basis. At the degree in (3) every empty monomial in this basis has one of the required powers. Use linearity of the image. In both arguments the preimages can be chosen to preserve the required highest and invariant types by equivariant splitting of the evaluation map onto its image in the fixed degrees. No choice of the directions themselves needs to be equivariant.

## 4. Highest vectors with a long first row

Use $u$ sites of a common positive even degree $i$. Give each the letter $y_1$ and $i-1$ further letters. Antisymmetrize all $(i-1)u$ further letters together on the next distinct basis letters, in order. The resulting expression in the core entries $f_1,\ldots,f_u\in\operatorname{Sym}^{t-1+i}F$ is alternating in those entries. Interchanging two blocks of $i-1$ letters gives a minus sign, while the sites commute. This gives an injection
$$
        \bigwedge^u(\operatorname{Sym}^{t-1+i}F)
                   \longrightarrow \operatorname{Sym}^{u}
                     (\operatorname{Sym}^{t-1+i}F\otimes\bigwedge^i U)
$$
when $1+(i-1)u\le k$. Indeed on distinct core basis entries, the monomial with the designated blocks occurs with coefficient $((i-1)!)^u$ up to overall sign. Different core subsets give disjoint monomials. The row type is highest of weight $(u,1^{(i-1)u})$. An addition of the first letter duplicates it in a site, and the other additions vanish by alternation. We can also use several groups of different even degrees and alternate their further letters **jointly**. The same proof gives an injection from the tensor product of the indicated exterior powers, with first part the total number of sites and ones on the remaining designated letters.

In core dimension three take all 15 entries of degree-two sites and all 45 entries of degree-six sites. Their core spaces are $\operatorname{Sym}^4\mathbb C^3$ and $\operatorname{Sym}^8\mathbb C^3$. The top exterior powers are core special linear invariant. There are $15+5\cdot45=240$ further letters. The joint alternation thus gives a nonzero polynomial of row weight $(60,1^{240})$ on 60 sites. Raise to the $n$th power and multiply by $(\det P)^{(240n-9)/3}$. This reaches $a$ sites and the required weight. The exponent is at least $3\cdot241$ for $n\ge10$. Section 3 gives $S>0$.

On the target we will use an analogous weight
$$
                 \xi=(u,1^{k-1}),\qquad (i-1)u=k-1,\qquad
                             u\le\binom{i+6}{3},                    \tag{4}
$$
for $t=4$ and an even $i\ge2$. A **positive multiple** of $\xi$ occurs on core invariant polynomials using just these $i$-letter sites. To justify this, view the rows $\bigwedge^i U$ as a single alphabet $Z$. The alternation above gives a copy of $\mathbb S_\xi U$ in $\bigwedge^u Z$ by taking the coefficient in the alternating core slots. A rectangular type $(w^u)$ on $Z$ occurs in core invariants for some positive $w$. Indeed on $u$ forms of degree $i+3$ in four variables a balanced $u$-plane gives a nonzero invariant in its Plücker coordinates by [the balanced plane argument](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms). Write $u=4j+s$ with $1\le s\le4$. Take $s$ orthonormal equal-modulus Fourier combinations of the pure powers and $j$ full cyclic orbits of other monomials. All mixed orbits have size four since $i+3$ is odd. The diagonal weights sum to a constant vector and the off-diagonal expectations vanish. This proves the required balance. The invariant pulled back to ordered forms is of determinant type and remains highest on the larger alphabet. Lastly $\mathbb S_{(w^u)}Z$ contains a vector of row type $w\xi$ by raising the original highest vector to the $w$th power in the Cartan algebra of $Z$, as in [the row multiplication argument](../all-pairs/Rows.md#1-the-cone-and-the-step-size). The resulting polynomial uses $wu$ sites.

## 5. A dimension gain in the remaining row degrees

Here is a sufficient condition that includes the example. Fix $k\ge225$, and let $h$ be an integer with $1<h<u$ for some choice in (4). Take
$$
         \gamma=(h,1^{k-1}),\qquad A=h+k-1,\qquad
         \gamma=\nu\,\xi+\rho\,{\bf1},\quad
               \nu=\frac{h-1}{u-1},\qquad \rho=\frac{u-h}{u-1}.
$$
The same conclusion holds if the right side is a positive rational combination of several weights from (4) and a positive multiple of $\mathbf1$, with $\gamma$ an integral partition. We give the argument for one summand and specify the additive counts below.

In the source the odd variables are exterior, in a number depending only on $k$. The total number of even variables is
$$
        V=\sum_{j\ {\rm even}}\binom kj\binom{j+4}2
         =2^{k-4}(k^2+15k+48).
$$
This follows from the zeroth, first and second factorial moments of the binomial expansion restricted to even indices. Counting all monomials with $a=An-9$ sites, ignoring the group and harmonic conditions, gives $S=O_\gamma(n^V)$.

In the target choose $j=2\lfloor(k+2)/4\rfloor$ and use only the variables of row degree $j$ for the rectangular part. Their number is
$$
          D=\binom kj\binom{j+6}3>2V .                              \tag{5}
$$
Indeed the middle binomial is at least $2^k/(2\sqrt k)$ by induction in steps of two starting at one and two. The chosen binomial is at least nine tenths of the middle one, and $\binom{j+6}3\ge k^3/48$. Thus $D/V\ge .9\sqrt k/(6(1+15/k+48/k^2))>2$ from $k=225$.

The polynomial ring in these $D$ variables has at least
$$
                             f=D-k^2-14
$$
algebraically independent homogeneous invariants for $\mathrm{SL}_4\times\mathrm{SL}_k$. Indeed the group has dimension $15+k^2-1$. The invariant rational field has transcendence degree at least $D$ minus that dimension by the [coefficient field argument](../linear-sites/Proof.md#6-counting-the-independent-copies), used here on affine space. Explicitly, translate all coordinate monomials of degree at most $s$ by a general group element. Their span over the coordinate field has dimension $O((s+1)^{k^2+14})$ by clearing denominators in rational group coordinates. The coefficients expressing them in a maximal independent sublist are invariant by translation and uniqueness. At the identity this bounds the transcendence degree of the coordinate field over the invariant field by $k^2+14$. Write independent rational invariants as coprime fractions. Numerators and denominators are invariant since the polynomial ring is factorial and the special linear groups have no nontrivial characters. Their homogeneous components are also invariant and together have transcendence degree at least $f$. Extract $f$ independent ones.

Raise these polynomials to positive powers making all degrees a common multiple $L_0$ of $8k$. Independence persists. They have row character $\det_U^{jL_0/k}$ by scalar degree. Every monomial of total exponent $M$ in this list gives this character raised to $M$, and the $\binom{M+f-1}{f-1}$ such monomials are independent.

Restrict $n$ to multiples of one fixed integer so that
$$
                \nu n/w,\qquad M=\rho n k/(jL_0)
$$
are integers, $An$ is a multiple of eight and $\nu n u$ is a multiple of eight. This is possible by rationality. Use the $\nu n/w$ power of the invariant giving $w\xi$ in Section 4. Multiply it by each of the monomials of exponent $M$ above. For several weights use one such power for each and add their site counts, imposing the same divisibilities for each. Since this is multiplication by a common nonzero polynomial in commuting variables, the resulting polynomials remain independent, including if some of the row degrees of sites coincide. Their row type is $n\gamma$ and they are core invariants. They use $\nu n u+M L_0$ sites. Since every used site carries at least two row letters, the number used is at most $An/2$.

The remaining number of sites $X=An-8-\nu n u-M L_0$ is a multiple of eight and tends to infinity. Fill them with powers of a core invariant on eight empty sites. Such an invariant on cubics in four variables is given by two blocks of four sites with three determinant columns each. Exchange positions in the one-sets of two distinct binary digits of the four site indices, one digit per column. The third column stays local. At a sum of pure powers the local columns force permutations and the exchanged ones force identical permutations. The signs multiply to one, giving value $4!$.

The empty degree now satisfies (3) for $t=4$ eventually, since $k$ is fixed. The evaluation and splitting there give at least
$$
                T\ge\binom{M+f-1}{f-1}\ge c_1 n^{D-k^2-15}
$$
for a constant $c_1>0$. By (5) the exponent exceeds $V+5$, proving the comparison on the stated progression.

### Removing the divisibility restriction

Suppose in addition that there is a nonzero polynomial $H$ of highest row type $\gamma$ in the target commuting variables of **positive** even row degree, of homogeneous site count $q_0$. No core condition is imposed on $H$. Then the comparison holds for **every sufficiently large admissible $n$**. The following step deals with degrees for which the preceding divisibilities fail.

Let $L$ be a fixed common period as above and write $n=n'+r$, where $n'$ is divisible by $L$ and $0\le r<L$. At $n'$ use the nonempty products of the preceding construction, before filling any empty sites or lifting. Their common site count $N'$ is a multiple of eight, at most $An'/2$, and they are independent core invariants of row type $n'\gamma$. Their count grows at least as a positive constant times $n^{D-k^2-15}$ since $n'\sim n$.

For the remainder take $H^r$ of core degree $e=r(3q_0+A)$. The number of empty sites available is
$$
                 X=An-8-N'-r q_0,\qquad X\equiv e\pmod4.
$$
Indeed $An'$ and $N'$ are multiples of eight, and $3q_0\equiv-q_0\bmod4$. We have $X\asymp n$, while $e$ is bounded for the fixed family.

Use [the single-form evaluation in dimension four](../all-pairs/Bottom.md#fixed-dimension-at-least-four) for the cubic variables $p$. Its hypotheses are exactly $X\equiv e\bmod4$ and $X\ge C_4(e+1)$. Multiplying $H^r$ by a polynomial in $p$ of degree $X$ and projecting to core invariants gives a polynomial evaluating to $H^r$ at the chosen cubic, hence nonzero. The row highest type is still $r\gamma$, since the operations commute with the row group. Multiply all the independent products for $n'$ by this one nonzero polynomial. In the commuting algebra they remain independent, now of site count $b$, row type $n\gamma$ and empty degree $X$. Apply (3) to obtain the required target solutions. There are only finitely many remainders, so one onset suffices.

In Theorem 1 take $i=4$, $u=80$, $k=241$. We have $\binom{10}3=120\ge80$, $\nu=59/79$ and $\rho=20/79$. For $H$ use the joint alternation of Section 4 with 15 and 45 distinct core entries in the respective target spaces of dimensions 56 and 220. This is nonzero by the same monomial test, and $q_0=60$. Thus the last step applies to every sufficiently large $n$. This proves Theorem 1. $\square$

## 6. Arbitrarily many excess columns

For each integer $t\ge50$ choose the source row degree $p=6t+4$ and put
$$
           h=\binom{p+4}2,\qquad k=1+(p-1)h,\qquad
           \gamma=(h,1^{k-1}),\qquad A=ph .
$$
Use the parameters and partition of Section 2. The width of the excess is $k$. There are $h$ core entries of source degree $p$ in the sense of (1), since their symmetric degree in three core variables is $p+2$. Use all of them in Section 4, giving a nonzero row highest polynomial of weight $\gamma$ by the top exterior power. Raise to the $n$th power. There are $(k-1)n-9$ empty sites left. This is divisible by three since $3\mid p-1$, and is at least $9k$ when $n\ge10$. Fill by powers of $\det P$ and apply Section 3. Thus $S>0$ for every $n\ge10$. Equation (2) forces at least $(h-56)n$ row letters outside pairs.

For the target take $i=2t+2$ and $u=3h$. Then $(i-1)u=k-1$ and
$$
         \binom{i+6}{3}-u
           =\binom{2t+8}{3}-3\binom{6t+8}2 >0
$$
for $t\ge50$, by expansion about 50. The hypotheses of Section 5 hold. For the remainder polynomial $H$, choose $h$ distinct core entries in target row degree $p$ and use the alternation of Section 4. There are $\binom{p+6}3\ge h$ such entries and no core invariance is needed at this stage. Thus for each fixed $t$ we have $T\ge C_t n^5 S$ for every sufficiently large $n$. The parameter $t$ may be taken arbitrarily large before letting $n$ grow. The proof supplies no estimate uniform in $t$.
