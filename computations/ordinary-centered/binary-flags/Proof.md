# Higher differences along the binary flag

Work over the complex numbers. These statements concern the ordinary Foulkes comparison, with no hypothesis on the rank of the canonical map. The centered coinvariant character and the scalar filtration used below are those of Section 2 of [Mixed differences](../mixed-layers/Proof.md).

## 1. Differences and a genuine quotient

Fix $a\ge2$, a partition $\nu$ of $p$, and write
$$
 \lambda=(A,B,\nu),\qquad A=ab-B-p,\qquad m=A-B.
$$
Write $P_X(b,B)$ for the multiplicity at $\lambda$ in $X_b$, where
$$
 S_b=\operatorname{Sym}^a(\operatorname{Sym}^b V),\qquad
 T_b=\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
Use zero at illegal labels. Put $F_0^X=P_X$ and
$$
 F_{j+1}^X(b,B)=F_j^X(b,B)-F_j^X(b-1,B-j),\qquad
 G_j=F_j^T-F_j^S.
$$
Thus $G_0$ is the ordinary difference and $G_1$ is its first increment. The step from $G_2$ to $G_3$ is along $(a-2,2)$.

For $1\le j\le a$ put
$$
 c_j=\binom j2,\qquad M_j=\sum_{i=0}^{j-1}(a-2i)_+.
$$
Assume $\lambda$ is a partition, $b\ge j$ and
$$
                 m\ge M_j-1,\qquad B-\nu_1\ge c_j-1.                 \tag{1}
$$
Use zero for all absent parts of $\nu$.

**Proposition 1.** Let $Q_i=x^{a-i}y^i$ in $T_1$ and $J_j=(Q_0,\ldots,Q_{j-1})$. Then $F_j^T(b,B)$ is the dimension of the highest space of weight $\lambda$ in $(T/J_j)_b$. Every such highest vector has a highest lift to $T_b$. In particular $F_j^T\ge0$.

Take the standard positive roots, with upper triangular matrices acting on column vectors. The span of $Q_0,\ldots,Q_{j-1}$ is upper triangular stable. The variables are part of a basis in a polynomial ring, so the Koszul complex on them resolves the quotient by $J_j$. In exterior degree $s$ its degree-$b$ term has a stable filtration with quotients $T_{b-s}$ twisted by the one-dimensional weights
$$
 (as-d,d,0,\ldots),\qquad |I|=s,\quad
 d=\sum_{i\in I}i,\quad I\subseteq\{0,\ldots,j-1\}.
$$
Take cohomology of the strictly upper triangular Lie algebra $\mathfrak n$ and extract weight $\lambda$. In each quotient one needs the cohomology of $T_{b-s}$ at
$$
                         (A-as+d,B-d,\nu).
$$
All simple gaps are at least $-1$ by (1). By [Kostant's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11), positive cohomology of an irreducible of highest weight $\gamma$ has weights $w(\gamma+\rho)-\rho$ for nonidentity permutations $w$. Each has a simple gap at most $-2$ because $w(\gamma+\rho)$ has an ascent. Thus positive cohomology vanishes here. Degree zero contributes exactly $P_T(b-s,B-d)$, also zero if the label is singular.

The same acyclicity holds for each Koszul term by the filtration. Resolving the quotient now computes its degree-zero highest space by the degree-zero cohomologies of the terms. Equivalently one can use the long exact sequences for the successive images, starting at the left end. This gives surjectivity of highest lifting and the stated alternating dimension formula. $\square$

In particular the transition from $F_2^T$ to $F_3^T$ is multiplication by $Q_2$ after killing $Q_0,Q_1$. The second transvectant on a highest lift of gap $m'$ reduces there to $a(a-1)m'(m'-1)Q_2$. It gives the same injection when $m'\ge2$. This identifies a quotient on which that operator has an especially simple form.

## 2. An exact source expansion

Use $z$ for the second row and $Y$ for all later rows. Write
$$
 W=z+Y,\qquad H(U)=\sum_{\ell\ge0}h_\ell(U),\quad E(U)=H(U)^{-1},\quad
 (z)_r=\prod_{i=1}^r(1-z^i).
$$
Let $\mathcal I_n(W)=E(W)h_n[H(W)]$ for $n\ge1$. This is the character of centered symmetric functions on $n$ sites, since splitting off the vector mean contributes $H(W)$. Let
$$
 Z_r=\operatorname{ch}\left(\mathcal R_r(z^{-1})\otimes
 \operatorname{Sym}((Y/z)\otimes\mathrm{Std}_r)\right)^{\mathfrak S_r},
$$
where $\mathcal R_r$ is the scalar coinvariant algebra on $r$ sites graded by $z^{-1}$, and $\mathrm{Std}_r$ is the sum-zero representation. Use Laurent series at zero in fixed $Y$-degree.

**Proposition 2.** In addition to (1), assume
$$
                             b\ge\nu_1+j-1.                         \tag{2}
$$
Put $x=B-jb$. For $1\le j<a$ one has
$$
 F_j^S(b,B)=[z^x s_\nu(Y)]\sum_{k=0}^{a-j-1}
   (-1)^k\frac{z^{kb+\binom{k+1}2}}{(z)_k}\,
                    Z_{j+k}\mathcal I_{a-j-k}(W).                 \tag{3}
$$
For $j=a$ the answer is zero.

For a subset $I$ as in Proposition 1 let $c=b-s$. The first two Weyl extractions give the source term at $(c,B-d)$ as
$$
 [z^{B-d}s_\nu(Y)]\,E(W)E(Y/z)\,h_a[h_c(1,W)] .
$$
Singular shifted labels contribute zero here as required. Through transverse width $\nu_1$ we may replace
$$
                 h_c(1,W)=H(W)-z^{c+1}H(Y/z)/(1-z).
$$
Indeed the expression on the right has the correct coefficients up to $Y$-degree $c+1$, and all later discrepancies are multiples of rows of length at least $c+2>\nu_1$. This remains valid inside symmetric or exterior powers by expansion of differences of alphabets and containment in tensor powers.

Take $r$ exterior factors of the subtracted alphabet, with sign $(-1)^r$. The term $r=a$ vanishes before the subset sum. To see this, use the actual excluded alphabet $\sum_{\ell\ge c+1}h_\ell(W)$. Its $a$th exterior power has total $W$-degree at least $a(c+1)$. This exceeds $B-d+p$ whenever the shifted label is dominant. For a singularity in the first gap one has $A-as+d=B-d-1$, so the same inequality holds if $B-d\ge0$. If $B-d=\nu_1-1$, the second Weyl extraction already gives zero on each symmetric $W$-character. All other factors either preserve or increase the total $W$-degree.

For each $r$ the subset sum is the multiplier
$$
                    \prod_{i=0}^{j-1}(1-z^{i-r}).
$$
It kills $r<j$ and for $r\ge j$ equals $(-1)^j z^{c_j-rj}(z)_r/(z)_{r-j}$. The scalar coinvariant identity of [Mixed differences](../mixed-layers/Proof.md) gives
$$
 E(Y/z)e_r[H(Y/z)/(1-z)]=\frac{z^{c_r}}{(z)_r}Z_r .
$$
Indeed the exterior power is the sign part of polynomials on $r$ sites. Split off the vector mean and the scalar symmetric parameters. On a permutation of cycle lengths $d_i$, the scalar coinvariant trace is $(z)_r/\prod_i(1-z^{d_i})$. Inverting $z$ multiplies the trace by the sign times $z^{-c_r}$, proving the identity. Combining the powers with $r=j+k$ gives $jb+kb+\binom{k+1}2$, proving (3). $\square$

**Corollary 3.** Assume (1) and (2). If
$$
                      B+\sum_{i=1}^{j-1}\nu_i<jb-c_j,              \tag{4}
$$
then $F_j^S=0$ and $G_j\ge0$. If
$$
                     B+\sum_{i=1}^{j}\nu_i<(j+1)b-c_j-j+1,        \tag{5}
$$
then only $k=0$ in (3) can contribute and $F_j^S\ge0$.

Use the actual excluded alphabet in the previous proof. Each term with $r$ excluded factors needs
$$
                      B-d+\sum_{i=1}^{r-1}\nu_i\ge r(b-s+1)
$$
by Pieri. Indeed the exterior power occurs inside a product of $r$ rows of total size at least $r(b-s+1)$ and hence contributes a subdiagram of height at most $r$ of at least that size. The extra $E(W)$ only adds boxes. A singularity of the second gap already gives zero. For $r\ge j$ the smallest possible right side after moving $d$ over is $r(b-j+1)+c_j$, attained at the full subset. This lower bound grows by $b-j+1\ge\nu_1$ with $r$. Applying it at $r=j$ and $r=j+1$ gives (4) and (5). $\square$

## 3. Simultaneous stabilization and positivity

Write $\mathcal S[U]=\sum_{r\ge0}h_r[U]$ and $H_{d,e}(U)=\sum_{\ell=d}^e h_\ell(U)$, with empty sums zero. For $1\le j<a$ put
$$
 \begin{split}
 \mathcal A_j&=H_{2,a-j}(W)+z^{-1}H_{2,a-j+1}(Y)
             +\sum_{\ell=2}^j z^{-\ell}H_{1,a-j+\ell}(Y),\\
 \Omega_j(\nu)&=\left\lfloor\frac{(j+1)p+
                 \sum_{i\ge1}(j+3-2i)_+\nu_i}{2}\right\rfloor .
 \end{split}
$$

**Theorem 4.** Assume (1), (2) and
$$
                        b\ge x+\Omega_j(\nu),\qquad x=B-jb.        \tag{6}
$$
Then
$$
 \boxed{\quad G_j(b,B)=[z^x s_\nu(Y)]
       \left(\mathcal S[\mathcal A_j]-Z_j\mathcal I_{a-j}(W)\right)\ge0.\quad}      \tag{7}
$$
In particular, writing $H=G_2$, one has
$$
                    H(b,B)\ge H(b-1,B-2)
$$
through the range of the theorem at $j=3$ and also under (1), (2), (4) at $j=3$.

**Target.** The generating series of $F_j^T$ in $b$ after replacing $B$ by $jb+x$ is obtained by Weyl extraction from
$$
 E(W)E(Y/z)\,\mathcal S\left[t z^{-j}
        \left(h_a(1,W)-\sum_{i=0}^{j-1}z^i\right)\right].
$$
Here we use this series only at a label satisfying (1). A pure scalar generator $t$ remains. Removing it makes the coefficient of $t^b$ a sum over monomials using at most $b$ of the other generators.

In a monomial using $N$ such generators and contributing to $z^x s_\nu(Y)$, every remaining pure generator has $z$-exponent at least one. A mixed generator $z^{i-j}h_r(Y)$ with $r\ge1$ contributes $j+1-i$ to the excess $N-x$. The factors in $E(W)E(Y/z)$ have cost at most one per transverse box. Put $w=(j+1)/2$. Every mixed generator with $r\ge2$ has cost at most $wr$, and the only larger costs per box come from singleton levels $i<w$. The first $l$ singleton levels together use at most $\nu_1+\cdots+\nu_l$ boxes. Their symmetric powers are rows and their product has height at most $l$. Summing the decreasing excesses $(w-i)_+$ by parts gives $N-x\le\Omega_j(\nu)$. Thus (6) allows us to remove the bound on $N$. Canceling $E(W)E(Y/z)$ against the free generators $z,Y,Y/z$ gives the first character in (7).

**Source.** For $r\ge1$ the character $Z_r$ is a quotient of the free algebra on $\sum_{\ell=2}^r z^{-\ell}H_{1,\ell}(Y)$. This follows by using polarized power sums in the scalar and vector variables, then imposing the scalar coinvariant and zero-mean relations. Indeed products of sums of one-site monomials generate all symmetric orbit sums by induction on the number of distinct sites. Polarizing Newton identities reduces their total degrees to at most $r$. Averaging passes onto the quotient invariants. The surviving power sums of total degree $\ell$ have weight $z^{-\ell}$.

In particular, in every type $\alpha\subseteq\nu$ the largest negative degree of $Z_{j+1}$ is at most $\Omega_j(\nu)$ by the same singleton-level argument. To bound further terms, the scalar filtration comparison in Proposition 3 of [Mixed differences](../mixed-layers/Proof.md) gives
$$
 Z_r\preceq_* Z_{r-1}\left(1+z^{1-r}(H(Y/z)-1)\right),
$$
where $C\preceq_*D$ means that $(D-C)/(1-z)$ has nonnegative coefficients. This bounds the largest negative degree of the left side by that of the right side. The new nonconstant factor adds a horizontal strip of size at most $\nu_1$, so the bound on negative degrees in subshapes of $\nu$ increases by at most $r-1+\nu_1$.

In (3) the term $k=1$ therefore starts at exponent at least $b+1-\Omega_j(\nu)>x$. Increasing $k$ to $k+1$ increases the explicit positive exponent by $b+k+1$, while the negative-degree bound increases by at most $j+k+\nu_1$. The first quantity is at least the second by (2). All terms $k\ge1$ vanish at the indicated coefficient.

**Comparison.** The centered multisymmetric algebra $\mathcal I_{a-j}(W)$ is a quotient of the free algebra on $H_{2,a-j}(W)$, by the same polarized sums argument. This alphabet and the one presented above for $Z_j$ are disjoint summands of $\mathcal A_j$. Hence the two quotient maps, with the other generators sent to zero, give a surjection onto their tensor product. This proves (7). $\square$

For $j=1$ the stabilization condition becomes $b\ge B-b+p+\nu_1$. For $j=2$ it becomes $b\ge B-2b+\lfloor(3p+3\nu_1+\nu_2)/2\rfloor$. For $j=3$ it is $b\ge B-3b+2p+2\nu_1+\nu_2$.

## 4. A limitation

The comparison $G_j\ge0$ fails if only the cohomological gaps are imposed. At $a=5,b=8$, $\lambda=(23,11,6)$ and $j=4$, one has $F_4^S=2$ and $F_4^T=1$. Here $b=\nu_1+j-2$, one below (2). Thus an argument that freely iterates the diagonal injections for the difference has an obstruction. These results do not remove the other boundary and growth conditions, or prove the unrestricted conjecture.
