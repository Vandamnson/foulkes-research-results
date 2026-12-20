# Harmonic numbers in the Foulkes transfer

Research draft of 20 December 2026. We work over $\mathbb C$. The results await independent review. The ordinary conjecture remains open.

## 1. Keeping track of the extra slots

Put $V_s=\operatorname{Sym}^s V$. Ordinary Foulkes asks for an equivariant injection $\operatorname{Sym}^a V_b\to\operatorname{Sym}^b V_a$ for $a\le b$. Let $b=a+k$, $k\ge1$. Write the source as symmetric polynomials of degree $b$ in each of $a$ slots $v_1,\ldots,v_a$ in $V^*$. Introduce $k$ empty slots $u_1,\ldots,u_k$ and apply
$$
             D_k=\prod_{q=1}^k\prod_{i=1}^a
                         (u_q\cdot\partial_{v_i}) .                     \tag{1}
$$
The result has degree $a$ in every slot. The two groups of slots retain their separate symmetries. All transfers in (1) commute. Each step is injective because the donor degree exceeds the receiving degree, by the commutator of the two opposite transfers. Even starting **each** $u_q$ with one letter keeps this inequality. Full averaging can lose information, as shown in [Common refinements](../common-refinements/Refinements.md).

We construct a local inverse for the extra letters, prove that its coefficients are forced, and then use the same operator after averaging. Write
$$
       \eta_0=0,\qquad \eta_t=\sum_{j=1}^t\frac1j .
$$
On two slots of degree $d$ let $H_{uv}$ act on the two-row summand $(2d-l,l)$ by $\eta_{d-l}$, $0\le l\le d$. Use the Fischer product with orthogonal monomials of squared norm the product of exponent factorials. Every $H_{uv}$ is self-adjoint.

**Recovery theorem.** In (1) take $d=a$. Attach an independent marked letter to each $u_q$, giving an extra factor $V$ per receiver. Write $P_q$ for symmetrization of this letter with the $a$ letters at $u_q$. Define
$$
 H_q=\sum_{i=1}^a H_{u_qv_i},\qquad
 B_q=P_q+2(a+1)(I-P_q)H_qP_q .                                       \tag{2}
$$
For every $Z$ in $V^{\otimes k}\otimes\operatorname{im}D_k$ we have $B_q Z=Z$ for every $q$. Thus from $(\prod_q P_q)Z$ we recover $Z$ by applying the $B_q$ in any order. Already for $k=1$ on two letters, with symmetric input, the rule (2) forces all the eigenvalues of the pair operator up to a common additive constant.

**After averaging.** Section 5 uses the same pair operator to correct a known kernel for every $b=ha+1$, $h\ge1$, $a\ge3$. The correction has coefficients of both signs. We compute its matrix element against a functional killing the entire old image. This gives a rank increase on labeled partitions of at least $\binom{ab}b-\binom{ab}{b-1}$.

**A second application.** For the adjacent last part one, two necessary equations for a surviving obstruction become the two orthogonal components of one commutator. Section 6 explains their relation to the ordinary comparison.

## 2. A local calculation

For this section take arbitrary $c=d+1$ with $d\ge1$. In the two slots $u,v$ put
$$
       E=u\cdot\partial_v,\qquad R=v\cdot\partial_u,\qquad
                        A=E s=sR ,
$$
where $s$ interchanges the slots. The map $E$ from degrees $(d,c)$ to $(c,d)$ is invertible. Indeed $\|Ef\|^2-\|Rf\|^2=(\deg_v-\deg_u)\|f\|^2$ and the dimensions agree. The self-adjoint operator $A$ on degrees $(c,d)$ acts on type $(2c-1-r,r)$ by
$$
                         A_r=(-1)^r(c-r),\qquad 0\le r\le d .          \tag{3}
$$
This follows from the two-slot model $\det^r\otimes\operatorname{Sym}^{2c-1-2r}\mathbb C^2$. The swap contributes the sign and $E$ differentiates a power of degree $c-r$.

A marked polynomial $Z$ has values in $V$ and degrees $(d,d)$. Put $mZ=\langle u,Z\rangle$, $\nabla=\partial_u$ for the vector of derivatives, and $P=\nabla m/c$. This is the orthogonal projection onto the image of $\nabla$ on degrees $(c,d)$, since $m=\nabla^*$ and $m\nabla=cI$. We claim
$$
       2(I-P)H_{uv}\nabla G=\frac1c\nabla G-s\nabla A^{-1}G .           \tag{4}
$$

Indeed $P s\nabla G=\nabla A G/c$. On a type with index $r$ in (3), before inserting the marked letter the two slots can only have second row $r$ or $r-1$, by Pieri. The two swap signs are opposite. Thus on this type
$$
          H_{uv}=\frac{\eta_{d-r}+\eta_{d-r+1}}2 I
                           -\frac{1}{2A_r}s .                         \tag{5}
$$
At $r=0$ only the first alternative occurs and this formula still gives $\eta_d$. Applying $2(I-P)$ to (5) on $\nabla G$ proves (4). No three-row type is needed because the right input to $H_{uv}$ belongs to the gradient image.

**A transfer formula for the coefficients.** The same operator on equal degrees is
$$
             H_{uv}=\sum_{j=1}^d\frac{(-1)^{j-1}}{2j}
                                   \frac{R^j E^j}{(j!)^2} .           \tag{6}
$$
Indeed on the summand with $t=d-l$ the divided power has eigenvalue $\binom tj\binom{t+j}j$ by the two-slot model. The rational function $\prod_{i=1}^t(i-z)/(i+z)$ has residue $(-1)^{j-1}j\binom tj\binom{t+j}j$ at $-j$. Its derivative at zero is $-2\eta_t$. Differentiating the partial fraction expansion there proves (6).

## 3. Recovering a marked letter

Keep $a$ donor slots $v_i$ and just one receiver $u$. Other slots are spectators. Denote the operators in Section 2 for the pair $u,v_i$ by $E_i,R_i,A_i,s_i$ and write $H=\sum_i H_{uv_i}$. Let $G$ have degree $c$ in $u$ and $d$ at every donor. Since $s_i\nabla A_i^{-1}G=\partial_{v_i}E_i^{-1}G$, summing (4) gives
$$
           2(I-P)H\nabla G=\frac ac\nabla G
                              -\sum_i\partial_{v_i} E_i^{-1}G .        \tag{7}
$$

Now take $c=a+1$, $d=a$. At the time of the last extraction in (1) all donors have degree $c$. We may take any particular receiver last. Put $D=\prod_i E_i$ for this extraction, let $f$ be the polynomial just before it, and take $Z=\ell\otimes Df$, $G=mZ=\ell(u)Df$. Then $E_i^{-1}G=\ell(u)\prod_{j\ne i} E_j f$. The product rule gives
$$
               \nabla G-\sum_i \partial_{v_i} E_i^{-1}G=Z .
$$
Since $\nabla G=cP Z$, equation (7) is exactly $2c(I-P)H PZ=(I-P)Z$. This proves (2), also for arbitrary sums by linearity. Each projection $P_q$ symmetrizes a letter into its receiver, then records the result as a normalized gradient. Projections at other receivers commute with $B_q$. Thus $B_qP_q=B_q$ recovers one letter even if some of the others are still symmetrized. Iterating proves recovery in any order on the stated image.

### 3.1. What the test means on arbitrary inputs

Take an arbitrary scalar polynomial $g$ of degree $a$ in $u$ and each donor. The equation $B(\ell\otimes g)=\ell\otimes g$ for all $\ell\in V$ holds if and only if
$$
   g=E_i f_i\ \text{for every }i,\qquad
              \partial_u g=\sum_i\partial_{v_i} f_i ,                 \tag{8}
$$
where $f_i$ has degrees $a-1,a+1$ at $u,v_i$ and $a$ elsewhere. The $f_i$ are unique by the positive commutator. In particular the test recovers the individual image conditions as well as the gradient equation of [the reverse-transfer paper](../exterior-transfer/Exterior.md#3-inverting-a-single-transfer).

To prove necessity, (7) rewrites the proposed test as
$$
           \sum_i\partial_{v_i} E_i^{-1}\big(\ell(u)g\big)
                                    =\ell(u)\partial_u g .             \tag{9}
$$
Here the inverses act at degrees $(a+1,a)$ as in (7). In the equal degrees $(a,a)$ the orthogonal complement of the image in (8) is the type $(a,a)$, killed by both transfers. This follows from the same two-slot model. Write $Q_i$ for its projection. On the image part the inverse in (9) gives $\ell(u)$ times its preimage in (8). On $Q_i g$ the inverse gives $\ell(v_i)Q_i g$, by applying $E_i$.

Take the trace from the letter $\ell$ to the vector of derivatives. For the image part the result is $(I-Q_i)g$, and on the other part it is $(a+\dim V)Q_i g$. The right side has trace $ag$. Hence $(a+\dim V-1)\sum_i Q_i g=0$. Taking the inner product with $g$ kills each projection separately. Now cancel $\ell(u)$ in (9). Conversely (8) gives (9) directly. For two donors (8) also suffices for simultaneous membership. Indeed differentiating $g=E_1 f_1$ gives $E_1\partial_u f_1=\partial_{v_2}f_2$ by (8). Contract with $v_2$ and use Euler to obtain $f_2=E_1(R_2 f_1/c)$. Thus $g=E_2E_1(R_2 f_1/c)$. For arbitrary $a$ we do not assume this implication.

## 4. Why the coefficients are forced

Take $k=1$ and $\dim V=2$, with basis $x,y$. Suppose another equivariant pair operator satisfies (2) for every symmetric input and every mark. By multiplicity-free Pieri it is scalar on each two-row type. Subtract $H_{uv}$ and then the scalar on the top type. Let $K_{uv}$ denote this difference, with eigenvalues $\kappa_l$ and $\kappa_0=0$. We have
$$
           \sum_i (I-P)K_{uv_i}P(\ell\otimes Df)=0                   \tag{10}
$$
for every test input.

Suppose inductively that $\kappa_l=0$ for $l<r$, where $1\le r\le a$. Use the mark $x$ and take $f$ to be the sum over the $a$ positions of one donor $x^{c-r}y^r$ and $a-1$ donors $x^c$, with $c=a+1$. For an exceptional donor at $i$, multiplication of the marked output into the receiver gives, omitting the spectator powers of $x$ and a common nonzero scalar,
$$
     (c-r)x(u)^c x(v_i)^{d-r}y(v_i)^r
         +r x(u)^{c-1}y(u)x(v_i)^{d-r+1}y(v_i)^{r-1}.               \tag{11}
$$
For $r\ge2$ the other pairs carry at most one $y$ and contribute zero to (10). On the exceptional pair only the type with second row $r$ can contribute, since there are just $r$ copies of $y$ in all. Its component before applying the gradient is nonzero. Indeed the Fischer pairing of (11) with
$$
         [u,v_i]^r x(u)^{c-r} x(v_i)^{d-r},\qquad
         [u,v]=x(u)y(v)-y(u)x(v),
$$
is $c!(d-r)!r!(c-r)(1-r/c)$.

On this type the projector to second row $r$ of the unmarked pair is $(I+(-1)^r s_i)/2$. Its part from $P$ to $I-P$ is nonzero on every nonzero vector of the gradient image in this type. Indeed the compression of $s_i$ is $A_r/c$ by Section 2, with absolute value strictly below one. The result at weight $r$ in $y$ is a highest vector in the complement of $P$. Represent the mark by a slot $w$ of degree one. By Pieri this highest line is spanned by
$$
            [w,u][u,v_i]^{r-1}x(u)^{d-r}x(v_i)^{d-r+1}.
$$
Its term with $r-1$ letters $y$ at $v_i$ cannot cancel against another choice of exceptional donor. Thus $\kappa_r=0$.

For the initial step $r=1$ use instead all donors $x^c$ and the mark $y$. Each marked pair before the gradient is proportional to $x(u)^{c-1}y(u)x(v_i)^d$, which pairs nontrivially with $[u,v_i]x(u)^{c-1}x(v_i)^{d-1}$. The same calculation leaves the line $[w,u]x(u)^{d-1}x(v_i)^d$. With the spectator powers restored all $a$ contributions coincide, so $\kappa_1=0$. This starts the induction and proves uniqueness. The same necessity follows in larger dimension by restriction to two letters.

## 5. A correction after full averaging

Use $b=ha+1$ with $h\ge1$, $a\ge3$ and $N=ab$. For clarity use the model on labeled set partitions. Keep $h$ whole output blocks of size $a$ from each input block of size $b$. The remaining letter of each input block forms one transversal $u$. Retain this marking at first. Let $\delta$ denote this extraction and $\pi$ the map forgetting the marking. Define
$$
       M=\pi\delta,\qquad
       R_H=\pi\left(\sum_{v\ne u} H_{uv}\right)\delta .                \tag{12}
$$
Here $H_{uv}$ uses $d=a$. Normalize the choices by averaging, so that on pure powers each output is averaged over its slot permutations. At $h=1$ this is (1) with the scalar from differentiating powers removed, followed by full averaging. Write $C$ for the canonical transfer, also normalized by averaging. It makes every output block transversal.

We will prove
$$
 \operatorname{rank}_{\mathbb C(z)}(M+zR_H)
             \ \ge\ \operatorname{rank}M+\binom{N}{b}-\binom{N}{b-1}. \tag{13}
$$
The underlying missing copy and the functional used below come from [Common refinements, Section 4](../common-refinements/Refinements.md#4-a-vector-lost-and-recovered). We give the calculation to handle the alternating signs of the harmonic operator.

### 5.1. A functional killing the image

In two letters, take $w=[y^b][x^b]^{a-1}$, where brackets indicate the inner powers, and let $v$ be its orthogonal highest projection of weight $(N-b,b)$. Use the symmetric tensor norms, so $x^{a-r}y^r$ has squared norm $1/\binom ar$. Dehomogenize in each slot by $x=1,y=s_i$. A highest vector is killed by $\sum_i\partial_{s_i}$. In the source the centered sum $\sum_i(s_i-\bar s)^b$ has nonzero coefficient at $s_1^b$, so $v\ne0$. In the output the profile $(a^h,1)$ has zero coefficient in every such highest vector. Indeed take the coefficient of $(a^h)$ after one differentiation and use the cap $a$. Since $Mw$ has just that first profile, $Mv=0$.

The operator $C^*M$ is self-adjoint. On labeled inputs a common output requires $h$ letters in each intersection cell for the whole blocks and a permutation matrix of residual letters. All such tables are equivalent up to relabeling, and their set is stable under transposition. This proves symmetry of the matrix, which passes to symmetric tensors by polarization. Thus $Cv$ annihilates the whole image of $M$ under the inner product.

The vector $Cw$ has profile $(1^b)$. Write $p=N-2b$. Its highest projection $Cv$ pairs with an averaged monomial of profile $\gamma$ as
$$
       (p+1)\int_0^1 (1-t)^p
                              \prod_{i=1}^b(\gamma_i/a-t)\,dt .         \tag{14}
$$
For a direct verification put $E=\sum_i\partial_{s_i}$ and $F=E^*=\sum_i(a s_i-s_i^2\partial_{s_i})$. The highest projection in this weight is $\sum_{j=0}^b(-1)^j F^j E^j/(j!(p+2)\cdots(p+j+1))$, with the empty product understood. Commutation with $E$ makes the sum highest, and every correction lies in the image of $F$. Pairing the $j$th term against the monomial gives $(-1)^j/\binom{p+1+j}j$ times the elementary symmetric function of degree $b-j$ in the $\gamma_i/a$. This follows by deleting $j$ letters from distinct slots of $\prod s_i$. Integrating each power of $t$ gives (14).

Relative to $(a^h,1)$ the profile $(a^{h-1},a+1-r,r)$ replaces two factors in (14). Their product increases by $(r-1)(a-r)/a^2$. With
$$
             I=(p+1)\int_0^1 (1-t)^{p+h-1}(-t)^{b-h-1}\,dt\ne0 ,
$$
the pairing at the new profile is exactly $I(r-1)(a-r)/a^2$.

### 5.2. Evaluating the signed correction

Let $S_j$ sum all ways to exchange $j$ letters from each of the two degree-$a$ slots, choosing the two subsets without ordering them. Formula (6) gives
$$
             H_{uv}=\frac{\eta_a}2 \mathrm{Id}
                    +\sum_{j=1}^a\frac{(-1)^{j-1}}{2j\binom aj}S_j .  \tag{15}
$$
Indeed the $k$th divided power in (6) equals $\sum_{j=0}^k\binom{a-j}{k-j}S_j$, by choosing the letters sent back immediately. For $j>0$ the remaining scalar sum uses $\int_0^1 t^{j-1}(1-t)^{a-j}\,dt=1/(j\binom aj)$, and the identity term uses $\int_0^1(1-(1-t)^a)/t\,dt=\eta_a$.

In $\delta w$, slot $u$ contains one $y$. Pairing it with an all-$x$ block gives only the old profile after averaging. Pair it with one of the $h$ all-$y$ blocks. After $j$ exchanges the new exponent at $u$ is $j$ if its original $y$ was sent away, and $j+1$ otherwise. The respective fractions of choices are $j/a$ and $1-j/a$. Thus for $2\le r\le a-1$ the total coefficient at exponent $r$, before identifying complementary profiles, is
$$
   \frac{(-1)^{r-1}}{2r}\binom ar\frac ra
     +\frac{(-1)^{r-2}}{2(r-1)}\binom a{r-1}\frac{a-r+1}a
       =\frac{(-1)^r\binom ar}{2a(r-1)} .
$$
Combining with (14) yields
$$
    \langle Cv,R_H v\rangle=\langle Cv,R_H w\rangle
        =\frac{hI}{2a^3}\sum_{r=2}^{a-1}(-1)^r\binom ar(a-r)
        =\frac{h(a-2)}{2a^2} I\ne0 .                                \tag{16}
$$
The equality on the left uses equivariance. The last sum is $a(a-2)$ by the binomial theorem.

Consequently the induced map from $\ker M$ to the quotient by $\operatorname{im}M$ detects one copy of type $(N-b,b)$. By Schur–Weyl duality this contributes the two-row Specht dimension in (13) on labeled partitions. Appending a nonsingular minor of this induced map to one of the old rank gives a minor of the pencil with nonzero lowest coefficient. This proves (13). It establishes a rank gain, leaving the other possible null directions open.

## 6. One commutator for two tests

Now return to $b=a+1$ and a partition $\lambda$ with $a$ rows and last part one. Take $c=a$, $d=a-1$, $B=V_d$, $C=V_c$, and
$$
       X=\bigwedge^a C,\qquad
       \mathcal E=C\otimes\bigwedge^a B,\qquad
       J=V\otimes\bigwedge^{a+1}B .
$$
By [removing one determinant](../exterior-transfer/Exterior.md#2-removing-a-determinant) the desired ordinary gap is the multiplicity of $\mu=\lambda-(1^a)$ in $\mathcal E-X-J$. We may now use $\dim V=a-1$. The three maps of [the reverse-transfer argument](../exterior-transfer/Exterior.md#3-inverting-a-single-transfer) are
$$
    D=\prod_i E_i:X\longrightarrow\mathcal E,\qquad
    j=m|_J:J\longrightarrow\mathcal E,\qquad
    L=I+\sum_i A_i^{-1}:\mathcal E\longrightarrow\mathcal E .
$$
Here $u$ starts empty. Both $D$ and $j$ are injective. For $j$, vanishing of the pairing at the first slot implies vanishing at all slots by alternation, and a generic tuple spans $V^*$. Also $D^*Lj=0$. Indeed $R_i A_i^{-1}jT=s_i jT=-\langle v_i,T\rangle$, and $\prod_i R_i$ applied to $jT$ must differentiate the explicit first letter once. The product rule gives cancellation.

**Combining the maps.** Let $\pi$ now denote passage to $\mathcal E/jJ$. For $F\in X$,
$$
   \pi(I+\mathrm i L)DF=0
        \quad\Longleftrightarrow\quad DF\in jJ\ \text{and}\ LDF=0 ,
                      \qquad \mathrm i^2=-1 .                         \tag{17}
$$
Indeed $LDF$ is orthogonal to $jJ$ and $\langle DF,LDF\rangle$ is real. Pair with $LDF$ and take imaginary parts. Thus one can test the two failures on the very same vector.

On $V\otimes B^{\otimes(a+1)}$ use $P$ from Section 2 at slot zero and put
$$
            \mathcal H=\sum_{0\le i<j\le a}H_{v_i v_j},
                            \qquad v_0=u .
$$
This operator treats all slots alike. Define the gradient obstruction
$$
          \Gamma G=\nabla G-\sum_i \partial_{v_i} E_i^{-1} G .
$$
By the product rule $\Gamma D=0$. The following identity holds for every $T\in J$.
$$
       \boxed{\displaystyle
       2a[P,\mathcal H]T=\nabla LjT-\Gamma jT .}                       \tag{18}
$$
The terms on the right lie in $\operatorname{im}P$ and $\ker P$ respectively. Hence the commutator is zero exactly when both terms vanish.

**Proof.** The low-low pairs commute with $P$. Put $G=jT$, so $PT=\nabla G/a$. By (7) with $c=a$,
$$
               2a(I-P)\mathcal H PT=\Gamma G.
$$
For the other term, $s_iT=-T$. On the two-row type of index $r$ in (5), write $PT$ for the corresponding projected component. We have
$$
       P s_i(I-P)T=-(1+A_r/a)PT,\qquad
       P H_{uv_i}(I-P)T=\frac{1+A_r/a}{2A_r}PT .
$$
The two-row types exhaust the image of $P$ at these slots. Thus summing gives $2aP\mathcal H(I-P)T=\nabla LjT$. This proves (18).

**Consequence.** If $\ker[P,\mathcal H]\cap J$ vanishes on type $\mu$, then (17) gives the ordinary comparison at $\lambda$. More precisely the dimension of the kernel on that multiplicity space in (17) equals the dimension of
$$
                \{T\in J:[P,\mathcal H]T=0,\ jT\in DX\}
$$
on the same type. The identification uses the unique equation $DF=jT$. This retains the simultaneous image requirement even if the gradient test has extra solutions. On $J$ the vanishing of the commutator for one slot also implies it for every slot by permutation symmetry.

**A strict distinction.** For $a=3$ on three letters take $T=x\otimes(x^2\wedge xy\wedge y^2\wedge xz)$. The [earlier example](../exterior-transfer/Exterior.md#6-rank-and-scope) has $LjT=0$. The commutator detects it. For instance with the indicated wedge order, the coefficient of
$$
           x\otimes y^2\otimes (xz\wedge xy\wedge x^2)
$$
in $2a[P,\mathcal H]T$ has absolute value one, by (6) or direct differentiation. This example separates the two tests in a larger dimension than the ordinary application at $a=3$.

The unresolved issue in (18) is to control the simultaneous kernel on the full exterior space. For general $a,b$, (2) recovers marks while the two groups of slots can still be distinguished. Equation (13) gives one uniform gain after that distinction is removed. Neither conclusion establishes full rank after averaging.
