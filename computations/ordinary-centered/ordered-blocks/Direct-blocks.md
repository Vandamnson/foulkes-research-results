# A comparison using large site variables

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here. The [companion proof](Proof.md) uses a different width estimate. Sections 2, 3 and 8–10 below give the common framework. We use [One excess box, Sections A–D](../one-over/Proof.md), abbreviated OE.

## 1. The estimate

Write $b=a+g$ with $g\ge1$ and let $\lambda\vdash ab$ have length $a-m\ge2$ with $m\ge0$, padding by zeros to $a$ parts. Put
$$
 q=\lambda_2=a+s,\qquad s\ge2,\qquad H=s-1,\qquad W=m+1,\qquad
 e=\lambda_1-q .
$$
We compare the multiplicities of the Schur function $s_\lambda$ in two plethysms of complete symmetric functions. Choose an integer $J\ge2$ satisfying at least one of the conditions
$$
\begin{array}{ll}
 {\rm(i)}&\sum_{i=2}^{J+2}\lambda_i<(J+1)(a+1),\\
 {\rm(ii)}&a+1\text{ is odd},\qquad
            S=\sum_{i=2}^a(\lambda_i-a-1)_+<J,\\
 {\rm(iii)}&J\ge s+\sum_{i=2}^a(\lambda_i-a)_+.
\end{array}
$$
Thus (iii) is always available by increasing $J$. Define
$$
 \begin{gathered}
   M=WJ,\qquad D=H,\qquad u=4q/H,\qquad
   L=\lceil 32D\log_2 u\rceil,\qquad P=2L+48WH,\qquad E_0=MP.
 \end{gathered}
$$

**Theorem (proposed).** If
$$
               q\ge64(W+1)E_0,\qquad e\ge(m+g)a,                   \tag{1}
$$
then
$$
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
For fixed $m$ the first inequality in (1) follows from
$$
                       q/H\ge C_m J\log(2J)
$$
with a sufficiently large constant independent of $g$. This follows by monotonicity of $x/\log(4x)$ for $x\ge1$, since $\log(4CJ\log(2J))/\log(2J)$ grows at most logarithmically in $C$, uniformly in $J\ge2$. The second inequality can be replaced, at each fixed $m\ge0$, by $a\ge3P_{m+1}(g)$ for the polynomial of [Polynomial row thresholds](../fixed-rank-polynomials/Proof.md). Its degree and coefficients are not explicit here. Only this alternative uses the separate theorem. The hypothesis involving $e$ gives explicit conditions for varying $m$ and $g$. The width estimate implies $J+2<a$ and $m+2<a$.

The proof uses a family of polynomials on exterior site symbols. Their central factors occupy $w+1$ large sites. Other sites will be called satellites. Taking the small variables as parameters permits testing a large collection of polynomials by their gradients in the large variables alone. We prove regularity in the site counts needed for the comparison by applying the depth lemma twice, first on each suitable fiber and then over the ring of small variables.

## 2. Complement and source filtration

As in OE, Sections A–C, set
$$
 \rho=(q-\lambda_a,\ldots,q-\lambda_2),\qquad h=\max(0,s-g),\qquad
 \epsilon=\operatorname{sgn}^{q}.
$$
Then $|\rho|=as+e-ag$ and $\ell(\rho)<a$. The source uses $a$ sites of threshold $h$, ordinary label $\rho$ and character $\epsilon$. The target uses $a+g$ sites of threshold $s$, label $(q^g,\rho)$ and the same character. A threshold means that all site degrees are at least that value, and a simultaneous derivative dropping below threshold at the differentiated site is discarded. These are multiplicities in the joint kernel of the simultaneous derivatives. The complement calculation of OE applies since the upper cap $c$ on the original letters becomes a lower bound $q-c$. A nonpositive lower bound gives threshold zero, with the ordinary translation kernel.

Pass to the odd letters of OE, Section C, on a space $E$ of dimension $q$. This exact operation transposes the Schur labels. Write $\delta=(1^q)$, and denote transposition by a prime. The source type is $\rho'$ with last coordinate $m$. We will compare it to the intermediate joint kernel on $a+1$ sites of threshold $s$ and type $\rho'+\delta$. The full-site integration of OE, Section D, applies from there to the final target since the intermediate ordinary type has length below the site count. Indeed an invariant lifting to unrestricted sites is the image of the product of all $q$ odd derivatives on the threshold algebra, by multiplying by the exterior volume in the simultaneous direction before projecting. Integrating the preimage in the full symbol $g-1$ times and applying the same derivatives gives the required preimage with $g-1$ additional determinants.

Use the supercommutative algebra $A$ on symbols $u_I$ for $I\subseteq[q]$ of size at least $s$. Such a variable is one site with its exterior letters in increasing order, of parity $q+|I|$. Write $Z=u_{[q]}$, which is even, and $A^\circ$ for the subalgebra without $Z$. The odd derivatives $D_i$ delete letter $i$ with the exterior sign unless this drops the size below $s$, in which case they vanish. The derivatives anticommute, and $\partial_Z$ commutes with them. Write $H^0$ for the joint kernel. With the commuting cochain markers in the collected differential $\sum z_iD_i$, at site count $k$ and total letter degree $d$ including these markers,
$$
             H^p(A_k)=0 \quad\text{for }p\ge1,\quad d>ks+p .         \tag{2}
$$
This is the argument of OE, Section B, since only the last column in Koszul degree $k+p$ could contribute, and has degree at most $k(s-1)+k+p$. At zero sites the claim is immediate. Also, at $d>ks$ the ordinary labels in $H^0(A_k)$ have length at most $k-1$ for $k>0$.

Filter the source by its least number $j$ of sites of sizes $h,\ldots,H$, then by its greatest total degree on them at that count. Call these low sites markers. Contraction can only increase the count and at that count marker contraction decreases the second statistic. Thus the source is bounded above by the sum of the highest multiplicities at $\rho'$ in the marker space tensored with $H^0(A_{a-j})$. At $j=0$ this bound is supplied in the image of $\partial_Z$ on intermediate invariants by OE, since $\ell(\rho)<a$. All other outputs will be in its kernel. Enlarge the markers at a fixed positive count to allow all sizes $0,\ldots,H$ with the same site character. Write $\mathcal B_j$ for this space in the odd alphabet. In the symbol notation it is the space of products of $j$ low symbols. It has the full contraction action down to size zero.

We show $j\le J$ for every nonzero contribution before enlargement. The active surplus is at least $e-ag+j>0$. In ordinary letters a contributing marker label $\gamma$, of length at most $j$ by Pieri, satisfies
$$
               \gamma_i\ge \rho_{a-j-1+i}=q-\lambda_{j+2-i}
                   \qquad(1\le i\le j)
$$
by the Littlewood–Richardson rule, since the complementary skew diagram has no column longer than the active length bound $a-j-1$. Zero active sites cannot occur. Under (i) this excludes $j>J$ by summing and using $|\gamma|\le jH$. Under (ii) the site module $\mathbf S_\gamma\mathbb C^j$ twisted by $\det^{-H}$ must contain sign on the sum of nonpositive weights, since $q-H=a+1$ is odd. This module embeds in a product of $d_+=\sum_i(\gamma_i-H)_+$ ordinary and $d_-=\sum_i(H-\gamma_i)_+$ dual tensor factors by highest-weight addition. A nonpositive weight basis tensor uses no index absent from its dual factors. Hence two unused indices would annihilate its sign projection. Thus $j-1\le d_-\le S$, giving (ii). For (iii), in odd letters each marker omits at least one of the first $s$ letters, and
$$
                    as-\sum_{i\le s}\rho'_i=s+\sum_{i=2}^a(\lambda_i-a)_+.
$$
This proves the cutoff claim.

## 3. A list of generators

Use all ordered rooted trees with a positive level $w_i$ and count $j_i$ at each vertex, subject to
$$
             1\le j_i\le J,\qquad \sum_i w_i=w\le W .
$$
Put $j=\sum_i j_i$, so $j\le M$. A tree has marker space $\mathcal B_{j_1}\otimes\cdots\otimes\mathcal B_{j_v}$ in preorder, with its tensor product differential. Denote by $\mathcal T$ the direct sum of these spaces twisted by $(\det E)^w$. A generator for such a tree is an equivariant map $T$ from its summand to $A^\circ_{w+j}$. We use all homogeneous weight basis elements of this summand as individual generators. In positive marker count the level $w$ is determined by the last entry of a highest label, since the marker part has degree at most $jH<q$. The generator parity is the parity of the marker symbol product because $w$ determinant factors and $w$ extra symbols together do not affect it. The tree list reserves a separate copy for multiplying a single original marker group by any ordered list of previous generators, by attaching their trees as children at a new root.

For $j=1$ there is a single vertex for each $1\le w\le W$. On $w+1$ labelled exterior sites write
$$
       \omega_i=\sum_{t=1}^{w+1}(-1)^{t-1}
              e_{i,1}\cdots\widehat e_{i,t}\cdots e_{i,w+1},
       \qquad \bar e_i=(w+1)^{-1}\sum_t e_{i,t}.
$$
The map $Q_w$ on a marker $I$ uses
$$
               (-1)^{qw|I|}\left(\prod_{i\in I}\bar e_i\right)
                                            \prod_{i=1}^q\omega_i ,
$$
in increasing letter order, projected to threshold $s$ and site character. Each volume is killed by simultaneous contraction and the mean gives the original marker contraction. The symbol convention of OE, Section C, has common sign $(-1)^{q(n-1)}$ at site count $n$, so the displayed sign yields $D_i Q_w=Q_w D_i$ as maps on marker and site symbols. Selecting one full site leaves the corresponding expression on $w$ sites up to a nonzero scalar at $w>1$. Indeed every repeated letter fills all sites and each remaining letter omits exactly one site with the alternating sign. All choices of the full site reinforce, and the nonvanishing of the smaller map follows also from Section 5 below. The scalar after contraction normalization is independent of marker size by commutation of $\partial_Z$ and $D_i$. At $w=1$ the remaining site would have size below $s$. Thus normalize so that
$$
        \partial_Z Q_w=Q_{w-1},\quad Q_0=0,\qquad
        T_w=Q_w\big|_{Z=0},\qquad
        D_i T_w=T_wD_i-(D_iZ)T_{w-1}.                              \tag{3}
$$

## 4. Inserting the marker directly at two or more positions

Take $j\ge2$. Separate $w+1$ core sites, numbered $0,\ldots,w$, and $j-1$ satellites. Reserve one of the original root marker positions. Assign the other positions bijectively to the satellites by the following ordered groups, allowing empty groups.

* The first $4w$ groups are empty or singletons. Use $v-1$ of them, each with one position of a nonroot vertex, in preorder.
* The next group is a singleton with one further root position when there is just one vertex, and is otherwise empty.
* The last $w$ groups contain the remaining positions of the vertices in preorder.

Choose the $v-1$ occupied singleton positions to record the tree shape and its levels. This is possible since the number of choices is at most $4^{v-1}\binom{w-1}{v-1}$ by the parenthesis encoding for ordered trees and the composition count for the levels, whereas $\binom{4w}{v-1}\ge4^{v-1}\binom{w-1}{v-1}$. The group-size list now determines the entire tree including counts. The first nonempty group is a singleton. Call its satellite 1. Put $C=(w+1)(H+1)$, and for satellite $i$ in group $d$ set
$$
                   m_i=L+(H+2)d+\left\lceil C/2\right\rceil 1_{i\ne1},
       \qquad      l_i=2m_i+C\,1_{i=1}.
$$
Thus $l_i$ lies between $2L+2(H+2)d+C$ and one more than this number.

Use $w$ ordinary prefix rows $X$ on all sites. Write
$$
 \Delta=\det(1,X)_{\rm core},\qquad
 \Delta_{i,c}=\det(1,X)_{\rm core\ with\ column\ }c
                                      \ {\rm replaced\ by\ satellite\ }i ,
$$
where the first row is constant. Thus $\sum_c\Delta_{i,c}=\Delta$. Define
$$
  V_i=\sum_{c=0}^w\left(\Delta_{i,c}-\frac{\Delta}{w+1}\right)^2,\qquad
  N=q-\sum_i l_i,
$$
and take the prefix polynomial
$$
        F=\Delta^N\prod_{c=0}^w\Delta_{1,c}^{H+1}
                     \prod_i V_i^{m_i}.                          \tag{4}
$$
It has ordinary type $(q^w)$ and is translation invariant. The prefix itself is symmetric on the satellite groups because the exponents are constant there and the extra factor uses a singleton. It has character $\epsilon$ on the core because replacements permute with a common determinant sign and the total number of factors of prefix degree one in each row is $q$.

Evaluate (4) in the odd alphabet, obtaining a determinant of weight $w\delta$ on the letters. Take the original marker on labelled positions using its character in each vertex group, move the reserved position to the mean of the core and the others to their satellite positions. In exterior notation the reserved letter $e_i$ becomes $(w+1)^{-1}\sum_{c=0}^w e_{i,c}$. Place the odd evaluation of (4) on the left of the resulting marker in the product. Project to site character $\epsilon$ on all sites, discard sites below $s$, and pass to symbols. This is $T$.

The operation is understood using the conversion from labelled exterior tensors to symbols of OE, Section C, both on input and output. The labelled contraction sign from passing through the prefix is $(-1)^{wq}$, cancelling the change of the common sign for the additional $w$ sites. The marker substitution respects the simultaneous contractions. Thus
$$
                             D_iT=T D_i.                             \tag{5}
$$
In the symbol model a tensor product of the separate vertex groups has the same convention. Explicitly the labelled conversion on their concatenation contributes the ordinary product of the block conversions times the sign $(-1)^{q\sum_{a<b} n_b d_a}$ for block sizes $n_b$ and total letter degrees $d_a$. Using this concatenated conversion before insertion gives exactly the symbol tensor differential.

No output uses $Z$. Each core site is omitted in at least $H+1$ factors of (4), so even the reserved marker cannot make it full. On each satellite the degree is at most
$$
       l_i+H\le2L+42WH\le P .
$$
Also $N\ge q-E_0>0$, using $j\le M$ and $l_i\le P$. Degree bounds hold before and after odd evaluation, since these are operations on prescribed site degrees.

## 5. The selected terms

Call a variable large if its size is greater than $P$, and small otherwise. Each generator contains at most $w+1$ large variables. Its selected part consists of the terms with exactly this many large variables, all small variables polynomial, and either zero or one exterior large variable according to generator parity.

Here is the needed monomial assertion. For every nonzero weight vector in the abstract generators at fixed $w,j$, write its weight as $w\delta+\mu$ and call the support of $\mu$ special. It has cardinality $n\le jH$. The selected part of its image has a nonzero monomial satisfying both properties below.

1. For every core site $c$, at least $6E_0$ nonspecial letters occur precisely on the other $w$ core sites.
2. On each satellite $i$ of selected size $p_i$ we have $2L-D-3\le p_i\le P$. At least $p_i-D$ nonspecial letters occur precisely on this satellite and $w-1$ core sites.

At $j=1$ use the expansion in Section 3. Distribute the $q-n$ nonspecial omissions nearly equally on the $w+1$ sites, rounding down to even for the first $w$ and assigning the remainder to the last. Each count is at least $(q-H)/(w+1)-2>6E_0$. The core site sizes are therefore large, with parity $q$ except possibly the last. Each labelled choice is unique and reinforces under the character projection.

### 5.1. Reading a labelled marker

For $j\ge2$ choose the lexicographically largest nonzero group-size list in the vector, reading groups from last to first. For now work in just that list on labelled sites. Expand its markers in the exterior basis and choose a coefficient with maximal reserved degree. This coefficient prescribes the reserved set $I$ and a set $B_i$ at each satellite, of size $d_i\le H$. The coefficient is taken on labelled positions, using the faithful embedding of marker symbols into labelled tensors. The group-size list determines just one tree.

Test the odd output with exactly $B_i$ as the special letters on each satellite. A contributing old marker has satellite sets contained in these $B_i$. Since its total marker degree is fixed, maximality of the reserved degree forces equality at every satellite. The prescribed weight then determines its reserved set as well. Consequently every special letter in the prefix must occur only on the core. Each such letter occurs on $w$ core sites, or on all $w+1$ after multiplying by its reserved mean if it was in $I$.

We record the precise ordinary test for the remaining prefix. Expanding products of initial $w$-row minors defines the Cartan multiplication
$$
    \Phi:\ \bigotimes_{\ell=1}^q\bigwedge^w\mathbb C^{w+j}
                          \longrightarrow \mathbf S_{(q^w)}\mathbb C^{w+j}
$$
on the site space. In the exterior realization, grouping the odd variables by letter identifies weight $w\delta$ with the source of $\Phi$. Its determinant-isotypic part on letters is the unique copy of the target by exterior Cauchy, since the highest sum has multiplicity one. The odd evaluation of a prefix is therefore the adjoint $\Phi^*F$ up to a common nonzero scalar with the usual unitary pairings. Indeed both identifications commute with the general linear group on sites. Equivalently this tensor evaluates on $q$ equal decomposable $w$-covectors belonging to a row matrix $X$ as $F(X)$, after common normalization. We use real coordinate signs and linear evaluations here, or conjugate the test covectors in the Hermitian pairing.

For the $n$ special positions contract the tensor with the same $w$-covector $\chi$, supported on the core with the coefficients of the expansion of $\Delta$ along the row of ones. Thus its signed cofactor values are all ones. At a letter in $I$ this is, up to a common scalar and sign, precisely the core volume coefficient after wedging by its reserved mean. At the other special positions it is a linear combination of their allowed core tests. Reordering the labelled variables by letters gives only the signs of the exterior pairings, since each prefix letter occurs $w$ times and all old marker sets were fixed. We will subsequently fix one choice of the core subsets for the letters outside $I$ among these special positions.

### 5.2. A rank-one perturbation

Write $X^{(0)}$ for a $w$-row matrix on the core, zero on the satellites, with centered core columns affinely independent and all its signed cofactors equal to one. Such a matrix exists by scaling one row of any centered affine simplex. Thus its $w$-covector is $\chi$. Put
$$
 X=X^{(0)}+v r,\qquad
 r_c=1\ (c\text{ on the core}),\qquad r_i=z_i\ (i\text{ a satellite}),
$$
where $v$ is a real nonzero column. Every $w$-minor of $X$ is affine in the perturbation, since it has rank one. In particular the entire line of covectors
$$
                        \bigwedge^w X+t\chi
$$
is decomposable, as seen by using $(1+t)\bigwedge^w(X^{(0)}+v r/(1+t))$. Thus evaluation on $n$ copies of $\chi$ and $q-n$ copies of the covector of $X$ is the coefficient of $t^n$ in (4) on this line divided by $\binom qn$. This argument uses only decomposable points, so no unrestricted polarization of a polynomial on the Grassmannian is assumed.

On the line, $\Delta$ becomes $(w+1)(1+t)$ and $\Delta_{i,c}$ becomes
$$
                         1+t+\nu_c(z_i-1)
$$
for a fixed real nonzero vector $(\nu_c)$ of sum zero. Indeed replacement determinants give the barycentric coordinates times $\Delta$, and the direction $v$ gives a nonzero centered change of those coordinates. By choosing $v$ generically, all $\nu_c$ are nonzero, since the possible directions give every vector of sum zero. Thus $V_i$ becomes a positive constant times $(z_i-1)^2$.

Allow the direction $v$ to be rescaled by a parameter $u_0$. The coefficient of its highest possible power $u_0^{\sum_i l_i}$ in (4) on the line is a nonzero constant times
$$
                   (1+t)^N\prod_i(z_i-1)^{l_i}.
$$
Indeed the top powers in the replacement product give the nonzero scalar $\prod_c\nu_c^{H+1}$ up to the indicated satellite power. Since $N\ge q-E_0>n$, after taking the coefficient of $t^n$ the top term still contains the product with a nonzero scalar. For each $i$ choose independently
$$
               r_i'\in\{l_i-1,l_i\},\qquad r_i'+d_i\equiv q\bmod 2.  \tag{6}
$$
The chosen coefficient of $\prod_i z_i^{r_i'}$ is nonzero by the same top term.

This proves nonvanishing with the specified satellite sizes $p_i=r_i'+d_i$ and on proportional ordinary satellite columns. For each special letter outside $I$ choose now a specific core $w$-subset in the preceding test retaining this nonvanishing. The special degrees at all core sites are now fixed.

### 5.3. Choosing the core degrees

The ordinary polynomial obtained after those $n$ contractions and evaluation of the other $q-n$ positions on equal decomposable covectors is divisible by $\Delta^{q-n-E_0}$. We justify this even though the special-letter choices need no longer stay on the line just used.

Contraction of a single position by the covector of a core minor is, up to a nonzero common scalar, the alternating determinant differential in that minor's columns, taking one derivative in each prefix row. To see this, the remaining tensor is in the Cartan summand for $q-1$ positions. Indeed the highest-sum summand for $q$ factors lies in the tensor product of the first factor with the highest-sum summand for $q-1$, by the highest-weight vector and equivariance. The corresponding adjoint of multiplication by a minor is its determinant differential for the factorial pairing. The invariant pairings on these irreducibles differ only by scalars. The same applies to any linear combination of such covectors and to successive contractions. Thus at most $wn$ powers of $\Delta$ can be lost. In (4)
$$
 \sum_i l_i+(w-1)n\le j(2L+43WH)\le E_0
$$
by $n\le jH$. This proves the divisibility. All derivatives here are on core columns, and taking the satellite degrees from (6) preserves it.

Scale the core columns independently by variables $z_c$, leaving the constant row of ones unchanged. Use the proportional satellite columns already chosen, or take them generic within this condition. The resulting nonzero polynomial on core scalings has the form
$$
                   Q(z)\Delta(z)^{N_0},\qquad N_0=q-n-E_0 ,
$$
where $Q$ is homogeneous with individual degrees at most $E_0$. Indeed every core site has degree at most $q-n$ on the remaining ordinary tensor, and $\Delta$ has degree one at each core site. Use generic core columns so all complementary cofactors $\delta_c$ are nonzero. Factoring out $\prod_c z_c^{q-n}$ and writing $\zeta_c=1/z_c$ leaves
$$
                    R(\zeta)\left(\sum_c\delta_c\zeta_c\right)^{N_0},
 \qquad R(\zeta)=\prod_c\zeta_c^{E_0}Q(\zeta^{-1}).
$$
The degree $D'$ of $R$ is $E_0+\sum_i r_i'\le 2E_0$ by the total degree $w(q-n)$ on remaining letters.

For omissions $a_c$ of the nonspecial letters at the core sites, with sum $N_0+D'$, multiply the coefficient of $\zeta^{\mathbf a}$ by $\prod_c a_c!/(N_0!\prod_c\delta_c^{a_c})$. The result is the polynomial
$$
              \sum_{|\nu|=D'}R_\nu\delta^{-\nu}
                               \prod_c(a_c)_{\underline{\nu_c}}
$$
in falling factorials. Its restriction to this affine sum is nonzero, since otherwise the whole polynomial being expanded would vanish. For each of the first $w$ sites choose a grid of $D'+1$ consecutive integers of the required parity starting just at or above $8E_0$. The required parity makes the total degree there, including the fixed special occurrences, congruent to $q$. The last omission is determined by the sum and is at least $8E_0$, since
$$
              (W+1)(8E_0+2D'+2)+E_0+n<q.
$$
Grid interpolation supplies a nonzero coefficient. Each omission is at most $q-n+E_0-8wE_0\le q-n-7E_0$, so the core sites are large, with at most one exterior site.

Every ordinary minor using two satellites vanishes on the chosen proportional columns. Expanding the actual Cartan tensor on the remaining letters, the nonzero coefficient therefore has a term in which every nonspecial letter uses at most one satellite. In particular $r_i'=p_i-d_i$ letters use satellite $i$ and $w-1$ core sites. For each core site at least $8E_0-\sum_i r_i'\ge7E_0$ ordinary omissions use only core sites. This gives the two desired properties at the labelled profile.

Finally the profile survives the site projection. Only the core can supply degrees above $P$. Within the satellites each $p_i$ from group $d$ is at least $2L+2(H+2)d+C-1$, strictly above the maximum degree $2L+2(H+2)(d-1)+C+1+H$ at all lower groups. Hence a contributing group list must have at least as many members of the last group as the selected list and therefore equally many by maximality. Continue down the group indices. Within the same list only permutations preserving the groups and core are possible, and their character was already imposed. Site symbols thus add the labelled coefficients with the matching signs. Every resulting satellite degree is above the threshold. This proves the assertion of Section 5 in all weights.

## 6. The small variables

Let $N_*$ denote the dimension of the entire generator space. We have
$$
        N_*\le WM(8J)^W (H+1)^M\binom qH^M,\qquad
        8(N_*+a+3)\le 2^{E_0}.                                      \tag{7}
$$
For fixed $w,j$, level compositions and ordered trees cost at most $2^{w-1}4^{w-1}$ and choices of counts at most $J^w$. There are at most $M$ labelled positions, each an exterior power of degree at most $H<q/2$. This gives the first estimate. Since $W\le M\le q/H$, $\log_2(H+1)\le H$ and $\binom qH\le(3q/H)^H$, the base-two logarithm of the bound is at most $10MH\log_2u$. Also $\log_2 q\le H+\log_2 u$ and $E_0\ge64MD\log_2u$, proving (7).

Choose $3M$ disjoint blocks of letters of size $16P$ each. This is possible since $48MP=48E_0<q$. In each block prepare the following subsets, called words. For every satellite size $p$ in $[2L-D-3,P]$ of parity $q$, every set $B$ of $D$ letters of the whole alphabet, and every forbidden set $F$ of at most $D$ letters in the block, choose $a+2$ different words $C$ of size $p-D$ avoiding $F$ and $B$. Require for any two different choices in the same block that
$$
                          |C\setminus C'|>2D,\qquad |C'\setminus C|>2D. \tag{8}
$$
It suffices to use $F$ containing the intersection of $B$ with the block, though this is unnecessary.

Here is a counting proof of existence. The number of words required in a block is at most
$$
              (q+1)^2\binom qD\binom{q+D}D\le u^{8D}.
$$
For the last inequality use $\binom{q+D}D\le (3(q+D)/D)^D$, $D\ge H$, $D<q$, $u=4q/H>8$, and $\log_2(q+1)\le 2H+\log_2 u$. Choose each new word uniformly without replacement within that word from the permitted letters, of which at least $14P$ remain. For an earlier word $C$ the probability that $|C\setminus C'|\le2D$ is at most $2^{|C|}14^{-(|C|-2D)}$ by testing subsets of $C$. The opposite failure has the analogous bound with $|C'|$ using specified draw positions for the new word. Both are at most $2^{-L}$ since the word lengths are at least $2L-2D-3$. The union bound is below one, so greedy selection works.

Specialize the small polynomial variables to zero except those labelled by $C\cup B$ for the designated choices. All retained coordinates are distinct by (8), since a word in a variable belonging to another word would be covered except for at most $D$ letters, and different blocks are disjoint. Give the retained variables arbitrary values subject to requiring a nonzero option among the $a+2$ coordinates for each triple $(p,B,F)$ and block. The excluded locus in this linear subspace has codimension at least $a+2$.

The following elementary property is the reason for using this specialization. Suppose $k$ words in distinct blocks were selected, each disjoint from all $k$ corresponding data sets $B_i$ of size $D$. If at most $k$ retained variables cover their union, then they are exactly the corresponding $k$ variables, with no repetitions. To prove this, discard one copy of each correctly matched variable and its word. This does not help cover any unmatched word. If $l>0$ words remain, there are at most $l$ variables. In at least $l/2$ of their blocks at most one remaining variable has its word in the block. By (8) that leaves more than $2D$ letters of the required word in each such block uncovered by all remaining words. The remaining data sets cover at most $lD$ letters, a contradiction.

## 7. The rank on the large variables

For an even generator take the gradient of its selected part with respect to the large polynomial variables. For an odd generator take its coefficient row in the exterior large variables. After fixing the small variables these are two matrices of homogeneous polynomials in the large polynomial variables, with every row at level $w$ homogeneous of degree $w$.

Fix the small variables at any of the points constructed in Section 6. For any nonzero constant combination of rows at fixed $w$ and parity, the common-zero codimension of its entries is at least $2^{E_0}$. To see this, select the largest $j$ in the combination, then any one nonzero weight component at this $j$. Use the monomial of Section 5 for this component. For satellite $i$ separate off $p_i-D$ of its designated nonspecial letters, retaining the other $D$ letters as its data $B_i$. These separated letters are disjoint from all the data since they do not occur on any other satellite.

The union of all data with the support $U$ of the marker weight has cardinality at most $(j-1)D+jH<2MD$. Thus among our $3M$ blocks at least $M$ intersect this union in at most $D$ letters. Assign distinct such blocks to the satellites. Use the intersection as $F$ and choose a word $C_i$ with nonzero variable for each satellite size and data. By a permutation outside $U$ fixing all data letters, move its separated letters to $C_i$ at every satellite. This simultaneous permutation exists because the sets on each side are disjoint, the sizes agree and all are outside the fixed set. The permutation acts by its determinant to the power $w$ on the whole chosen weight vector, since the marker uses only $U$. The resulting monomial thus has nonzero coefficient. Each satellite now uses a specified polynomial variable with nonzero value.

The core letters used in the first incidence property in Section 5 are disjoint from all satellite letters. At every core site reserve $2E_0$ of its nonspecial omitted letters as fixed anchors and a further $E_0$ as variable letters, one for each of $E_0$ bits. For each binary word of length $E_0$, cyclically permute the $w+1$ letters for each bit set to one across the omission positions of the $w+1$ core sites. The resulting monomial has nonzero coefficient, since these permutations fix the marker support and the satellites. A fixed anchor distinguishes each core site, and its pattern on the bits distinguishes every binary word.

Distinguish one core, the exterior one if present. Restrict the large polynomial variables to just the variables at the other $w$ core sites obtained in all these binary choices. In the coordinate belonging to the distinguished variable at word $v$, the combination then gives exactly a nonzero scalar times the product of the $w$ other variables at word $v$. We justify the assertion including all weights and all other marker counts in the combination.

Count the distinguished variable as present once. A potential product has $w+1$ core variables. If two use the same core position, all its $2E_0$ fixed anchors occur less than $w$ times on the core. At most $(j-1)P<E_0$ small letters are available, so the determinant weight at each anchor cannot be reached. Thus each core position occurs once. Every letter in $C_i$ therefore occurs exactly $w-1$ times on the core, independently of the bit choices. Since every possible weight is at least $w\delta$, the small variables must cover all those words. By Section 6 this forces exactly the designated variables, hence also exactly $j-1$ satellites. They use none of the bit letters. On each bit the $w+1$ core positions omit that set of $w+1$ letters according either to the identity or to the cycle, independently at each position. The requirement of at least $w$ copies of each letter forces the omissions to be a permutation. Since the cycle is a single cycle, either every site or no site uses the cycle. The distinguished variable fixes that choice. Consequently the entire product is prescribed, so its weight is fixed as well. Its nonzero coefficient at the chosen weight survives, multiplied by the nonzero values of the small variables. This proves the asserted formula.

The products in the displayed coordinate restriction use disjoint variables across binary words, so their common-zero codimension is $2^{E_0}$. Homogeneity and the dimension inequality for linear sections prove this lower bound on the whole space of large polynomial variables.

Let the small polynomial variables now vary in their full affine space. For each fixed $w$ and parity, the locus where some constant row combination with nonzero parameter has smaller common-zero codimension in the large variables is closed. Indeed dimensions of projective zero sets of the homogeneous entries are upper semicontinuous, and projection away from the projective parameter is proper. The locus is conical, since scaling the small variables by a common nonzero scalar rescales each row by a nonzero scalar, its small degree being $j-1$. It has codimension greater than $a+1$ since its intersection with the linear specialization of Section 6 does. This applies to the union over $w$ and parity as well.

At any remaining small point a combination involving several $w$ has the same codimension bound, by taking the highest $w$ part. Indeed any positive-dimensional component of the common zero locus has projective closure meeting the hyperplane at infinity in codimension one there within the component. That intersection is contained in the homogeneous zero locus of the highest parts. Thus after allowing for the projective choice of row parameter, each of the two matrices on the large polynomial variables has full row rank outside a set of codimension at least $2^{E_0}-N_*+1>2N_*+a+2$ by (7).

## 8. Koszul exactness through the required degrees

We prove exactness in positive homological degree through site count $a+1$ of the super Koszul complex on every subset of the generators in the full algebra $A^\circ$. Give each Koszul marker the site count of its generator. Use, in order, the three following bounded filtrations at each site count.

1. Count large variables, counting a marker at level $w$ as $w+1$ large variables. The differential cannot increase that number, since each generator has at most $w+1$ large variables. Retain its term with $w+1$.
2. Count exterior small variables, assigning zero to each marker. This number cannot decrease. Retain terms using only polynomial small variables.
3. Count exterior large variables plus the number of odd-generator markers. This cannot decrease and retaining the same number gives the selected parts of Section 5.

These successive filtrations give a complex whose differential is multiplication by the selected parts with the super Koszul signs. Exterior small variables factor out with zero differential there. It suffices to prove exactness through large-variable count $a+1$, with a marker at level $w$ still counted as $w+1$. The original site bound implies this count bound.

First fix the small polynomial variables at any point off the bad locus in Section 7. In the large polynomial variables, by the height theorem no component of the zero locus of any subset of the even selected polynomials can be contained in the exceptional locus of gradients. Thus the equations of every subset have the expected codimension by the Jacobian criterion. In this polynomial ring the even equations form a regular sequence in any order, and their quotient is Cohen–Macaulay by the [dimension criterion](https://stacks.math.columbia.edu/tag/02JN) applied at the primes containing the relevant equations. In that quotient each subset of the odd coefficient rows has full rank off a set of codimension greater than $a+1$. After taking the even Koszul homology, the remaining wedge complex at fixed exterior large count plus odd-marker count $d\le (a+1)$ is free over the even quotient and has length at most $d$. Off the rank failure locus the vectors extend locally to a basis and the complex is exact in positive degree. The [acyclicity lemma](https://stacks.math.columbia.edu/tag/00N0) extends this to the whole quotient by localization at a prime minimal among positive homology supports, as detailed for the second application below. This proves exactness on the chosen fiber in every allowed large-variable count.

We apply the depth argument once more. At a fixed large-variable count $n\le (a+1)$, the whole selected complex, before taking any homology, is finite free over the small polynomial ring. Indeed the number of markers and large variables is bounded by $n$, and every term of the selected differential preserves this count. Its length is at most $n$. Off the bad small locus it is exact in positive degree by the preceding fiber argument. To justify passage from fibers to local rings, at each such closed point split the injective top matrix using a maximal minor invertible there. Remove the resulting contractible summand and repeat downward. This proves localized exactness, so any positive homology is supported on the bad locus. Since the bad locus has codimension greater than $a+1$ in the polynomial ring, localize at a prime minimal in the union of positive homology supports if nonempty. The local ring has depth greater than the complex length, and the positive homology modules there have finite length. Starting at the top, a finite-length kernel in a positive-depth module is zero. Removing the injected module decreases the depth available at the next term by at most one, so descending gives the same conclusion at every positive degree. This contradiction proves positive-degree exactness.

Restore the small polynomial grading, with markers of small degree $j-1$ in the selected complex, and reattach the exterior small variables. Exactness on each homogeneous piece follows, and the bounded filtrations now prove exactness of the original complex through site count $a+1$.

Let $\mathcal I$ denote the ideal of all generators and $\overline A=A^\circ/\mathcal I$. Order the generators by level, then by total marker degree, taking homogeneous weight bases and any order within each step. Every initial ideal is derivative stable by (3) and (5), since a generator is invariant modulo its predecessors.

In the quotient by its predecessors, multiplication by a generator is injective if even and has kernel its own image if odd, for outputs through $a+1$ sites. Indeed a relation for the last coefficient is a degree-one Koszul cycle and thus a boundary. In the last coefficient the terms from this boundary are in the predecessor ideal, together with an additional multiple of the last generator permitted precisely for an odd generator, by the square of its commuting Koszul marker. The converse follows from the odd square being zero. The resulting short exact sequences give the Hilbert series of $A^\circ$ through this site count as the product of the series of $\overline A$ and the free supercommutative series of the abstract generators. The natural equivariant multiplication map to the associated graded for powers of the ideal is surjective, so this series identity gives
$$
          \operatorname{gr}_{\mathcal I} A^\circ
                      \simeq \operatorname{Sym}_{\rm sup}(\mathcal T)
                                       \otimes\overline A              \tag{9}
$$
through $a+1$ sites.

## 9. Lifting joint kernels

Let $\mu$ now denote the last-letter weight and $d$ the total letter degree, including cochain markers. For $A^\circ$ and its quotient by each initial generator list, at $k\le a+1$ sites we have
$$
           H^p=0\qquad(p\ge1,\quad d-ks>\mu a+p).                    \tag{10}
$$
The map on $H^0$ at each quotient step is onto when $d-ks>\mu a$.

For $A^\circ$ use the exact sequence
$$
       0\longrightarrow A^\circ_k\longrightarrow A_k
         \xrightarrow{\partial_Z}\det E\otimes A_{k-1}
                         \longrightarrow0,
$$
with zero right term at $k=0$. The right term after removing the determinant has surplus $d-ks-a$ and last-letter count $\mu-1$, and is zero if $\mu=0$. At $p>1$ use (2) in degree $p$ on the middle and $p-1$ on the right. At $p=1$ the positive surplus on the right ensures surjectivity on invariants by the length bound and full-site integration of Section 2. At zero shifted sites that positive surplus gives no invariants. This proves (10) for $A^\circ$.

At a quotient step $B\to B/(T)$ the kernel by Section 8 is a shift of $B$ for even $T$ and a shift of $B/(T)$ for odd $T$. Multiplication is a map of derivative complexes up to the parity sign since $T$ is invariant modulo its predecessors. A generator of level $w$ and marker count $j$ contributes $w+j$ sites, degree $\Delta_T\le wq+jH$ and last-letter count $\eta\ge w$. Hence
$$
          d-\Delta_T-(k-w-j)s\ge d-ks-wa+j .
$$
The bound in (10), also allowing $p=0$ for the surjectivity claim, implies the bound at $p+1$ for the shifted kernel, since $j\ge1$ and its last-letter count is $\mu-\eta$. Induct first on site count, then on the length of the ordered list. The long exact sequence gives both statements. The full quotient is equivariant, so the lifting statement to $A^\circ$ from $\overline A$ holds at highest types also with auxiliary marker factors whenever the weight inequalities hold on the needed components. One first lifts the relevant weights and then takes highest sections by complete reducibility.

## 10. Recovering the source

### 10.1. Markers on two or more positions

For a tree with $j\ge2$ take any highest input of type
$$
                      \sigma_w=\rho'-(w-1)\delta
$$
in its untwisted marker tensor times $H^0(\overline A_k)$, with $k=a+1-w-j$. We need only cases $k\ge0$. The coefficient degree $d$ before any primitive satisfies
$$
       d-ks\ge e-ag-(w-1)a+j\ge(W-w)a+j>\mu a ,
                  \qquad \mu\le W-w.                                 \tag{11}
$$
Lift it to coefficients in $H^0(A^\circ_k)$ by Section 9. Complete the result to a combined invariant $f$ by solving downward in total marker degree, using the full marker derivatives. Specifically at each step solve for the active contraction equal to the negative of the marker contraction of the previous term, with tensor-product signs. The family is closed by anticommutation. With one additional cochain marker the active degree has increased by at least one and the last-letter count stays at most $W-w$, so (10) gives the required primitive. Choose highest solutions and linear sections. The procedure ends in degree zero.

Apply the insertion $T$ to the marker factor and multiply by the active coefficient, using (5). This gives a joint invariant in $A^\circ_{a+1}$ of type $\rho'+\delta$. Its class of ideal degree one in (9) recovers the original input at its own generator and marker degree, plus terms of strictly lower marker degree. Consequently all these inputs are supplied independently, taking the highest original degree first. Different tree copies have distinct generator coordinates.

### 10.2. The single marker

Take the bound of Section 2 before enlarging, with one marker and active coefficients in $H^0(A_{a-1})$. Complete a highest input to a combined invariant $f$ as before, now using (2) on the full algebra. This works since its initial coefficient surplus is at least $e-ag+1>0$. Use
$$
              \sum_{\ell=0}^{m}(-1)^\ell
                               Q_{1+\ell}[\partial_Z^\ell f],         \tag{12}
$$
where brackets denote insertion on the marker followed by multiplication by the coefficient. Each term is invariant, with the required sites and weight. Its full derivative telescopes to zero by (3) and $\partial_Z^{m+1}f=0$, the latter following from the last-letter count. Thus (12) can be read in $A^\circ$ by setting $Z=0$.

At each initial marker degree, the coordinates of (9) in ideal degree one at that marker degree recover all the coefficients of the original input in powers $Z^\ell$ modulo $\mathcal I$, up to nonzero signed factorials, at the generators $T_{1+\ell}$ of Section 3. Take a complement to the common kernel of this recovery at each initial degree. These outputs are independent in descending degree. They are independent of Section 10.1 since the latter uses different generators.

### 10.3. Products in the coefficient ideal

For each original bound with $j_0\ge2$ filter the active coefficients by highest power $Z^{w_0-1}$. The leading coefficient is invariant on $A^\circ$ because differentiation cannot increase the power, and $w_0\le W$ by last-letter weight. Its image in $\overline A$ was supplied by Section 10.1 for the tree with just its root of count $j_0$ and level $w_0$. The remaining upper bound uses coefficients in $\mathcal I$. Apply the same filtration to the residual single-marker input of Section 10.2, whose every coefficient in powers of $Z$ lies in $\mathcal I$.

Filter each such bound by least ideal degree $p\ge1$ in the coefficients and use (9). The leading piece has $p$ generator factors with a coefficient in $\overline A$. Within it take the greatest sum of generator levels and then the greatest total marker degree on those factors. Differentiation of a generator decreases these ordered values, by (3) and (5), while differentiation on the coefficient preserves them. Thus the leading coefficient in $\overline A$ is invariant. After stripping the generator determinants the resulting type is
$$
     \sigma_w,\qquad
       w=w_0+\sum_{\nu=1}^p w_\nu\le W,\qquad
       j=j_0+\sum_{\nu=1}^p j_\nu\ge2,
$$
again by the last-letter count. The remaining site count is $a+1-w-j$. The graded symmetric product of the generator factors is a summand of their ordered tensor products. Every such ordered product of marker spaces occurs as a separate tree copy by attaching the contributing trees in order at a new root of level $w_0$ and count $j_0$. The original root and all children are recoverable from this tree. Different marker-degree and weight components use the corresponding direct summands of the marker spaces. Hence the outputs of Section 10.1 for these larger trees supply every remaining upper bound independently.

These positive-marker outputs are all in $\ker\partial_Z$ on intermediate invariants. The original zero-marker bound was supplied in its image. Rank–nullity and the final integration of Section 2 now prove the theorem.

For the variant without the first-row hypothesis, if $e<(m+g)a$ write $D_0=\sum_{i=2}^a(a+1-\lambda_i)_+$. Then $D_0=e+H+S-a(g-1)$. Removing the $m$ zero rows leaves less than $a-m+H+S$. Under each of (i)–(iii), $S\le JH$. For (i) the prefix contains at most $J$ positive excesses and the subsequent rows are at most $a$. Consequently
$$
          \lambda_{a-m-1}\ge a+1-\frac{a-m+H+S}{2}>a/3
$$
by (1), counting the two smallest positive rows. Thus $a\ge3P_{m+1}(g)$ suffices at fixed $m\ge0$ by [Polynomial row thresholds, Theorem A](../fixed-rank-polynomials/Proof.md#the-result). $\square$

## 11. Finite checks

The [Cartan calculation](Cartan-check.py) computes the alternating determinant differentials directly, using the factorial-pairing normalization, and compares them with the rank-one line in Section 5.2 in [50 small instances](Cartan-check.txt). The [counting checks](Direct-blocks-check.py) test the small-variable coverage implication, the binary core choices and the parameter arithmetic at selected powers of two. See [the recorded counts](Direct-blocks-check.txt). These tests concern individual steps and do not verify the theorem over the infinite parameter range.
