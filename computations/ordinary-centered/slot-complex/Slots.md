# Two boxes per factor in ordinary Foulkes multiplicities

Research draft of 21 December 2026 in characteristic zero. This argument and the earlier results it uses await independent mathematical review. There is no formal verification or numerical onset. The unrestricted comparison remains open.

## 1. Main result

For $b\ge a$ and $\lambda=(ab-B-p,B,\nu)$ a partition of $ab$, put
$$
        p=|\nu|,\qquad
        c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b]).
$$
Thus $p$ counts the boxes below the first two rows. Work over the complex numbers.

**Theorem 1.** Fix $0<\epsilon<2$. For every sufficiently large $a$ and all $b\ge a$,
$$
                \boxed{\quad p\le(2-\epsilon)a
                                    \quad\Longrightarrow\quad c_\lambda\ge0 .\quad}    \tag{1}
$$
There is no further condition on the individual rows or columns of $\nu$. **Theorem 7** allows us to set aside any fixed number of initial rows of $\nu$ in (1), provided $p=O(a)$. Its examples have $p/a$ tending to arbitrarily large constants.

**Theorem 2.** Fix $0<\delta<1/8$. Suppose that
$$
 \begin{gathered}
          b>a,\qquad a\longrightarrow\infty,\qquad
                L=a/\sqrt B\longrightarrow\infty,\qquad L\le(\log a)^2,\\
                          a/2\le p\le(2-4\delta)a .
 \end{gathered}                                                                    \tag{2}
$$
Then eventually $c_\lambda\ge0$. The relative formula of Section 8 applies, including exact equality when the main sum is zero.

To deduce Theorem 1, choose $4\delta\le\epsilon$. On an unbounded sequence of failures, the [earlier area theorem](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree) gives $p>a/2$ eventually. The [second row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$ and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B+p>a^2/(10^7\log a)^2$. Since $p\le2a$ this implies $L\le(\log a)^2$ eventually. The diagonal is equality, so Theorem 2 excludes such a sequence.

We use G for [Counting occupied factors](../generator-count/Count.md) and P for [The pole at one](../pole-count/Pole.md). G uses a height condition in the range (2). P gives a comparison at all heights for $p\le a+(aB)^{1/3}/1000$ in that range. The new argument replaces the endpoint estimate P (5). It uses the counting estimate of G and the later tag change of P. It does not use the redistribution of all pairs in P, Lemma 4.

**Idea.** A large number of occupied factors forces many singletons unless the exterior columns in the Weyl denominator are long. Those columns occur with signs. We realize the terms beyond the cutoff as Euler characteristics of complexes. Their cohomology is zero above a degree depending only on $\delta$. To bound the Euler characteristic it is therefore enough to use a bounded number of exterior letters.

The calculation for the empty site is important. For the part independent of the inner degree, multiplication by an empty site makes a direct system. Subtracting its limit leaves a quotient in which every extra site is nonempty. Two shifted rows of scalar variables then have full rank on projective space. When the inner degree occurs through an excluded factor, differentiation on that factor eliminates one of the two rows instead.

## 2. A bound for a complex of linear forms

We first give the cohomology bound used twice below. Let $R=\mathbb C[P_1,\ldots,P_m]$, graded by total degree, $m\ge2$. Let $W,D$ be finite-dimensional vector spaces, with $d=\dim D\ge1$. Suppose a matrix $M$ of linear forms gives a surjection on every fiber
$$
        W\otimes\mathcal O\longrightarrow D\otimes\mathcal O(1)
                              \quad\text{on }\mathbf P^{m-1}.
$$
For any finite-dimensional $X$ take the complex in degrees $i\ge0$
$$
     R_{u+i}\otimes\operatorname{Sym}^{k-i}(W\otimes X)
                          \otimes\bigwedge^i(D\otimes X) ,                       \tag{3}
$$
where $u\ge1$, $k\ge0$. The differential replaces a symmetric factor $w\otimes x$ by $M(w)\otimes x$ in the exterior product, multiplying the polynomial by the corresponding linear forms. It is extended by the usual derivation rule, with zero differential on the exterior letters and the polynomial ring.

**Lemma 3.** The cohomology of (3) is zero in degrees $i>d^2 k/u$. The same bound holds on every grading preserved by the differential.

**Proof.** Let $F$ be the kernel bundle. Replace $R_{u+i}$ by $\mathcal O(u+i)$ in (3). This resolves $\operatorname{Sym}^k(F\otimes X)(u)$ in cohomological degrees starting at zero. Indeed locally split the surjection. On the complementary variables the differential is polynomial differentiation followed by exterior multiplication, exact in positive total degree by contraction with the Euler field. The line bundles have vanishing higher cohomology, so (3) computes the cohomology of the indicated bundle. We use the [cohomology of line bundles on projective space](https://stacks.math.columbia.edu/tag/01XS) throughout.

By Cauchy it suffices to bound $H^i(\mathbf S_\tau F(u))$ for $|\tau|=k$. Write $r=\operatorname{rank}F$ and assume $\ell(\tau)\le r$. Rank zero is immediate. Two facts give the bound.

* For a partition $\beta$ of width $w$, $\mathbf S_\beta F(v)$ has no higher cohomology when $v\ge dw$. Indeed take the complement in the $r$ by $w$ rectangle, obtaining $\mathbf S_\beta F=\mathbf S_{\beta^c}F^\vee\otimes(\det F)^w$. The determinant contributes $\mathcal O(-dw)$ up to a constant line. To see acyclicity of $\mathbf S_{\beta^c}F^\vee(t)$ for $t\ge0$, resolve $F^\vee$ by $D^\vee\otimes\mathcal O(-1)\to W^\vee\otimes\mathcal O$ and take tensor powers. In degree $-j$ the twisted resolution has only copies of $\mathcal O(t-j)$. Higher cohomology could occur only in degree $m-1$ for $j\ge t+m$, giving negative total degree. Hence the tensor power has no higher cohomology. The Schur functor is a direct summand.
* If $\alpha$ has $s$ rows, $\mathbf S_\alpha F$ has a resolution to the right with terms direct sums of $\mathcal O(j)$ in degrees $0\le j\le ds$. Use the sheaf complex of (3) without the twist, with auxiliary space $\mathbb C^s$ in place of $X$, and take the multiplicity space of $\mathbf S_\alpha\mathbb C^s$. The exterior factor vanishes above $ds$.

Split $\tau$ into the initial rows $\alpha$ longer than $u/d$ and the remaining rows $\beta$. By the Littlewood–Richardson rule $\mathbf S_\tau F$ is a direct summand of $\mathbf S_\alpha F\otimes\mathbf S_\beta F$ since $\tau/\alpha$ is a translated copy of $\beta$. Tensor the second resolution by $\mathbf S_\beta F(u)$. All its terms are acyclic by the first fact. Thus cohomology can occur only through $ds\le d^2k/u$. This proves the lemma.

## 3. A complex for the two leading rows

From now on assume (2). Set
$$
        J=\lfloor(1-\delta)a\rfloor,\qquad R=\frac{\sqrt B}{(\log L)^{3/4}}.
$$
In particular $B/a\to\infty$, $B/a=o(R)$, $\log a=o(R)$ and $B>p$ eventually. We work at scalar grade $B$ and transverse degree $p$ throughout. Let $X$ be the space of transverse letters of dimension at least $p$, with basis $x_i$. The letter $t$ has scalar weight $q$. Write $V_i=h_i(X)$, $\mathcal H(X)=\sum_{i\ge0}V_i$ and $\mathcal S[F]=\sum_{i\ge0}h_i[F]$. Characters use the same notation as the spaces.

For $(n,f)=(b,a)$ or $(a,b)$ put
$$
     H=\operatorname{Sym}(\mathbb C t\oplus X),\qquad
     U_f=\bigoplus_{d>f}\operatorname{Sym}^d(\mathbb C t\oplus X).
$$
The orientation $h_n[h_f]$ evaluated at the alphabet $1+q+X$ is the character of $\operatorname{Sym}^n(H/U_f)$. By the product identity for symmetric and exterior powers this is the alternating sum, with signs $(-1)^s$, of the characters
$$
              \operatorname{Sym}^N H\otimes\bigwedge^s U_f,\qquad N=n-s .         \tag{4}
$$
Call the $N$ symmetric factors positive sites and the $s$ alternating factors upper sites. A site has scalar degree $v\ge0$ and transverse size $i\ge0$, with $v+i>f$ on an upper site. In particular we have made no extension to fictitious negative scalar levels.

**The differential.** On polynomials in the site variables use the operators
$$
       A_i=\sum_{u\ {\rm positive}}\partial_{x_{u,i}},\qquad
       T=\sum_{u\ {\rm positive}}\partial_{t_u},\qquad
       D_i=\sum_{u\ {\rm all}} t_u\partial_{x_{u,i}} .
$$
They preserve the symmetries and the upper site condition. The only nonzero brackets are $[T,D_i]=A_i$ and their reverses. Tensor (4) with the exterior algebra on letters $a_i,b_i,w$ of weights $x_i,x_i/q,q$ respectively, in cohomological degree one. Use the Chevalley–Eilenberg differential
$$
 \begin{aligned}
   dF&=\sum_i a_i A_i F+\sum_i b_iD_i F+wTF,\\
   d a_i&=-w\wedge b_i,\qquad d b_i=d w=0 .
 \end{aligned}                                                                    \tag{5}
$$
Extend by the graded rule. The brackets give $d^2=0$. This complex $C_N^s$ is equivariant for $\operatorname{GL}(X)$ and the scalar grading. For $s=0$ the superscript is independent of $f$.

Write $\chi$ for the alternating character in cohomological degree. In (5) every exterior letter has nonnegative combined degree (scalar plus transverse). Consequently
$$
             s\le (B+p)/(f+1)=O(B/a)=o(R),\qquad N-J\ge\delta a/2              \tag{6}
$$
for any contributing term eventually. In particular $N>0$. The Euler factor of the exterior algebra is $(1-q)/(\mathcal H(X)\mathcal H(X/q))$. By [binary Weyl extraction](../linear-area/Area.md#2-interpolation-with-fixed-columns), $c_\lambda$ is the multiplicity of $q^B s_\nu$ in the difference of the two sums $\sum_s(-1)^s\chi(C_{n-s}^s)$ in the indicated order.

**Lemma 4.** At these grades $C_N^s$ has zero cohomology in positive degrees.

**Proof.** Filter by the number of $b$ letters, taking the translations $A_i,T$ first. In the positive site variables split off the mean of each coordinate. The translation complex is polynomial de Rham in those means, with cohomology only in degree zero. This computation respects both gradings and site symmetries. Taking symmetric or alternating parts is exact. The remaining site polynomials have centered positive coordinates and all upper coordinates. The operator induced by $D_i$ replaces $x_i$ by $t$ in each copy, with the variables in the positive copies now centered. These are the actions $E_{ti}$ of the matrix units for $\mathbb C t\oplus X$ on a polynomial representation.

For clarity, choose the unitary inner product on a tensor realization of the coefficients, so $E_{ti}^{\dagger}=E_{it}$. With $\epsilon_i$ exterior multiplication by $b_i$ and $\iota_i$ its adjoint, the differential is $\sum\epsilon_i E_{ti}$. On exterior degree $j$ its Laplacian is
$$
       \sum_i E_{it} E_{ti}+j E_{tt}-\sum_{i,h}\epsilon_i\iota_h E_{hi}.
$$
This follows from $[E_{ti},E_{ht}]=\mathbf1_{i=h}E_{tt}-E_{hi}$. Here the site degrees are $B+j$ in $t$ and $p-j$ in $X$. The last sum has norm at most $j(p-j)$. Indeed in each pattern of tensor positions of $t$ and $X$, it sums exchanges of one of the $j$ exterior positions with one of the $p-j$ transverse positions, compressed to the alternating subspace. Each exchange has norm one. The same estimate holds on the site representation. The Laplacian is bounded below by $j(B+j-(p-j))$, positive for $j>0$. This proves the assertion by finite dimensionality at fixed grades and the translation filtration.

## 4. The cutoff and the empty site

Give a monomial the tag
$$
      \ell=j+D+e,\qquad
      \begin{cases}
         j=\text{number of positive sites of nonzero transverse size},\\
         D=\text{sum of transverse sizes on upper sites},\\
         e=\text{number of letters of types }a_i,b_i .
      \end{cases}                                                               \tag{7}
$$
The letter $w$ is untagged. A positive site of transverse size one is a singleton. The differential never decreases $\ell$. An action of $A_i,D_i$ on a positive singleton preserves the tag, and on a larger positive site increases it. On an upper site $D_i$ preserves it. The terms involving $w$ also preserve it.

For any of our complexes $C$ write $C_{>}$ for the subcomplex of tags above $J$, and $C_{\le}=C/C_{>}$ for the low quotient. Within $C_{\le}$ take the subcomplex $C_{\rm cut}$ where every positive size is at most $J$. This is a subcomplex because a size can only decrease. Write $C_{\rm big}=C_{\le}/C_{\rm cut}$ for the quotient in which some positive size exceeds $J$. Thus
$$
                  \chi(C)-\chi(C_{\rm cut})=\chi(C_{>})+\chi(C_{\rm big}).
$$

Let $\mathcal T$ keep powers of $y$ from zero to $J$ and then put $y=1$. Use the notation of P (4)
$$
 \begin{aligned}
 P_J(z,x)&=\mathcal S\left[\frac z{1-q}
           \left(y\sum_{i=1}^J V_i-xq\sum_{i\ge1}y^iq^{-i}V_i\right)\right],\\
 E&=1/(\mathcal H(yX)\mathcal H(yX/q)),\\
 W_{n,f,J}&=[z^n]\,\frac{E P_J(z,q^f)}{\prod_{v=0}^f(1-zq^v)},\\
 c^0&=[q^B s_\nu]\,(1-q)\mathcal T(W_{b,a,J}-W_{a,b,J}).
 \end{aligned}                                                                  \tag{8}
$$
Then $c^0$ uses precisely the cut complexes in the two alternating sums of Section 3. In fact upper sites of size $i\le J<f$ start at scalar degree $f+1-i$ and have tag $i$. For $i=0$ they cancel pure positive levels above $f$. For $i>J$ their contributions vanish under $\mathcal T$, so the formal extra levels in (8) do not enter. The positive sites of nonzero size have tag one. This gives (8) by the same product identity as (4).

**Subtracting the stable part.** For $s=0$, multiplication by the empty site $1\in H$ embeds $C_n^0$ in $C_{n+1}^0$. These inclusions commute with (5) and respect all the restrictions just defined. In a symmetric monomial basis they pad by one empty site. At fixed grades the direct limit $C_\infty^0$ stabilizes since there are at most $B+p$ nonempty sites. Put
$$
                        Q_n=C_\infty^0/C_n^0.
$$
Lemma 4 and the long exact sequence show that $Q_n$ has zero positive cohomology. Its basis uses only nonempty sites, with support size $d>n$. A term of the differential taking the support to $n$ is zero there. For each restriction the short sequence remains exact, as is seen by padding the monomial bases.

The stable part for $s=0$ cancels between the two orientations, both before and after the cutoff. It therefore suffices to estimate $\chi(C_{>})$ and $\chi(C_{\rm big})$ for
$$
       C=Q_n\quad\text{or}\quad C=C_N^s\text{ with }s\ge1.                       \tag{9}
$$
The support constraint for the first of these will ensure a strictly positive twist in (3).

## 5. Vanishing in the low quotient

**Lemma 5.** For either complex in (9), $C_{\le}$ and $C_{\rm big}$ have zero cohomology above $1+\lceil 8/\delta\rceil$. Consequently $C_{>}$ has zero cohomology above $2+\lceil 8/\delta\rceil$.

**Proof.** First pass to the graded pieces for the tag, then for the presence of $w$. These are finite filtrations at fixed grades. The second passage discards $wT$ and the term $d a_i$ in (5). A copy containing $w$ shifts the cohomological degree by one. On each piece, positive sites of size at least two are fixed because differentiation on one of them would increase the tag. Call their count $m$. Thus the condition defining $C_{\rm big}$ just selects some of the fixed data. We give the remaining calculation for any such data and either choice of $w$.

Write $P_v$ for the positive pure site $t^v$ and $Y_{vi}$ for the positive singleton site $t^v x_i$. These are **generators** of the symmetric algebra on the space of sites. In particular $P_0$ is a variable when empty sites are counted. Take all indices through some $M>B+p+2$ for the following computations. The omitted variables have scalar degree too large even allowing the negative weight of every $b_i$. Thus we may put $P_{M+1}=0$ at this cutoff.

**No upper sites.** For $Q_n$ also pass to the graded pieces for the support size $d>n$, which cannot increase. Now $P_0=0$ in the substitution rule, since producing an empty site lowers support. The differential on the singleton generators becomes
$$
                 dY_{vi}=P_v a_i+P_{v+1} b_i,\qquad 0\le v\le M .
$$
Set $k=\ell-m$. With $e$ exterior letters of the two indicated types there are $k-e$ singleton variables and $u+e$ pure variables, where $u=d-m-k=d-\ell\ge\delta a$. Hence the complex is (3) on the polynomial ring in $P_1,\ldots,P_M$ with matrix
$$
        \begin{pmatrix}
            0&P_1&P_2&\cdots&P_{M-1}&P_M\\
            P_1&P_2&P_3&\cdots&P_M&0
        \end{pmatrix}.                                                         \tag{10}
$$
At a nonzero point the first nonzero entries in the two rows are in different positions. Lemma 3 with two rows bounds $e$ in cohomology by $4k/u\le8/\delta$. The scalar grading just selects a direct summand.

**At least one upper site.** Work first with ordered upper sites of fixed total degrees $d_1,\ldots,d_s>f$. On each upper site divide a homogeneous polynomial by $t_j^{d_j}$ and use coordinates $z_{ji}=x_{j,i}/t_j$. The resulting polynomials would normally have degree at most $d_j$ at site $j$. This restriction is automatic, since the entire upper degree in these variables is at most $\ell\le J<d_j$. Retain the scalar weight of the divided powers as a fixed shift. The upper part of $D_i$ is now $\sum_j\partial_{z_{ji}}$. With $z_i=s^{-1}\sum_j z_{ji}$ it differentiates the mean and annihilates the centered variables.

Here $P_0$ is retained. Make the invertible change of generators
$$
                  Y'_{vi}=Y_{vi}-P_{v+1}z_i .
$$
It preserves the positive site count, the total tag and both weights. In particular any increased upper degree still stays within the automatic bound. The associated graded differential becomes
$$
           dY'_{vi}=P_v a_i,\qquad dz_i=b_i ,
$$
and vanishes on the centered upper variables and on the $P_v$. The polynomial de Rham complex on $z_i,b_i$ contracts onto constants by the Euler contraction, preserving the fixed tag and weights. This works at every fixed total degree in $z_i,b_i$.

Fix the remaining centered upper degree $D'$. Put $k=\ell-m-D'$ and $u=N-m-k\ge N-J\ge\delta a/2$. The remaining piece with $e$ letters $a_i$ has $k-e$ singleton and $u+e$ pure variables. Apply Lemma 3 with the single row $(P_0,\ldots,P_M)$, giving $e\le k/u\le4/\delta$ in cohomology. Summing over the degree tuples and taking the alternating part preserves the vanishing.

The bounds on the graded pieces give the asserted bounds on both low quotients. The last assertion follows from the long exact sequence of $C_{>}\to C\to C_{\le}$ and the positive-degree vanishing for $C$.

## 6. Bounding the omitted Euler characteristics

Use the positive reference sum $\mathcal B$ of [G (3)–(4)](../generator-count/Count.md#2-a-positive-reference-count) with this $J$. In that notation $m\ge1$ marks $h_m[\sum_{i=2}^J V_i]$, the other pairs $(i,v)$ carry $h_{n_{iv}}[V_i]$ at scalar level $v\ge\mathbf1_{i=1}$, and the total count is at most $J$. An ordinary partition of size $X_0$ fills the grade
$$
                      X_0+\sum v n_{iv}=B-a-1+m .
$$
All such contributions with $X_0\ge2$ are included in $\mathcal B$, by G (5).

**Proposition 6.** For some $c>0$ in (2),
$$
                   |c_\lambda-c^0|\le e^{-cR}\mathcal B .                       \tag{11}
$$

**Proof.** By Lemma 5, for each omitted Euler characteristic in (9) we need only the cochains through degree $K_0=2+\lceil8/\delta\rceil$. Indeed each irreducible multiplicity in cohomology is bounded by its multiplicity in the cochains of that degree, by complete reducibility. We apply [G, Lemma 3](../generator-count/Count.md#3-a-counting-lemma) to their characters. Its proof uses $p\le(2-4\delta)a$ for the count $p/2+o(a)\le J$, and has no need for a bound on the height of $\nu$.

Keep positive sites of size $2\le i\le J$ with multiplicities at each level, giving the retained pairs of G. The $t_v$ positive singletons at level $v$ supply one row $V_{t_v}$. A pure positive contribution of scalar size $X_0$ costs at most the ordinary partition number $\mathsf p(X_0)$. In the finite case pad with empty sites to reach $N$ if possible. In $Q_n$ the nonempty support is determined already once that partition and the transverse sites are given.

Use the following further rows.

* Take each positive site larger than $J$ as a row. There are at most $p/(J+1)=O(1)$ of them.
* Take one row for each upper site of nonzero size. Within each pair $(i,v)$ the exterior power embeds in the tensor power of $V_i$. Its multiplicity is recorded without ordering the different pairs.
* Use $e\le K_0$ individual rows of size one for the two exterior factors in (5).

The number of further rows is $o(R)$ by (6). For $s\ge1$ the unordered upper pairs have total size at most $2a$ and total scalar degree at most $B+K_0$. Record $i+1$ instead of $i$ to allow zeros, with sum at most $3a$. By the geometric product estimate [P (3)](../pole-count/Pole.md#2-the-counting-estimate), the logarithm of the number of choices is
$$
          O\left(s\left(1+\log\frac{aB}{s^3}\right)\right)
                    =O((B/a)\log L)=o(R).
$$
The remaining labels, including $s$, the exterior lengths and the levels of oversized sites, cost polynomial factors in $a$. This is uniform in $b$ because all scalar degrees on sites are nonnegative and sum to at most $B+K_0$. In particular $X_0+\sum v t_v+\sum v n_{iv}\le B+K_0$ for the inputs of G.

When some positive size exceeds $J$ the further rows already have total size greater than $J$. Otherwise an omitted term must have $\ell>J$. Put $n_1=\sum t_v$. Since $p\ge 2j-n_1+D+e$,
$$
                        n_1+D+e\ge2\ell-p>2J-p\ge 2\delta a-2.
$$
Thus the singletons and further rows together supply at least $\delta a$ boxes eventually. This verifies the last hypothesis of G, Lemma 3, proving (11) after summation. No positivity of the reference sum is required.

## 7. Returning to occupied factors

Proposition 6 is exactly the endpoint estimate P (5) for the new range. We give the details of the change of hypotheses for [P, Sections 5–7](../pole-count/Pole.md#5-interpolation-through-the-cutoff). From here on no site complex is needed.

**Interpolation.** Use $U=q^a$, $V=q^b$, $x=(1-s)V+sU$ and $0\le s\le1$, substituting after plethysm. Write $d=b-a$ and
$$
 \begin{aligned}
     G_0&=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\\
     \mathcal L(z^j)&=L_j=\prod_{v=0}^{j-1}
              \frac{(1-Uq^{-v})(1-Vq^{-v})}{(1-UVq^{-v})(1-xq^{-v})}.
 \end{aligned}
$$
The tag bounds the $z$ power. At $x=U,V$ respectively, the product $G_0L_j$ gives the two pure rectangles after $j$ occupied factors. Consequently P (10) applies to (8), and the [two recursions](../linear-area/Area.md#3-removing-the-exterior-factors) give
$$
  c^0=[q^Bs_\nu]\,q^{a+1}(1-q^d)G_0
             \int_0^1\mathcal T\mathcal L[A(z)F(z)]\,ds,\qquad
        A(z)=P_J(z,x)/\mathcal H(yzX).
$$
Here $F$ is the auxiliary expression of P, Section 5. Its order zero term is $\mathcal S[yzq^{-1}\sum_{i=2}^J V_i]-1$. The cancellation on columns holds at fixed tag since on the column only singleton letters in the original product contribute. Every moment used has index at most $J$.

**Changing the tag.** As in [P, Section 6](../pole-count/Pole.md#6-changing-the-tags-after-the-recursions), change only $A$ to
$$
            A^\flat(z)=\mathcal S\left[yz\sum_{i=1}^J
                      \frac{q^{u_i}-xq^{1-i}}{1-q}V_i\right],\qquad
                       u_i=\mathbf1_{i=1}.
$$
The auxiliary expression keeps its tags. In a term of order $r$ use $n_1$ positive singletons from $A^\flat$, $j_2$ positive nonlinear factors over all levels, $W$ boxes in individual auxiliary rows and $s_-$ negative factors of total size $D_-$ in $A^\flat$. The changed terms have
$$
  \begin{gathered}
    n_1+j_2+W+s_-\le J<n_1+j_2+W+D_-,\\
    n_1+2j_2+W+D_-\le p,\qquad n_1+W+D_->2J-p\ge 2\delta a-2 .
  \end{gathered}
$$
The sign of a negative factor does not change its transverse degree. The last inequality supplies the fraction required by G, Lemma 3. After translating all positive nonlinear levels by $r+1$, the grade estimate P (12) is
$$
                  X_0+S+V_-+as_-\le B+p+J-r(a-J).
$$
Here $X_0$ is the residual scalar index, $S$ the sum of the resulting positive levels with multiplicities, including untranslated singletons, and $V_-$ the sum of the nonnegative levels of the negative pairs. This gives $r+s_-=O_\delta(B/a+1)$. As in P, the translated levels are disjoint, the individual rows number at most $32r$, and the labels including the negative multisets and the coefficients of the shifts cost $\exp(o(R))$. The counting argument uses $p\le2a$ and $a-J\ge\delta a$. It gives error at most $e^{-cR}\mathcal B$.

**Shifted terms.** Now use [P, Section 7](../pole-count/Pole.md#7-relative-comparison). In order $r\ge1$ with $W>r(a-J)/2$, we have $r=O_\delta(1)$ and at least $\delta a/2$ boxes in individual rows. G (16) and the same translation give the bound $e^{-cR}\mathcal B$. For $W\le r(a-J)/2$ retain the deepest positive nonlinear level as a mark, with the noncolumn correction as in [G, Section 6](../generator-count/Count.md#6-the-shifted-terms). The combined cost in depth and initial exponent for the added strips and individual rows is at most $rJ+W$, by the [joint strip estimate](../prefix-area/Prefix.md#5-comparison-of-the-errors). The separate corner cost is $O(r\sqrt B)=o(ra)$ because the initial energies are at most $B+O(a)$, bounding the component heights by $O(\sqrt B)$. These are heights of the component partitions, with no hypothesis on $\ell(\nu)$. Thus G (20)–(21) still apply with starting delay $r(a-J)/3$. In both estimates the change from a fixed numerical cutoff margin to $\delta$ only changes constants. The use of P, Lemma 4 and its smaller upper bound on $p$ ended with the old endpoint calculation.

## 8. The relative formula

For clarity we spell out the sum [G (22)](../generator-count/Count.md#7-relative-comparison) used here. For $m\ge1$ and partitions $\rho_i$ indexed by $1\le i\le J$, put
$$
 \begin{aligned}
  j&=m+\sum_i|\rho_i|\le J,\qquad
  A_{\rho,m}=[s_\nu]\,h_m\left[\sum_{i=2}^J V_i\right]\prod_i s_{\rho_i}[V_i],\\
  K&=B-a-1+m-|\rho_1|-\sum_i n(\rho_i),\qquad
                n(\tau)=\sum_{h\ge1}(h-1)\tau_h,\\
  D_\rho&=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},\qquad
  Q_\rho=\prod_{i,\square\in\rho_i}(1-xq^{1-i-u_i+c(\square)}),\\
  Z&=G_0 D_\rho Q_\rho L_j,\qquad \Pi=\prod_{v\ge1}(1-q^v)^{-1}.
 \end{aligned}
$$
Here $h(\square)$ and $c(\square)$ are hook length and content. Define
$$
 \begin{aligned}
  \mathcal M&=\sum_{\rho,m}A_{\rho,m}\int_0^1 R_{\rho,m}(s)\,ds,\\
  R_{\rho,m}(s)&=
  \begin{cases}
      [q^K]\,(1-q^d)\Pi D_\rho,& K\le a^{19/10},\\[3pt]
      \displaystyle\frac{e^{tK}(1-e^{-td})Z(e^{-t})}{\sqrt{2\pi\sigma^2}},
                                   & K>a^{19/10}.
  \end{cases}
 \end{aligned}                                                                    \tag{12}
$$
Negative indices give zero. In the second case use the saddle $-\partial_t\log Z(e^{-t})=K$ of G, Section 7, with $1/t$ between constant multiples of $K/(p+\sqrt K)$ and $\sqrt K$ as lower and upper bounds respectively, and $\sigma^2=\partial_t^2\log Z(e^{-t})$.

**Conclusion.** In (2) we have
$$
             c_\lambda=(1+o(1))\mathcal M,\qquad
             \mathcal M\ge e^{-o(R)}\mathcal B\ge0 .                               \tag{13}
$$
Indeed the order zero term gives $Z$ with the stated shift by principal specialization. All subtracted exponents in the specialization and moment products are at least $\delta a/2$ eventually. For a component of size index $i$ and height $l$, both are at most $J$ and $il\le p$, so $\min(i,l)\le\sqrt p$. The tag bound controls the moment index. Thus the [coefficient comparison of G](../generator-count/Count.md#7-relative-comparison) applies with $p=O(a)$, $L\to\infty$ and $L\le(\log a)^2$. Its estimates give the first formula up to the additive errors $O(e^{-cR}\mathcal B)$ and give the second formula directly. These errors are absorbed. If $\mathcal M=0$, the counting errors vanish exactly. For the assigned terms, the delay in Section 7 exceeds the possible low-index zeros and the extraction below that delay is exact. We have omitted the separate strict positivity argument of G, which would require its height condition. This proves Theorem 2.

## 9. A family with both multiplicities positive

For example, let
$$
       b=a+1,\quad B=2\left\lfloor\frac{a^2}{2\log a}\right\rfloor,\quad
       h=\lfloor3a/8\rfloor,\quad w=2h,\quad \nu=(w,2^{h-1}).
$$
Then $p=4h-2\sim3a/2$ and $L\sim\sqrt{\log a}$. Use $\delta=1/10$. The term $m=p/2$ with all marked factors of size two and all $\rho_i$ empty has $A_{\rho,m}=1$ by the symmetric square identity since all parts of $\nu$ are even. It has $m\le J$, $K=B-a-1+m\ge2$ eventually. Thus $\mathcal B>0$ and (13) gives strict comparison.

To see that the smaller multiplicity is positive, use $a$ vector arguments. Take a squared initial determinant on the first $h+2$ and an initial determinant to the even power $w-2$ on the first three, giving weight $(w,w,\nu)$. On disjoint pairs of remaining arguments use binary determinants to even powers summing to $B-w$, each at most $2\lfloor b/2\rfloor$. There is room since $a-h-2$ is linear in $a$ and $B=o(a^2)$. Complete each argument to degree $b$ with its first coordinate. The resulting highest weight is $\lambda$ and symmetrization is nonzero by evaluation on generic real arguments with positive first coordinates.

Here $h/\sqrt B\to\infty$ and $p+w\sim9a/4$, so both the height condition of G and the [prefix test](../prefix-area/Prefix.md#1-main-result) fail. Also $p-a$ is linear in $a$, outside P. At $p=2a$ the lower bound $2J-p$ in Section 6 is lost even with an arbitrarily small fixed $\delta$. In particular a configuration of $a$ positive sites of size two has no singleton at all. This argument alone gives no comparison there in general.

## 10. Setting aside a fixed number of rows

The obstacle at the end of Section 9 can sometimes be removed. For a fixed integer $l\ge0$ put
$$
                  p_l=\sum_{j>l}\nu_j .
$$
Here $p_0=p$. The following strengthening allows the first $l$ rows of $\nu$ to contribute any bounded multiple of $a$.

**Theorem 7.** Fix $C\ge2$, $0<\epsilon<2$ and a nonnegative integer $l$. For all sufficiently large $a$ and all $b\ge a$ we have
$$
   \boxed{\qquad p\le Ca,\qquad p_l\le(2-\epsilon)a
                     \quad\Longrightarrow\quad c_\lambda\ge0 .\qquad}             \tag{14}
$$
In particular, for any fixed number of rows the comparison holds uniformly when the third row is $O(a)$. More precisely, the relative formula (13) holds under (2) with its condition on $p$ replaced by
$$
                a/2\le p\le Ca,\qquad p_l\le(2-8\delta)a .                       \tag{15}
$$

The point is that a monomial involving at most one letter outside the first $l$ can be grouped with many others of its kind. We must preserve the multiplicity of a Schur character in doing so. Merely counting the vectors of a particular weight would lose this information.

**A polarization map.** Consider the retained factors and an additional polynomial representation $D$ in total degree $p$,
$$
                D\otimes \bigotimes_{i,v}\operatorname{Sym}^{n_{iv}}(V_i),
               \qquad V_i=\operatorname{Sym}^i X,\quad 2\le i\le J.             \tag{16}
$$
Set $I=\lceil C/\delta\rceil$ and take $a$ large enough for $I\le J$. Call a type a choice of $2\le i\le I$ and $\alpha\in\mathbb N^l$ with $e=i-|\alpha|\in\{0,1\}$. For every type use the polarization
$$
               \Delta_{\alpha,e}:V_i\longrightarrow
                           \left(\bigotimes_{j=1}^l V_{\alpha_j}\right)\otimes V_e
$$
given by the indicated multidegree of the symmetric algebra coproduct. Regard the $l$ output spaces for the prefix as symmetric algebras on $l$ separate copies of $X$, shared over all types and levels. For $e=1$ put the last factor in a separate copy of $X$ for each $(i,v,\alpha)$. Introduce an independent scalar variable $z_{iv\alpha}$ for each such triple, including the types with $e=0$.

Leave $D$ unchanged. On the symmetric algebra for each pair $(i,v)$ substitute on generators
$$
         u\longmapsto u+\sum_\alpha z_{iv\alpha}\Delta_{\alpha,e}(u) .            \tag{17}
$$
The first term belongs to the original copy of $V_i$ and the sum is empty for $i>I$. Multiply in the indicated algebras. This map is $\operatorname{GL}(X)$-equivariant. The coefficient of a profile $\mathbf r=(r_{iv\alpha})$ of powers of $z$ takes values in
$$
 \begin{aligned}
 &D\otimes\bigotimes_{i,v}\operatorname{Sym}^{n'_{iv}}(V_i)
     \otimes\bigotimes_{j=1}^l V_{b_j}
     \otimes\bigotimes_{i,v,\alpha:\ e=1} V_{r_{iv\alpha}},\\
 &n'_{iv}=n_{iv}-\sum_\alpha r_{iv\alpha},\qquad
           b_j=\sum_{i,v,\alpha}\alpha_j r_{iv\alpha} .
 \end{aligned}                                                                   \tag{18}
$$
Use only nonnegative counts. There is one such target per profile. The binomial scalars in the map do not count as copies.

**Lemma 8.** Assume (15). The multiplicity of $\mathbf S_\nu X$ in (16) is bounded above by the sum of its multiplicities in (18) over profiles with
$$
                    \sum n'_{iv}\le (1-3\delta)a .                              \tag{19}
$$

**Proof.** We check injectivity of the direct sum of these coefficient maps on the highest weight space of weight $\nu$. In fact the entire weight space injects. Use the basis $x_1,x_2,\ldots$ and call letters with index greater than $l$ outside letters. For this test only, evaluate the $j$th shared copy on $x_j^\vee$ and project every last copy onto the outside letters. For $i\le I$ project the original generators onto the span of monomials with at least two outside letters. Leave larger $i$ and $D$ alone.

Under this specialization, a degree $i\le I$ generator with at least two outside letters survives just in its original copy. A generator $x^\alpha$ on the prefix alone becomes a nonzero scalar times $z_{iv\alpha}$. One of the form $x^\alpha x_h$ with $h>l$ becomes a nonzero scalar times $z_{iv\alpha}x_h$ in the indicated last copy. These follow directly from the coproduct on monomials. The images distinguish monomials in the symmetric algebras. The profile gives the counts for every prefix, and in the mixed case the exponents in its private last copy give the counts for every outside letter. Tensoring with a weight basis of $D$ leaves this property unchanged.

In weight $\nu$ there are $p_l$ outside letters altogether. The unchanged small generators number at most $p_l/2$. The number with $i>I$ is at most $p/(I+1)\le\delta a$. Thus every specialized image already obeys (19). Keeping only those profiles preserves injectivity on this weight space. Before the specialization each coefficient map is equivariant, so it takes highest weight vectors to highest weight vectors or zero. Their dimensions give the asserted multiplicity inequality.

## 11. The count after polarization

For a product as in G, Lemma 3, let $n$ count the retained factors with multiplicity and $Q$ be the total size of the singletons and the further rows. As there, the further list has $o(R)$ rows, with $\exp(o(R))$ choices and total numerical cost at fixed retained and singleton data, and
$$
              X_0+\sum v t_v+\sum v n_{iv}\le B+C_0a .
$$
We use (15) and keep all the other hypotheses of (2).

**Lemma 9.** If each input satisfies at least one of
$$
                      n+Q>J \qquad\text{or}\qquad Q\ge\delta a/2,                \tag{20}
$$
the sum of its $s_\nu$ multiplicities over these inputs with weights $\mathsf p(X_0)$ is at most $e^{-cR}\mathcal B$ for some $c>0$.

**Proof.** If $n\le(1-2\delta)a$, (20) implies $Q\ge\delta a/2$ eventually. Leave the product alone. Otherwise use Lemma 8, with the singletons and further rows in $D$. At least $\delta a$ retained factors have been removed in each target. Count the new symmetric powers $V_{b_j}, V_{r_{iv\alpha}}$ as individual rows, dropping zeros. They contain the entire transverse size removed. Thus in either case the new retained count is at most $(1-2\delta)a$, and the total size of the singletons and further rows is at least $\delta a/2$.

Let $T$ be the sum of the original singleton levels with multiplicities plus $\sum v r_{iv\alpha}$, the scalar cost of the removed factors. Take this last sum zero in the unchanged case. Hence
$$
                X_0+T+\sum v n'_{iv}\le B+C_0a .
$$
The number of types is bounded in terms of $C,\delta,l$. For each type, the distinct positive levels of the removed factors number at most $\sqrt{2T}$. Their profile at positive levels is a partition of an integer at most $T$, and the count at zero has $O(a)$ choices. Therefore at fixed $T$ the new rows and all profile labels, including the old singleton data, have the bounds
$$
       \#\text{ individual rows}=O(R+\sqrt T),\qquad
       \#\text{ choices with weights}\le \exp(o(R)+O(\sqrt T)).
$$
The second bound is at fixed surviving retained data. The removed profile recovers the original retained counts by (18), so the old auxiliary label bound still applies. These estimates also account for all tensor factors in $D$ used here, which are the original singleton and further rows.

Apply the redistribution proof of [G, Lemma 3](../generator-count/Count.md#3-a-counting-lemma) as in [P, Lemma 3](../pole-count/Pole.md#2-the-counting-estimate). We give the modifications to the estimates since the bound on $p$ is different.

* Take $N=\lceil C_1\max(R,\sqrt T)\rceil$, $U=\lceil C_2 N^2/a\rceil$, in that order of constants, and put $P_0=NU$. Choose $C_1$ to fit the displayed row bound within $N/20$. Then $N=O(\sqrt B)=o(a)$, $P_0/a\to\infty$, $P_0=o(B)$. Releasing $T$ supplies the scalar room if $T\ge3P_0$. Otherwise $N=\lceil C_1R\rceil$ eventually. In the case needing extra scalar room remove up to $\lceil24aP_0/B\rceil$ further retained factors of largest level as in G (7). There are at most $a$ retained factors before this removal. Its number is $o(R/\log L)$, and the logarithm of the multiset cost is $o(R)$ by the same geometric series bound, with total transverse size at most $Ca$.
* The size $Q'$ to distribute is now in $[\delta a/2,Ca]$. With $D_0=(Q'-2)/N$ we still have $D_0\to\infty$ and $2D_0<J$. The new degrees in $[D_0/2,2D_0]$ and the marked pair are dominated by the old rows since there are at most $N/10$ of the latter after the extra removal. At most $2Ca/D_0=O_{C,\delta}(N)$ old pairs are forbidden in that interval. Hence G (8) gives at least $(UD_0/32)^{N-1}/N!$ outputs per input once $C_2$ is large. The count now fits because $(1-2\delta)a+N+1\le J$.
* The same partition ratio G (9) costs $\exp(o(N))$. The subset of new pairs in a given output has $\exp(O_{C,\delta}(N))$ choices by the same interval count. Together with the profiles above and the multiset of extra removals this costs $\exp(O(N))$ with a constant independent of $C_2$. The output lower bound has logarithm at least $N\log(c_\delta C_2)-O(\log a)$ for fixed $c_\delta>0$. Taking $C_2$ large absorbs all these costs with exponential saving. The remaining grouping parameters have polynomially many choices. The outputs are counted in $\mathcal B$ with residual partition size at least two.

This proves Lemma 9.

## 12. Proof of the extension

Use (15). The construction through Lemma 5 works unchanged. In particular $s=O(B/a+1)$, each $k$ in Section 5 is at most $J$, and $B>p$ eventually. The multiset and row estimates still cost $\exp(o(R))$. For example, changing the upper bound $2a$ on total size to $Ca$ in the geometric product estimate only changes the constant in $O(s(1+\log(aB/s^3)))$. There are now at most $Ca/(J+1)$ oversized positive sites.

Use Lemma 9 in the three places where Sections 6–7 used G, Lemma 3.

* In Section 6 an oversized site gives $Q>J$. Otherwise $n$ is the number of nonlinear positive sites and $Q=n_1+D+e$. Thus $n+Q=\ell>J$.
* In the change of tag, $n=j_2$ and $Q=n_1+W+D_-$. Thus $n+Q>J$ by the **old** tag. The scalar budget still follows from the **new** tag.
* In the large individual row estimate, $Q\ge W>r(a-J)/2\ge\delta a/2$. There are only $O_{C,\delta}(1)$ such orders.

All other estimates use $p=O(a)$. In detail, the residual exponents after translation are bounded by $B+O_C(a)$, and $r+s_-=O_{C,\delta}(B/a+1)$ as before. The upper corrections begin at degree at least $a-J-O(\sqrt p)\ge\delta a/2$ eventually. The reverse box bound of G, Section 6 involves $(1-e^{-t})p=O_C(at)$ and the strip numerator costs $\exp(O_C(rat e^{-\delta at/2}))$. These losses are $\exp(o(rat))$ for $at\gtrsim L$. The depth bound $rJ+W$, the moment cutoff and the delay remain the same. For the inversion there are still at most $J$ hooks in a list and the lower bound on the large saddle scale is still a constant times $a^{9/10}$. This proves (13) under (15). Choosing $8\delta\le\epsilon$ and applying the reduction of Section 1 with $p\le Ca$ proves (14).

**An example above two.** Let $b=a+1$, $B=2\lfloor a^2/(2\log a)\rfloor$ as before. Fix a positive integer $l$, and put
$$
         h=\lfloor3a/4\rfloor,\qquad w=2\lfloor2a/5\rfloor,\qquad
                         \nu=(w^l,2^h).
$$
We have $p_l/a\to3/2$ and $p/a\to 3/2+4l/5$. Take $\delta=1/20$ and $C=2+l$. Use a mark of $h$ pairs, giving the constituent $(2^h)$. For each of the $l$ large rows take a factor $V_w$ at one of the distinct scalar levels $0,\ldots,l-1$. Successive horizontal strips give $\nu$ by adding one initial row of length $w$ each time. This is allowed since $w\le J$, $h+l\le J$, and $X_0=B-a-1+h-\binom l2\ge2$ eventually. Therefore $\mathcal B>0$ and (13) gives a positive difference. For a positive source use the construction of Section 9 with initial determinants on $h+l+2$ and $l+2$ arguments respectively. There are still linearly many remaining arguments. Thus for any prescribed constant one can give families with $p/a$ larger than this constant and both multiplicities positive.

The constant $l$ is fixed before $a$ grows. The estimates do not allow a growing number of types without further work. For example, a tail with $3$ boxes in each of $\lfloor 4a/5\rfloor$ rows has $p_l/a\to12/5$ for every fixed $l$. Theorem 7 gives no comparison for this shape.
