# A height-independent trace bound for ordinary Foulkes multiplicities

Research draft, 19 December 2026. Independent review is pending. Work in characteristic zero and extend scalars to the complex numbers. For integers $b\ge a\ge2$ and a partition $\lambda=(ab-d,\mu)$ of $ab$, set
$$
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
 d=|\mu|,\quad m=\mu_1,\quad E=\sum_j\mu_j^2 .
$$
Use zero for missing parts. Here $h_i$ denotes a complete symmetric function.

## 1. From the height to the outer degree

**Proposed theorem.** For every height and every gap $b-a$,
$$
                \boxed{\qquad E\le 10^{-60}a^3
                             \quad\Longrightarrow\quad S\le T .\qquad}         \tag{1}
$$
For all sufficiently large $a$ the constant can be replaced by $10^{-18}$. In particular $E=o(a^3)$ suffices eventually. If $m\le C a$ for a fixed $C>0$, this covers every $d=o(a^2)$ and even $d\le 10^{-18}a^2/C$ eventually, since $E\le md$.

The small constants make the estimates easy to separate. The following more useful finite version is the main content of this paper. In the nontrivial range $m>a$ put
$$
                           R=\lceil(am)^{1/3}\rceil .
$$
**Proposition.** If $E\le10^{-18}a^3$ and $d\ge aR$, then each increase of the site count pays for the corresponding increase in the degree cap with a factor of at least $201/200$, as specified in (2) below.

The [earlier trace argument](../pair-trace/Comparison.md) worked with the cube of the height. Its transfers need many occupied sites. At small height there can be very few of them. We separate the short lists of sites before making the transfers. A short list gives an elementary lower bound on the target, but that is only enough to pay for the list itself. We prove a uniform surplus by using several sites of degree two at once. Their Schur type records how many degree-two factors were removed from the input.

The argument compares ordinary multiplicities. It leaves the unrestricted conjecture open.

### 1.1. Reductions and constants

At $b=a$ there is equality. At height greater than $a$ the source vanishes by Pieri. Assume $b>a$ and $\ell(\mu)<a$. For $m\le a$ the first row is legal already at the square since $d+m\le am$. The site cap is automatic and the site count is monotone, as recalled in Section 2. Hence suppose $m>a$.

Under $E\le10^{-18}a^3$ we have
$$
 a>10^{18},\qquad m\le10^{-9}a^{3/2},\qquad
 100\sqrt a<R\le2\cdot10^{-3}a^{5/6}\le 2\cdot10^{-6}a .
$$
Indeed $m^2\le E$, $R>a^{2/3}$ and the upper bound allows for rounding. Also $m\le R^3/a$ and $m\le aR/2$.

For $d<aR$ use the [redistribution bound](../redistribution/Comparison.md) proved in this series, which gives $S\le T$ for $d\le a^2/(10^{14}\log^2 a)$, with natural logarithms. The displayed estimate for $R$ gives this eventually. Under the smaller constant in (1) we have $a>10^{60}$ and $R\le2\cdot10^{-10}a^{5/6}$. At $a=10^{60}$ we have $2\cdot10^4\log^2(a)/a^{1/6}<1$, and the ratio decreases thereafter. This proves the deduction of (1) from the proposition. The rest of the paper proves the proposition without using redistribution.

## 2. Separating the short lists

Write $f(j,t)=[s_{(jt-d,\mu)}]h_j[h_t]$ with zero for an illegal first row. For $a<i\le b$ we prove
$$
 \begin{aligned}
 K_i&=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1),\\
                    K_i&\ge (201/200) C_i .
 \end{aligned} \tag{2}
$$
Summing $K_i-C_i$ gives $T-S$. Let $V$ be the space of transverse letters, of dimension at least $\ell(\mu)$, and $V_v=\operatorname{Sym}^v V$. Use $[U]_\mu$ for multiplicity of the Schur module $S_\mu V$ in $U$.

The algebra of sites has one generator $[u]$ for every monomial $u$ in the transverse letters, extended linearly. In
$$
 P_{j,t}=\operatorname{Sym}^j\Big(\bigoplus_{v=0}^t V_v\Big)
$$
there are $j$ brackets and the degree cap in each is $t$. Derivatives $D_k$ differentiate inside every bracket in letter $k$, by the product rule. Write $H^0$ for the common kernel. By homogenizing each site in an initial letter, the raising equations to that letter are exactly $D_k=0$. Thus $f(j,t)=[H^0(P_{j,t})]_\mu$. Multiplication by $[1]$ and inclusion at higher cap give monotonicity. No site of degree above $m$ contributes, by Pieri. Hence we need only $a<i\le\min(b,m)$.

Write $Q_{j,t}$ for the version with positive brackets only, obtained by setting $[1]=0$, and $L_{j,t}=H^0(Q_{j,t})$. For a multiset $\alpha$ write $\ell(\alpha)$ for its count with repetitions, $n_v(\alpha)$ for its multiplicities, and
$$
       W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v .
$$
Throughout the proof we set
$$
          N=\lfloor a/1000\rfloor,\quad c=\lfloor N/4\rfloor,\quad
          H=\lfloor a/100\rfloor .
$$
By Cauchy, $d\le\sqrt{aE}\le10^{-9}a^2$, so $d+m\le ac$. If one-row factors of degrees $t_1,\ldots,t_s$ occur in a product contributing to type $\mu$, their sum is at most $\sum_{k\le s}\mu_k$, by applying Pieri to those factors first. Thus at most $P=\lfloor E/(c+1)^2\rfloor$ of the factors exceed $c$. Here
$$
           E/N^3\le 8\cdot10^{-9},\qquad P<N/1000 .
$$

### 2.1. The target and the source

We use [Moving equal degrees, Section 3](../degree-shift/Comparison.md). Because $d+m\le ac$,
$$
 K_i=\sum_{\beta}[W_\beta\otimes L_{i-\ell(\beta),c}]_\mu,\qquad
                  c<v\le a\quad(v\in\beta),                         \tag{3}
$$
with $\ell(\beta)\le i$. We will also use $K_i=[L_{i,a}]_\mu$. In brief, first-letter Weyl alternation on $Q_{i,a}$ gives the difference defining $K_i$. After separating $\beta$, the remaining type $\eta$ satisfies $|\eta|+\eta_1\le d-|\beta|+m\le(i-\ell(\beta)-1)c$. In this range the lifting argument of that paper identifies each alternating coefficient with the actual kernel multiplicity.

For $C_i$ take the coefficient of degree $i$ in the last of $a$ arguments. Its kernel is the previous cap space, and its coefficients are invariant under translating the other sites together. This bounds $C_i$ by the multiplicity in $V_i\otimes H^0(P_{a-1,i})$. Filter first by the sum of degrees of brackets above $c$. In the associated graded the derivatives ignore those brackets, since differentiating one strictly lowers that sum. Leading terms therefore give an upper bound using
$$
      V_i\otimes W_\alpha\otimes H^0(P_{a-1-\ell(\alpha),c}),
                   \qquad c<v\le i\quad(v\in\alpha).
$$
Only $\ell(\alpha)<P$ can contribute. In the remaining factor filter by the number $q$ of positive brackets. Above $N$ the associated graded kernels are bounded by $L_{q,c}$, since a linear bracket differentiates to a constant. Keep the entire piece through $N$ together. After deleting the common power of $[1]$ it is $H^0(P_{N,c})$.

This last kernel injects by setting the linear brackets to zero. Indeed invert $[1]$ and translate the letters by $-[x_k]/[1]$ in each coordinate $k$. The translation sends the linear brackets to zero, and invariants are unchanged, since the identity for a constant translation is polynomial in its parameters. Localization is injective. At bracket count $N$, the power of $[1]$ remaining on the slice is determined by the number of nonlinear brackets.

### 2.2. Three bounds to prove

Consequently
$$
                         C_i\le G+U+Z .                              \tag{4}
$$
Here $G+U$ sums $[V_i\otimes W_\alpha]_\mu$ over multisets with entries in $[2,i]$ and at most $N$ entries at most $c$. The part $G$ has $\max\alpha\le N$, and $U$ has $\max\alpha>N$. The empty maximum is zero. There is no duplication because the cut at $c$ recovers the two lists. Every contributing list has length at most $N+P<2N$.

The sum $Z$ uses weights $[V_i\otimes W_\alpha\otimes L_{q,c}]_\mu$, with
$$
 \begin{gathered}
 N<q\le a-1,\qquad c<v\le i\quad(v\in\alpha),\\
             j=1+q+\ell(\alpha),\qquad
             j+\max(a+1,\max\alpha)\le a+i .
 \end{gathered}
$$
This enlargement includes all required states with $j\le a$.

We will prove
$$
              U\le10^{-5}G,\qquad Z\le10^{-5}K_i,\qquad
                              K_i\ge(1+1/103)G .                    \tag{5}
$$
These estimates imply (2), since $(1+10^{-5})/(1+1/103)+10^{-5}<200/201$. We use the same $K_i$ in both estimates and need no independence between them.

## 3. The two bounds from pair traces

Here are the details of using the [pair trace argument, Sections 4 to 6](../pair-trace/Comparison.md) with $N$ in place of the height. Put $F=\lceil N/7\rceil$. In $U$ remove a largest degree $D>N$, retaining $V_i$. In $Z$ do the same when $\max\alpha>a+1$. These are internal steps. Set $t_0=D-F$.

In the remaining states of $Z$ take a final step. Use $D=j+1$ and $t_0=a-F+1$. Transfer $i-D$ powers from $V_i$ to new linear brackets, leaving $V_D$. This is injective since $D\ge q$, and commutes with the derivatives on $Q$ since they kill linear brackets. Indeed, fixing the monomial of nonlinear brackets leaves the usual two-position lowering operator with at most $q$ letters in the receiving position. The exponent is nonnegative by the enlargement in Section 2.

In each case write $\gamma$ for the unmarked multiset. Choose $t_0\le t<t_0+F$ with $t+1$ absent from $\gamma$. Lower each of its $L$ entries above $t$ by one. Insert an ordered pair $x,y$ of new, distinct degrees with
$$
               c<x,y\le t_0,\qquad x+y=D+L.
$$
Polarize $V_D$ into $V_y\otimes V_{D-y}$ and move the $L$ letters into the latter factor. These are injective two-position transfers since the lowered donors remain above $t$. The product respects equal-degree symmetry. The pair has second row at most $L$ on the image, by Pieri from $V_D\otimes V^{\otimes L}$.

In $U$ the number of entries through $c$ is unchanged, so the output belongs to $G+U$. In an internal step of $Z$, $q$ is unchanged, $j$ increases by one and the maximum drops by at least one. A final step ends in (3) since the new low count is $q+i-D=i-\ell(\gamma)-2$.

For each input of positive weight there are at least $F/2$ choices of $t$ and $N/4$ choices of the ordered pair for each $t$. Indeed $L\le P<N/1000$, and before exclusions the count is
$$
         \min(D+L-2c-1,\ 2t_0-D-L+1)\ge N/2 .
$$
Use $D\ge N+1$ in the internal steps and $N+1\le D\le a+P$ in a final step. At most $2P+1$ pairs are excluded. Given the output and ordered pair there are at most $2F$ inverse choices within each step. At fixed $t$ the number $L$ is read above $t$, hence $D=x+y-L$. This recovers the marked input, including $q=D-2-\ell(\gamma)$ in a final step. The union of possible internal intervals has length at most $F+P$.

On two one-row factors set $J_{xy}$ equal to the sum of swaps between letters in those factors plus $\min(x,y)$ times the identity. Its eigenvalue at $(x+y-s,s)$ is
$$
                    (\min(x,y)-s)(\max(x,y)+1-s).                   \tag{6}
$$
It is positive semidefinite and exceeds $N^2/10$ on the image above. Sum over ordered pairs among degrees occurring exactly once in the output multiset above $c$, keeping $V_i$ separate when present. By the quadratic Casimir calculation in the earlier paper the operator sum on type $\rho$ of these listed factors is
$$
 \kappa(\rho)-\kappa(t_1,\ldots,t_l),\qquad
 \kappa(\xi)=\sum_j \xi_j(\xi_j-2j+1),
$$
where $t_1>\cdots>t_l$ are the listed degrees. This is at most $E$ since $\rho\subseteq\mu$ and $t_l>c\ge 2l$ for a nonempty list.

Summing traces on multiplicity spaces now gives, with $\epsilon=160 E/N^3$,
$$
              U\le\epsilon(G+U),\qquad Z\le\epsilon(Z+K_i).
$$
Indeed the lower weight per input is at least $(FN/8)(N^2/10)$ and the upper bound per output is $2FE$. Since $\epsilon\le1.28\cdot10^{-6}$, the first two bounds of (5) follow.

## 4. Independent contributions from several double sites

Call a degree-two site a double. Let $B$ count doubles, let $\delta$ be a multiset of $l$ degrees in $[3,H]$, and put $p=i-l-B$. We use $l+B\le H$. With $\nu$ a partition of $B$, write $(p,2\nu)$ for the shape with top row $p$ and all subsequent parts doubled from $\nu$. Let
$$
               A_B=\sum_{l,\delta,\,\nu\vdash B}
                       [S_{(p,2\nu)}V\otimes W_\delta]_\mu ,
                  \qquad J=\sum_{1\le B\le H} A_B .
$$
The required lower bound is
$$
                        K_i\ge A_0+J,\qquad A_0\ge G .              \tag{7}
$$
The second inequality follows by moving one letter from $V_i$ to each entry of a list in $G$. The transfers are injective, commute, and raise each ordinary degree by one. In general $E_{k0}$ from degrees $(p,z)$ is injective for $p>z$, since its squared norm on a unit vector exceeds that of the reverse operator by $p-z$. The resulting list recovers the original.

We prove the first inequality by extending the [test with one double](../sparse-increments/Blocks.md) to all $B$. The proof also gives the transfers needed later.

### 4.1. The first row as a donor

Realize the donor in
$$
                       V_p\otimes\operatorname{Sym}^B V_2
$$
with position $0$ for its first factor and positions $1,\ldots,B$ for the doubles. Write $E_{jk}$ for the derivation replacing a letter at $k$ by the same letter at $j$. The common kernel of $E_{0j}$ for $1\le j\le B$ contains the direct sum of $S_{(p,2\nu)}V$ over $\nu\vdash B$.

Here are details of the assertion and the estimates. Use first the full ordered product, with the factorial monomial inner product so that $E_{0j}^*=E_{j0}$. On a type $\chi$ of the last $2B$ letters and a Pieri summand $\tau$ of $V_p\otimes S_\chi V$, the operator $\sum_j E_{j0}E_{0j}$ has eigenvalue
$$
            2B+\tfrac12(\kappa(\tau)-\kappa((p))-\kappa(\chi))
                         =\tfrac12(\kappa(\tau)-\kappa((p,\chi))).
$$
This follows by expanding the derivations, which gives $2B$ plus the cross swaps. By interlacing, $\tau$ is obtained from $(p,\chi)$ by moving boxes from below to the first row. Each move increases half the content expression $\kappa$ by at least $p-2B$. Thus the kernel has type $(p,\chi)$ and all other eigenvalues are at least $p-2B$. For the symmetric part in the doubles we only need that each $S_{2\nu}V$ occurs in $\operatorname{Sym}^B V_2$. In the symmetric matrix of generators $[x_jx_k]$ take the product of the leading minors of orders given by the column heights of $\nu$. It is a highest vector of weight $2\nu$ by row and column operations, nonzero on a diagonal matrix. Shapes too long for $V$ are omitted.

To transfer to an ordinary site $k$ of degree $z$, apply $E_{k0}$ and then project onto the new common kernel. In our applications $p\ge a/2$, $B\le H$ and $z\le 2H$. For a kernel vector $f$ the unprojected squared norm is at least $(p-z)\|f\|^2$ by the commutator. Since $E_{0j}E_{k0}f=-E_{kj}f$, the squared norm lost is at most
$$
                     \frac{2B(z+1)}{p-1-2B}\|f\|^2 .
$$
Indeed the two-position strings bound the squared norm of $E_{kj}$ by $2(z+1)$ on degrees $(z,2)$. The loss is strictly smaller than the lower bound. The projected transfers therefore are injective.

They commute in the following sense. The common kernel is the orthogonal model of the quotient by the sum of the images of $E_{j0}$ from adjacent degrees. The transfers commute with these operators and each other before projection. Hence one may project just at the end. The unprojected transfers act as the identity on the double letters, and the kernel projection is block diagonal in $\chi$. Thus each specified tail $2\nu$ is preserved. Equal receivers raised equally retain their symmetry.

### 4.2. A quotient test on blocks of sites

By $K_i=[L_{i,a}]_\mu$ we may count multiplicities in the quotient of polynomials of degrees $1,\ldots,a$ at each of $i$ sites by the images of multiplication by the coordinates of the sum of sites, dropping overflow. The multipliers have positive degree at every site. This is the adjoint description in the factorial monomial metric, with site symmetry imposed by averaging.

Polarize the first part of the donor on $p$ singletons, take its $B$ doubles and the $l$ other sites, then average over site permutations. Suppose a sum of such vectors is zero in the quotient. Replace each site by $z_j u_j$ and divide by $\prod_j z_j$. The result is in the ideal generated by $z_j^a$ and the coordinates of $\sum_j z_j u_j$. In disjoint blocks set $z_j=c_j t$ with a separate variable $t$ per block and $\sum c_j u_j=0$ in each block. Put the other $z_j$ equal to zero, leaving their directions free. Every coefficient with all block exponents below $a$ vanishes.

Choose a putative relation with a nonzero component of maximal $l+B$. Use one block for each of its nonsingletons and request exponent one less than the corresponding degree. Each block must contain a nonsingleton, hence exactly one. The multiset and $B$ are recovered. The sites in each block have the same combinatorial weight for carrying the nonsingleton, by averaging.

For ordinary degrees use two identical directions with scalars $(1,-1)$ for even exponents and three identical directions with scalars $(1,1,-2)$ for odd exponents. Since these exponents are at least two, their power sums are nonzero. Substitution transfers one or two singleton letters into each ordinary site, up to nonzero factors from polarization. At most $2l$ such transfers are needed and $2B$ singleton letters can still be used in the double tests. The first part remains at least $i-3H$ before those tests. Section 4.1 proves injectivity after projection. The next test vanishes on the discarded subspace and is injective on the common kernel.

### 4.3. The simultaneous double test

Write $p$ now for the remaining singleton degree before testing the doubles. Give each double a triple of directions $x,y_j,x+y_j$ with scalars $1,1,-1$. Give the unused singletons direction $x$. If $F$ is polarized, the action on a triple with two singleton positions, shown after the semicolon in the formula, is
$$
 \begin{aligned}
 &F(x,x\,;\,y_j,x+y_j)+F(y_j,y_j\,;\,x,x+y_j)
                      -F(x+y_j,x+y_j\,;\,x,y_j)\\
 &\qquad=F(x,x\,;\,y_j,y_j)+F(y_j,y_j\,;\,x,x)
                             -2F(x,y_j\,;\,x,y_j).
 \end{aligned}
$$
Thus in tensor notation pair each of the $2B$ double letters $s$ with a different donor letter $d_s$ and apply
$$
                        A=\prod_s (1-(s\,d_s)).
$$
Evaluate the donor at $x$ and each double at its own $y_j$. If the input belongs to an image of $E_{j0}$ the triple for $j$ gives zero. Indeed the transferred letter occupies one of its two positions, and was symmetric with both paired donor letters. Equivalently one can use the linear dependence in that triple. This proves the assertion about discarding the orthogonal complement.

Let $P_0$ average the $p$ donor letters. On any input tensor $f$ in the common kernel, symmetrizing the donor and any single double letter $s$ gives zero. Writing $\mathcal D$ for the donor positions, we get
$$
                 (1+\sum_{d\in\mathcal D}(s\,d))f=0 .
$$
For a subset $I$ of the $2B$ letters, $k=|I|$, one has
$$
 P_0\prod_{s\in I}(s\,d_s)f
                   =\frac{(-1)^k}{\binom pk}\operatorname{Sym}_I f ,           \tag{8}
$$
where $\operatorname{Sym}_I$ is the average over permutations of $I$. For the induction, isolate the last $s$, apply the displayed kernel relation, multiply on the left by the earlier swaps and average the donor. The $p-k+1$ unused donor choices give equal terms. Each used donor choice instead gives the corresponding transposition of $s$ with an earlier letter, on the left of the earlier product. Together with the identity these $k$ choices turn the preceding symmetrization into $k\operatorname{Sym}_I$. This proves (8).

Expanding $A$ now gives
$$
           \langle f,Af\rangle
                 =\sum_I\binom p{|I|}^{-1}\|\operatorname{Sym}_I f\|^2
                   \ \ge\ \|f\|^2 .                                \tag{9}
$$
If evaluation vanished for all $x,y_j$, polarization would make the projection of $Af$ onto the tensors symmetric in the donor and separately in each double zero. That subspace contains $f$, contradicting (9) for nonzero $f$. This establishes joint injectivity for the selected profile, including different $\nu$. It rules out a relation of maximal count and proves (7).

## 5. Removing the initial doubles

Fix a contributing term $V_i\otimes W_\alpha$ in $G$. Let $C$ count its degree-two entries, and let $\gamma$ be the remaining list of length $l$. There are at least $R$ entries of $\gamma$ of degree at least $20R$. Otherwise
$$
          d\le m+RN+ 2N\cdot20R<aR ,
$$
by Section 1. Rank the entries of $\gamma$ in decreasing order with ties broken arbitrarily for tests on labeled positions. The rank tests respect multiplicities by inclusion into ordered tensor products, keeping symmetry on unselected equal factors.

We recall the two tests of [Surplus, Section 3.1](../sparse-increments/Surplus.md). For $C>0$ separate one double and project it with the donor to $(i,2)$. For $C\ge2$ also separate a pair and project the pair with the donor to $(i+2,2)$. Retain all multiplicities, at most two in the pair test since $\operatorname{Sym}^2 V_2=S_{(4)}V\oplus S_{(2,2)}V$. By symmetry one test of each kind suffices. On their joint kernel all doubles with the donor embed into
$$
                          V_{i+2C-1}\otimes V_1 .
$$

For clarity, the reason for this last assertion is as follows. On each pair of doubles with the donor, the single tests restrict the expectation of the sum of cross differences $1-(s\,t)$ between donor and pair to at most $2(i+2)$ on unit vectors. This is (6) subtracted from the appropriate constant. On a type with $k$ boxes below the first row the lower bound is $(i-4)k$ by horizontal Pieri, as in the cited proof. The conditions on this triple are invariant under its letter group. Thus only $k\le2$ is possible. The pair test excludes $(i+2,2)$ and $(i+2,1,1)$ cannot occur by Pieri. Only trivial and standard permutation types remain, also for a single double.

Let $A$ now be the sum of cross differences between the donor and all $2C$ letters. Products of two disjoint cross differences kill the vector, as does alternation on any triple involved in two overlapping swaps, by the local conclusion for at most two doubles. The diagonal terms in $A^2$ give $2A$. For overlapping swaps $s,t$ with third swap $u$, the anticommutator of their differences is $(1-s)+(1-t)-(1-u)$ plus six times the triple alternator. Dropping the negative term gives $\|Af\|^2\le(i+2C)\langle Af,f\rangle$. On a component with $k$ boxes below the first row the eigenvalues are at least $(i-2C)k$. Indeed for outside type $\chi$ and added horizontal strip with row counts $b_j$, the cross difference has scalar
$$
       \sum_j b_j(2C-\chi_j)+\sum_{j<t} b_j b_t+\sum_j(j-1)b_j .
$$
The terms involving $b_1$ alone or paired with the others give $b_1 k$, and $b_1\ge i-2C$. The same argument gives the preceding local lower bound. As $i>6C$, the joint kernel has only the one-row type and first hook. Each has multiplicity one, by counting weights with zero and one occurrence of a second letter. This proves the embedding. The tests act only on the donor and doubles, so the remaining factors can be tensored throughout.

### 5.1. The two test images

For these images take $B=1$ in Section 4. After removing one or two doubles, raise every remaining degree by one and give one or three more letters, respectively, to a maximal site. These are exactly the transfers needed from the donors $(i,2)$ and $(i+2,2)$ to end at first part $i-l'-1$, with $l'$ the number of remaining ordinary sites. An extra positive increase on a maximum makes it unique, so one can first separate it from its equal group. The output degrees are at most $N+4$, and $l'+1\le H$.

In either case undo the extra increase on the maximum, subtract one from all ordinary degrees and restore the removed doubles. Thus the sums of the ranks of the single and pair tests on multiplicity spaces over all profiles are at most $J$ and $2J$, respectively. Full image dimensions used as upper bounds need no independence between the tests.

### 5.2. What remains

Including $C=0$, we bound the joint kernels by the multiplicities in
$$
           V_r\otimes V_e\otimes W_\gamma,\qquad
           e=\mathbf1_{C>0},\quad r=i+2C-e .                       \tag{10}
$$
We use one or two positions among the first $R$ of $\gamma$. We will average over the ranks chosen, including ranks with the same degree.

## 6. Most of the rank tests succeed

Work in the labeled realization of (10) and let $v_1,\ldots,v_R$ be the first $R$ degrees. All are between $20R$ and $N$. On type $\mu$ the positive operators of (6) satisfy
$$
 \begin{aligned}
            \sum_j J_{r,v_j}&\le rm+RN\le 2rm ,\\
            \sum_{j<k} J_{v_j,v_k}&\le (m+2R)RN .
 \end{aligned}                                                       \tag{11}
$$
For the first sum combine the $R$ positions into type $\chi$, then add $r$ boxes by Pieri. The cross swaps have scalar equal to the sum of the contents of the added boxes minus $\binom r2$. Each content is at most $m$ since the resulting type is contained in $\mu$. Add the total of the $v_j$. For the second use the sum formula of Section 3 on the ordered tensor product, where repeated degrees are allowed at distinct labeled positions. The same calculation holds because the minimum for a pair is still the later degree. Here $\kappa(\chi)\le m|\chi|$ and $\kappa((v_j))\ge-2R|\chi|$.

For a single rank $j$ keep only pair types $(r+v_j-s,s)$ with $s\ge3R$. On each discarded type $J_{r,v_j}\ge rR$ by (6). Thus the sum of squared norms lost on a unit vector is at most $2m/R$, which is less than $R/2$.

For ranks $j<k$, write $v=v_j$, $u=v_k$. Project $V_r\otimes V_v\otimes V_u$ to types $\tau$ with $\tau_3\ge3R$. On the discarded space,
$$
        \frac{J_{v,u}}{R^2}+\frac{J_{r,v}+J_{r,u}}{rR}\ \ge\ 1 .    \tag{12}
$$
Indeed first combine $v,u$ into $\chi=(v+u-t,t)$. When $t<5R$ the first term suffices. Otherwise at least $2R$ boxes move up from the third row in passing from $(r,\chi)$ to $\tau$. Interlacing gives $\tau_2\le\chi_1$, $\tau_3\le\chi_2$. The sum of the two donor operators has scalar $(\kappa(\tau)-\kappa((r,\chi)))/2$. Each upward move to the first row contributes at least $r-\chi_1\ge r/2$. Both terms in (12) are diagonal for this coupling, proving the bound for the discarded projection.

The total squared norm lost over pairs is therefore at most
$$
           (m+2R)N/R+2m<\tfrac12\binom R2 ,
$$
since $R^3\ge am$, $N\le a/1000$ and $m/R^2\le R/a\le2\cdot10^{-6}$. Thus for either test the average retained squared norm is at least one half. Taking traces on the original multiplicity space shows that its dimension is at most twice the average of the ranks of the retained projections. Indeed the restrictions of orthogonal projections have singular values at most one. This argument does not require individual rank tests to preserve symmetry in the marked positions.

## 7. Recording the count in the target

We pay for the spaces in (10) by $J$. For each test, decompose the marked factors with $V_r\otimes V_e$, leaving the unmarked factors symmetric within each degree. We construct embeddings up to bounded multiplicity into
$$
                S_{(i+2C-2B,\,2\nu)}V
                      \otimes W_{\mathrm{marks}}             \tag{13}
$$
before the final transfers. Here $W_{\mathrm{marks}}$ denotes the ordered product of the marked one-row factors, even for equal degrees. The phrase up to multiplicity means an embedding into a stated number of copies, by comparing irreducible multiplicities in characteristic zero. No preferred choice of embedding is needed.

### 7.1. Zero through R original doubles

Take $B=\max(1,C)$, $\nu=(B)$. For a single successful mark of degree $v$ the type $(r+v-s,s)$ with $s\ge3R$ receives $e$ additional boxes by Pieri. Each resulting type $\rho$ occurs in $S_{(i+2C-2B,2B)}V\otimes V_v$. Indeed
$$
                \rho_1\ge i+2C-2B\ge \rho_2\ge 2B\ge\rho_3
$$
by $s\le v\le N$ and $\rho_3\le1$. At most three original paths yield $\rho$, by deleting the last box when $e=1$. This proves the embedding into three copies of (13).

Leave the mark at $v$, raise every other degree at least $v$ by one, and leave lower degrees alone. The mark is unique. If $k$ entries are below $v$, the number of transfers still needed to reach first part $i-l-B$ is
$$
                   (l+2C-B)-(l-k-1)=k+1+2C-B .
$$
Give these to a single maximum. They are nonnegative even for $C=0$. When the number is positive the maximum becomes unique.

**Inversion at fixed input rank $j$.** Before the final increase, the mark is the last of the original group of equal values $v$. Its output rank $D$ is either $j$ or the position immediately after the constant run containing position $j$. The latter holds if $j<D$, since the earlier positions in the group are now $v+1$ and the mark is $v$. Increasing a maximum can break this run at its first position. To cover this possibility when $j=1$, also allow the position immediately after the run starting at position two. Endpoints outside the list are ignored. Thus there are at most three choices.

For each such $D$, $k=l-D$. The donor shape fixes $C$ except that $B=1$ allows $C=0,1$. Undo the last increase on a maximum. Its size is now known, even if the maximum was the mark. Lower by one all entries before $D$, keep the others, and restore $C$ doubles. This recovers the input. With at most six inverses, three copies in (13) and the factor two in Section 6, this part of (10) costs at most $36J$. The same bound works for each rank, so averaging introduces no further factor.

### 7.2. More than R original doubles

Use two successful marks $v\ge u$ of ranks $j<k\le R$. Set $M=\lceil\sqrt a\rceil$, and let
$$
       b_1=M+1+\lfloor C/M\rfloor,\qquad
       b_2=1+(C\bmod M),\qquad B=b_1+b_2,\qquad \nu=(b_1,b_2).
$$
The donor tail recovers $C$, and $B\le3M+1<R/2$. In (10) we have $e=1$. We claim that eight copies of (13) suffice.

Indeed write the original Pieri path as
$$
       (r)\ \longrightarrow\ (r+v-t,t)\
           \longrightarrow\ \tau\ \longrightarrow\ \rho
$$
using degrees $v,u,1$. We have $\tau_3\ge3R$. Define $t'=\max(t,\rho_3)$, so $t\le t'\le t+1$. Replace the first two shapes by
$$
 \begin{aligned}
      &(r+1-2B,2b_1,2b_2),\\
      &\theta=(r+1+v-t'-2b_2,\ t',\ 2b_2).
 \end{aligned}
$$
These and $\rho$ form a Pieri path using $v,u$. For the first step $t'\ge t\ge\tau_3\ge2b_1$ and $t'\le v+1$, so $\theta_1\ge r+1-2B\ge t'$. For the second,
$$
              \rho_1\ge\theta_1\ge\rho_2\ge t'\ge\rho_3\ge2b_2\ge\rho_4.
$$
Here $\theta_1\le r+v-t$, $\rho_2\le v+u+1$, and $\rho_4\le1$. For each path obtained this way there are at most two choices of $t$ and four choices of the row of the last added box. This proves the claim.

Raise the high mark to $v+2$ and leave the low mark at $u$. On the other entries apply the rule
$$
          z\longmapsto
            \begin{cases}
             z+2 & z>v,\\
             z+1 & u\le z\le v,\\
             z   & z<u .
            \end{cases}                                             \tag{14}
$$
Both marks are unique, also when $v=u$. Let $A$ be the first rank in the original group of $v$ and $D$ the last rank in the group of $u$. These are the ranks of the two marks after the change. Put $h=A-1$ and $k_0=l-D$. The number of transfers used is $l-k_0+h$. Give the remaining $k_0+2C-B-h$ transfers to one maximum. This is positive since $h<R<C$ and $B<R/2$.

**Inversion at fixed input ranks $j<k$.** In the output $A$ is $j$ or the position immediately before the constant run containing position $j$. Indeed when $A<j$ all positions from $A+1$ through $j$ have degree $v+1$, and $A$ has degree at least $v+2$. Similarly $D$ is $k$ or the position immediately after the constant run containing position $k$. When $k<D$ the positions from $k$ through $D-1$ have degree $u+1$, and $k\ge2$ prevents interference from the last increase. These statements hold for $v=u$ as well.

Given $A,D$, read $C$ from the shape and undo the last increase. Decrease the entries through rank $A$ by two and those strictly between $A,D$ by one, then restore $C$ doubles. There are at most four inverses. Thus this part of (10) costs at most $2\cdot8\cdot4J=64J$.

All transfers in Section 7 stay in the range of Section 4. Indeed $l+C<2N$, $l+B\le 2N+1$, and even after the last increase the largest degree is at most $N+2+l+2C\le5N+2<H$. The first part ends at $i-l-B$. For each step we may separate marked factors by inclusion from their symmetric groups. The unmarked groups keep distinct degrees and their symmetries. A final positive increase separates its maximum strictly from the rest. Thus no injection through averaging a mark into an old group is assumed.

## 8. Conclusion and scope

Taking the two test ranks and their joint kernel gives an upper bound on each input multiplicity. We have proved
$$
                    G\le(1+2+36+64)J=103J .
$$
Together with (7) this gives $K_i\ge(1+1/103)G$, completing (5) and the proposition. In particular the comparison is strict in the proposition if some $C_i>0$.

As an illustration take $a=10^{24}n^4$, $b=2a$, and $\mu=((2a)^q)$ with $q=2\cdot10^4 n^4$ and $n$ an integer at least $10^{10}$. Then $E/a^3=8\cdot10^{-20}$, $d/a^2=4\cdot10^{-20}$ and $d\ge aR$ since $R\le 2a^{2/3}$ and $a^{1/3}\ge 10^{21}$. The height is $q+1$, much smaller than $a$. The height test $100E\le(q+1)^3$ fails. The area has a fixed positive ratio to $a^2$, so the earlier bound by $a^2/(10^{14}\log^2 a)$ also fails eventually.

Here $T>S>0$. On $a$ arguments sum the $b$-th powers of the determinants with rows indexed by subsets of size $q+1$ and columns the constant one and the first $q$ coordinate letters. The result is translation invariant and highest of type $\mu$. Every argument has degree at most $b$. On the $q$ basis vectors scaled by independent parameters, and all other arguments zero, its value is $(a-q)$ times the product of the parameters to power $b$, since $b$ is even. Thus the degree-$b$ coefficient is nonzero and $C_b>0$.

The large-area argument still needs a small ratio $E/a^3$. In Section 3 the weighted number of overlapping images may otherwise exceed the available trace bound. For instance a positive fraction of $a$ rows of length $2a$ can already exceed the hypothesis by many orders of magnitude. The simultaneous double test supplies a surplus for short lists, but does not by itself control that overlap on long lists. No assertion about the rank of the canonical Foulkes–Howe map is made.
