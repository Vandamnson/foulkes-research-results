# A linear degree bound for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and its earlier dependencies await independent mathematical review. No formal verification or numerical value of the constant is claimed.

We propose that a single absolute degree ratio suffices in the ordinary Foulkes comparison. The main argument rules out failures with a subquadratic second row and a fixed positive relative gap. It uses two facts about scalar degrees. Equal scalar exponents allow us to combine whole groups of linear vector factors into one symmetric power. A logarithmic derivative bounds the increase of a scalar coefficient in terms of the distance from the first term. We use this distance to compare centered multiplicities on successively shorter intervals.

## 1. The assertions

Work over $\mathbb C$. Write
$$
 \begin{aligned}
 S&=[s_\lambda]h_a[h_b],& T&=[s_\lambda]h_b[h_a],&
                   1&\le a<b,\qquad \lambda\vdash ab,\\
 \lambda&=(ab-m-p,m,\nu),&p&=|\nu|,& H&=\log a .
 \end{aligned}
$$
Here $h_i$ denotes the complete symmetric function and $s_\lambda$ the Schur function. Use zeros for missing parts. A failure means $S>T$. Pieri then requires $\ell(\lambda)\le a$.

**Theorem 1.** There exists an absolute constant $C$ such that
$$
                     \boxed{\quad b\ge Ca\quad\Longrightarrow\quad S\le T
                                   \quad\text{for all }\lambda\vdash ab .\quad}       \tag{1}
$$
More precisely, for every fixed $\eta>0$ there are $c_\eta,C_\eta>0$ such that, in every failure with $b\ge(1+\eta)a$ and $a$ sufficiently large,
$$
                 m\ge c_\eta a^2,\qquad
                    b-a<p\le C_\eta a .                                         \tag{2}
$$

This concerns multiplicities. We make no claim of injectivity of a particular map. The proof is asymptotic, including its use of earlier results. It does not give a test at a specified ratio such as two. The comparison for all $b\ge a$ remains open here.

**Theorem 2.** Suppose $a\to\infty$, $b\ge(1+\eta)a$ for fixed $\eta>0$, $m>0$ and $\ell(\lambda)\le a$. Assume
$$
        R=a^2/m\longrightarrow\infty,\qquad R=O(H^2),\qquad
                         0<c\le p/a\le C_0 R                                     \tag{3}
$$
for fixed $c,C_0>0$. Then eventually $T\ge S$. No lower bound on the rate of divergence of $R$ is needed.

**Deduction of Theorem 1.** These are the earlier inputs. For a failure at such a gap, with $a$ large, [the product estimate and its reductions](../scalar-labels/Labels.md#7-consequences-for-possible-failures) give
$$
              m\ge a^2/(2\cdot10^{14}H^2),\qquad
                  \prod_i(1+c'\nu_i/a)\le C'\max(1,a^2/m).
$$
The constants can depend on $\eta$. The first bound uses [Redistribution, (1)](../redistribution/Comparison.md#1-the-proposed-bound) on $m+p$ and [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) on $p$. The product dominates $1+c'p/a$. By [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3), failure requires $b-a<p$.

If the lower bound in (2) were false, there would be failures with $a\to\infty$ and $m/a^2\to0$. They satisfy (3), contradicting Theorem 2. Apply the product bound again to obtain the upper bound in (2). Taking $\eta=1$ gives (1) for sufficiently large $a$. The finitely many smaller values of $a$ require only an enlargement of $C$, by [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) at $b\ge a(a-1)$ for $a\ge2$ and equality at $a=1$.

**Proof strategy for Theorem 2.** We give the details below, reusing parts of the [preceding scalar comparison](../scalar-windows/Windows.md). We do not use its main theorems. Assume (3) and the other hypotheses of Theorem 2. For a fixed scalar grade $s_0$, we count polynomials on $L$ symmetric sites, varying $L$ in a short range above $a$. Under failure we first bound the possible growth over the whole range. A second argument forces a doubling on each of many subintervals. At step $i$ the number of retained increments is proportional to $1/i^2$ up to rounding. The stronger the growth already obtained, the shorter an interval we can use for the next doubling.

## 2. Sites and centering

Let $x$ be the second letter and $Y$ the letters after it. Use $\ell(\nu)$ letters in $Y$, enough to retain the full multiplicity of $\nu$. A site is an independent argument $(x_i,Y_i)$. Denote by $W_L(s)$ the multiplicity of type $\nu$ in $Y$ at scalar degree $s$ on $L$ symmetric sites without a degree cap. Empty sites are allowed.

Dehomogenizing the initial letter, the ordinary multiplicity with $L$ sites of degree $f$ and lower rows $(m,\nu)$ counts symmetric polynomials of the stated grades on $(x_i,Y_i)$, highest in $Y$, of degree at most $f$ per site. They must also be invariant under common translations of $x,Y$ and shears $Y_i\mapsto Y_i+x_i z$. These conditions are the raising equations, and homogenization is inverse. In particular $S\le W_a(m)$. Multiplication by pure first powers in the symmetric algebra increases the number of sites injectively, keeping all lower rows fixed.

The counts $W_L(s)$ are nondecreasing in $s$ by multiplication by $\sum x_i$, and in $L$ by adding an empty site and symmetrizing. The latter operation is multiplication by the constant single-site generator in the symmetric algebra. Set $V_k=\operatorname{Sym}^k Y$. A profile records the multiset of pairs $(i,k)$ of scalar and $Y$ degrees, including $(0,0)$. With frequencies $c_{ik}$ it contributes the multiplicity of $\nu$ in
$$
                    \bigotimes_{i,k}\operatorname{Sym}^{c_{ik}} V_k .           \tag{4}
$$
Indeed take a fixed order and impose its stabilizer. We may split off a factor from a group if it gets its own new pair, by the inclusion of a symmetric power in the ordered tensor power.

**Centered comparison.** Put $\mu=(m,\nu)$. Use $X=(x,Y)$ for the letters after the initial letter. Denote by $I_j(\rho)$ the multiplicity of type $\rho$ on $j$ symmetric sites on the centered locus $\sum X_i=0$, without degree bounds. Write $\mu\succ\rho$ when $\mu/\rho$ is a horizontal strip. For $a\le j\le b$ write $T_j$ for the multiplicity with $j$ sites of degree $a$ and lower rows $\mu$. The first row for each $T_j$ is legal since $2m+p=o(a^2)$. Then
$$
 \begin{aligned}
  S\le I_a(\mu),\qquad T\ge T_j&\ge I_j(\mu)-Z_j,\\
 Z_j&=\sum_{\substack{\mu\succ\rho\\|\rho|\le m+p-a-1}}I_{j-1}(\rho)
                \le \sum_{s=0}^{s_0} W_{j-2}(s),\qquad s_0=m-a-1 .
 \end{aligned}                                                               \tag{5}
$$
Indeed centered polynomials extend uniquely to translation-invariant ones by subtracting the mean. On $j$ sites use the first $j-1$ sites centered among themselves and the last minus their mean. Only the last difference uses the last independent site. Cutting off its degrees above $a$ imposes the cap at every site by symmetry. Pieri bounds the loss by $Z_j$. Every $\rho$ in the sum interlaces $\nu$ on branching off $x$, since $\mu_i\ge\rho_i\ge\mu_{i+1}$. Thus it supplies a distinct contribution at scalar grade $s=|\rho|-p$. Eliminate one centered position on the $j-1$ sites to get the indicated bound.

The $I_j(\mu)$ are nondecreasing in $j$. Restriction by an extra zero is onto, since sums of single-site monomials generate symmetric polynomials by expansion and induction on coincidences, and lift by the same expressions. Use translation-invariant extension before this argument on a centered locus. In particular, under failure, for $a+1\le j\le b$ we have
$$
                    I_j(\mu)-I_{j-1}(\mu)<Z_j.
$$

We will also need
$$
                              Z_j\le W_{j-1}(s_0).                             \tag{6}
$$
In the branching just used, keep $Y$ centered but leave the scalars independent, and let $C(s)$ count type $\nu$ there on $j-1$ sites. The scalar mean is a free invariant. Thus with both centerings the count at grade $s$ is $C(s)-C(s-1)$. Summing these differences from zero to $s_0$ gives (6).

Set
$$
 \begin{gathered}
 N=(mp)^{1/3},\qquad V=\lceil\sqrt m\,R^{1/12}\rceil,\qquad
            l=\lfloor m/V\rfloor,\qquad J=\lceil a^{19/20}\rceil,\\
 s_-=m-\lceil 200(a^2/V+p+a)\rceil,\qquad
                 s_1=s_0+\lfloor V/8\rfloor .
 \end{gathered}
$$
By (3), $a/R^{1/3}\lesssim N\lesssim a$, $V\sim a/R^{5/12}=o(N)$, $l\sim a/R^{7/12}$ and $m-s_-=O(aR)$. In particular $J=o(l/H^k)$ for every fixed $k$. Also $m-\lfloor aH^3\rfloor\le s_-<s_0<s_1\le m$ eventually.

## 3. Concentration and redistribution

Call $d_2=\sum_{i\ge0,\ k\ge2}c_{ik}$ the number of sites of vector degree at least two, where the scalar index $i$ runs from zero. A profile is sparse if $d_2<V$. For $a\le L\le2a$ we claim that for some $c_1>0$,
$$
                 \sum_{s=0}^{m}W_L(s)_{\mathrm{sparse}}
                              \le e^{-c_1 N} W_L(s_-).                       \tag{7}
$$

**Counting inputs.** For each of $k=0,1$ record the number of sites and the partition of positive scalar exponents. This costs $O(H+\sqrt m)=o(N)$ in the logarithm. The partition bound $\exp(3\sqrt u)$ for size $u>0$ follows by evaluating its generating function at $\exp(-1/\sqrt u)$. For the other pairs bound their number with the series $\prod_{i,k\ge0}(1-zx^i y^k)^{-1}$. Use $x=e^{-V/m}$, $y=e^{-V/p}$ and $z=V^3/(16mp)=o(1)$. Its logarithm is $O(V)$ by the geometric sums since $V=o(m),V=o(p)$. Thus the log count is at most
$$
                     O(V)+V\log(16N^3/V^3)=o(N).
$$

**Merging the linear sites.** For one profile in (4), forget the groups with $k=0$. For each fixed scalar exponent $i$ all $c_{i1}$ linear sites contribute the single factor
$$
                    \operatorname{Sym}^{c_{i1}} V_1=V_{c_{i1}} .
$$
There are at most $1+\sqrt{2m}$ such nonempty groups. Split all the sites of vector degree at least two into ordered factors. Consequently the profile multiplicity is at most that of $\nu$ in a product of $q\le V+1+\sqrt{2m}=o(N)$ ordinary symmetric powers with total degree $p$.

Take $K=\lfloor\alpha N\rfloor$ for a sufficiently small constant $\alpha>0$, so $2q\le K<L$ eventually. Pad the ordered list of degrees with zeros to length $K$. It dominates **every** length-$K$ list of total $p$ and maximum at most $2p/K$. Indeed the first $j\le q$ terms in decreasing order have sum at least $jp/q\ge 2jp/K$, and the full sum has been reached at $q$. Dominance gives an equivariant injection of ordered products. To recall the proof, move a unit from the first surplus to the next deficit against the decreasing target and sort again. The sender exceeds the receiver by at least two. Prefix dominance persists, the sum of squares decreases, and every move is injective by the two-position $\mathfrak{sl}_2$ strings.

**Making distinct pairs.** Put $U=\lfloor m/(8K)\rfloor$, $D=p/K$. Both tend to infinity. In fact $p/N=(p^2/m)^{1/3}\gtrsim R^{1/3}$. There are at least $(UD/32)^{K-1}$ ordered lists of distinct pairs with
$$
         1\le i\le U,\qquad D/2\le k\le 2D,\qquad \sum k=p .
$$
For each of the first $K-2$ choose any scalar level from $1$ through $U$ and a vector degree within $D/8$ of $D$ on the side opposite the accumulated deviation, which remains at most $D/8$ in absolute value. Exclude used pairs. For the last two use the same scalar exponent, choose the penultimate degree within $D/8$ and force the last degree. This excludes at most $2K$ pairs for earlier collisions and at most $U$ more for equality of the last two. These counts suffice since $UD/K\sim 1/(8\alpha^3)$.

Divide by $K!$ to forget order. For small enough $\alpha$ at least $\exp(2K)$ lists remain, since $\log(UD)=O(H)=o(K)$. Every such list realizes the ordered product in (4) with no new symmetry. Fill the remaining positions with empty sites. The scalar sum is at most $m/8<s_-$. Different outputs count separately in the sum over grades through $s_-$, which is at most $(m+1)W_L(s_-)$. This bounds a single input with an exponential saving. Multiplying by the input count proves (7). This argument does not require a drop between any two parts of $\nu$.

**Large vector degrees.** Uniformly for $a\le L\le 2a$ and $s_-\le s\le m+\lfloor aH^3\rfloor$, the contribution to $W_L(s)$ with any $k\ge J$ is at most
$$
                              e^{-a^{1/4}} W_L(s_-).                            \tag{8}
$$
We extend the [redistribution on existing sites](../degree-histograms/Degrees.md#8-redistributing-a-large-degree-in-the-remaining-letters). First keep the scalar degrees fixed. Put $I=\lfloor a^{2/3}\rfloor$. Choose a largest $Y$ degree $d\ge J$ and $K-1$ other positions with $Y$ degrees at most $H^6$, where $K=\lfloor d/(2I)\rfloor$. We have $K\gtrsim a^{17/60}$ and $K=O(a^{1/3}H^2)=o(I)$. There are enough small positions since $p/H^6=o(a)$. Replace the selected $K$ degrees by distinct integers in $[I,4I]$ of the same sum, avoiding every remaining $Y$ degree. At most $p/I=o(I)$ values are forbidden.

There are at least $(I/8)^{K-1}$ ordered choices. Their required mean is in $[2I,3I]$. Choose the first $K-2$ entries within $I/4$ of the mean on the side opposite the cumulative deviation. The deviation stays within $I/4$. Choose the penultimate within $I/4$ and force the last, excluding forbidden and used values at both positions and the one possible equality.

In decreasing order every proper suffix of the selected input list contains only degrees at most $H^6$. Every output degree is at least $I$. Thus the input dominates the output. A transfer of one unit from a larger to a smaller symmetric power is injective when the degrees differ by at least two, by the two-position $\mathfrak{sl}_2$ strings. Successive such transfers realize dominance, by taking the first surplus and next deficit against the ordered target, then sorting. The prefix inequalities persist and the sum of squares decreases. Splitting off the old factors and using the distinct new degrees gives an injection for each choice.

To lower the scalar grade take the $K_0=\lceil H^7\rceil$ positions with largest scalar exponents before redistribution. Include every one of these with old $Y$ degree at most $H^6$ among the $K-1$ selected small positions. After redistribution reset the scalar exponents on these $K_0$ positions to distinct nonnegative integers at most $m/(20a)$, avoiding the scalar levels of all other sites whose final $Y$ degree is above $H^6$. This is possible since $p/H^6=o(m/a)$. All reset sites now have $Y$ degree above $H^6$, so none gains an unwanted symmetry. The old scalar sum there was at least $K_0 m/(3a)$. Thus the new grade is at most $s_-$ eventually.

For fixed $d$ the output admits at most $(p/I)^K$ choices of the ordered new positions, and at most $(1+H^6)^{K-1}$ records for the old small degrees. Record also the old scalar exponents and the new pairs of the $K_0$ reset sites at cost $\exp(O(H^8))$. Undo the scalar changes simultaneously before reversing redistribution. Fix deterministic rules at the input. These records recover the old multiset and the ordered choice. Divide by the lower bound on the number of choices. Since $p/I^2=O(a^{-1/3}H^2)$, even summing over $d$ and the polynomially many output grades gives (8) by monotonicity.

## 4. Lower and upper growth of scalar coefficients

At fixed counts $c_k=\sum_i c_{ik}$ of vector degrees the scalar series for (4) is a nonnegative integral combination of products
$$
                       \prod_{k\ge0}s_{\theta(k)}(1,q,q^2,\ldots),
                              \qquad |\theta(k)|=c_k .                        \tag{9}
$$
Indeed decompose the $\nu$ multiplicity space of the ordered tensor by the groups permuting equal $Y$ degrees. Taking simultaneous invariants with the scalar factors gives the products by Schur-Weyl duality. The partition at $k=0$ is the row of length $e=c_0$. Imposing the cap $D$ on the scalar exponents simply ends the alphabet at $q^D$.

By [principal specialization](https://www.symmetricfunctions.com/schur.htm), after removing a common initial power of $q$, each factor has one denominator $1-q^d$ per hook length $d$. A finite cap also gives a numerator $1-q^{D+1+j-i}$ for each box $(i,j)$. Among all the shapes at least $u$ hooks have length at most $u$ for every $1\le u\le L$. In each shape take the last $\min(u,c_k)$ boxes of a standard numbering. All the other boxes in each of their hooks have larger numbers.

Write $\beta=\sum_{k,i}(i-1)\theta(k)_i$ for the initial exponent of a product. Ignore products with $\beta>m$. In particular every shape has height at most $1+\sqrt{2m}$ since a column of height $d$ costs $\binom d2$ in $\beta$. Write $f_s$ for the coefficients after removing $q^\beta$, taking negative indices as zero.

**Lower growth.** For the unrestricted product, uniformly in $1\le u\le L$,
$$
                     f_s\ge 2 f_{s-16u}\qquad(0\le s\le u^2).                 \tag{10}
$$
The coefficients are nondecreasing since there is a hook of length one. The logarithmic derivative gives
$$
                        s f_s=\sum_d d\sum_{j\ge1} f_{s-jd}
$$
over denominator lengths $d$. At $s\ge16u$, the $u$ small hooks already give at least $15u^2 f_{s-16u}$. This proves (10).

**Upper growth.** With $A_s=\sum_{i\le s}f_i$, the same identity gives
$$
                   s f_s\le L A_{s-1},\qquad A_s\le(1+L/s)A_{s-1}
                           \quad(s>0).                                        \tag{11}
$$
Indeed for each $d$ replace $d f_{s-jd}$ by the sum of the next $d$ coefficients starting at that index. The blocks are disjoint for fixed $d$ and finish at $s-1$. For $0\le z<s\le m$, apply (10) at $u=\lceil\sqrt m\rceil$ to get $A_{s-z}\le 32u f_{s-z}$. Thus, for $L\le2a$,
$$
                     f_s\le \frac{64au}{s}
                          \exp\left(\frac{2az}{s-z}\right) f_{s-z}.           \tag{12}
$$
For $z=0$ the bound also follows directly. This controls growth without a factor polynomial in $a$ when $s$ is comparable to $m$ and $R$ grows slowly.

## 5. Imposing the cap at one scalar grade

Set $D=a-\lfloor V/8\rfloor$ and $q_0=\lfloor V/4\rfloor$. For $a\le L\le a+V/16$ let $W_{L+q_0,D}^{<J}$ impose scalar exponents at most $D$ and vector degrees below $J$. We claim that for $0\le s\le m$,
$$
                  W_L(s)_{d_2\ge V,\,k<J}\le W_{L+q_0,D}^{<J}(s).             \tag{13}
$$
Here $k<J$ must hold at every site. In (9) increasing $e=c_0$ by $q_0$ preserves the multiplicities in the decomposition. The extra factors are trivial in the vector letters and the pure type is still a single row. Different input counts give different output counts.

Fix a product in (9) with $\beta\le m$. Then $e\le L-V$. Every capped numerator length for the shapes with $k>0$ is at least $D-\sqrt{2m}\ge e+3V/4$ eventually, using the height bound in Section 4. All shapes fit. Pure numerator lengths are $D+i$ with $1\le i\le e$, also large enough.

Write $F_v$ for the capped product at pure count $v$ from $e$ to $e+q_0$, including its initial power. Its coefficients $f_v(s)$ are nondecreasing through $m$. Indeed $(1,q,\ldots,q^D)$ comes from the weights of the irreducible $\mathfrak{sl}_2$ module of highest weight $D$, with weight at index $j$ equal to $D-2j$. The product is the character of a tensor product of Schur functors. Each irreducible string is centered at scalar degree $D(L-e+v)/2>m$. This allows use of a single grade in (13).

For each of these products, (10) still holds through $m$ at $u=\lceil\sqrt m\rceil$. In the logarithmic derivative the numerator subtracts
$$
                      \sum_{b'} b'\sum_{j\ge1} f_v(s-jb')
$$
where $a/2\le b'\le 3a$ and there are at most $2a$ terms in the outer sum. One can shift the indices by $\beta$ throughout. Put $B=16u$. By induction up to index $s-B$ and monotonicity, each $f_v(s-jb')$ is at most $2^{-\lfloor(jb'-B)/B\rfloor} f_v(s-B)$. The subtraction therefore costs $O(a^2 e^{-c_2\sqrt R}) f_v(s-B)=o(m) f_v(s-B)$ for some absolute $c_2>0$. The positive part is at least $15m f_v(s-B)$ when $s\ge B+\beta$. Earlier indices are automatic.

Distribute the numerator lengths of $F_e$ as evenly as possible into $q_0$ groups. Each group contains $O(a/V)=O(R^{5/12})$ entries, with repetitions counted. At step $j=v+1$, for the corresponding group $\mathcal B$, we have
$$
             [q^s]F_v\prod_{b'\in\mathcal B}(1-q^{b'})^{-1}
                              \le f_{v+1}(s)\qquad(s\le m).                   \tag{14}
$$
Indeed $F_{v+1}=F_v(1-q^{D+j})/(1-q^j)$. The gain in coefficients is $\sum_{k\ge1}(f_v(s-kj)-f_v(s-kj-D))$. All terms are nonnegative and the first is at least $\tfrac12 f_v(s-j)$ by doubling. On the left a nonconstant term with $k$ parts takes at least $j+kV/2$ degrees, since $j\le e+V/4$. Thus it costs at most $2^{-\lfloor kV/(2B)\rfloor} f_v(s-j)$. Summing over at most $|\mathcal B|^k$ terms for each $k\ge1$ costs $o(1) f_v(s-j)$, as $V/B\gtrsim R^{1/12}$.

Starting with $F_e$ and all inverse numerator factors gives the unrestricted product. Multiply (14) by the remaining inverse factors, which have nonnegative coefficients, and repeat. The new capped product at each step is again an actual character. This proves (13).

## 6. A bound independent of the degrees

Assume failure for the rest of the proof. We have $W_a(s_0)>0$ by (5), (6) at $j=a$. We prove for $a\le L\le a+V/16$ that
$$
                               W_L(s_-)\le 28 W_a(s_0).                        \tag{15}
$$
This constant bound will be needed even if $R$ increases very slowly. If the left side is positive, (7), (8) and (13) give at least half that dimension at the single grade $s_-$ with $L'=L+q_0$ sites, scalar cap $D$ and all vector degrees below $J$.

**Two translations.** Multiply the chosen inputs by $\prod_{j=1}^{L'} x_j$ and substitute $Y_j-Y_0$ for each vector. Homogenize the new vector argument to degree $gJ$ with $g=\lceil p/J\rceil$ and polarize it into $g$ positions of degree $J$, then dehomogenize and symmetrize on all $L'+g$ sites. Here polarization is used only in the vector letters with the initial homogenizing letter. It preserves the common $Y$ translation equations. The map is injective since the new positions have scalar exponent zero and all old ones have positive scalar exponent. Setting the new vectors to zero in this component recovers the input up to the common scalar monomial and a nonzero constant. Each site has degree at most $D+J+1$.

Apply the common scalar derivative $\partial=\sum\partial_{x_j}$. It commutes with vector translations. Filter the input image by the kernels of successive powers of $\partial$. The quotient at step $u+1$ injects by $\partial^u$ into the simultaneous translation kernel of scalar grade $s_-+L'-u$. Take the direct sum of the images over $u$. Distinct $u$ give different grades, so this sum retains the whole dimension. Keep a parity of the scalar grade with at least half the dimension.

**A fixed scalar factor.** In the symmetric algebra of site polynomials, multiply by the product $G$ of three copies of $(x_1-x_2)^{2\lfloor a/3\rfloor}$. This means taking three disjoint pairs and averaging over six positions. Its degree $D_0=6\lfloor a/3\rfloor$ is at least $a+1$ eventually. If necessary, also multiply by the fixed cubic $\sum_{i=1}^3(x_i-\bar x)^3$ on three more sites, with $\bar x$ the mean, so that each new scalar grade $i'$ has the parity of $m$. These are nonzero translation-invariant factors. Multiplication is injective in this polynomial algebra, where every site can be homogenized to degree $a$.

**Markers for all surviving grades.** Put $A=2\lfloor a/2\rfloor$. At grade $i'$ write $M=m-i'$ and $r=\lceil M/A\rceil$. By the choice of $s_-$, $M\ge p+100a^2/V$ eventually. There exist $r$ even exponents $t_j$ such that
$$
                a-V/16\le t_j\le A,\qquad \sum_{j=1}^r t_j=M.
$$
Indeed $0\le rA-M<A$ is even and $r\ge100a/V$, so distributing this deficit in twos costs at most $V/50+2$ at each position. Each $t_j$ is strictly larger than every original individual degree, since $D+J+1<a-V/16$ eventually.

On an input $f$ at this grade use two auxiliary arguments $C,E$. Put $z=x_C-x_E$ and form
$$
                       z^{M-p} f\big((x_i,zY_i-x_i(Y_C-Y_E))_i\big).             \tag{16}
$$
This is invariant under shears and both translations. A common translation in the scalars adds the same vector to all vector arguments of $f$. The substitution commutes with the vector letter group. The scalar grade is $m$, each old site retains its degree bound and each auxiliary argument has degree at most $M$. Homogenize each auxiliary argument to degree $ra$ and polarize it into $r$ sites of degree $a$. Average all sites and append empty sites with averaging up to $b$. Indeed $r\le1+m/A$, $g=\lceil p/J\rceil=o(a)$ and the total site count used is at most $a+O(V+g+1+m/a)=a+o(a)$.

To prove joint injectivity, in a relation take the **largest** $M$ present. Extract pure scalar exponents $t_1,\ldots,t_r$ on prescribed positions. They must all come from auxiliary arguments and require their full scalar budget $M$. Smaller values of $M$ cannot contribute, regardless of their site counts. At the chosen marker sum only $z^M f$ survives, since using any $Y_C-Y_E$ lowers the auxiliary scalar degree. All other auxiliary positions are empty. Every fitting division between the two auxiliary groups gives a positive coefficient since each $t_j$ is even, and at least one fits. This recovers $f$ multiplied by empty site generators up to a positive factor. That multiplication is injective. Descend in $M$.

Write $U$ for the resulting subspace in the target. It retains at least $W_L(s_-)/4$ dimensions. Each element has the common factor $G$ in the symmetric algebra since (16) leaves this pure scalar factor unchanged.

**Overlap with the old space.** Embed the space counted by $T_a$ into the target by appending $b-a$ empty sites and averaging. Use the inner product with ordered affine monomials orthonormal. The adjoint of appending empty sites and averaging, on symmetric polynomials, sets the last $b-a$ arguments to zero. It suffices here to take this evaluation in the ambient space, without projecting back onto highest vectors.

On $U$ the evaluation has rank at most $6W_a(s_0)$. Indeed expand the averaged product with $G$ according to the number $q$ of its six sites in the first $a$. For $q=0$ the result is zero. For each $1\le q\le6$ it is an averaged product with the fixed restriction of $G$ to $q$ sites, times a symmetric polynomial of type $\nu$ in $Y$ at scalar grade $m-D_0$ on $a-q$ sites. Indeed the other factor before evaluation is highest in $Y$ by injectivity of multiplication by $G$. Evaluation commutes with this action. The rank bound follows by monotonicity since $m-D_0\le s_0$.

The kernel on $U$ is orthogonal to the embedded space of dimension $T_a$. By (5), (6) and failure,
$$
                \dim U\le T-T_a+6W_a(s_0)
                        \le Z_a+6W_a(s_0)\le 7 W_a(s_0) .
$$
This proves (15).

## 7. A preliminary bound on growth with the number of sites

We show, still under failure,
$$
           W_L(s_0)\le \exp(H^{15})W_a(s_0)
               \qquad (a\le L\le a+V/16-1).                                  \tag{17}
$$
The bound (15) is at a lower grade. The first term of some products in (9) may come so late that they contribute nothing there. The following use of a single centered increment takes care of this possibility.

Take $B_0=2\lfloor V/32\rfloor$ and let $U_+$ count the contribution to $W_L(m-B_0)$ with every site of positive total degree. For a list with $e$ pure sites this amounts to taking grade
$$
                    s_c=m-B_0-e
$$
in its unrestricted series, by raising each pure exponent by one. For a nonsparse list $e\le L-V$, so $s_c\ge s_0+3V/4$ eventually. By (7), (15) and monotonicity on each list,
$$
                    W_L(s_0)\le U_+ + W_a(s_0).
$$

We give two bounds on the summands in (9), including repetitions. Write $\beta$ for the initial exponent of a product, and only consider nonsparse products with $\beta\le s_c$.

* If $s_c-\beta\ge m/H^6$, (12) bounds the coefficient at $s_c$ by $\exp(H^{12})$ times that at $s_-$. Indeed the shift is $O(aR)$, the smaller index after removing $\beta$ is at least $m/(2H^6)$, and $a^2R H^6/m=O(H^{10})$. Monotonicity gives the same bound at all smaller grades.
* If $s_c-\beta<m/H^6$, the coefficient at every grade at most $s_c-B_0/8$ is at most $a^{-A_0}$ times the one at $s_c$ for every fixed $A_0>0$ eventually. Apply (10) with $u=\lceil\sqrt m/H^3\rceil$. The number of available doublings is at least a constant times $R^{1/12}H^3$.

To use these alternatives we need a lower bound on one centered increment. Use the [two largest degrees argument](../redistribution/Comparison.md#3-two-equal-largest-degrees) with $j=L+2$. Let $\mathcal V$ be the space on $L$ symmetric sites of total degree $m+p-B_0$ with individual degrees positive and strictly below $B_0/2$. Then
$$
               I_j(\mu)-I_{j-1}(\mu)
                       \ge [s_\mu]\,h_{B_0}\operatorname{ch}\mathcal V .
$$
Indeed polarize the first factor equally on two extra sites and average. On the centered locus this lies in the kernel of setting one site to zero. Substitute $u,-u-\sum z_i,z_1,\ldots,z_L$. Degree $B_0$ in $u$ comes only from the two extra sites in the first two positions, recovering the original tensor up to a nonzero scalar. This proves the inequality by surjectivity in Section 2.

On branching off $x$ at degree $m-B_0$, the $\nu$ multiplicity in $\mathcal V$ counts types $(m-B_0+u,\tau)$ with $\nu\succ\tau$, $u=p-|\tau|$. The Pieri expression keeps exactly those with $u\le B_0$. For a given $u>B_0$, branch the discarded types at their full first part and apply Pieri on $Y$. Their sum is bounded by the $\nu$ multiplicity of the product of $h_u(Y)$ with the scalar grade $m-B_0+u$ part of $\mathcal V$. Raise all $L$ scalar exponents by one and put $h_u(Y)$ at a new site of scalar exponent zero. This factor is distinguished. The result is bounded by the part of $W_{L+1}(m-B_0+u+L)$ having some $k\ge J$. This grade is within the interval in (8) since $u\le p$. By (8) and (15) the polynomial sum of such losses is $o(W_a(s_0))$. The same estimates apply to the part of $U_+$ with any $k\ge B_0/4$.

It remains to count the part of $U_+$ having some scalar exponent at least $B_0/4$. For a nonsparse list choose such a site and replace its scalar exponent by an absent positive exponent at most $2\sqrt m+1$. One exists by summing distinct positive integers. The position splits off its old group without gaining a symmetry. This lowers the grade by at least $B_0/8$ eventually since $V/\sqrt m\sim R^{1/12}$. The old and new exponents and the vector degree recover the profile. After subtracting the pure-site shift, sum over the polynomial number of records and lower grades. Apply the two product bounds above to the entire series for the list at each lower grade. A total degree of at least $B_0/2$ forces one of the scalar and vector degrees to be at least $B_0/4$. Sparse lists cost at most $W_a(s_0)$ by (7) and (15). These estimates give
$$
       I_j(\mu)-I_{j-1}(\mu)
          \ge (1-o(1))U_+ - \exp(H^{13})W_a(s_0).
$$

Finally the same two product bounds at $s_0$ give
$$
           Z_j\le(m+1)W_L(s_0)
               \le a^{-2} U_+ +\exp(H^{13})W_a(s_0)
$$
by (5), (7) and (15). Under failure the increment is below $Z_j$. Combining the last two inequalities proves the asserted upper bound on $W_L(s_0)$.

## 8. A lower bound over any short interval

For integers $t,L,n$ take
$$
        10\le t\le V/1000,\qquad
        a\le L<n=L+t+2J\le a+V/16-1,\qquad b_0=n-t+1 .
$$
We prove under failure, for some $c_3>0$ independent of the interval,
$$
                         W_n(s_0)\ge c_3(t/l) W_L(s_1).                        \tag{18}
$$
We detail the [cancellation and gap argument](../scalar-windows/Windows.md#7-two-cancellations) since the length will be allowed to vary. By (5), (6), monotonicity and $b_0>a$,
$$
               T-S\ge\sum_{j=b_0}^n(I_j(\mu)-I_{j-1}(\mu))-W_n(s_0).
$$

**The increments.** Let $H_i=\sum_{d\ge i}h_d(X)$, $E(X)=\prod_{z\in X}(1-z)$, and
$$
              B_v(\rho)=[s_\rho(X)] E(X)h_v[H_2] .
$$
Graded equalities use only the indicated total degree. Separating the mean gives the centered character $E(X)h_j[H_0]$. Taking an increment removes empty sites, and separating the singletons gives
$$
          I_j(\mu)-I_{j-1}(\mu)=
             \sum_{v=0}^j\ \sum_{\substack{\mu\succ\rho\\
                            |\rho|=m+p-j+v}} B_v(\rho).                      \tag{19}
$$
These summands are nonnegative, and $B_v(\rho)$ is bounded above by the multiplicity in $h_v[H_2]$. Here is the [Koszul argument](../strip-products/Strips.md#2-a-centered-increment-with-an-unrestricted-count-of-sites). Use $d_X=1+\ell(\nu)$ letters. For the polynomial ring $A$ of one site and $J_2=A_{\ge2}$, the Koszul complex on the coordinate sums acting on $J_2^{\otimes v}$ has after averaging the Euler character in the definition of $B_v$. Resolve the tensor by tensoring the $v$ complexes $A\to A/J_2$. Every term except the last is free over the coordinate sums by changing one free site to the sums. Thus positive homology in position $i$ equals homology in position $i+v$ on $(A/J_2)^{\otimes v}$. Its chain groups have total degree at most $v+d_X$, below $m+p-j+v$ here. For $v=0$ use the degree of $E$. Exactness of averaging proves both claims using homology in degree zero.

Retain $1\le v\le L+1$, so $j-v\ge2J$. Let $A_v(s)$ be the multiplicity of $\nu$ in $h_v[H_2]$ at scalar grade $s$ after taking the quotient by the $Y$ coordinate sums. For $s>v$ this equals the corresponding coefficient of $E(Y)h_v[H_2]$. Indeed at any fixed ordered list of scalar exponents some site has exponent at least two. It is free in $Y$. The quotient is the restriction to $\sum Y_i=0$, injectively realized there by eliminating that free site. This identifies the quotient also after symmetrization.

At $s=m-j+v$ the sum over all $\rho$ interlacing $\nu$ with $|\rho|=s+p$ in $B_v$ is therefore $A_v(s)-A_v(s-1)$. Here $B_v$ can be computed in $d_X$ letters, which retains all such $\rho$. The only extra terms beyond (19) have
$$
       \rho=(s+u,\tau),\qquad \nu\succ\tau,\quad
                  u=p-|\tau|>j-v .
$$
At fixed $u$ their sum is bounded by the $\nu$ multiplicity of $h_u(Y)$ times the $v$-site character $h_v[H_2]$ of scalar grade $s+u$. To see this, discard the coordinate quotient, branch off $x$ at the full first part $s+u$, then apply Pieri in $Y$.

Place the extra factor at scalar exponent zero, raise every old scalar exponent by one, and append empty positions up to $n$. The extra factor is the only nonempty position at scalar exponent zero. This injects the bound into profiles with some $k\ge J$ at grade $s+u+v\le m+aH^3$. By (8), (15) and monotonicity even the polynomial sum over $j,v,u$ of these errors is $o(W_a(s_0))$. Summing the differences over $j$ in (19), write $g_v=m-b_0+v$ to obtain
$$
       T-S\ge\sum_{v=1}^{L+1}\big(A_v(g_v)-A_v(g_v-t)\big)
                            -(1+o(1)) W_n(s_0).                              \tag{20}
$$
The consecutive scalar differences telescope over the interval.

**Small gaps.**

For the high grades in (20), multiplication by $p_t=\sum_i x_i^t$ is injective in the spaces counted by $A_v$ by their realization on $\sum Y_i=0$. In any nonzero input consider the lexicographically largest ordered scalar monomial with nonzero coefficient there. Its exponent list is decreasing by symmetry. The leading monomial of the product increases its first exponent by $t$. Thus for $v\ge2$ the difference in (20) counts at least all dimensions supported on lists with gap strictly less than $t$ between their largest two scalar exponents. The other differences are nonnegative. A subspace supported on such lists meets the image only in zero.

Use the nonsparse profiles at grade $s_1$ with first gap at most $V/64$. The sparse part is negligible by (7). In every remaining profile with gap greater than $V/64$ lower the uniquely largest exponent by $\lfloor V/128\rfloor$. It stays uniquely largest, so this is reversible with unchanged multiplicity in (4). By (10) with $u=\lceil\sqrt m\rceil$ the lower grade contributes at most $\exp(-c_4 R^{1/12})W_L(s_1)$ for some $c_4>0$. Therefore at least half of $W_L(s_1)$ remains.

We now send these profiles into the spaces in (20). First delete all empty positions. Raise the scalar exponent by one at every remaining pure scalar position and at every position of $Y$ degree one. All sites now have degree at least two. Write $v-1$ for their number, $d_2$ for the number of sites with $Y$ degree at least two. We have $d_2\ge V$ by nonsparsity. Write $x'_1\ge x'_2\ge\cdots$ for the resulting scalar exponents. Their first gap is at most $V/64+1$. The budget to reach $g_v$ after adding one further site is
$$
           K=g_v-(s_1+v-1-d_2)=a+2-b_0+d_2-\lfloor V/8\rfloor .
$$
In particular $K\ge 3V/4$ for large $a$, since $b_0\le a+V/16$. The original pairs can be recovered from the shifted ones and $L$.

The new site will have a pure scalar exponent different from every other scalar exponent and above two. We call it the distinguished site. Once the new scalar multiset and this distinguished level are fixed, the remaining polynomial data embed into $A_v(g_v)$. Indeed at that multiset take one ordering, with symmetry required within each level. Eliminate the distinguished $Y$ vector by the coordinate sum as in the quotient description above. The other $Y$ variables are then independent, and the distinguished factor can be taken constant in $Y$. Distinct remaining pair profiles give a direct sum for this fixed choice. We will count the possible choices of the distinguished level separately.

**Small maximum.** Suppose $x'_1<V/8$. Replace the first exponent by $b'$ and give the new site exponent $a'$ so that
$$
             a'+b'=K+x'_1,\qquad 1\le a'-b'<t .
$$
Both are strictly above the previous maximum eventually, since $t\le V/1000$. There are at least $t/3$ choices by parity. Splitting one position off its old symmetric group is allowed since it now has a unique scalar exponent. In the output the largest exponent identifies the distinguished site, and the next identifies the changed old site. The other $Y$ degrees, including the one at this changed site, give $d_2$. Hence $K$ and $x'_1$ are recovered. The total contribution of the inputs in this case, multiplied by $t/3$, is bounded by the sum of the dimensions with gap below $t$.

**Large maximum.** Suppose $x'_1\ge V/8$. Then $x'_2>V/10$ eventually. Choose a new exponent $I$ in $[V/40,V/20]$ absent from the old list, for the distinguished site. At most $O(m/V)=O(l)$ levels in this interval are occupied by the scalar sum, so there are at least $V/100$ choices. Replace the largest two old exponents by $a',b'$ with
$$
         a'+b'=x'_1+x'_2+K-I,\qquad 1\le a'-b'<t .
$$
Both are strictly larger than $x'_1$ and distinct, giving at least $t/3$ choices. Use a fixed rule for ordering ties. The two changed sites are separated and (4) gives an inclusion at every choice.

At a fixed output scalar multiset there are $O(l)$ possibilities for $I$, again by total scalar grade. Fix one. Given the remaining pairs, the first two output positions are recognized and $d_2$ is known. Thus the old first sum is known. The old gap in $[0,V/64+1]$ costs $O(V)$ records. The pairs, including the two $Y$ degrees attached in order, recover the whole input and the choices. For this fixed $I$ the bounds add over the remaining profiles by the elimination argument above. Thus the input dimension times $Vt/300$ is bounded by $O(lV)$ times the dimension with gap below $t$. This argument uses no independence across different choices of $I$ at the same output scalar multiset.

The two cases may overlap at the output. Adding their bounds on the inputs shows that the sum of differences in (20) is at least a constant times $(t/l) W_L(s_1)$. Under failure this proves (18).

## 9. Successively shorter intervals

The distinction between (15) and (17) is essential. The stronger bound at the lower grade limits which products can supply a large value of $W_L(s_0)$. For the other products a shift to $s_1$ is particularly effective.

Let $M_0=\lceil H^{16}\rceil$. Start with $L_0=a$ and take
$$
             t_i=\left\lfloor\frac{V}{1000 i^2}\right\rfloor,\qquad
             L_i=L_{i-1}+t_i+2J\qquad(1\le i\le M_0).
$$
All intervals qualify for (18). Indeed $V/H^{32}\to\infty$, $\sum i^{-2}<2$ and $JH^{16}=o(V)$. We prove by induction
$$
                       W_{L_i}(s_0)\ge 2^i W_a(s_0).                           \tag{21}
$$
Write $L=L_{i-1}$. At every step $t_i/l\gtrsim R^{1/6}/i^2$.

**First steps.** For $i\le R^8$, apply (10) with $u=\lceil\sqrt m\rceil$ over the shift $s_1-s_0$ at every product. This gives $W_L(s_1)\ge\exp(c_5 R^{1/12})W_L(s_0)$ for some fixed $c_5>0$. The exponential beats every fixed power of $R$. Thus (18) gives a factor of at least two.

**Later steps.** Suppose $i>R^8$. Put $U_i=m/\sqrt i$. For products with $s_0-\beta\ge U_i$ apply (12) at $s=s_0-\beta$ and $z=s_0-s_-$. Uniformly over these steps, $z=O(aR)=o(U_i)$ since $i\le M_0$ and $R=O(H^2)$. Thus the total contribution of those products to $W_L(s_0)$ is at most
$$
 \begin{aligned}
          C_1\sqrt{Ri}\exp(C_2 R^2\sqrt i)\,W_L(s_-)
                       &\le 28 C_1\sqrt{Ri}\exp(C_2 R^2\sqrt i)\,W_a(s_0)\\
                       &=o(2^{i-1})W_a(s_0).
 \end{aligned}                                                               \tag{22}
$$
The constants are independent of $i$. Indeed $a\sqrt m/U_i=\sqrt{Ri}$, $az/U_i=O(R^2\sqrt i)$ and $R^2/\sqrt i\le R^{-2}$. The inequality in (22) uses (15).

By induction at least half of $W_L(s_0)$ comes from products with $0\le s_0-\beta<U_i$. These have $s_1-\beta\le2U_i$ eventually. Apply (10) with $u=\lceil\sqrt{2U_i}\rceil$ to these products alone. The number of doublings over the shift is bounded below by a fixed positive multiple of
$$
                      V/\sqrt{U_i}\ \ge\ R^{1/12} i^{1/4}.
$$
Consequently $W_L(s_1)\ge\tfrac12\exp(c_6 R^{1/12}i^{1/4})W_L(s_0)$ with a uniform $c_6>0$. In (18) this beats the factor $i^2$ for all the later steps, proving (21).

Finally $2^{M_0}>\exp(H^{15})$ eventually, contradicting (17) since $W_a(s_0)>0$. This proves Theorem 2 and hence Theorem 1.

**Remaining range.** For a fixed positive relative gap a failure at large $a$ would now require two rows of quadratic size and a tail of linear size. The proof depends on $R$ tending to infinity for the gain over a scalar shift. It also uses the spare sites available at fixed relative gap and a lower bound on $p/a$. These arguments leave open both the regime of bounded $R$ and the approach to the diagonal.

## 10. A finite inequality

A part of Section 8 can be used before any asymptotic estimates. Take integers $1\le v_0\le b_0\le n\le b$ with $b_0>a$ and suppose
$$
                na\ge 2m+p,\qquad m\ge n+2,\qquad
                       m+p>n+1+\ell(\nu).
$$
Use $t=n-b_0+1$ and $g_v=m-b_0+v$. With the characters of Section 8 put
$$
 \begin{aligned}
 G_0&=\sum_{v=1}^{v_0}\big(A_v(g_v)-A_v(g_v-t)\big),\\
 E_0&=\sum_{j=b_0}^n\sum_{v=1}^{v_0}\ \sum_{\substack{\nu\succ\tau\\u=p-|\tau|>j-v}}
                   B_v((m-j+v+u,\tau)).
 \end{aligned}
$$
Then
$$
                   T-S\ge G_0-E_0-W_{n-1}(m-a-1).                             \tag{23}
$$
Indeed the target at $n$ is legal and the original source is bounded by $I_a(\mu)$. The Koszul degree cutoff holds by the last hypothesis. The two adjacent scalar grades for each retained $v$ are both above $v$ because $m\ge n+2$. Thus (19) and the branching calculation give exactly $G_0-E_0$ from the retained terms. Use (6) for the loss. This proves (23) without any lower bound on the length of the interval.

**Example.** Take $a=11$, $\lambda=(11b-34,22,11,1)$, $b\ge20$. With $n=20$, $b_0=12$, $v_0=10$, the [integer calculation](interval.py) gives
$$
       G_0=587353,\qquad E_0=102790,\qquad W_{19}(10)=440591,
                     \qquad T-S\ge43972.
$$
Increasing $b_0$ to 13 makes this estimate negative. At $b=20$ a separate weight calculation gives $S=611833$ and $T=1026754$. The sharper full centered estimate gives $T-S\ge413109$ for $b\ge20$. For this particular family (5) at $n=12$ also gives $T-S\ge161162-126266=34896$ for every $b\ge12$, using only the comparison with $I_{11}$ and the loss at $12$. The finite test illustrates the subtractions in (23). It does not supply an effective value of $C$ in (1).
