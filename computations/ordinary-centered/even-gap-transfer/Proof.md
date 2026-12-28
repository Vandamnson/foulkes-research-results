# Even gaps for every third part at most two

Research draft of 28 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work in characteristic zero, over $\mathbb C$ by base change.

## 1. Main result

**Theorem 1.** Suppose $b\ge a\ge1$ and $b-a$ is even. Then for every $\lambda\vdash ab$ with $\lambda_3\le2$,
$$
              \boxed{\quad
              [s_\lambda]\,h_b[h_a]\ \ge\ [s_\lambda]\,h_a[h_b].
              \quad}                                                        \tag{1}
$$
There is no asymptotic threshold. The length and the top two parts are unrestricted. A missing part is zero.

We use two facts. First, an exterior-power map simultaneously compares the two orders of a binary coefficient module at **every twist** relative to its middle degree. It descends to any quotient generated there. Second, for two-column tails the ordinary multiplicities split into the contributions from these modules and one Schur functor of hook shape. That hook needs the *opposite* direction of the same exterior comparison, exactly one twist below the middle.

This builds on the [common-root comparison](../common-roots/Binary.md) and [the outer Koszul construction](../common-roots/Many.md), which treated an even gap at tail area at least $a$ in this width. The [two-column estimates](../two-column-tails/Tails.md) address every gap for sufficiently large $a$. The [adjacent identity](../super-characters/Adjacent.md) handles gap one separately. The present theorem concerns ordinary multiplicities. The unrestricted conjecture remains open here.

Write $U_i=\operatorname{Sym}^i\mathbb C^2$, $G(i,j)=\operatorname{Sym}^j U_i$, with negative symmetric powers zero. All characters in the proof are for $\mathrm{SL}_2$, and $A\succeq B$ means that $A-B$ has nonnegative irreducible multiplicities. Use binary self-duality throughout. Write $[i]=U_{i-1}$ for $i\ge1$ and $[0]=0$.

## 2. Interpolation on subsets

Let $s\ge0$, $0\le x<y$ and put
$$
       L=x+y,\qquad W=U_{s+L-1}^*,\qquad V=U_{L-1}^*,
       \qquad R=\operatorname{Sym}(U_s^*).
$$
A binary form $F\in U_s$ determines the transpose of multiplication
$$
                   \pi_F:W\longrightarrow V,\qquad
                (\pi_F w)(g)=w(Fg).
$$
Write $R_e$ for the degree-$e$ part, with negative indices zero. For $0\le i\le L$ we obtain
$$
 \begin{aligned}
       J_{i,e}:\ &\bigwedge^i W\otimes R_e
                          \longrightarrow \bigwedge^i V\otimes R_{e+i},\\
                  & f(F)\longmapsto (\bigwedge^i\pi_F) f(F).
 \end{aligned}                                                               \tag{2}
$$

**Lemma 2.** At $e=L-i$ the map (2) is an isomorphism. It is injective for smaller $e$ and onto for larger $e$.

**Proof.** Choose $s+L$ distinct points of the projective line with fixed nonzero representatives. The evaluation vectors at these points are a basis of $W$ by binary interpolation. For an $s$-subset $T$ take the form $F_T$ whose roots are exactly $T$, with any fixed scaling (take a nonzero constant at $s=0$). The map $\pi_{F_T}$ kills the evaluations in $T$ and sends the other $L$ to a basis of $V$, since each surviving vector is evaluation on $U_{L-1}$ times the nonzero scalar $F_T$ at its point.

Suppose (2) kills $f$ at $e=L-i$. Expand it in the exterior basis. For each $i$-subset $I$ the coefficient $f_I$ vanishes at $F_T$ for all $s$-subsets $T$ disjoint from $I$. These evaluations are a basis of $R_{L-i}^*$. Indeed their number is $\binom{s+L-i}{s}$, and the product
$$
                    \prod_{j\notin I\cup T} F(j)
$$
of evaluations at the remaining points is nonzero at $F_T$ and zero at every other such $F_{T'}$. Thus $f_I=0$. The dimensions agree by counting the disjoint pairs $(I,T)$ in either order. This proves the isomorphism. The smaller degrees follow by multiplying by a nonzero scalar polynomial to reach the indicated twist. The larger ones follow by generation of the target from that twist. $\square$

## 3. One map at all twists

Suppose $d=y-x$ is even. On the even-dimensional space $V$ there is a nondegenerate invariant alternating form $\omega$, since $L-1$ is odd. Contraction by $\omega^{\wedge d/2}$ is an isomorphism
$$
                       C:\bigwedge^y V\longrightarrow\bigwedge^x V .
$$
For a direct proof split $V$ into symplectic planes. On the exterior algebra of a plane the scalar and the volume element form a doublet under contraction and wedge, and the degree-one vectors are trivial summands. On the tensor product, contraction is the lowering operator of the resulting $\mathfrak{sl}_2$, up to the choice of sign. Its indicated power identifies the opposite weights $y-L/2$ and $x-L/2$ in each string, up to a nonzero normalization.

Contract on $\bigwedge^y W$ by the pullback $\pi_F^*(\omega^{\wedge d/2})$. The entries are degree $d$ in $F$. This gives an equivariant matrix over $R$ with homogeneous components
$$
         \Phi_e:\bigwedge^y W\otimes R_e
                       \longrightarrow \bigwedge^x W\otimes R_{e+d}.
$$
Naturality of contraction gives
$$
                         J_{x,e+d}\Phi_e=C J_{y,e}.                            \tag{3}
$$

**Theorem 3.** The map $\Phi_e$ is an isomorphism at $e=x$, injective for $e\le x$ and onto for $e\ge x$.

**Proof.** At $e=x$ both vertical maps in (3) have the isomorphism twists of Lemma 2. The other assertions follow by multiplication as in Lemma 2, now applied to $\Phi$. $\square$

Here are the two directions we need. Take $s\le a<b$, $x=a-s$, $y=b-s$. By the Vandermonde identification of alternating binary polynomials with symmetric ones,
$$
             \bigwedge^y W=G(a,b-s),\qquad
             \bigwedge^x W=G(b,a-s)
$$
as binary characters. Indeed removing the Vandermonde reduces each degree by the number of other arguments. The empty exterior power is trivial. We obtain
$$
          G(b,a-s) G(s,y-1)\succeq G(a,b-s)G(s,x-1).                          \tag{4}
$$
Also let $N$ be any graded equivariant $R$-module such that $R_y N_s=N_b$. Acting with the same matrix on $N$ gives a surjection and hence
$$
                         G(a,b-s) N_a\succeq G(b,a-s)N_b .                    \tag{5}
$$
In fact multiply the isomorphism $\Phi_x$ by elements of $N_s$. The images span the right hand side by hypothesis. No restriction on relations of $N$ is required.

The parity assumption arises in the construction of $C$. Simply replacing it by the Hodge isomorphism does not give (3) for a pulled-back contraction. In fact (4) can fail at odd gaps, as Section 7 illustrates.

## 4. The modules obtained by keeping occupied sites

For $m\ge l\ge1$ put
$$
       \nu=(2^l,1^{m-l}),\qquad p=m+l,\qquad H=[m-l+1].
$$
First allow arbitrary site count $n$ and degree $c\ge1$. Define the binary character
$$
        K_{n,c}=\sum_{\substack{A+B=nc-p\\ A\ge B\ge2}}
                 [s_{(A,B,\nu)}]\,h_n[h_c]\ U_{A-B}.
$$
Take $K_{0,c}=0$. In polynomials on sites with two binary and $m$ transverse letters, take transverse highest vectors of type $\nu$ invariant under adding binary linear forms to the transverse letters. Impose degree $c$ per site and symmetry in the sites. This gives $K_{n,c}$. On each irreducible the shear invariants form the Levi representation on the first two rows and the tail, since a Levi highest vector there is already a full highest vector. In particular $K_{n,c}=0$ for $n<m+2$ by Pieri.

Call a site occupied if its transverse degree is positive. Let $P_{s,c}$ be the projection of $K_{s,c}$ keeping only monomials in which all $s$ sites are occupied. This is the image modulo the ideal of the pure binary generators in the outer symmetric algebra. The spaces $P_{s,c}$ form a graded module over $R=\operatorname{Sym}(U_s^*)$, under multiplication by symmetric multilinear binary forms on the $s$ sites. These preserve the occupied sites and commute with the invariances. To identify the coefficient ring, take the product of the binary linear forms of the $s$ points. Its coefficients are the symmetric multilinear forms, algebraically independent by binary factorization. In any degree $j$ their products fill the symmetric polynomials of degree $j$ per point by equal dimensions $\binom{s+j}{s}$. We use these identifications up to binary self-duality.

Two properties will suffice.

**Lemma 4.** For every $s\ge m+2$ the module $P_s$ is generated from degree $s$ in every higher degree. For $1\le s\le p$ one has, for all $c\ge1$,
$$
       P_{s,c}=\sum_{j=0}^s(-1)^j\bigwedge^j U_c\ K_{s-j,c}.                   \tag{6}
$$

### 4.1. Generation

It suffices to generate $K_{s,c+1}$ from $K_{s,c}$ for $c\ge s$, since projection preserves the action. By the initial-minor description of highest vectors, followed by binary translates, a spanning family consists of site averages of products of two minors of heights $m+2,l+2$ times binary polynomials filling the remaining site degrees. Indeed all other columns in the diagram have heights one or two and so give binary factors. Each larger minor uses the indicated initial rows and a subset of the sites. Conversely any binary polynomial multiplying those two minors preserves the shear invariance and transverse highest conditions.

Fix these two subsets and let $e_i\in\{0,1,2\}$ count uses of site $i$. The remaining binary degrees $d_i=c+1-e_i$ are at least $s-1$. If one is at least $s$, order the sites so that $d_i\ge i$ for $1\le i\le s$. Multiplication gives a surjection from symmetric multilinear forms tensored with the binary polynomials of degrees $d_i-1$ onto all binary polynomials of degrees $d_i$. To see this, its transpose up to nonzero normalization takes one letter from each site into a common receiver. Immediately before step $i$ the receiver has degree $i-1<d_i$. The raising/lowering operators exchanging the two sites form an $\mathfrak{sl}_2$ pair, so this transfer is injective on that weight. Composition remains injective. Restoring the minors and averaging proves the assertion.

The only remaining case has $c=s$ and $e_i=2$ everywhere. Both minors then use every site. Their product is symmetric, so the binary polynomials can be averaged first. The symmetric coefficient ring just described gives generation also in this case.

### 4.2. Exactness through area $p$

We include the short cohomological argument of [Many, Section 3](../common-roots/Many.md#3-a-koszul-resolution-after-taking-shear-invariants) to record the endpoint $s=p$. Let $\mathfrak u$ be the abelian Lie algebra of the shears. Before taking shear invariants, in the $s$th strand of the Koszul complex of the pure binary generators, the $j$th term is
$$
           C_j=\bigwedge^j U_c\otimes
                \operatorname{Sym}^{s-j}(\operatorname{Sym}^c\mathbb C^{m+2}).
$$
This resolves the quotient by those generators. It suffices to have no transverse type $\nu$ in $H^v(\mathfrak u,C_j)$ for $1\le v\le j-1$. Indeed to lift an invariant in the image of $C_i$ for $i\ge1$ to an invariant in $C_i$, the successive connecting maps place obstructions in $H^{j-i}(\mathfrak u,C_j)$ for $j>i$. The transverse projection is exact. This gives exactness before the final image $P_{s,c}$, including at the kernel of projection from $K_{s,c}$.

For a constituent $\gamma$ of the symmetric power in $C_j$, $\ell(\gamma)\le s-j$. The exterior factor is shear trivial. By [Kostant's theorem, as stated by Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13), the possible Levi weights are
$$
             \eta_i=\gamma_{w(i)}+i-w(i),
$$
where $w(1),w(2)$ are increasing, as are $w(3),\ldots,w(m+2)$, and $w$ has $v$ inversions. We require $\eta_{i+2}=\nu_i$. Write $w(1)=r+1,w(2)=t+2$ with $0\le r\le t\le m$, so $v=r+t$. The displacements $i+2-w(i+2)$ are two through $r$, one from $r+1$ through $t$, and zero afterwards.

If $v>0$ we claim $\ell(\gamma)+v\ge p$. If $t<m$, the final transverse index stays fixed and $\ell(\gamma)\ge m+2$. The first $l$ transverse indices must have consecutive images because the corresponding shifted weights $\gamma_j-j$ strictly decrease in integers and these $\nu_i$ are equal. A positive $t$ cannot fall strictly inside this block, so $t\ge l$. If $t=m$ and $r\ge l$, the claim follows from $v\ge p$. If $t=m$ and $r<l$, the $l$th two is displaced by one, giving $\gamma_{l+1}=1$, so $\ell(\gamma)\ge l+1$. This proves the claim. For $s\le p$ it forces $v\ge j$, as desired. Taking the Euler character gives (6).

## 5. A single hook beyond the area

The next identity explains why the limited range of (6) suffices. For $n,c\ge1$ put
$$
        B_{n,c}^{p}=
        \begin{cases}
             \mathbf S_{(n-p,1^p)} U_c,&n>p,\\
             0,&n\le p .
        \end{cases}
$$

**Theorem 5.** In binary characters, for every $n,c\ge1$,
$$
       \boxed{\quad K_{n,c}=\sum_{s=m+2}^{\min(n,p)} P_{s,c}\ G(c,n-s)
                              +H B_{n,c}^{p}.\quad}                         \tag{7}
$$
Thus the extra summand when $n>p$ depends on the two column heights only through their sum and the factor $H$.

**Proof.** Use the involution on the transverse alphabet alone and specialize it to two letters $X,Y$, with binary letters $z,z^{-1}$. Write
$$
 \begin{aligned}
    A_i(u)&=\prod_{j=0}^i(1-u z^{i-2j}),\\
    D_i(u)&=\prod_{j=0}^i (1+uXz^{i-2j})(1+uYz^{i-2j}),\\
    P&=(1+Xz)(1+X/z)(1+Yz)(1+Y/z).
 \end{aligned}
$$
Use empty products for $i<0$. The plethysm generating function, with $u$ recording the number of sites, becomes
$$
                    \frac{D_{c-1}(u)}{A_c(u) A_{c-2}(XYu)} .
$$
Indeed only transverse degrees zero, one, two survive within a site, carrying $U_c$, the two exterior copies of $U_{c-1}$ and a commuting copy of $U_{c-2}$ respectively. The exterior sign comes from applying the involution after the outer Adams operations.

For $n>0$, division by $P$ followed by extraction of $s_{(m,l)}(X,Y)$ gives exactly $K_{n,c}$. Here are the details. At two ordinary and two involuted letters a Schur function becomes
$$
       \sum_{\eta\subseteq\lambda} s_\eta(z,z^{-1})s_{\lambda'/\eta'}(X,Y).
$$
It vanishes when $\lambda_3>2$. For $\lambda=(A,B,\rho)$ with $B\ge2$ and $\rho_1\le2$, it equals $P s_{(A,B)}(z,z^{-1})s_{\rho'}(X,Y)$. One proof is to allow independent binary letters first. Substituting a transverse letter equal to minus a binary letter cancels that pair in the complete generating function and gives zero at $B\ge2$. The product of the four cross sums thus divides the expression. The possible transverse degrees in the skew sum range from $|\rho|$ to $|\rho|+4$. Comparing the lowest degree after division proves the factorization, as in [the collision calculation](../collision-interpolation/Proof.md#5-counting-the-actual-spaces).

Only the single row occurs among diagrams of second part below two. Indeed at one ordinary letter set to one and one involuted letter $X$ the entire plethysm for $n,c\ge1$ specializes to $1+X$, exhausted by that row, and every hook has nonzero nonnegative specialization. The row for $N=nc\ge1$ contributes after division by $P$
$$
 \frac{1}{z-z^{-1}}
   \left(\frac{z^{N+1}}{(1+Xz)(1+Yz)}
           -\frac{z^{-N-1}}{(1+X/z)(1+Y/z)}\right).
$$
This contains only one-row Schur functions of $X,Y$, and $l\ge1$.

In contrast, the constant at $n=0$ contributes $[s_{(m,l)}]P^{-1}=(-1)^p H$ by Cauchy. We have proved
$$
       (-1)^p H+\sum_{n\ge1} u^n K_{n,c}
       =\frac{Q(u)}{A_c(u)},\qquad
       Q(u)=[s_{(m,l)}(X,Y)]\frac{D_{c-1}(u)}{P A_{c-2}(XYu)}.                \tag{8}
$$
The polynomial $Q$ has degree at most $p$, since each power of $u$ in the extraction costs at least one transverse degree. By (6), the coefficients of $Q-(-1)^p H A_c$ through $p$ are $P_{s,c}$, zero also at $s=0$. Consequently
$$
          Q(u)=\sum_{s=1}^p P_{s,c} u^s+
                      H\sum_{s=0}^p(-1)^{p-s}\bigwedge^s U_c\,u^s.         \tag{9}
$$
After division by $A_c$, the final alternating sum at degree $n>0$ is zero through $p$ and $B_{n,c}^p$ afterwards. This is the hook Jacobi–Trudi identity, or follows by canceling the two hooks of each Pieri product. Thus (7) holds. $\square$

## 6. Comparison at even gaps

Assume $b>a$. For each $s\le a$ in the sum (7), Lemma 4 gives $R_{b-s} P_{s,s}=P_{s,b}$. Applying (5) gives
$$
                P_{s,a}\,G(a,b-s)\succeq P_{s,b}\,G(b,a-s).
$$
At $s>a$ only a genuine contribution to the target is present.

If $p\ge a$ the source hook in (7) is zero. If $p<a$, take $s=p$ in (4), so $x=a-p$, $y=b-p$. The binary hook-content formula gives
$$
         B_{b,a}^p - B_{a,b}^p
             =G(b,x)G(p,y-1)-G(a,y)G(p,x-1).                               \tag{10}
$$
Indeed with $[j]!=\prod_{i=1}^j[i]$, the target hook is
$$
               \frac{[a+b-p]!}{[a-p]!\,[b]\,[b-p-1]!\,[p]!}
                      =G(b,x)G(p,y-1)
$$
and the source has $a,b$ interchanged. Now (4) gives positivity even before the factor $H$. Adding the comparisons proves (1) when $\nu$ contains a two.

For the empty tail, binary weight multiplicities agree by transposing rectangular partitions. For a single column of length $m\ge1$ one can use just one involuted transverse letter $X$. Before division by the two cross factors the coefficient of $X^i$ is
$$
                \bigwedge^i U_{c-1}\ G(c,n-i)
                 =\frac{[c+n-i]!}{[c-i]![n-i]![i]!},
$$
zero for $i>\min(n,c)$. This is symmetric in $n,c$. Schur functions of tails wider than one vanish here. The single rows agree, and the cross factors separate the remaining tail coefficients by the same cancellation argument with one transverse letter. This proves equality for columns. At $a=b$ equality is immediate. This completes the proof of Theorem 1.

## 7. What parity changes

At $(a,b,p)=(4,7,3)$ the bare hook difference (10) is
$$
             G(7,1)G(3,3)-G(4,4).
$$
Its trivial multiplicity is negative. In (7) the only possible pair of positive column heights is $(m,l)=(2,1)$, with $H=U_1$. The ordinary comparison at this tail holds. Thus the stronger assertion of positivity before the factor $H$ cannot be required for every odd gap. In particular even the one-hook reduction does not settle the unrestricted conjecture.

For a nonzero example of both parts of (7), the checks evaluate $(a,b)=(9,13)$, $(m,l)=(4,2)$. The occupied part has dimension $16{,}816{,}800$ in the source and $31{,}711{,}680$ in the target. Its difference starts at binary highest weight $89$. The hook part including $H$ goes from $960{,}960$ to $1{,}552{,}320$ and its difference starts at weight $71$. The observations about odd gaps concern the proof method and give no negative ordinary multiplicity.
