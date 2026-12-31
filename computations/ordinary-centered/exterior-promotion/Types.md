# A criterion on individual partitions

This refines [the insertion theorem](Proof.md). The basic vanishing in that note used the structure sheaf. Twisting by a bundle of differential forms tests a whole product of insertions in one calculation.

## 1. The obstruction

Keep the notation of the insertion theorem. In particular $q=\dim B$, $s\ge2$, $n=j+p\le q$. Choose $1\le r\le j$, put $m=j-r$, and pad a type $\alpha$ of $R_{j,p}$ to $q$ entries. Thus $|\alpha|=sn-j$. Write $\ker_\alpha T_r$ for the multiplicity space of this type in the kernel.

**Proposition.** A nonzero $\ker_\alpha T_r$ requires an integer $v$ such that
$$
     m+1\le v\le n,\qquad \alpha_{q+1-v+m}=v.                       \tag{1}
$$
Moreover, set $k=q+1-v+m$ for each such $v$, and form the partition
$$
   \eta(v)=(\alpha_1+1,\ldots,\alpha_{k-1}+1,
                         \alpha_{k+1},\ldots,\alpha_q).
$$
For a vector space $W$ of dimension $q-1$ we have
$$
 \dim\ker_\alpha T_r\le
   \sum_{v\text{ satisfying (1)}}\Big[
      F^v(\Lambda^{s-2}W)\otimes F_*^{n-v}(\Lambda^s W)
                                \otimes\Lambda^{q-r} W\Big]_{\eta(v)} .              \tag{2}
$$
Here brackets denote a Schur multiplicity. This is an upper bound. Some nonzero terms on the right can die in the spectral sequence.

**Useful special case.** If $q=a+s$ and $n\le a$, then $v\le s-1$ in (1). Indeed
$$
                       v(q+1-v+m)\le |\alpha|=sn-j .             \tag{3}
$$
If $n\ge s$, concavity on $[s,n]$ excludes this whole interval. At $v=s$ the left side is $s(a+1+m)>sn-j$, and at $v=n$ it is at least $n(s+1+m)>sn-j$. For instance, if $\alpha_{a+2}=0$, then every marker can be used. At $q=a+s$ and $n\le a$ formula (1) for full insertion becomes the short test $\alpha_{q-i}=i+1$ for some $0\le i\le s-2$.

When applying this test to complementary sites, it is the type of the two groups on which we act that matters. If the entire input of type $\sigma'$ also contains spectators, the two-group type $\alpha$ is contained in $\sigma'$ by Littlewood–Richardson. Thus for the full product a **necessary** condition for a kernel on this input is
$$
       \#\{2\le l\le a:\lambda_l\le i\}=\sigma'_{q-i}\ge i+1
                                  \quad\text{for some }0\le i\le s-2 .
$$
Without spectators one needs equality for some $i$. This criterion concerns injectivity before the residual determinant factor is combined with other sites.

## 2. The product as a differential

On the projective space of lines in $B$ let $Q$ be the tautological quotient. Put
$$
 \mathcal E_i=\det B\otimes\Omega^{r-1}(i)
             =\Lambda^{q-r}Q\otimes\mathcal O(i-r).
$$
This follows from $\Omega^1=Q^*\otimes\mathcal O(-1)$ and $\det Q=\det B\otimes\mathcal O(1)$. Use the complex
$$
     \mathcal C^i=R_{j-i,p+i}\otimes\mathcal E_i,\qquad
                  -p\le i\le j,
$$
with differential $D_z$ as before.

First take bundle cohomology of the terms. By [Borel–Weil–Bott in the convention of §2](Proof.md), the first $q-1$ entries of the shifted weight of $\mathcal E_i$ are the numbers $1,\ldots,q$ in decreasing order with $r$ omitted. The last entry is $r-i$. Since $p\le q-r$, all terms with $i<r$ are acyclic except at $i=0$, where the only cohomology is $H^{r-1}(\mathcal E_0)=\det B$. For $i\ge r$ only global sections occur, with $H^0(\mathcal E_r)=\Lambda^{q-r}B$. Consequently the sole possible differential out of position $(0,r-1)$ is
$$
             d_r:\det B\otimes R_{j,p}
                 \longrightarrow \Lambda^{q-r} B\otimes R_{j-r,p+r},                \tag{4}
$$
where for $r>1$ the receiving term is viewed inside the displayed target as the kernel of the next global-sections differential. There is no incoming differential. For $r=1$ this is just the ordinary differential of global sections. In particular $\mathbb H^{r-1}(\mathcal C^\bullet)$ is exactly the kernel of (4).

We verify that (4) is the determinant version of $T_r$ up to nonzero scalar. Consider instead the complex with terms $\Lambda^i B\otimes\mathcal E_i$ for $0\le i\le q$, differential $z\wedge -$. It is exact because locally a linear functional taking the value one on the chosen generator of the line gives a contracting interior product. Its analogous differential out of $\det B$ must be nonzero by convergence, as it has no other way to kill that term. Its image in $\Lambda^r B\otimes\Lambda^{q-r}B$ is a nonzero scalar times exterior coproduct by equivariance and Pieri.

Tensor this exact complex by $R_{j,p}$. There is a morphism to $\mathcal C^\bullet$ given on the first two factors by
$$
      (z_1\wedge\cdots\wedge z_i)\otimes f\longmapsto D_{z_1}\cdots D_{z_i}f .
$$
It is well defined by anticommutation, equals the identity at $i=0$ and vanishes for $i>j$. Naturality of the spectral sequence gives (4) by applying this morphism to the coproduct. Reversing the order of the $r$ operators contributes a common sign. This proves the assertion about (4).

## 3. The other filtration

Take cohomology sheaves first. The surviving generators from the calculation in the insertion theorem give at position $i=j-v$
$$
 \mathcal H^{j-v}(\mathcal C^\bullet)=
 F^v(\Lambda^{s-2}Q)\otimes F_*^{n-v}(\Lambda^s Q)
       \otimes\Lambda^{q-r}Q\otimes\mathcal O(m-2v).
$$
Indeed the term twist is $j-v-r=m-v$, and each of the $v$ unpaired markers contributes another $-1$. To contribute to total degree $r-1$ one needs sheaf cohomology of degree
$$
                     u=r-1-j+v=v-m-1 .
$$
Hence $m+1\le v\le n$. For each Schur constituent $\mathbf S_\eta Q$ of the first three factors the shifted weight ends with $2v-m$. For degree $u$ this entry must cross exactly $u$ positions in the sort, with no equalities. After subtracting the staircase, it supplies the part $2v-m-u=v+1$ in position $q-u=k$ of the resulting $\mathrm{GL}(B)$-weight. The other entries of that weight are $\eta_l$ for $l<k$ and $\eta_{l-1}+1$ for $l>k$. Since the weight we want is $\alpha+(1^q)$, we obtain exactly (1) and the displayed formula for $\eta(v)$.

The spectral sequence is equivariant and every limiting term is a subquotient of the corresponding term on this page. Summing multiplicities on the diagonal of total degree $r-1$ gives (2). $\square$

This also gives a second proof of the uniform range. For $m=\lfloor sn/(q+1)\rfloor$ and $j>m$, at $v=m+1$ the left side of (3) is $(m+1)q>sn-j$. At $v=n$ it is at least $sn$ since $m\ge n+s-q-1$. Concavity rules out (3). Injectivity at $r=j-m$ implies injectivity for every smaller $r$ by factoring the products of operators.

## 4. An alternating example

Take $q=a+3$ odd. Give the groups the complementary site parity $q+d$ at degree $d$. For $j+p\le a$ put $d_0=a-j-p$. On transposing back, the two-group input of type $\alpha'$ occurs in
$$
                \Lambda^j(S^2 V)\otimes\Lambda^p(S^3 V).
$$
Its first two rows have total size at most
$$
              j+3+2p+4=2a+7-j-2d_0 .
$$
Indeed among distinct quadratic monomials at most three can use only the first two letters, and among distinct cubics at most four can. Apply this count to the highest weight.

**Leaving one marker suffices.** For $j\ge2$ take $r=j-1$. The only possible obstruction in (1) is $v=2$, $\alpha_q=2$. The first two rows of $\alpha'$ would then total at least $2q=2a+6$, contradicting the count. The cases $j\le1$ need no operation.

For full insertion the $v=2$ obstruction would force $\alpha_{q-1}=2$ and hence $j+2d_0\le3$. The $v=1$ obstruction requires $\alpha_q=1$. In an overall type $\sigma'$ from the complementary model the latter is impossible if $\lambda_a>0$, by containment. It is also impossible when $H+2p\le a$ with $H=\ell(\sigma)$. Indeed one may work before transposition in dimension $H$. Among distinct quadratics the first letter can occur at most $H+1$ times in total, and among $p$ distinct cubics at most $2p+1$ times. The sum would be less than $q$.

Consequently, with $j\ge4$, on an input of overall type $\sigma'$ the full insertion works at every coupled value of $p\le a-j$ if $\lambda_a>0$ or $H+2(a-j)\le a$. Here spectators have nonnegative polynomial weights. The conclusion still leaves the residual exterior factor separate.
