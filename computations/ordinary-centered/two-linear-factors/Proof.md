# Two linear factors in the square Foulkes problem

Research draft of 1 January 2027, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

For a finite-dimensional vector space $V$ write
$$
 X_{a,b}=\operatorname{Sym}^a(\operatorname{Sym}^b V).
$$
Regard its elements as degree-$a$ polynomials on degree-$b$ forms in $V^*$. For $k\le b$ consider the restriction
$$
 A_{a,b;k}P(u_1,\ldots,u_k;Q)=P(u_1\cdots u_k Q),
 \qquad u_i\in V^*,\quad Q\in\operatorname{Sym}^{b-k}V^*.
$$
At $k=b$ set $Q=1$. This last restriction is the canonical Foulkes–Howe map in the direction $X_{a,b}\to X_{b,a}$.

**Theorem.** For every $b\ge a\ge2$ the map
$$
 \boxed{\quad A_{a,b;b-a+2}\ \text{is injective}.\quad}                 \tag{1}
$$
In particular the locus of degree-$a$ forms having two linear factors has no nonzero equation of degree $a$ or less. For $b=a+1$ one may prescribe three linear factors. The lower-degree assertion follows by multiplying a proposed equation by a nonzero polynomial of complementary degree.

The elementary degree comparison for transfers gives the first $b-a+1$ factors. At the next step the donor degrees are too low for that comparison. In fact the last restriction on its full intermediate space can have a kernel. We prove it is injective on the preceding image by using a third, auxiliary vector and induction on the size of the square.

When $a\ge4$, $Q$ in (1) can have degree at least two. The result leaves open injectivity after full splitting and does not imply the unrestricted ordinary multiplicity comparison. At $(5,5)$ full splitting has a known kernel by [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://www.sciencedirect.com/science/article/pii/S0747717116300931).

## 1. Transfer operators

Write $E_{ij}=v_i\cdot\partial_{v_j}$, also using the names of the variables as indices. A transfer moves one unit of degree from the second variable into the first. We use
$$
 [E_{ij},E_{kl}]=\delta_{jk}E_{il}-\delta_{li}E_{kj},\qquad
 \|E_{ij}p\|^2-\|E_{ji}p\|^2=(d_j-d_i)\|p\|^2.                    \tag{2}
$$
The second formula uses a polynomial of multidegree $d$ and the Fischer inner product in coordinates, for which monomials are orthogonal with squared norms the products of their exponent factorials. Multiplication and differentiation are adjoint. Thus $E_{ij}$ is injective if $d_j>d_i$. At equal degrees, if one direction vanishes then the other does too. In this case the two shears fix the polynomial, hence the two slots transform by the determinant to their common degree. This is the same degree test as in [OpenAI, quadratic stabilization, transfer lemma](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L1564).

Represent $P$ by
$$
             f(z_1,\ldots,z_a)=\widetilde P(z_1^b,\ldots,z_a^b)
$$
where $\widetilde P$ is its symmetric multilinear polarization. This identifies $X_{a,b}$ with the polynomials symmetric in these $a$ slots, homogeneous of degree $b$ separately. Applying $\prod_i E_{u,z_i}$ replaces each $z_i^b$ by $u z_i^{b-1}$ up to a nonzero common scalar. Repeating with fresh receivers gives the polarization of $A_{a,b;k}P$ in $Q$, evaluated at powers in its $a$ arguments. These powers span, so vanishing is equivalent in the two descriptions. This also holds when the residual degree is zero.

An extraction from all $a$ slots of current degree at least $a$ is injective by (2), since its fresh receiver has degree at most $a-1$ before each transfer. We may first extract $b-a$ factors. With those variables as spectators we are left with the square.

## 2. The commutator at the missing degree

**Lemma.** Let $h$ have degree $r+1$ in $x$ and degree $r$ in each of $u,v,w$. Suppose
$$
                  E_{j x}E_{i x}h=0
       \qquad(i,j\in\{u,v,w\},\ i\ne j).                              \tag{3}
$$
Then $E_{x j}h=0$ for every $j\in\{u,v,w\}$. If $r$ is odd and $h$ is symmetric in the three new slots, then $h=0$.

**Proof.** For distinct $i,j,l$ in the three slots set $h_i=E_{i x}h$. In $h_i$ the slots $x,j,l$ all have degree $r$. Both $E_{j x}$ and $E_{l x}$ kill it. By (2) the opposite directions kill it too, so all transfers among these three slots kill it by commutation. In particular $E_{x j}h_i=0$ and, upon changing the distinguished index, $E_{ij}h_l=0$. It follows that
$$
 E_{l x}E_{i x}E_{x j}h
       =E_{l x}(E_{ij}h+E_{x j}h_i)
       =E_{ij}h_l=0.                                                  \tag{4}
$$
On $E_{x j}h$ the $x$ degree is $r+2$. The two transfers out of $x$ in (4) are injective in succession against receivers of degree $r$. Thus $E_{x j}h=0$.

If $r$ is odd, exchanging $j,l$ negates $h_i$ by the equal-degree determinant rule. Symmetry fixes $h_i$ under that exchange. Thus $h_i=0$, and $E_{i x}$ was injective on the initial degrees. $\square$

## 3. Induction on the square

For $a=2$ the first extraction is injective by (2). The remaining two slots are symmetric and linear. The next extraction reads their diagonal, which determines the bilinear form by polarization.

Assume the result for $r=a-1\ge2$. In the square of size $a$ name the original slots $x,z_1,\ldots,z_r$. Suppose two full extractions kill $f$. Write
$$
       D_t=\prod_{j=1}^r E_{t,z_j},\qquad G=D_w f,\qquad
       h=D_vD_u G.
$$
The $D_t$ omit the original slot $x$. The three new variables $u,v,w$ enter symmetrically. For each distinct pair of receivers, (3) is the assumed two full extractions followed by a third extraction omitting $x$. Thus the lemma applies.

If $r$ is odd, $h=0$. The $z_j$ in $G$ are symmetric and of degree $r$ each. By induction $D_vD_u$ is injective there, with $x,w$ as spectators. Hence $G=0$. Also $D_w$ is injective on $f$ by (2), so $f=0$.

Suppose now that $r$ is even. The lemma gives
$$
                  0=E_{x w}h=D_vD_u E_{x w}G.
$$
The two operators pulled out on the right use neither $x$ nor $w$. Applying induction to the same $r$ symmetric slots gives $E_{x w}G=0$.

We use the following exchange identity in degrees $(r+1,r)$ on $(x,w)$, where $s_{xw}$ swaps the arguments.
$$
               E_{w x}G=(-1)^r s_{xw}G.                                \tag{5}
$$
Indeed put $E=E_{x w}$ and $F=E_{w x}$. We have $EG=0$, $EFG=G$ and $F^2G=0$. The last identity follows from (2) on $FG$, since $\|FG\|^2=\|G\|^2$. Therefore $\exp(F)\exp(-E)\exp(F)G=FG$. The three shears send $x$ to $w$ and $w$ to $-x$, proving (5).

The left side of (5) is the full first extraction, symmetric in all the original slots $x,z_1,\ldots,z_r$. Consequently $G$ is symmetric in $w,z_1,\ldots,z_r$. Transporting $E_{xw}G=0$ through these symmetries gives
$$
                0=E_{x,z_j}G=D_w E_{x,z_j} f \qquad(1\le j\le r).
$$
Here the two transfers commute even at a shared donor. After $E_{x,z_j}$ the $r$ donors have degrees at least $r$, and $w$ is empty. By (2), $D_w$ is still injective. Thus $E_{x,z_j} f=0$ for every $j$.

In $f$ the two indicated degrees both equal $a$. Their exchange acts by $(-1)^a=-1$ from (2), whereas $f$ is symmetric in the original slots. Hence $f=0$, finishing the induction and proving (1). $\square$

## 4. Consequences and limits

**The final step can fail by itself.** In the square with odd $a$, take $a$ coordinates and form
$$
                  \det(z_1,\ldots,z_a)^{a-1}.
$$
This polynomial is nonzero, symmetric, and of degree $a-1$ in each slot. Extracting a single factor from all $a$ slots kills it. In each summand of the product rule two replacements must hit the same determinant, leaving two equal columns. Theorem (1) says the first extraction from degree $a$ avoids the entire kernel of this second operation, even with the first receiver retained.

**Partial factorizations.** For a partition $\rho$ of $b$ with $\rho_1\ge a-2$, write $m_j$ for its number of parts of size $j$. Every form tested in (1) is a product of forms of degrees $\rho_i$, by grouping the remaining degree-$a-2$ form with enough linear factors. Hence evaluation on all such products gives an injection
$$
    X_{a,b}\ \hookrightarrow\
                     \bigotimes_{j\ge1}\operatorname{Sym}^{m_j}(X_{a,j}).   \tag{6}
$$
The symmetry in equal-sized factors gives the outer symmetric powers. For $a=2$ the remaining degree is zero and the same grouping applies.

**Restriction of the canonical kernel.** Let $R_{a,c}$ and $K_{a,c}$ be the image and kernel of the full restriction $X_{a,c}\to X_{c,a}$. If $a\ge3$ and $k=b-a+2$, (1) restricts to an injection
$$
                      K_{a,b}\ \hookrightarrow\
                          R_{a,k}\otimes K_{a,a-2}.                     \tag{7}
$$
Indeed for fixed $Q$ the function of the $k$ linear factors comes from the degree-$a$ polynomial $L\mapsto P(LQ)$ on degree-$k$ forms. For fixed factors the dependence on $Q$ vanishes on completely split forms. Taking the intersection of these two coefficient conditions gives the tensor product in (7).

For $b=a+1$, (1) gives the three-factor implication without any second map, bound on a coefficient span, or restriction on the parity of $a$. Earlier [four-slot work](../four-slot-transfer/Four.md#1-statements) supplies the last step directly when $a$ is even by vanishing of an entire one-factor kernel. The induction here also handles odd $a$. None of these statements rules out a kernel when the remaining $Q$ is required to split. The ordinary Foulkes conjecture allows arbitrary equivariant injections and remains open in this work.
