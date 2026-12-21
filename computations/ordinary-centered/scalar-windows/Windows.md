# A subpower of the logarithm in the ordinary Foulkes bound

Research draft of 21 December 2026. Independent mathematical review and formal verification are pending.

We propose a degree bound of $a(\log a)^{o(1)}$ at every height for the comparison of the two plethysm multiplicities. The proof compares a short interval of increments at once. A difference in the scalar degree cancels a sum at each end of the argument. The resulting gain can be smaller than every fixed positive power of $a$. We use auxiliary positions to impose the highest weight equations and a separate scalar factor to bound the overlap with the old space. A fast growth alternative deals with scalar series whose first term occurs very late. This alternative is important when there are many rows.

## 1. Results and dependencies

Work over $\mathbb C$. For $1\le a<b$ put
$$
 \begin{aligned}
 S&=[s_\lambda]h_a[h_b], &T&=[s_\lambda]h_b[h_a], &\lambda&\vdash ab,\\
 \lambda&=(ab-m-p,m,\nu), & p&=|\nu|, & w&=\nu_1.
 \end{aligned}
$$
Use zeros for missing parts. We call $S>T$ a failure. This requires $\ell(\lambda)\le a$ by Pieri. Use natural logarithms and, for large $a$, set
$$
       H=\log a,\qquad Q=\log H,\qquad F=\exp(\sqrt{Q\log Q}).
$$

**Theorem 1.** For all sufficiently large $a$, at every height,
$$
   \boxed{\quad b\ge aF^{200}\qquad\Longrightarrow\qquad S\le T
              \quad\text{for every }\lambda\vdash ab .\quad}                 \tag{1}
$$
In particular for each fixed $\epsilon>0$, the comparison holds eventually for $b\ge a(\log a)^\epsilon$. More precisely, fix $\eta>0$. At $b\ge(1+\eta)a$, every sufficiently large failure has $p\le aF^{150}$. The onset is ineffective. The constants in the exponents are chosen for convenience. The result concerns ordinary multiplicities. It does not assert injectivity of a specified map.

**Theorem 2.** Take a sequence with $a\to\infty$, $b\ge(1+\eta)a$, $\ell(\lambda)\le a$ and $m>0$. Suppose
$$
 \begin{gathered}
 R=a^2/m=O(H^2),\qquad F^{100}\le P=w/a=O(R),\qquad p\le 2w\sqrt Q,\\
 \nu_r-\nu_{r+1}\ge w/(2\sqrt Q)
        \qquad\text{for some }1\le r\le\sqrt{Q/\log Q}.
 \end{gathered}                                                               \tag{2}
$$
Then $T\ge S$ eventually. The index $r$ is allowed to vary. In particular the first several parts of $\nu$ can be equal.

**Deduction of Theorem 1.** We use the [product estimate and its reductions](../scalar-labels/Labels.md#7-consequences-for-possible-failures) from this project. For fixed $\eta>0$ and $b\ge(1+\eta)a$, a failure at sufficiently large $a$ requires
$$
        m\ge a^2/(2\cdot10^{14}H^2),\qquad
                       \prod_i(1+c\nu_i/a)\le C\max(1,R) .                     \tag{3}
$$
Here $c,C>0$ can depend on $\eta$. The numerical first inequality uses the [redistribution estimate](../redistribution/Comparison.md#1-the-proposed-bound) and $p=O_\eta(a^{3/2})$ from [Absolute bounds](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds).

Suppose $p>aF^{150}$ along a sequence of failures. By (3) the parts of $\nu$ at most $aF^{100}$ add up to $O_\eta(aF^{100}Q)$, using $\sum_i\min(\nu_i,a)=O_\eta(aQ)$. The number $k$ of larger parts is positive eventually and at most $3Q/(99\log F)\le\sqrt{Q/\log Q}$. Thus $p\le 2kw$, $P\ge F^{100}$ and $P=O(R)$. Since $\nu_{k+1}=o(w)$, one of the first $k$ drops is at least $w/(2k)$. This gives (2), a contradiction.

Take $\eta=1$. By [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) a failure needs $b<a+p$. This proves (1) since $1+F^{150}<F^{200}$ eventually. Finally $\log F=o(Q)$.

**Plan.** Assume (2) henceforth. On independent sites $(x_i,Y_i)$, let $W_L(s)$ count the copies of type $\nu$ in $Y$ at scalar degree $s$ on $L$ symmetric sites with no degree bounds. The sites may be empty. The letter dimension for $Y$ can be taken equal to $\ell(\nu)$, since this retains every multiplicity of type $\nu$. We argue under $S>T$. Sections 2 through 6 show that for a short interval of $L$ just above $a$, $W_L(m-a-1)$ cannot grow too much in total. Sections 7 through 9 use a subinterval of slow growth. The loss from capping degrees is bounded by one value of $W$. The increments over the subinterval give more than that value.

## 2. Independent and centered sites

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

## 3. Lists with few different degrees

Put
$$
 \begin{aligned}
 N&=(mw)^{1/3},\qquad h=Q^2,\qquad
 V=\lceil\sqrt{mh}\rceil,\qquad l=\lfloor m/V\rfloor,\qquad
 J=\lceil a^{19/20}\rceil .
 \end{aligned}
$$
Thus $N=O(a)$ and $N^2/m=(P^2R)^{1/3}\gtrsim P$, so $V/N=O(Q/\sqrt P)=o(F^{-48})$ and $V/l\sim h=o(P)$. Also $V\ge a/H$ eventually, $a/l$ is bounded by a fixed power of $H$, and $J=o(l)$. We use the fact that $\exp(-c h)$ beats every fixed inverse power of $H$ for any fixed $c>0$.

Let $c_k=\sum_i c_{ik}$. A list is spread if
$$
                          \sum_{k\ge1}\min(c_k,l)\ge V .                       \tag{6}
$$
Otherwise call it concentrated. For $a\le L\le 2a$ we claim
$$
          \sum_{0\le s\le m} W_L(s)_{\mathrm{concentrated}}
                          \le e^{-N/F^{11}} W_L(m-\lfloor aH^3\rfloor)             \tag{7}
$$
eventually. We give the details allowing several large equal parts, extending the [single-row encoding](../degree-histograms/Degrees.md#6-encoding-a-concentrated-profile-in-two-letters).

**Counting.** Call $k=0$ and all $k$ with $c_k\ge l$ common. There are $O(h)$ such values and fewer than $V$ exceptional sites. Recording the common values, their counts, scalar sums and partitions of the positive scalar exponents costs $O(hH+\sqrt{hm})=o(N/F^{11})$ in the logarithm. We used Cauchy-Schwarz and the bound $\exp(3\sqrt u)$ on the number of partitions of $u$, obtained by evaluating the partition series at $\exp(-1/\sqrt u)$ for $u>0$. There are only $O(h+\sqrt{hm})=O(V)$ distinct common pairs, by summing the least possible distinct exponents for each value.

For the exceptional pairs evaluate $\prod_{i,k\ge0}(1-zx^iy^k)^{-1}$ at $x=e^{-V/m}, y=e^{-V/p}, z=V^3/(16mp)$. Its logarithm is $O(V)$ since $z=o(1)$ and $V=o(\min(m,p))$. The log count is at most $O(V)+V\log(16mp/V^3)=o(N/F^{11})$ since $N^3\le mp\le 2\sqrt Q N^3$ and $\log(N/V)=O(Q)$. Thus there are $\exp(o(N/F^{11}))$ input profiles.

**Removing the top letters.** Fix a profile. Write $Y=(y_1,\ldots,y_r,Z)$ and $\sigma=(\nu_{r+1},\ldots)$. On highest vectors in (4), in a fixed ordering, set $y_1=1$ at every site and set $Z=0$ at $r$ designated sites. This restriction is injective. On a dense open set we first normalize the $y_1$ coordinates by separate homogeneity. The top $r$ letters at the designated sites form an invertible matrix. A common shear of the lower coordinates by the top coordinates kills all $r$ designated $Z$ vectors and preserves the highest vector.

Expand in the remaining top coordinates $y_2,\ldots,y_r$ at all sites. The designated exponents cost at most $(p+1)^{r(r-1)}$ possibilities. At each other site write $u=(u_2,\ldots,u_r)$ for these exponents. Taking one ordering of the $u$ within each old group suffices. The coefficients are highest of type $\sigma$ and retain symmetry within each group labeled by $(i,k,u)$. We may forget the individual $Z$-degree restrictions.

**Encoding.** Choose $D=\lceil Q^4\rceil$. Then $D>20r$ and $p/D=o(w/\sqrt Q)$. On $L-r$ positions assign scalar and top exponents $(i',j_1,\ldots,j_r)$. For $b=2,\ldots,r$ use $j_b=\lfloor u_b/D\rfloor$. Store the $r-1$ residues by a number $e$ from zero to $A-1$, $A=D^{r-1}\le F^5$ by (2). In all assignments below $j_1$ is $A$ times a code plus $e$.

Separate $\lfloor\alpha N\rfloor$ individual positions, chosen using only the original pairs, where $\alpha=F^{-10}$. This is less than $(L-r)/2$ eventually. For each remaining common group use
$$
             i'=1+\lfloor i/D\rfloor,\qquad
             \text{code}=D\operatorname{rank}(k)+(i\bmod D),
$$
where the ranks among the common values start at zero. Their total scalar cost is at most $L+m/D$ and the total $j_1$ cost is $O(ADhL)=o(w/\sqrt Q)$. For remaining exceptional groups and the individually separated positions choose pairs $(i',\text{code})$ in the integer rectangle
$$
     1\le i'\le m/(20DN),\qquad
           w/(40AN)\le \text{code}\le w/(20AN).
$$
Both sides grow. The rectangle contains asymptotically $N/(800DA)$ points, and the codes are above the common range since $w/(AN)\gtrsim P/A\gg Dh$ with ratio tending to infinity. Assign distinct points first to the remaining exceptional pairs $(i,k)$, using fewer than $V=o(N/(DA))$ points. Then choose an unordered set of points for the individual positions, ordered by a fixed rule. This gives at least $\exp(\alpha N)$ choices since $\alpha DA=o(1)$. At most $V+\alpha N$ positions use the rectangle. Including all positions, the total scalar cost $I$ is below $m/(4r)$ and the total top cost $B=\sum j_b$ over all positions and letters is below $w/(4\sqrt Q)$ eventually. Indeed the rectangle costs $O(\alpha m/D)$ in scalar degree and $O(\alpha w)$ in the first top letter, and all the remaining top letters cost at most $p/D$. Every individual scalar degree is at most $1+m/D$.

Given the original profile, the multiset of new labels recovers the point set, the groups and all the retained top exponents up to the allowed permutations. Indeed the points for the remaining exceptional pairs are fixed, the individual points have a prescribed assignment, and each residue can be read separately. We may impose an order on equal original pairs before separating individual positions. For each original exponent multiset use a deterministic representative in that order. The encoding therefore distinguishes different such multisets, even after extra symmetry is dropped.

**Restoration by complementary columns.** For fixed scalar multiset on these $L-r$ sites and fixed $B$, allow all $Y$ polynomials of degree $B+|\sigma|$ with symmetry within equal scalar levels. Denote this module by $M$. In the restriction to $Z$, all the encoded contributions with this scalar multiset and $B$ add at type $\sigma$. Indeed distinct multisets of top exponents within scalar levels give a direct sum by the stabilizer description. We show
$$
     [s_\sigma(Z)]\,\operatorname{ch}M(1^r,Z)
        \le [s_\nu(Y)]\,\operatorname{ch}M(Y)
                          \left(\sum_{j\ge0}h_j(Y)\right)^r .                 \tag{8}
$$
It suffices to compare $s_{\theta/\sigma}(1^r)$ with $s_{\nu/\theta}(1^r)$ for each constituent $\theta$ of $M$ contributing on the left. Here $\theta\supseteq\sigma$ and $\theta_1\le\sigma_1+B<\nu_r$. The first expression counts chains of $r$ horizontal additions from $\sigma$ to $\theta$. For every column $j\le \nu_r$, if the heights in such a chain are $d_j(0),\ldots,d_j(r)$, replace them by
$$
                          d'_j(i)=i+d_j(r-i).
$$
The new heights start at $\theta'_j$, end at $r+\sigma'_j=\nu'_j$, increase by zero or one at a step and are weakly decreasing across columns. For $j>\nu_r$ use $\min(i,\nu'_j)$, which fits since the preceding block has heights at least $i$. This is an injection of chains, proving (8) by branching and Pieri.

Realize the $r$ added factors on the designated sites with distinct scalar exponents larger than $m/(3r)$ of sum $m-\lfloor aH^3\rfloor-I$. Such a list exists by the bound on $I$. Use a fixed list for each $I$. The designated sites are recognizable by their large scalar exponents. Different original scalar multisets in the new encoding are separated, and different $B$ use different total $Y$ degree on these sites. Thus the right sides of (8) add inside the same output space. The designated exponents from the initial restriction cost at most the factor noted above. Its logarithm is $O(QH)=o(N/F^{11})$. This proves the required gain for one profile. The profile count proves (7).

## 4. Growing scalar coefficients

At a fixed list $c=(c_k)$ the scalar series for (4) is a nonnegative integral combination of products
$$
                       \prod_{k\ge0}s_{\theta(k)}(1,q,q^2,\ldots),
                              \qquad |\theta(k)|=c_k .                        \tag{9}
$$
Indeed decompose the $\nu$ multiplicity space of the ordered tensor by the groups permuting equal $Y$ degrees. Taking simultaneous invariants with the scalar factors gives the products by Schur-Weyl duality. The partition at $k=0$ is the row of length $e=c_0$. Imposing the cap $D$ on the scalar exponents simply ends the alphabet at $q^D$.

By [principal specialization](https://www.symmetricfunctions.com/schur.htm), after removing a common initial power of $q$, each factor has one denominator $1-q^d$ per hook length $d$. A finite cap also gives a numerator $1-q^{D+1+j-i}$ for each box $(i,j)$. In a spread list at least $V$ denominator lengths from $k>0$ are at most $l$. In each shape use the last $\min(c_k,l)$ boxes in a standard numbering, since the rest of each such hook has larger numbers.

**Growth estimate.** Let $\mathcal F$ be a product after removal of its initial power, possibly also with one extra denominator $1-q$. Suppose it has nonnegative, nondecreasing coefficients $f_s$, at least $V$ denominator lengths at most $l$, and at most $4a$ numerator lengths, all between $V/2$ and $4a$. Write $B=16l$. Then for all sufficiently large $a$,
$$
                       f_s\ge 2 f_{s-B}\qquad(0\le s\le m).                   \tag{10}
$$
Coefficients at negative indices are zero. In the uncapped case monotonicity holds from a hook of length one. In the capped case we use cumulative coefficients by inserting the extra denominator.

Take the logarithmic derivative. With $d$ running over the denominator lengths and $b'$ over numerator lengths, it gives
$$
           s f_s=\sum_d d\sum_{t\ge1} f_{s-td}
                         -\sum_{b'} b'\sum_{t\ge1} f_{s-tb'} .
$$
For $s\ge B$ the positive part is at least $V(B-l)f_{s-B}\ge 10m f_{s-B}$ eventually. By induction through index $s-B$ and monotonicity, each $f_{s-tb'}$ is at most $2^{-\lfloor(tb'-B)/B\rfloor} f_{s-B}$. The negative part is $O(a^2 e^{-c h}) f_{s-B}=o(m)f_{s-B}$. This proves (10), the earlier indices being automatic. An initial power is handled by shifting indices.

**Large vector degrees.** Uniformly for $a\le L\le 2a$ and $m-\lfloor aH^3\rfloor\le s\le m+\lfloor aH^3\rfloor$, the contribution to $W_L(s)$ with any $k\ge J$ is at most
$$
                              e^{-a^{1/4}} W_L(m-\lfloor aH^3\rfloor).                            \tag{11}
$$
We extend the [redistribution on existing sites](../degree-histograms/Degrees.md#8-redistributing-a-large-degree-in-the-remaining-letters). First keep the scalar degrees fixed. Put $I=\lfloor a^{2/3}\rfloor$. Choose a largest $Y$ degree $d\ge J$ and $K-1$ other positions with $Y$ degrees at most $H^6$, where $K=\lfloor d/(2I)\rfloor$. We have $K\gtrsim a^{17/60}$ and $K=O(a^{1/3}H^2\sqrt Q)=o(I)$. There are enough small positions since $p/H^6=o(a)$. Replace the selected $K$ degrees by distinct integers in $[I,4I]$ of the same sum, avoiding every remaining $Y$ degree. At most $p/I=o(I)$ values are forbidden.

There are at least $(I/8)^{K-1}$ ordered choices. Their required mean is in $[2I,3I]$. Choose the first $K-2$ entries within $I/4$ of the mean on the side opposite the cumulative deviation. The deviation stays within $I/4$. Choose the penultimate within $I/4$ and force the last, excluding forbidden and used values at both positions and the one possible equality.

In decreasing order every proper suffix of the selected input list contains only degrees at most $H^6$. Every output degree is at least $I$. Thus the input dominates the output. A transfer of one unit from a larger to a smaller symmetric power is injective when the degrees differ by at least two, by the two-position $\mathfrak{sl}_2$ strings. Successive such transfers realize dominance, by taking the first surplus and next deficit against the ordered target, then sorting. The prefix inequalities persist and the sum of squares decreases. Splitting off the old factors and using the distinct new degrees gives an injection for each choice.

To lower the scalar grade take the $K_0=\lceil H^7\rceil$ positions with largest scalar exponents before redistribution. Include every one of these with old $Y$ degree at most $H^6$ among the $K-1$ selected small positions. After redistribution reset the scalar exponents on these $K_0$ positions to distinct nonnegative integers at most $m/(20a)$, avoiding the scalar levels of all other sites whose final $Y$ degree is above $H^6$. This is possible since $p/H^6=o(m/a)$. All reset sites now have $Y$ degree above $H^6$, so none gains an unwanted symmetry. The old scalar sum there was at least $K_0 m/(3a)$. Thus the new grade is at most $m-\lfloor aH^3\rfloor$ eventually.

For fixed $d$ the output admits at most $(p/I)^K$ choices of the ordered new positions, and at most $(1+H^6)^{K-1}$ records for the old small degrees. Record also the old scalar exponents and the new pairs of the $K_0$ reset sites at cost $\exp(O(H^8))$. Undo the scalar changes simultaneously before reversing redistribution. Fix deterministic rules at the input. These records recover the old multiset and the ordered choice. Divide by the lower bound on the number of choices. Since $p/I^2=O(a^{-1/3}H^2\sqrt Q)$, even summing over $d$ and the polynomially many output grades gives (11) by monotonicity.

## 5. Paying for the cap with pure sites

Set $D=a-4J$, $q_0=\lfloor V/4\rfloor$. Write $W_{L,D}^{<J}$ for the version with scalar exponents at most $D$ and vector degrees below $J$. For $a\le L\le a+V/16$ and any $s\le m$ we claim
$$
       W_L(s)_{\mathrm{spread},\,k<J}
                 \le\sum_{i=0}^s W_{L+q_0,D}^{<J}(i).                        \tag{12}
$$
Here the subscript on the left imposes $k<J$ at every site. We compare each product in (9). Appending pure sites only changes $e$, with its Specht type still a single row.

Write $d=L-e$. For $k>0$ we have $c_k\le d-V+l$ by (6). Hence each numerator exponent for such a $k$ is at least $D+1-c_k\ge e+3V/4$ eventually. In particular all finite Schur factors fit. The pure factors at initial count $e$ have numerator exponents $D+i$ for $1\le i\le e$, also at least $e+3V/4$ since $e\le L-V$.

Let $F_u$ be the capped product at pure count $u$ and keep the common initial power. Denote its cumulative coefficients by $f_u(s)$. For $e\le u\le e+q_0$ these satisfy (10). Distribute all numerator exponents of $F_e$ among $q_0$ groups as equally as possible, with repetitions counted. Each group has size $O(a/V)$, bounded by a fixed power of $H$. We show, for the group $\mathcal B$ at step $j=u+1$,
$$
           [q^s]\frac{F_u}{1-q}\prod_{b'\in\mathcal B}(1-q^{b'})^{-1}
                           \le f_{u+1}(s) \qquad(s\le m).                      \tag{13}
$$

Indeed $F_{u+1}=F_u(1-q^{D+j})/(1-q^j)$. Expanding the denominator, all terms after the constant give nonnegative differences by monotonicity. Indeed the change in cumulative coefficients is $\sum_{k\ge1}(f_u(s-kj)-f_u(s-kj-D))$. The first difference is at least $\tfrac12 f_u(s-j)$ by (10) since $D\ge B$. On the left a nonconstant term with $t$ parts uses total degree at least $j+tV/2$. Thus its contribution is at most $2^{-\lfloor tV/(2B)\rfloor} f_u(s-j)$. There are at most $|\mathcal B|^t$ such terms for $t\ge1$. Their sum is $o(1) f_u(s-j)$ as $h$ dominates $\log H$. This proves (13).

Starting with $F_e$ and all inverse numerator factors gives the uncapped product. At each step multiply (13) by the remaining inverse factors, which have nonnegative coefficients. At the next step the finite product is again an actual character. Iteration bounds the uncapped cumulative coefficients by the final capped ones, proving (12). This argument does not use coefficientwise positivity of the quotient of the two endpoint products.

## 6. A lift and a short interval

Write $s_-=m-\lfloor aH^3\rfloor$ and $s_0=m-a-1$. For $a\le L\le a+V/16$ we claim
$$
                         W_L(s_-)\le a^{10} W_a(s_0)\quad\text{under failure}.                               \tag{14}
$$
By (7) and (11) the conditions on the left of (12) retain at least half of $W_L(s_-)$. Take a single scalar grade $i\le s_-$ on the right retaining at least $W_L(s_-)/(2(m+1))$ dimensions. Write $L'=L+q_0$.

**Two translations.** Multiply the chosen inputs by $\prod_{j=1}^{L'} x_j$ and substitute $Y_j-Y_0$ for each vector. Homogenize the new vector argument to degree $gJ$ with $g=\lceil p/J\rceil$ and polarize it into $g$ positions of degree $J$, then dehomogenize and symmetrize on all $L'+g$ sites. Here polarization is used only in the vector letters with the initial homogenizing letter. It preserves the common $Y$ translation equations. The map is injective since the new positions have scalar exponent zero and all old ones have positive scalar exponent. Setting the new vectors to zero in this component recovers the input up to the common scalar monomial and a nonzero constant. Each site has degree at most $D+J+1$.

Apply the common scalar derivative $\partial=\sum\partial_{x_j}$. It commutes with vector translations. Filter the input image by the kernels of successive powers of $\partial$. The quotient at step $u+1$ injects by $\partial^u$ into the simultaneous translation kernel of scalar grade $i+L'-u$. Select a step of dimension at least the input dimension divided by $i+L'+1$. Call its grade $i'$. The individual degree bounds are preserved.

**Filling and imposing the shear.** Put $A=2\lfloor a/2\rfloor$, $r_1=\lceil p/A\rceil$, $M=r_1 A$. The difference $m-M-i'$ is at least $3a$ eventually since $p=O(aH^2\sqrt Q)$ and $i'\le s_-+L'$. Fill this difference by multiplying in the symmetric algebra of site polynomials by nonzero translation-invariant pure scalar factors on $O(1+m/a)$ extra sites. Reserve degree $D_0=6\lfloor a/3\rfloor$ on six of these sites as the symmetric product of three powers $(x_1-x_2)^{2\lfloor a/3\rfloor}$. Call this fixed factor $G$. We have $a+1\le D_0\le2a$ eventually. For the remaining even part use powers $(x_1-x_2)^{2j}$ with $2j\le a/2$. For odd degree use first $\sum_{i=1}^3(x_i-\bar x)^3$ on three sites with mean $\bar x$, then even powers. Their products are nonzero and multiplication is injective. Polarized products here mean averaging over all positions, with sites homogenized to degree $a$. We have obtained polynomials $f$ of scalar grade $m-M$, invariant under both translations, with degree strictly below $A$ at each site.

Use two auxiliary arguments $C,E$, put $z=x_C-x_E$ and form
$$
             z^{M-p}\, f\big((x_i,zY_i-x_i(Y_C-Y_E))_i\big).                   \tag{15}
$$
This is invariant under the shear, and also under translations. In particular a common scalar translation changes all the vector arguments inside $f$ by the same vector. The grade is $m$ and the $Y$ type is $\nu$. Each auxiliary degree is at most $M\le r_1 a$. Homogenize each to degree $r_1 a$ and polarize it into $r_1$ sites of degree $a$. Average all sites.

We modify the [two-site recovery](../scalar-labels/Labels.md#2-recovering-a-polynomial-after-symmetrization). At just $r_1$ prescribed positions extract the pure scalar exponent $A$ each. These positions have to be auxiliary. They use total scalar grade $M$ there. Every term of (15) using $Y_C-Y_E$ has strictly smaller auxiliary scalar grade, so only $z^M f$ contributes. The other $r_1$ auxiliary positions are then empty. Each division between the two groups gives positive coefficients since $A$ is even, and at least one division fits. The recovered image is $f$ multiplied by $r_1$ constant site generators up to a positive factor, an injection. The total site count is at most $a+O(V+g+1+m/a+r_1)=a+o(a)$, so we may increase it to $b$. Denote the subspace so obtained inside the target by $U$. Since the vector substitutions leave pure scalar factors unchanged, every element of $U$ has $G$ as a factor in the symmetric algebra.

**Overlap with the old space.** Embed the space counted by $T_a$ into the target by appending $b-a$ empty sites and averaging. Use the inner product with ordered affine monomials orthonormal. The adjoint of appending empty sites and averaging, on symmetric polynomials, sets the last $b-a$ arguments to zero. It suffices here to take this evaluation in the ambient space, without projecting back onto highest vectors.

On $U$ the evaluation has rank at most $6W_a(s_0)$. Indeed expand the averaged product with $G$ according to the number $q$ of its six sites in the first $a$. For $q=0$ the result is zero. For each $1\le q\le6$ it is an averaged product with the fixed restriction of $G$ to $q$ sites, times a symmetric polynomial of type $\nu$ in $Y$ at scalar grade $m-D_0$ on $a-q$ sites. Indeed the other factor before evaluation is highest in $Y$ by injectivity of multiplication by $G$. Evaluation commutes with this action. The rank bound follows by monotonicity since $m-D_0\le s_0$.

The kernel on $U$ is orthogonal to the embedded space counted by $T_a$. Under failure, (5) now gives
$$
 \dim U\le T-T_a+6W_a(s_0)
       \le Z_a+6W_a(s_0)\le (m+7)W_a(s_0).
$$
The losses before constructing $U$ amount to at most $2(m+1)(i+L'+1)$. This proves (14). Also $W_a(s_0)>0$ since otherwise (5) already forbids failure.

**From the lower grade to the comparison grade.** We next prove under failure
$$
           W_L(s_0)\le \exp(2H^{20})W_a(s_0)
               \qquad(a\le L\le a+V/16-1).
$$
It is important here that (14) controls only the lower grade $s_-$. The comparison of coefficients near an initial power of $q$ need not be uniform in the height.

Take $B_0=2\lfloor V/32\rfloor$ and let $U_+$ count the contribution to $W_L(m-B_0)$ with every site of positive total degree. For a list with $e$ pure sites this amounts to taking grade
$$
                    s_c=m-B_0-e
$$
in its unrestricted series, by raising each pure exponent by one. For a spread list $e\le L-V$, so $s_c\ge s_0+3V/4$ eventually. By (7), (14) and monotonicity on each list,
$$
                    W_L(s_0)\le U_+ + W_a(s_0).
$$

We give two bounds on the summands in (9), including repetitions. Write $\beta$ for the initial exponent of a product, and only consider spread products with $\beta\le s_c$.

* If $s_c-\beta\ge m/H^8$, its coefficient at $s_c$ is at most $\exp(H^{18})$ times its coefficient at $s_-$. Indeed an occupation list for the hook denominators has at most $2a$ entries. Delete the $\lceil H^{14}\rceil$ largest contributions to the degree. They sum to at least $mH^6/(2a)> aH^3$ eventually. Record their positions and occupancies at log cost $O(H^{15})$. The remaining grade is at most $s_-$ including $\beta$. Sum over its polynomially many possibilities and use monotonicity. Smaller grades up to $s_c$ satisfy the same bound.
* If $s_c-\beta<m/H^8$, the coefficient at every grade at most $s_c-B_0/8$ is at most $a^{-A_0}$ times the one at $s_c$ for every fixed $A_0>0$ eventually. Take $l'=\lfloor l/H^3\rfloor$. The small hook count is at least $V l'/l\ge V/(2H^3)$ by (6). For the unrestricted product after removing $\beta$, the positive part of the logarithmic derivative argument in (10), with step $16l'$, now gives doubling all the way up to $m/H^8$. Indeed $15l' V/(2H^3)>2m/H^8$ eventually. The number of steps available in $B_0/8$ is of order $hH^3$, larger than every constant multiple of $H$.

To use these alternatives we need a lower bound on one centered increment. Use the [two largest degrees argument](../redistribution/Comparison.md#3-two-equal-largest-degrees) with $j=L+2$. Let $\mathcal V$ be the space on $L$ symmetric sites of total degree $m+p-B_0$ with individual degrees positive and strictly below $B_0/2$. Then
$$
               I_j(\mu)-I_{j-1}(\mu)
                       \ge [s_\mu]\,h_{B_0}\operatorname{ch}\mathcal V .
$$
Indeed polarize the first factor equally on two extra sites and average. On the centered locus this lies in the kernel of setting one site to zero. Substitute $u,-u-\sum z_i,z_1,\ldots,z_L$. Degree $B_0$ in $u$ comes only from the two extra sites in the first two positions, recovering the original tensor up to a nonzero scalar. This proves the inequality by surjectivity in Section 2.

On branching off $x$ at degree $m-B_0$, the $\nu$ multiplicity in $\mathcal V$ counts types $(m-B_0+u,\tau)$ with $\nu\succ\tau$, $u=p-|\tau|$. The Pieri expression keeps exactly those with $u\le B_0$. For a given $u>B_0$, branch the discarded types at their full first part and apply Pieri on $Y$. Their sum is bounded by the $\nu$ multiplicity of the product of $h_u(Y)$ with the scalar grade $m-B_0+u$ part of $\mathcal V$. Raise all $L$ scalar exponents by one and put $h_u(Y)$ at a new site of scalar exponent zero. This factor is distinguished. The result is bounded by the part of $W_{L+1}(m-B_0+u+L)$ having some $k\ge J$. This grade is within the interval in (11) since $u\le p$. By (11) and (14) the polynomial sum of such losses is $o(W_a(s_0))$. The same estimates apply to the part of $U_+$ with any $k\ge B_0/4$.

It remains to count the part of $U_+$ having some scalar exponent at least $B_0/4$. For a spread list choose such a site and replace its scalar exponent by an absent positive exponent at most $2\sqrt m+1$. One exists by summing distinct positive integers. The position splits off its old group without gaining a symmetry. This lowers the grade by at least $B_0/8$ eventually since $V/\sqrt m\sim Q$. The old and new exponents and the vector degree recover the profile. After subtracting the pure-site shift, sum over the polynomial number of records and lower grades. Apply the two product bounds above to the entire series for the list at each lower grade. Concentrated lists cost at most $W_a(s_0)$ by (7) and (14). These estimates give
$$
       I_j(\mu)-I_{j-1}(\mu)
          \ge (1-o(1))U_+ - \exp(H^{19})W_a(s_0).
$$

Finally the same two product bounds at $s_0$ give
$$
           Z_j\le(m+1)W_L(s_0)
               \le a^{-2} U_+ +\exp(H^{19})W_a(s_0)
$$
by (5), (7) and (14). Under failure the increment is below $Z_j$. Combining the last two inequalities proves the asserted upper bound on $W_L(s_0)$.

**Choosing the interval.** Put $t=\lfloor V/H^{60}\rfloor$. As $J=o(t)$, the interval $[a,a+V/16-1]$ contains more than $H^{40}$ consecutive steps of size $t+2J$ for large $a$. By monotonicity and multiplication of ratios there is a step
$$
       a\le L<n=L+t+2J\le a+V/16-1,\qquad W_n(s_0)\le2W_L(s_0).
                                                                                \tag{16}
$$
Write $b_0=n-t+1$. In the comparison below we will retain exactly the $t$ increments from $b_0$ through $n$.

## 7. Two cancellations

**The loss.** By (5), monotonicity and $b_0>a$,
$$
              T-S\ge\sum_{j=b_0}^n (I_j(\mu)-I_{j-1}(\mu))-Z_n .             \tag{17}
$$

Each $\rho$ in $Z_n$ interlaces $\nu$ upon branching off $x$ and supplies a distinct contribution at scalar grade $m-d$, where $d=m+p-|\rho|$. Keep the $Y$ centering but leave the scalars independent, and write $C(s)$ for the corresponding $\nu$ multiplicity on $n-1$ sites. The scalar mean is a free invariant, so the centered multiplicity of type $\nu$ in $Y$ at that grade is $C(m-d)-C(m-d-1)$, with $C(-1)=0$. Summing over $a+1\le d\le m$ gives
$$
                        Z_n\le C(s_0)\le W_{n-1}(s_0)\le 2 W_L(s_0).            \tag{18}
$$
This cancels the sum of all scalar grades in the loss.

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

Place the extra factor at scalar exponent zero, raise every old scalar exponent by one, and append empty positions up to $n$. The extra factor is the only nonempty position at scalar exponent zero. This injects the bound into profiles with some $k\ge J$ at grade $s+u+v\le m+aH^3$. By (11), (14) and monotonicity even the polynomial sum over $j,v,u$ of these errors is $o(W_L(s_0))$. Summing the differences over $j$ in (19), write $g_v=m-b_0+v$ to obtain
$$
       T-S\ge\sum_{v=1}^{L+1}\big(A_v(g_v)-A_v(g_v-t)\big)
                            -(2+o(1)) W_L(s_0).                              \tag{20}
$$
This is the second cancellation.

## 8. A gap between the two largest exponents

For the high grades in (20), multiplication by $p_t=\sum_i x_i^t$ is injective in the spaces counted by $A_v$ by their realization on $\sum Y_i=0$. In any nonzero input consider the lexicographically largest ordered scalar monomial with nonzero coefficient there. Its exponent list is decreasing by symmetry. The leading monomial of the product increases its first exponent by $t$. Thus for $v\ge2$ the difference in (20) counts at least all dimensions supported on lists with gap strictly less than $t$ between their largest two scalar exponents. The other differences are nonnegative. A subspace supported on such lists meets the image only in zero.

Put
$$
                    s_1=s_0+\lfloor V/8\rfloor.
$$
Consider profiles at $W_L(s_1)$ with spread lists. At each fixed list (10) without the cap gives a gain of $\exp(c h)$ from $s_0$ to $s_1$. We may discard profiles with scalar gap exceeding $V/64$ even at the new grade. Indeed lower the uniquely largest exponent by $\lfloor V/128\rfloor$. It is still uniquely largest, so this is reversible on profiles and costs no multiplicity in (4). Apply (10) to return to $s_1$. The fraction lost is $O(\exp(-c' h))$. Also (7) shows that at $s_0$ the concentrated part is negligible by monotonicity. We thus retain at least
$$
                          \exp(c_1 h)\,W_L(s_0)                                \tag{21}
$$
dimensions for some $c_1>0$.

We now send these profiles into the spaces in (20). First delete all empty positions. Raise the scalar exponent by one at every remaining pure scalar position and at every position of $Y$ degree one. All sites now have degree at least two. Write $v-1$ for their number, $d_2$ for the number of sites with $Y$ degree at least two. We have $d_2\ge V-l$ by (6). Write $x'_1\ge x'_2\ge\cdots$ for the resulting scalar exponents. Their first gap is at most $V/64+1$. The budget to reach $g_v$ after adding one further site is
$$
           K=g_v-(s_1+v-1-d_2)=a+2-b_0+d_2-\lfloor V/8\rfloor .
$$
In particular $K\ge 3V/4$ for large $a$, since $b_0\le a+V/16$ and $l=o(V)$. The original pairs can be recovered from the shifted ones and $L$.

The new site will have a pure scalar exponent different from every other scalar exponent and above two. We call it the distinguished site. Once the new scalar multiset and this distinguished level are fixed, the remaining polynomial data embed into $A_v(g_v)$. Indeed at that multiset take one ordering, with symmetry required within each level. Eliminate the distinguished $Y$ vector by the coordinate sum as in Section 7. The other $Y$ variables are then independent, and the distinguished factor can be taken constant in $Y$. Distinct remaining pair profiles give a direct sum for this fixed choice. We will count the possible choices of the distinguished level separately.

**Small maximum.** Suppose $x'_1<V/8$. Replace the first exponent by $b'$ and give the new site exponent $a'$ so that
$$
             a'+b'=K+x'_1,\qquad 1\le a'-b'<t .
$$
Both are strictly above the previous maximum eventually, since $t=o(V)$. There are at least $t/3$ choices by parity. Splitting one position off its old symmetric group is allowed since it now has a unique scalar exponent. In the output the largest exponent identifies the distinguished site, and the next identifies the changed old site. The other $Y$ degrees, including the one at this changed site, give $d_2$. Hence $K$ and $x'_1$ are recovered. The total contribution of the inputs in this case, multiplied by $t/3$, is bounded by the sum of the dimensions with gap below $t$.

**Large maximum.** Suppose $x'_1\ge V/8$. Then $x'_2>V/10$ eventually. Choose a new exponent $I$ in $[V/40,V/20]$ absent from the old list, for the distinguished site. At most $O(m/V)=O(l)$ levels in this interval are occupied by the scalar sum, so there are at least $V/100$ choices. Replace the largest two old exponents by $a',b'$ with
$$
         a'+b'=x'_1+x'_2+K-I,\qquad 1\le a'-b'<t .
$$
Both are strictly larger than $x'_1$ and distinct, giving at least $t/3$ choices. Use a fixed rule for ordering ties. The two changed sites are separated and (4) gives an inclusion at every choice.

At a fixed output scalar multiset there are $O(l)$ possibilities for $I$, again by total scalar grade. Fix one. Given the remaining pairs, the first two output positions are recognized and $d_2$ is known. Thus the old first sum is known. The old gap in $[0,V/64+1]$ costs $O(V)$ records. The pairs, including the two $Y$ degrees attached in order, recover the whole input and the choices. For this fixed $I$ the bounds add over the remaining profiles by the elimination argument above. Thus the input dimension times $Vt/300$ is bounded by $O(lV)$ times the dimension with gap below $t$. This argument uses no independence across different choices of $I$ at the same output scalar multiset.

## 9. Conclusion

The two cases may overlap at the output. Adding the two upper bounds on the input, we obtain from (21)
$$
    \sum_{v=1}^{L+1}\big(A_v(g_v)-A_v(g_v-t)\big)
               \ \ge\ c_2(t/l)\exp(c_1 h)\, W_L(s_0).
$$
Here $t/l\sim h/H^{60}$, so the factor on the right tends to infinity since $h=Q^2$ and $\log H=Q$. Since $W_L(s_0)>0$ under failure, (20) is a contradiction. This proves Theorem 2 and hence Theorem 1.

**Limits.** The interval for the construction of (14) uses spare sites from the fixed relative gap. Also, when $P$ is bounded, the gain in (21) need not pay for the quotient $l/t$. The proof leaves the general comparison at linear degree ratios open, including the adjacent case.
