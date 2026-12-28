# Threes ending in a two, and a reduction to two site counts

Research draft, 28 December 2026. Work in characteristic zero, over the complex numbers by base change. Independent review and proof assistant verification are pending.

## 1. Results

Take $v,w\ge1$, $\nu=(3^v,2^w)$, $M=v+w+2$, $p=3v+2w$. For $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge3$, the ordinary comparison is
$$
                       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].             \tag{1}
$$

**Theorem 1.** For $w=1$, (1) holds whenever $1\le a\le b$. In particular both the number of threes and the difference $a-M$ can grow without bound at odd gaps, including the adjacent gap with $A=B$.

We also give a sufficient test at **all** $w$ with just two site counts. Use binary special linear characters $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $G(n,j)=\operatorname{Sym}^j U_n$ and $E_i^m=G(i,m-i)$. Set $G$ to zero for negative arguments and use the signed convention $[j]=(z^j-z^{-j})/(z-z^{-1})$ at arbitrary integers. Write $\mu_j$ for the multiplicity of $U_j$, and $V\succeq W$ if all irreducible multiplicities of $V-W$ are nonnegative.

For $a<b$ write
$$
  D_h(n)=G(a,b-n)G(n,a-n+h)-G(b,a-n)G(n,b-n+h).
$$
Let $\Delta$ be the sum of the right minus left multiplicities in (1) on $U_{A-B}$, over the indicated leading parts.

**Theorem 2.** At $b>a\ge M+1$ one has
$$
 \begin{aligned}
    \Delta &\succeq R_0+R_1,\\
    R_0 &=\sum_{j=0}^w(-1)^{w-j}[w+1-j]E_j^M D_{j-2}(M),\\
    R_1 &=\sum_{h=-2}^w(-1)^{w-h}
          \big( [w+2]E_{h+2}^{M+2}-[2M+w+2-2h]E_h^M \big)D_h(M+1).
 \end{aligned}                                                              \tag{2}
$$

Thus it suffices to show $R_0+R_1\succeq0$. We prove this at $w=1$. For general $w$ the [even-gap theorem](../hook-classification/Proof.md#1-ordinary-comparison) already gives (1) at even gaps. At $a=M$ and $w\ge2$ the source has only the first occupied term, generated in degrees at most $M$ by [the incidence bound](../third-width-transfer/Proof.md#3-the-part-generated-by-occupied-sites). The target contains its products with $G(M,b-M)$, which suffice by generation. At $a=M$, $w=1$ use [Theorem 1 of the one-short calculation](../one-short/Proof.md#1-ordinary-results). At $a<M$ the source vanishes by Pieri. The diagonal gives equality. The unrestricted conjecture remains open here.

## 2. Cancellation at a single two

**Proof of Theorem 1 from Theorem 2.** Assume $w=1$ and $b>a\ge s=M+1$. Write $x=a-s$, $y=b-s$, $D=x+y$, $L=s+D$. Use
$$
  C(n)=-D_{-1}(n),\qquad C_2(n)=-D_{-2}(n),
$$
and let primes denote the same characters formed at orders $a-1,b-1$. The [hook sign theorem](../hook-classification/Proof.md#2-the-criterion-at-every-gap) applies to $C(n)=C(a,b,n)$ in that notation.

The two identities we need are
$$
 \begin{aligned}
   [n+1]C(n)-C_2(n)&=[a+b-n]C'(n-1),\\
   D_1(n)&=C(n)+C(n-1).
 \end{aligned}                                                              \tag{3}
$$
In the first line the term involving $G(b,a-n)$ on the left uses
$$
     [n+1]G(n,b-n-1)-G(n,b-n-2)=[b]G(n-1,b-n-1).
$$
This follows by the Gaussian product formula or by $[n+1][b-1]-[b-n-1]=[n][b]$ when $b>n$. Now use $[b]G(b,a-n)=[a+b-n]G(b-1,a-n)$, then exchange $a,b$. The second line is [the free comparison identity at one](../one-short/Proof.md#2-a-free-character-identity). Also
$$
 [M]D_1(s)=[L]D'_1(M)=[L]\big(C'(M)+C'(M-1)\big),                            \tag{4}
$$
since $D_1(s)=G(M,D+1)(G(x+1,y-1)-G(y+1,x-1))$ by factorial cancellation.

In (2) put $K_1=[3]E_3^{M+2}-[2M+1][M]$. The $D_0$ terms are zero. Then
$$
 \begin{aligned}
   R_0&=-[M]C(M)+[2]C_2(M)
        =[M+2]C(M)-[2][L+1]C'(M-1),\\
   R_1&=K_1D_1(s)-[3][s+1]C(s)+[3]C_2(s)
        =K_1D_1(s)-[3][L]C'(M).
 \end{aligned}
$$
Substitute (4) and use $[3][L]-[2][L+1]=[L-2]$ to obtain
$$
 \boxed{\quad
    R_0+R_1=V D_1(s)+[M+2]C(M)+[L-2]C'(M-1),\qquad
    V=[M+2]\big(G(2,M-3)-1\big).
       \quad}                                                               \tag{5}
$$
Indeed $V=K_1-[3][M]$. To see this, write $[3]E_3^{M+2}=[M+2]G(2,M-1)$. The first term in $G(2,M-1)$ is $U_{2M-2}$ and the rest is $G(2,M-3)$ by the symmetric-square rule and reciprocity. By Clebsch–Gordan the difference $[M+2]U_{2M-2}-[2M+1][M]$ is $U_{M-1}+U_{M-3}$. This gives (5).

Both $C$ terms after multiplication are genuine. Indeed $M\ge4$ and $L-2\ge4$, so the exceptional string length three in the hook sign theorem is excluded. The coefficient $V$ is genuine since $[M+2]U_{2M-6}$ contains $[M+2]$. At even $M$ it has odd weights, and at odd $M$ the trivial term in $G(2,M-3)$ can be removed before multiplication by $[M+2]$. Thus $(U_2-U_0)V\succeq0$. For gap one the [adjacent theorem](../adjacent-twists/Proof.md#1-the-result) makes $V D_1(s)$ genuine. For larger gaps the [first positive twist](../occupied-splitting/Proof.md#5-the-first-positive-twist) suffices, using that at $s=5$ every constituent of $V$ has positive highest weight. This proves (1). $\square$

## 3. Separating the occupied terms

Let $K_{n,c}$ collect the ordinary multiplicities at $(A',B',\nu)$ of size $nc$ in $h_n[h_c]$ on $U_{A'-B'}$, with $A'\ge B'\ge3$. Model it on $n$ symmetric sites with two binary and $v+w$ transverse letters, in the kernel of shears adding binary letters to transverse ones, taking the transverse type $\nu$. Let $P_{n,c}$ be the image on retaining just monomials with positive transverse degree at every site. These are the [occupied modules](../occupied-splitting/Proof.md#2-separating-the-pure-sites) in degree $c$ over $\operatorname{Sym}(U_n)$ by multiplication by symmetric multilinear binary coefficients.

By [Proposition 3 of the sign criterion](../hook-classification/Proof.md#2-the-criterion-at-every-gap) we have
$$
 \Delta=K_{b,a}-K_{a,b}\succeq
       \sum_{n=M}^p\big(G(a,b-n)P_{n,a}-G(b,a-n)P_{n,b}\big).                 \tag{6}
$$
The correction criterion applies since the [width-three table](../third-width-transfer/Proof.md#6-positivity-and-the-families-in-section-1) has a single entry, of shear height $v$, increment at $M$ and $\beta=v-2M$. Terms at $n>a$ in (6) are genuine. Take $M\le n\le\min(a,p)$ and write $J=n-M$.

### The term at $M$

At $M$ sites $P_{M,c}=K_{M,c}$ by [exactness before the first correction](../one-short/Proof.md#3-occupied-sites). Indeed removing a site leaves too few rows and the positive row starts at $M$, so no exterior index $j\ge v+1$ can enter the correction. We claim for $c\ge M$ that
$$
            P_{M,c}=\sum_{j=0}^w(-1)^{w-j}[w+1-j]E_j^M G(M,c-M+j-2).          \tag{7}
$$
In the [complementary-minor model](../one-short/Proof.md#4-the-first-two-site-counts), dual type is the column $(1^w)$, the reversed complement in width three. We have a binary matrix $X$ with $M$ columns and dual rows $Z$ satisfying $XZ^{\mathsf t}=0$. Take alternating site character, with binary degree minus dual degree fixed at $c-3$ at every site. We may use exactly $w$ dual rows. The incidence equations form a regular sequence by the rank argument there, since $M-w\ge2$.

Taking the column type amounts to antisymmetry in the $w$ dual slots. If $w-j$ slots come from the Koszul equations, they contribute $\operatorname{Sym}^{w-j}U_1$ with sign $(-1)^{w-j}$, since the Koszul factor already alternates. The other $j$ slots mark distinct sites by antisymmetry. The permutation signs on marked sites cancel, leaving $G(c-2,j)$ there, and the remaining sites give $\bigwedge^{M-j}U_{c-3}$. Thus the product beside the bracket equals
$$
                  G(c-2,j)G(M-j,c-M+j-2)=E_j^M G(M,c-M+j-2)
$$
by factorial cancellation, including the common zeros. This gives (7), hence $R_0$.

### The subsequent terms

For $J\ge1$ and $c\ge2$ we have a decomposition of characters
$$
                 P_{n,c}=\sum_{g=2}^n F_{n,g}G(n,c-g)+S_n(c),                \tag{8}
$$
where the $F_{n,g}$ are genuine. The extra term is zero at $J>v$. At $1\le J\le v$, put $k=v+1-J$. We have
$$
        S_n(c)=\sum_{i\ge k}(-1)^{i-k}
              \sum_g(\operatorname{Tor}_i B)_g\,G(n,c-g),                    \tag{9}
$$
with Tor taken over $\operatorname{Sym}(U_n)$ against the residue field. Here $B$ starts at degree $\max(2,J)$ with
$$
                    B_c=G(J,c-J)U_{M(c-2)+v-J}.
$$
Its module action is restriction by $(x,W)\mapsto x^M W$ for a linear form $x$ and a form of degree $J$.

We give details of the use of [Sections 2.1–2.3 of the occupied calculation](../shared-row/Proof.md#21-the-two-cohomology-degrees), as the low twists and the new row at $J=1$ matter. On a product of $n$ projective lines take the shear cochain complex on occupied terms, then transverse type $\nu$, symmetric site invariants and twist $c$ on each line. At $c<0$ hypercohomology vanishes below $n$. At zero and one it vanishes entirely. Indeed after transposing the transverse alphabet and taking three variables, at zero the sites have degree two or three and at one they have degree one or three. Triples yield determinant factors, at most $v$. The other sites use an exterior power of a three-dimensional space, at most three, by the permutation signs as in the cited calculation. Here $n\ge v+4$.

For $c\ge2$ only the section row of the site complex occurs. In the outer Koszul resolution on the pure generators $U_c$, the quotient by the subcomplex of shear kernels has just the positive shear row at height $v$, with character $U_{lc+\beta}$ starting at $l=M$ sites. Indeed the first position is fixed since $c\ge2$. Deleting the leading row from a positive shuffle leaves only parts of size at most two, all of which must be two by the centered size test. This gives the entry used in (6). The calculation still works at these small $c$ because the determinant square on the sum-zero representation has site degrees at most two. The actions in both directions on this row are binary multiplication by the [maximal first-letter calculation](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term).

The evaluation sequence on a line gives the outer cohomology of this row solely in total degree $v-J$, equal to $B_c$ when $J\le c$ and zero otherwise. The initial line twist is $M(c-2)+v\ge1$, and the surviving exterior kernel has twist $M(c-2)+v-J\ge-1$ when $J\le c$. These bounds suffice for vanishing of the higher cohomology used there. Dividing the exterior kernel by the point brackets and the Vandermonde gives precisely the repeated-root action above.

The long exact sequence of the quotient gives only the occupied image in degree zero when $J>v$. For $J<v$ we have the occupied image in degree zero and $B_c$ in degree $k-1$. At $J=v$ the degree-zero group is an extension with submodule the occupied image and quotient $B_c$. Thus the [acyclic Koszul argument](../shared-row/Proof.md#23-where-the-relations-occur) applies with this $k$. Explicitly at internal degree $g$ the columns $-j$ for $0\le j\le n+1$ have twists $g-j$. The Koszul system of symmetric multilinear coefficients has no base points. For $k\ge2$, below height $n$ the differential on page $k$ from $\operatorname{Tor}_{k+i}B$ to $\operatorname{Tor}_i P_n$ must be injective and is onto for $i>0$. Indeed no row at height at least $n$ can reach the source or any strictly negative bottom column. At $i=0$ the cokernel is zero for $g>n$ by vanishing at twist zero. For $k=1$ the degree-zero hypercohomology module is free by the same argument with a single row, and its long exact sequence of Tor supplies the formula. With $J>v$ that single row gives freeness directly. All modules in degree one vanish. Taking graded characters yields (8)–(9).

### The range $2\le J\le v$

Set $\rho=w+1+J=M-k$ and $K=\rho J-2M$. The line calculation of [the two Tor degrees](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module) applies since the initial twist $D_0=M(J-2)+v-J$ is nonnegative. Over the line the evaluation $U_n\mathcal O\to U_J\mathcal O(M)$ has kernel $U_{M-1}\mathcal O(-J-1)$ by divisibility by the annihilating linear factor to order $J+1$. At exterior index $i$, line cohomology of the kernel power twisted by $D_0$ gives $E_i^M$ times a bracket with signed length
$$
        b_i=D_0+1-i(J+1)=(M-i)(J+1)-2M-\rho.
$$
If positive this is $\operatorname{Tor}_i$ at $g=J+i$, and if negative its absolute length gives $\operatorname{Tor}_{i-1}$ at the same $g$. In (9) the index $i=k$ therefore uses only the positive part of $b_k=K$. Reindexing by $h=M-i$ gives
$$
 S_n(c)=[\max(0,K)]E_\rho^M G(n,c-n+\rho)+
     \sum_{h=0}^{\rho-1}(-1)^{\rho-h}[h(J+1)-2M-\rho] E_h^M G(n,c-n+h).
$$
Its contribution to (6) is genuine by [Theorem 3 of the Koszul comparison](Syzygies.md#4-the-signed-relation-sum).

## 4. The term at $M+1$

Here $J=1$, $n=M+1$, $k=v$. Before taking sections, use on the line the graded symmetric algebra on $U_1\mathcal O(M)$ with generators of the module in degree one and initial twist $-w-3$. The degree $c\ge1$ term is $U_{c-1}\mathcal O(M(c-2)+v-1)$. Its sections give the module $B$. The only higher cohomology is $[w+2]$ at degree one.

At fixed total degree $g\ge1$, put $l=g-1$. Taking the Koszul differential first on the line gives just $\bigwedge^l U_{M-1}\mathcal O(-w-3-2l)$ at homological index $l$, by the same evaluation kernel as above. Its only possible cohomology is the first. Taking line cohomology first leaves the section row of $B$ and the single first-cohomology entry at exterior index $l$. Thus
$$
 0\to(\operatorname{Tor}_{g-2}B)_g
   \longrightarrow [w+2+2l]E_l^M
   \longrightarrow [w+2]E_l^{M+2}
   \longrightarrow(\operatorname{Tor}_{g-3}B)_g\to0 .                         \tag{10}
$$
Here negative homological indices mean zero. Indeed the only possible differential after the section homology goes from index $l$ on the higher row to index $l-2$ on the lower. The only possible total cohomological degree is $1-l$. There are no other Tor terms at that $g$.

**Lemma 3.** For $j\ge v$ we have $(\operatorname{Tor}_jB)_{j+2}=0$.

**Proof.** At the initial module degree a cycle belongs to
$$
                   \bigwedge^j U_n\otimes U_{v-1}\otimes U_1.
$$
Use affine variables $t_1,\ldots,t_j$ for the alternating factors and $x,y$ for the last two. Write its polynomial as
$$
                    A(x;T)+(y-x)B_*(x;T),\qquad T=(t_1,\ldots,t_j).
$$
We have $\deg_x A\le v$, $\deg_x B_*\le v-1$ and the coefficients of $x^v$ in $A$ and of $x^{v-1}$ in $B_*$ agree. The Koszul differential polarizes one degree-$n$ slot on $M$ copies of $x$ and one of $y$, by the module action. By alternation each slot gives the same equation up to sign. Evaluating at $y=x$ and taking the linear term at $y=x$ gives
$$
         A|_{t_i=x}=0,\qquad
         (B_*+n^{-1}\partial_{t_i}A)|_{t_i=x}=0\qquad(1\le i\le j).
$$
Thus $A$ is divisible by $\prod_i(t_i-x)$. If $j>v$ then $A=0$, and the second equations also give $B_*=0$. When $j=v$ write $A=C(T)\prod_i(t_i-x)$. The second equations give $B_*=n^{-1}\partial_x A$ by interpolation in $x$ at the $v$ points $t_i$, over their rational function field. Comparing the two leading coefficients gives $A=0$ since $v<n$. This also forces $B_*=0$. $\square$

Consequently (9) consists of the last term of (10) at $g\ge v+3$. The range ends at $g=M+3$. Putting $h=n-g$ gives exactly
$$
               S_n(c)=\sum_{h=-2}^w(-1)^{w-h}
               \big([w+2]E_{h+2}^{M+2}-[2M+w+2-2h]E_h^M\big)G(n,c-n+h),
$$
which contributes $R_1$ in (6).

## 5. The free terms

For $n=M+J$ with $J\ge1$ the top two free coefficients in (8) are
$$
 \begin{aligned}
 F_{n,n}&=0,\\
 F_{n,n-1}&=H_l(v)=\mathbf S_{(v-l,1^l)}U_3,\qquad l=n-v-2w-1 ,
 \end{aligned}                                                               \tag{11}
$$
with $H_l(v)=0$ unless $0\le l<\min(v,4)$.

To see this, use the occupied shear Euler character at large twist $c$. At $J>v$ it is the free sum. At $J\le v$ it equals $P_{n,c}+(-1)^{k-1}B_c$. Inserting (9) cancels the terms with Tor index at least $k$ from the numerator of $B$. At $J\ge2$ the remaining shifts have $g\le J+k=v+1$, and at $J=1$ they have $g\le v+2$ by (10). Both bounds are at most $n-2$. Hence the [two negative twists and pole calculation](../hook-generators/Proof.md#2-evaluating-the-occupied-series-at-two-negative-twists) applies to the top two free coefficients. It needs only this large-$c$ Euler identity and the bound on its shifts. In the notation of [Lemma 4 there](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables) the transposed shape is $(v+w,v+w,v)$, with second part strictly greater than $v$. The two coefficients are therefore zero and the hook of (11), since the first two parts agree and the index $j$ in its formula (4) is $v-1-l$.

For $n\le a$, each $F_{n,g}$ multiplies $D_{n-g}(n)$. At $n-g\ge2$ this is genuine by [positive twists](../odd-exterior/Proof.md#1-the-comparison) and [the adjacent theorem](../adjacent-twists/Proof.md#1-the-result). Here $g\ge2$ as required. At $n-g=1$ the [first twist argument](../occupied-splitting/Proof.md#5-the-first-positive-twist) applies at gaps of at least two, since $n\ge5$ and $n=5$ requires $v=w=1$ and has no scalar in $H_l(v)$.

At gap one put $x=a-n$. The adjacent theorem leaves possible losses only at the trivial representation, so take $v$ even by parity. At $x=2$ only $n=5,7,9$ need a check. The [direct products](hooks.txt) are nonnegative there. At $x=1$ we need to compare
$$
             (U_2-U_0)G(4,n-1)H_l(v).
$$

We use the following elementary multiplicity bounds, verified below.
$$
 \begin{array}{ll}
   \mu_2 H_l(v)+\mu_6 H_l(v)\ge\mu_0 H_l(v)
            & v\text{ even},\quad (v,l)\ne(2,1),(4,3),\\
   \mu_4 G(4,r)\ge\mu_0 G(4,r)&r\ge1,\\
   \mu_6 G(4,r)\ge\mu_0 G(4,r)&r\ge3\text{ odd},\\
   \mu_4 G(5,r)\ge\mu_0 G(4,r+1)& r\ge8\text{ even}.
 \end{array}                                                               \tag{12}
$$
Outside the two exceptions, pair each scalar in $H_l(v)$ with a copy at two or six. After multiplication by $U_2-U_0$ the pair with two already works. The pair with six gives $U_2-U_0+U_4+U_8$, which works after multiplying by $G(4,n-1)$ by the second line. All unused positive constituents work directly.

For $(v,l)=(2,1)$ the hook is $U_0+U_4$ and $n=2w+4$ is even. This gives $U_2-U_0+U_2+U_6$ after the same multiplication, so use the third line. For $(4,3)$ the hook is trivial and $n=2w+8$. Combine it with the free term of twist one at $n-1$, where $x=2$ and $H_2(4)=U_2+U_4+U_6$. This site is at least $M+1$. Its contribution is
$$
       G(5,n-2)(U_6+U_2-U_4)H_2(4).
$$
The last two factors together have multiplicities $1,1,3,2,2,1,1$ at $0,2,\ldots,12$. Thus the fourth line of (12) supplies the missing scalars. At fixed $a$ the $x=1$ site is unique, so this use of the preceding term requires no other allowance.

### Verification of the bounds

The [integer calculation](hooks.py) uses Pieri to write $H_l(v)$ as the alternating sum of $G(3,v-j)E_j^4$ with sign $(-1)^{l-j}$ for $0\le j\le l$. To justify the infinite ranges, the multiplicity at fixed $U_e$ in $G(t,r)$ is zero at unsupported parity, and otherwise equals
$$
       \sum_{I\subseteq\{1,\ldots,t\}}(-1)^{|I|}
       p_t\left((tr-e)/2-r|I|-\sum_{i\in I}i\right),
       \qquad \sum_{k\ge0}p_t(k)q^k=\prod_{i=2}^t(1-q^i)^{-1},
$$
with negative arguments zero. This follows by taking a consecutive weight difference. On each nonnegative residue class modulo $P=\operatorname{lcm}(2,\ldots,t)$ the function $p_t$ is polynomial of degree at most $t-2$. Multiply its generating function by $(1-q^P)^{t-1}$ to see this, since the numerator has degree strictly less than $(t-1)P$ and the binomial polynomials vanish at the initial missing indices.

For the cubic products we only need $e\le10$ by Clebsch–Gordan. At variable $v$ or $r$ at least 40 all subset arguments have fixed sign on each progression, since the least positive slope is $1/2$, the cubic argument loses at most three in its parameter, and the queried $e$ for the quartic and quintic is at most six. Thus the required differences are polynomial on residues of periods $12,12,120$ respectively, of degrees at most $1,2,3$. The program checks the smaller values directly and nonnegative forward differences at the start of each progression in the stated ranges. This proves (12), completing the free comparison and Theorem 2. $\square$
