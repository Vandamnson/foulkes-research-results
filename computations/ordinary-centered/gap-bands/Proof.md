# A fixed proportion of the heights at every gap

Research draft, 27 December 2026. Work over a field of characteristic zero, extending scalars to the complex numbers. Byline left blank. Independent mathematical review and formal verification are pending.

## 1. Statement

Use integers $b\ge a\ge2$ and a partition $\lambda$ of $ab$. Set
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
 h=\ell(\lambda),\quad \mu=(\lambda_2,\lambda_3,\ldots),\qquad
 d=|\mu|,\quad m=\mu_1,\quad H=a-h+2 .
 \end{gathered}
$$
Use zero parts for padding. The diagonal gives equality, $h>a$ gives $S=0$ by Pieri, and $m\le a$ gives the comparison as recalled below. Assume henceforth $b>a$ and $h\le a<m$.

**Theorem.** Let
$$
 c=\lfloor a/8\rfloor,\qquad
 P=\max\left\{r\ge0:r(c+1)\le\sum_{s\le r}\mu_s\right\}.
$$
Then for every gap $b-a$,
$$
                 \boxed{\quad 2^{120}P\le a,\quad 2^{50} H\le a
                          \quad\Longrightarrow\quad S\le T .\quad}            \tag{1}
$$
In particular the two tests
$$
                          2^{123}d\le a^2,\qquad 2^{50}H\le a                  \tag{2}
$$
suffice, since $P\le d/(c+1)$. There is no separate upper bound on the second row.

The constants are conservative. The [preceding all-gap bound](../all-gap-tail/Proof.md) allows a much larger area when $H$ is sufficiently small. Here both the height defect and the tail area may be fixed positive fractions of $a$ and $a^2$ respectively, even as $a$ tends to infinity. Section 10 gives a family with positive source and strict comparison. The unrestricted conjecture remains open in this work.

### 1.1. How the two counts fit together

A site is a vector argument. Suppose one removes an unoccupied degree level with exactly $k$ sites above it, lowering every one of those sites by one. This frees exactly $k$ letters. Recording the starting degrees when many levels are removed costs dimension. We sort the levels according to $F\le k<2F$ for powers $F$ of two. If $u$ levels were removed from this group and $D$ remain, undoing the move costs at most
$$
                                (1+u/D)^F
$$
after averaging over the deletions. We arrange $D>0$ wherever $u>0$.

For the same group we add pairs of low sites. Their larger degrees are chosen from a set of $512F$ possibilities. Old sites can already have those degrees. A weight for each choice, given by a product of binomial coefficients, still gives growth with a power of $1+u/D$. The exponent can be made larger than $F$. This requires a bound on how many of the old sites can interfere. We measure that bound separately in each set of degrees, using the number of rows in its own Schur decomposition. The sum of the local losses is bounded by the height defect. We choose the levels to remove using this sum.

One more set of degrees pays for the varying number of occupied input sites. It is chosen from a family of disjoint intervals. Finally, a donor of letters can split into two distinct output degrees. Once the insertions are identified, one of these degrees determines the other. This provides room for the transfer without having to count both degrees as independent pieces of information in the reverse direction.

## 2. The multiplicity spaces

Keep $\mu$ fixed and put
$$
 f(n,t)=[s_{(nt-d,\mu)}]h_n[h_t],\qquad
 K_i=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
$$
Invalid labels are zero. Under (1) we will prove the stronger conclusion $C_i\le K_i/2$ for $a<i\le m$. Both increments are nonnegative and $C_i=0$ for $i>m$. Thus $T-S=\sum_{a<i\le b}(K_i-C_i)$ also gives the reduction for $m\le a$.

Take a letter space $V$ of dimension at least $\ell(\mu)$, write $V_v=\operatorname{Sym}^v V$ and use juxtaposition for tensor products. A multiset $\omega$ has length $\ell(\omega)$, sum $|\omega|$ and counts $n_v(\omega)$. Put
$$
 W_\omega=\bigotimes_v\operatorname{Sym}^{n_v(\omega)} V_v,\qquad
 Q_{q,c}=\operatorname{Sym}^q\left(\bigoplus_{v=1}^c V_v\right).
$$
A bracket $[f]$ is the generator linear in a one-site polynomial. The joint kernel $L_{q,c}$ uses simultaneous differentiation inside brackets by the product rule with $[1]=0$. Filter by the multiset of degrees in lexicographic order of counts from $c$ down to one. The leading grade $L_{q,c}(\omega)$ embeds in $W_\omega$. A site is called linear when its degree is one.

We use the [increment formulas](../degree-shift/Comparison.md#3-what-the-increments-count) in the form of [Height and gap, Section 2](../height-and-gaps/Proof.md#2-two-increments-and-their-grades). We recall their exact scope. Homogenizing with an additional initial letter identifies $f(n,t)$ with the type $\mu$ multiplicity in the translation invariants on $n$ symmetric sites of cap $t$, allowing constant brackets. Multiplication by a constant bracket and inclusion at a larger cap give the two monotonicities. Extracting the coefficient of degree $i$ in a specified site bounds the cap increment by the contribution with this site separated and the other sites translation invariant. Pieri gives the vanishing above $m$.

Under (1) we have $a\ge 2^{120}$ since $P\ge1$. The first failed prefix gives
$$
 d+m\le 2m+(a-2)\left(c+1-\frac{m-c-1}{P}\right)\le ac .
$$
Indeed the average after the first row of $\mu$ is at most the average of its next $P$ rows with padding to length $a-1$. For the last inequality use $(a-2)/P\ge 8$ and $m>a$. Thus the lifting hypothesis at $c$ holds.

For $a<i\le m$ the upper bound for $C_i$ is the sum of the type $\mu$ multiplicities in
$$
 V_i W_\alpha L_{q,c}(\omega),\quad c<v\le i\ (v\in\alpha),\qquad
                   j=1+r+q\le a,\qquad r=\ell(\alpha) .                      \tag{3}
$$
The exact value of $K_i$ is the sum in
$$
                 W_\beta L_{i-\ell(\beta),c}(\omega'),\quad
                                 c<v\le a\ (v\in\beta).                        \tag{4}
$$
In (3) the remaining arguments have been filtered by occupied support and total degree above $c$. In (4) first-letter alternation on positive sites separates the degrees above $c$, and the lifting inequality for the residual type follows from $d+m\le ac$. The last low filtration in both formulas just takes leading grades. No assertion about the image of the canonical map is involved.

Put $g=i-a$, $z=i-j$. On nonzero inputs and outputs,
$$
      r+1,\ \ell(\beta)\le P,\qquad h\le j\le a,\qquad
                          n_1(\omega)\le H .                                 \tag{5}
$$
The high counts follow by multiplying the high factors first and applying horizontal Pieri. Initially $j\ge h-1$ by the number of factors, so $q\ge h-1-P\ge2$. A type in $L_{q,c}$ has length at most $q-1$ by the [lifting and length bound](../three-row-sum/Proof.md#21-lifting-through-a-quotient). Hence $j\ge h$. All linear brackets contribute a single symmetric power, giving the last inequality. Also the combined degree of the high sites in (3) is at most
$$
                  \sum_{v=1}^P\mu_v<(P+1)(c+1).                              \tag{6}
$$

For any collection of disjoint sets of low degrees, called bands, split the corresponding factors of $W_\omega$ into Schur types. If a band $B$ contains $n_B$ brackets and its type has length $r_B$, put $p_B=n_B-r_B$. Empty bands have $p_B=0$. In every simultaneous component contributing to type $\mu$,
$$
                         \sum_B p_B\le j-h+1\le H .                           \tag{7}
$$
Indeed the $n_B$ positions now contribute at most $r_B$ rows in the tensor product. We work throughout on highest spaces of type $\mu$. Projection of a subspace onto a collection of these components means its image under the indicated isotypic projections. We do not require the components separately to belong to the joint kernel.

## 3. Transferring from one symmetric power

### 3.1. Leading terms

Use a separate symmetric donor in letters $u$. Define
$$
       Z_v=\frac1v\sum_{|\rho|=v}\frac{v!}{\rho!}
                           [X^\rho]\partial_u^\rho,\qquad v\ge1 .
$$
For each odd $v\ge3$ use the operator
$$
                 \sum_{j=0}^{v-1}(-1)^j\binom{v-1}{j}Z_{v-j}Z_{1+j}.
$$
It commutes with the simultaneous derivatives in the brackets and has leading term $2Z_v Z_1$, by [Height and gap, Section 3](../height-and-gaps/Proof.md#3-inserting-low-degrees). We also use $Z_1$ alone. Thus a multiset $\tau$ of odd peaks and $e$ extra linear insertions give a map whose leading operator, up to a nonzero scalar, is
$$
                        Z^\tau Z_1^{\ell(\tau)+e}.                            \tag{8}
$$
Here $Z^\tau$ denotes the product over the multiset. Profile order respects addition. Whenever this operator injects on the ambient input grade, it therefore takes the leading grade of the actual kernel into the indicated leading grade of the new kernel. In (8) the number of new sites is $b'=2\ell(\tau)+e$ and the extra degree beyond one letter per new site is $B'=\sum_{v\in\tau}(v-1)$.

### 3.2. Coordinates and polarizing a donor

We give details on the use of the [Veronese decomposition, Sections 2 and 3](../veronese-transfer/Comparison.md#2-a-scalar-matrix-controls-the-vector-maps), including a property needed for the split into two marked degrees. Declare the bands used in this step and degree one active, and let $\theta$ be their profile. All other factors are spectators. Work at fixed total degree of the donor and the active brackets. In $V_X W_\theta$ use the independent coordinates
$$
                  Z^{\theta-\gamma}s_\gamma(B_\gamma),\qquad
                   \gamma\subseteq\theta,\quad \ell(\gamma)\le c ,            \tag{9}
$$
whenever $X\ge c$. They exhaust the space for $\ell(\theta)\le c$. Here, writing $M_v$ for the kernel bundle of the evaluation of degree $v$ forms on projective space of lines in $V$, the coordinate module is
$$
 B_\gamma=H^0\left(\bigotimes_v\operatorname{Sym}^{n_v(\gamma)}M_v
                  \ (t)\right)^*,\qquad t=X+|\theta-\gamma|.
$$
The twist applies to the whole tensor product. There is an equivariant quotient $V_t W_\gamma\to B_\gamma$ with chosen section $s_\gamma$. In particular (9) uses the same coordinates under any extra $Z$ insertions at fixed total. Arbitrary spectators can be tensored throughout.

To recall the justification, filter the dual by factors vanishing on the donor line. The piece with kernel profile $\gamma$ takes sections of the displayed bundle. The sections at twist $t\ge\ell(\gamma)$ are generated by those at twist $\ell(\gamma)$ times polynomial forms. This follows by tensoring the linear resolutions of the evaluation kernels, using $H^j(\mathcal O(t-\ell(\gamma)-j))=0$ for $j>0$, and taking symmetric summands in characteristic zero. When $X\ge\ell(\gamma)$, factor the polynomial multipliers into donor and evaluation factors to lift the indicated sections. The transposes of the $Z$ operators differentiate along evaluation, up to nonzero scalars. Pairing with the filtered pieces gives independence, and exhaustion when all subprofiles are included. We can use any fixed equivariant choices of sections.

We need the following assertions when polarizing $V_X\to V_{X-y}V_y$ with $X-y\ge c+1$, leaving $V_y$ as a spectator. Assume $\ell(\theta)\le c$ before the extra insertions.

1. A coordinate at $\gamma$ can go only to $\gamma'\subseteq\gamma$ for the smaller donor. Its diagonal map at $\gamma$ is injective.
2. Refine each coordinate by the length of the type of the **donor together with all active brackets**. Under this polarization the length can only go down. The projection of the diagonal map onto the old length is still injective on that length.

Indeed polarization can be performed first on the donor of twist $t$ before the insertions $Z^{\theta-\gamma}$ in (9), up to a nonzero scalar. Decomposing the remaining factor at $\gamma$ uses only its subprofiles. Modulo those strictly smaller, the diagonal map is dual to multiplication by degree $y$ forms on the bundle sections. This follows either by restricting constant-bundle sections to the kernel factors or by the quotient defining $B_\gamma$. Generation proves the injection.

For the assertion on length put $r_0=\ell(\gamma)$. Dualizing generation at twist $r_0$ embeds the coordinate at twist $t$ into
$$
                        V_{t-r_0}\,B_\gamma(r_0),
$$
where the argument in parentheses now denotes the chosen twist. The analogous embedding after splitting gives the usual polarization on the symmetric factor, by associativity of multiplication. At least one position of that factor remains since $t-y\ge c+1$. In a tensor power, projection to types with at least $r$ rows detects precisely the quotient by vectors killed by every alternation on $r$ positions. This is the vertical Pieri rule applied to the sign representation on those positions, taking all their permutations. The same test works on a submodule by embedding all factors into tensor powers. A nonzero alternation can involve at most one position of the symmetric factor. By permuting its identical positions, any such position can be retained on the smaller side of the polarization. Consequently a vector detected before splitting is still detected on the smaller side together with $B_\gamma(r_0)$. Losing the $V_y$ factor cannot increase length by Pieri. This proves assertion 2, also with spectator spaces and on their tensor products. Extra insertions on the retained side preserve its combined type exactly.

We record one other property. In a coordinate $\gamma$, the possible lengths on the brackets in a band $B$ alone are at most
$$
                              \ell(\gamma_B)+1 .                              \tag{10}
$$
Indeed the positions from $\theta_B-\gamma_B$ come from one symmetric power by polarization. Even after symmetrizing with the old positions the bound follows by Pieri. This uses the factorization of $Z^{\theta-\gamma}$, without any assumption on the sections.

### 3.3. Weights for repeated degrees

For an input coordinate $\gamma$ and a band $B$ let $m_v=n_v(\theta-\gamma)$ for $v\in B$, $p=\sum_{v\in B}m_v$ and $N=|B|$. Choose a multiset of $s$ peaks from the band with counts $t_v$. Attach the weight
$$
                 w(\gamma,\tau_B)=
                   \frac{\prod_{v\in B}\binom{m_v+t_v}{t_v}}
                        {\binom{p+s}s}.                                    \tag{11}
$$
At a fixed output profile and the same coordinate $\gamma$, all $m_v+t_v$ are fixed. The sum over all possible reverse choices is at most one by Vandermonde's identity. In the forward direction the sum over all such multisets is
$$
 A(N,s,p)=\frac{\binom{p+N+s-1}{s}}{\binom{p+s}{s}}
    =\prod_{k=1}^{s}\left(1+\frac{N-1}{p+k}\right)
    =\prod_{k=1}^{N-1}\left(1+\frac{s}{p+k}\right).                            \tag{12}
$$
Use the generating product $\prod_v(1-X)^{-m_v-1}$ for the numerator sum. The gain decreases with $p$. For several bands multiply the weights. A fixed number of linear insertions requires no weight.

## 4. The rank estimate for several bands and donors

Here we state the counting step independently of how the high degrees are lowered. Its use will be at fixed initial data for the numerical parameters. All projections described here are used to estimate ranks. The actual operations act on the original spaces in their leading grades.

Start with some already specified high degrees above $c$ and a collection of ordered donors. A step uses one of the donors, of degree $D+b'$, for the operation (8). The number of peaks $s_B$ in each participating band and the number of extra linear insertions are fixed for the step. For each choice of peaks take two ordered high degrees $x,y$ satisfying
$$
                                  x+y=D-B'.                                  \tag{13}
$$
Require that each is strictly above $c$, that they are distinct and absent from the existing high degrees, including those added at previous steps. Assume there are at least $a/32$ choices for each peak list. Polarize to a factor of degree $x+b'+B'$ and the separate $V_y$, then use (8) on the first factor to leave $V_x$. Both marks now enter the ordinary high multiset. Assume that before each step the active count is at most $c$ and that there are at most $P$ high entries after the step. The latter count will be checked even for intermediate steps.

We group spaces by their current high and low profiles, taking spans at identical profiles, and sum the dimensions on type $\mu$. Include all unused ordered donors as spectators. At each step an output profile and a choice of $x$ leave **at most one** contributing predecessor for each given peak list. Equation (13) determines $y$, and subtraction determines the two old profiles. The fixed parameters include $D$ and the number of new linear brackets. All maps with the same data are the same on the ambient grades, regardless of the histories used to reach them.

For a band with $n_B$ old entries impose a projection to types of length at least $r_B$ on that band, with $0\le r_B\le n_B$. We use simultaneous projections on all the specified bands. The rank before a step means dimension of the image of the current space under these projections. Afterward keep the projections on all unprocessed bands. A band that is finished has no subsequent constraint. There are two rules.

* In a step with several bands, finish all its bands at once. The ratio of the total ranks after and before is at least
$$
                        \frac{a}{32P}\prod_B
                              A(N_B,s_B,n_B-r_B+1).                          \tag{14}
$$
This includes the empty list of bands, with ratio $a/(32P)$.
* A step on just one band may keep it for further steps. Replace its required length by $\max(0,r_B-2)$ after this step. A lower bound for the ratio is
$$
                            \frac{a}{32P} A(N_B,s_B,n_B-r_B+2).               \tag{15}
$$

Lengths can equivalently be specified by upper bounds on $n_B-r_B$ in these estimates, clipping a negative threshold to zero. The needed parameters at each stage of a reversal must be determined by the output and the already fixed data.

**Proof of (14).** First project on the unprocessed spectator bands. This commutes with the operations, so we can do the dimension calculation on the projected spaces. In (9) put first those coordinates with $\ell(\gamma_B)\ge r_B-1$ for every participating band. This is an upward closed condition. Within each of the two classes put larger $\ell(\gamma)$ first, with fixed tie breaking. By (10), projection to these first coordinates has rank at least the rank required before the step. In particular we may count dimensions by leading coordinates in this class. Their $p$ in (11) satisfies $p\le n_B-r_B+1$ in each band.

For clarity, dimension at a leading coordinate means the rank of the projection to that coordinate from the subspace with all earlier coordinates zero. These dimensions sum to the dimension of the space, or to its projected rank when restricted to an initial segment. By Section 3.2 the leading coordinate of each vector is preserved and maps injectively there when applying the step. Indeed polarization goes only to subprofiles and the extra insertions act diagonally. The order is compatible across peak lists. At a fixed output, $x$ and the peak counts determine the old $n_B$ and the required thresholds are fixed. The coordinates are taken with the common final donor $V_x$, the other high factors being spectators.

Give the dimension at each counted input coordinate the product of weights (11) and sum over the choices. By (12) each dimension contributes at least $a/32$ times the product in (14). Conversely fix the output and $x$. At each coordinate the leading dimension of each image is at most the leading dimension of the total projected span there. In fact its vectors with all earlier coordinates zero already belong to that part of the span. For one fixed peak list, the factor $V_y$ is canonically among the spectators because $y$ occurs just once. The ordering among the spectator factors does not enter the coordinate order. Each peak list occurs at most once in this reversal, and by (11) the weights sum to at most one. Summing the coordinate bounds and allowing at most $P$ choices of $x$ proves (14). If the visible coordinates in (9) do not exhaust the output, the images use only those coordinates. No assumption that a kernel is a sum of coordinate spaces is needed.

**Proof of (15).** Keep the same spectator projections. Order the coordinates first by decreasing length of the type on the donor, this band and the linear brackets together, then by decreasing size $\ell(\gamma)$ as above. Use all leading coordinates of combined length at least $r_B$. Their total counts at least the required projected rank on the band, by Pieri. A coordinate in (9) has combined length at most $1+\ell(\gamma_B)+1$, since the donor and the group of linear brackets each have at most one row. Thus $p\le n_B-r_B+2$. The second assertion of Section 3.2 preserves these leading coordinates with their length, including after $V_y$ is set aside. Apply the same two weighted counts. On the output the projection to combined length at least $r_B$ has rank at most the projected rank on the band at length at least $\max(0,r_B-2)$, again by Pieri. This proves (15).

In both rules we take spans before going to the next donor. Nothing requires the coordinates for two donors to be compatible.

**Consequence.** Suppose a band starts with loss $n_B-r_B\le p_0$. Use $s$ peaks altogether, in one mixed step or in successive single-band steps with at least one peak each. Its contribution apart from the mark factors is at least
$$
               \exp\left(\frac{N_B-1}{3}
                        \log\left(1+\frac{3s}{p_0+N_B+2}\right)\right).       \tag{16}
$$
Indeed after $u$ peaks the bound on the loss is at most $p_0+3u$. For a step with $s'$ peaks use the last product of (12), with logarithm at least
$$
 (N_B-1)\log\left(1+\frac{s'}{p_0+3u+N_B+2}\right)
 \ \ge\ \frac{N_B-1}{3}\log\left(1+\frac{3s'}{p_0+3u+N_B+2}\right).
$$
The second expression telescopes. For a single step we can also use the middle product of (12) directly.

## 5. Lowering the high degrees

Set $T_0=\lfloor4a/5\rfloor$. Every change of an old high degree takes place strictly above $T_0$. Delete empty levels there, shortening the list of levels in order. This shifts degrees but preserves equality groups and their order. Write $\alpha'$ for the new multiset and $\Delta=|\alpha|-|\alpha'|$. We always have
$$
                        0\le\Delta\le gP,\qquad
                       \Delta<(P+1)(c+1)                                    \tag{17}
$$
by (5), (6), because we delete at most $g$ levels.

### 5.1. The short steps

If $z<8$, choose $g\le7$ empty levels in $(T_0,i]$. There are at least $\binom{i-T_0-P}{g}$ choices. For each inverse there are at most $\binom{i-T_0}{g}$ possibilities, whose ratio to the preceding lower bound is at most two. The upper part of $\alpha'$ is recognizable and the deletion set recovers the upper part of $\alpha$, hence $\Delta$.

Here take $x$ in $[2a/5,9a/20]$ and $y=j+1+\Delta-x$. At least $a/32$ choices give distinct $x,y$ absent from $\alpha'$, by (5), (17) and $j\ge h$. Both lie strictly between $c$ and $7a/10$. Polarize $V_i$ to degrees $x+z-1$ and $y-\Delta$. Insert $z-1$ linear brackets from the first by $Z_1^{z-1}$, injective by (9) on the linear group. Transfer the $\Delta$ freed letters to the second, one at a time from each equal group, as detailed in Section 7.2. This embeds the input into (4) at $\beta=\alpha'\cup\{x,y\}$, with the indicated new ones. For fixed $j$ and deletion set there are at most $P$ choices for $x$ at any output and $y$ then follows. Thus all $z<8$ together cost at most $7\cdot2\cdot32P/a$ times the output dimension. From now on take $z\ge8$.

### 5.2. Groups of empty levels

If $\max\alpha\le a$ (including the empty list) use no deletion. Otherwise let $G=\max\alpha-a>0$. For each empty level strictly between $T_0$ and $\max\alpha$ let $k$ count all entries of $\alpha$ above it, with multiplicities. The gaps below consecutive occupied groups, including the gap down to $T_0$, have distinct values of $k$ even when a gap is empty. These indices persist through deletion. For a power $F$ of two with $1\le F\le P$, put in one group the gaps with $F\le k<2F$. There are at most $F$ such gaps. The width of the group is the sum of its numbers of empty levels.

For each $F$ reserve the degrees congruent to one modulo four in
$$
                              [2^{15}F,2^{16}F) .
$$
They lie between $3$ and $c$. Divide in order into 16 equally sized bands. Use the one with the fewest occurrences in $\omega$, choosing the first on ties. This gives a band of
$$
                                   N_F=512F
$$
possible peaks. These selected bands are pairwise disjoint. For now fix one simultaneous Schur component of the input on their factors, giving losses $p_F$ as in (7). Section 8 explains how to use these choices on the actual subspaces.

### 5.3. Cutting widths in half

Start with remainder $G$. If a group has current width $d_F$ with
$$
                   d_F\ge 2^{40}(F+p_F),                                    \tag{18}
$$
call it available. While the remainder is positive and some available group allows removal of $\lceil d_F/2\rceil$ levels without exceeding it, do this at the smallest such $F$ and reduce the remainder accordingly. This is a full step. Keep only the totals for each group. If the remainder is zero we are done.

Otherwise, denote the final positive remainder by $u$ and take **every** available group as a possible last choice, removing $u$ levels there. This is a partial step. Weight this choice by $16 d_F/a$, with the width taken just before the partial step. The sum of these weights is at least one. Indeed the remaining maximum is $a+u$, so the total width is at least $a/5-P$. The unavailable widths sum to at most $2^{40}(2P+H)$ by (7), leaving more than $a/16$. Also $u<\lceil d_F/2\rceil$ at each available group by the stopping rule. Without a partial step use weight one.

In each group write $u_F$ for the total number of levels removed and $D_F$ for the width after the operations. Use any subset of $u_F$ levels from the initial $D_F+u_F$, with uniform weight. Only the subset matters. It can be removed in the prescribed quantities in any fixed order, and the width decisions are independent of which levels are used. For every used group $u_F>0$ we have the first inequality below. If at least one level is removed we have the other two as well.
$$
                  D_F\ge2^{39}(F+p_F),\qquad
              \sum_F F u_F\le\Delta<2\sum_F F u_F                            \tag{19}
$$
These estimates follow from (18) at the last operation in each used group and the cost $k$ of a deletion. The maximum is now $a$. The number of deletions was $G\le g$.

### 5.4. Counting the reverse choices

Fix the upper output list. Record the number $t_F$ of full steps per group and one parity bit per such step, giving the parity of the old width. If a partial step occurs record its group and its size $u$. Thus all $u_F$ and starting widths follow from the output widths $D_F$ by adding back the partial step and reversing the halvings. No order between different groups need be recorded. The starting multiset, once recovered, is counted once for the resulting choices of groups and subsets.

At a group with $n$ gaps, reversing a specified $u_F>0$ amounts to inserting $u_F$ empty levels. In a gap now having $d'$ empty levels there are $\binom{d'+v}{v}$ ways to add $v$ and specify the original deletion subset. Summing products gives $\binom{D_F+u_F+n-1}{u_F}$. Dividing by the outgoing number of subsets gives
$$
        \frac{\binom{D_F+u_F+n-1}{u_F}}{\binom{D_F+u_F}{u_F}}
             =\prod_{k=1}^{n-1}\left(1+\frac{u_F}{D_F+k}\right)
             \le(1+u_F/D_F)^F .                                             \tag{20}
$$
The logarithm of the combined bound is
$$
                  R=\sum_{F:\,u_F>0} F\log(1+u_F/D_F),\qquad
                        R\ge (\log 2)\sum_F F t_F .                         \tag{21}
$$
Here and below use natural logarithms. Also at the partial group $d_F\le2D_F$, so its outgoing weight is at most $32D_F/a$. Summing this upper bound over the possible partial groups costs at most 32, since $\sum D_F\le a$. The at most $g$ choices for $u$ are treated separately.

## 6. Choosing the insertions

We specify disjoint bands and peak counts before the marked degrees are chosen. The choices are constant for the rank calculation at fixed data.

### 6.1. Paying for the upper list

We limit the number of new sites even when $g$ is much larger than $a$. Let $F_*$ be the largest used group with $u_F\ge D_F$, or zero if none exists. For used groups put
$$
 w_F=\begin{cases}
       \min\{u_F,D_F+aF/F_*\},&F_*>0,\ F\le F_*,\\
       u_F,&\text{otherwise},
     \end{cases}
 \qquad s_F=\lfloor w_F/2^{25}\rfloor .
$$
Then $\sum w_F\le\min(g,3a)$ by the geometric sum of the powers through $F_*$. The total cost beyond one letter per added site is at most
$$
                            \sum_F 2^{16}F s_F\le\Delta/512 .                 \tag{22}
$$
On the band for each used group impose the initial projection to length at least $n_F-\lfloor D_F/2^{39}\rfloor$ where $n_F$ is its old bracket count. It includes the component used to choose the deletions by (19). Nonpositive thresholds are vacuous.

Write $L=\sum_{F:\,u_F>0}F\log(1+w_F/D_F)$, taking empty sums to be zero. We have
$$
                                  R\le3L+\Delta/a .                          \tag{23}
$$
Indeed where $w_F<u_F$ the difference of the logarithms is at most $\log(F_*/F)+u_F/a$, since $w_F\ge aF/F_*$. Summing after multiplying by $F$ gives at most $2F_*\log 2+\Delta/a$. If $F_*>0$, then $w_{F_*}\ge D_{F_*}$, so the first term is at most $2L$.

Let $q_*$ count the used groups. The product of (16) for their bands, with the convention of factor one if $s_F=0$, is at least
$$
                          \exp(52R-54\Delta/a-q_*).                          \tag{24}
$$
To check this, take $p_0=\lfloor D_F/2^{39}\rfloor$ in (16). By (19),
$$
                   p_0+N_F+2\le 2^{-29}D_F .
$$
Replacing $s_F$ by $w_F/2^{25}$ in the logarithmic bound (16) increases the exponent by at most $(N_F-1)/(p_0+N_F+2)\le1$. With that replacement the exponent is at least $160F\log(1+w_F/D_F)$ by $N_F=512F$. Sum and use (23). A band with zero peaks may be dropped after the initial projection as it needs no rank estimate.

### 6.2. Paying for the support

Set $Z=\min(z,a)$. For $Z<2^{20}$ use no additional peaks. For $Z\ge2^{20}$ take the powers of two $s$ with $Z^{1/3}\le s\le\sqrt Z$. For each such $s$ use the integers congruent to three modulo four in
$$
                             [a/(512s),a/(256s)).
$$
These sets are disjoint from one another and from all the bands in Section 5. Divide each into 16 consecutive bands with sizes differing by at most one, and choose the first of minimum occupancy for $\omega$. Its size $N$ is at least $a/(2^{16}s)$ since $a\ge2^{120}$ and $s\le\sqrt a$. All these candidate bands can be included in the simultaneous decomposition giving (7).

There are at least $\log Z/8$ powers in the indicated interval, since their number is at least $(\log Z)/(6\log 2)-1$. For the component being considered choose the first one with loss at most
$$
                              p_0=\lfloor 2^{-45}a/\log Z\rfloor .
$$
Such a choice exists by (1), (7). Impose the length threshold $n_B-p_0$ on this band. Insert $s$ peaks from it in one step. Their cost beyond one letter each is at most $a/256$. The middle product of (12) and either rule of Section 4 give a gain, apart from marks, of at least
$$
              \left(1+\frac{N-1}{p_0+s+2}\right)^s\ge Z^{40}.                \tag{25}
$$
Indeed $p_0+s+2\le 2^{-44}a/\log Z$ and $N-1\ge a/(2^{17}s)$. With $x=s/\log Z\ge7$ the logarithm divided by $\log Z$ is at least $x\log(1+2^{27}/x)>40$, using monotonicity. We write $A_0(Z)=Z^{40}$ in this range and $A_0(Z)=1$ otherwise.

## 7. Preparing the donors

### 7.1. Allocating the peak counts

Use
$$
                  l=2+\lfloor2\Delta/a\rfloor                               \tag{26}
$$
ordered donors. Each will split into two marks. We check that the bands can be handled by the two rules of Section 4. Give a peak its upper endpoint as a cost bound, namely $2^{16}F$ in Section 5 and $a/(256s)$ in Section 6.2. Each is at most $a/256$. Write $S_0$ for the total number of peaks. We have
$$
 \text{sum of the cost bounds}\le\Delta/512+a/256,\qquad
                  S_0\le\min(g,3a)/2^{25}+\mathbf1_{Z\ge2^{20}}\sqrt Z .
                                                                            \tag{27}
$$
Thus $S_0\le a/4096$ and
$$
                                2l-1+2S_0\le z .                             \tag{28}
$$
For the latter use $z\ge8$, $g\le z$, $2l-1\le3+4gP/a$ and, when present, $\sqrt Z\le z/1024$.

Give each donor capacity $a/32$ for the cost bounds. Bands costing more than $a/32$ are assigned to their own consecutive donors, filling in order until the next peak would exceed capacity. Each nonfinal donor has load greater than half the capacity and the total for this band is greater than the capacity, so the number used is at most three times the total divided by capacity. For all remaining bands keep each whole and pack in order, closing a donor when the next band does not fit. Two successive loads have sum greater than capacity, so this uses at most twice the total cost divided by capacity plus one. The combined number is at most
$$
                    1+\frac{96}a(\Delta/512+a/256)\le l .
$$
For this inequality use $l\ge2$ for $\Delta/a<1$, and $l\ge1+2\Delta/a$ otherwise. Fix all orders and fill any remaining donors with empty lists. In particular the band of Section 6.2 is kept whole.

Number the donors from $0$ to $l-1$ with donor zero last in the operations. Use the order of packing, including in each sequence that handles one band. Let $s_t'$ be the number of peaks for donor $t$, set $e=z-(2l-1)-2S_0$ and
$$
                           b_t=2s_t'+e\mathbf1_{t=0}.
$$
The $e$ extra linear insertions are made only at the last step. The chosen bands from both families together contain at most $q/16$ old brackets, since their parent sets are disjoint. Consequently the number active before any step, even counting all the chosen bands, is bounded by
$$
                          q/16+H+2S_0\le c .                                \tag{29}
$$
There is no bound needed on the number of linear brackets after the last operation.

### 7.2. Moving the high degrees

Divide $j+2l-1+\Delta$ as equally as possible into $l$ integers $D_t$ in fixed order. We have
$$
                      0.49a\le D_t\le0.751a .                              \tag{30}
$$
For the lower bound use $j\ge h$ and $l\le2+2\Delta/a$. For the upper bound, $(j+\Delta)/l<(l+1)a/(2l)$ by (26) and $l\ge2$. The remaining terms and rounding cost at most three. Also $r+2l\le 4P+6$ by (6), (17), (26).

There is an embedding
$$
                    V_i W_\alpha\ \longrightarrow\
                       W_{\alpha'}\prod_{t=0}^{l-1} V_{D_t+b_t}.              \tag{31}
$$
First polarize $V_i$ into $V_{D_0+b_0}$ and $V_{i-D_0-b_0}$. The latter degree is positive by $i-D_0-b_0\ge j+2l-1-D_0$. The remaining donors have desired degrees at most $0.76a$ by (27), (30). Their total is $i-D_0-b_0+\Delta$.

For detail, make a list with $i-D_0-b_0$ single letters, then for each unit decrease of a group of $v$ equal entries of $\alpha$ append an intact block of $v$ letters. Pack in order to capacity $T_0$. Each receiver closed before the end has more than $T_0-P$ letters and hence at least $0.76a$. Thus at most $l-1$ receivers are needed. Their degrees padded with zeros dominate the desired remaining list. Polarize the single-letter portion into the receivers. For each block send one letter from each of its donors into its one receiver. The two-position transfer from a larger degree to a smaller one is injective by the $\mathfrak{sl}_2$ weight strings. All affected old high degrees stay strictly above $T_0$ and the receivers stay at most $T_0$. The operators within a block commute, so their product respects the group of equal donors. The shifted groups are still distinct. Finally balance the ordered receivers to the desired degrees using the same one-letter injectivity. A dominating list can be balanced in this way by transferring from a first excess to a later deficit and resorting. This proves (31), as in [the all-gap proof, Section 5](../all-gap-tail/Proof.md#5-moving-the-letters).

Each ordered donor can now be used as in Section 4. Choose $x$ in $[a/5,a/4]$ and set $y=D_t-B'-x$ as in (13). By (30) and $B'\le a/32$, both are strictly above $c$ and below $7a/10$. At most $2(r+2l)+1$ choices are excluded by coincidences with previously present high degrees and with one another. Thus there are at least $a/32$ choices. Keep each ordered donor separate from the ordinary high multiset until its individual step. The number of ordinary high entries after any step is at most $P$ on a positive space, by applying the prefix argument of (5) to the current product. All operations commute with projections on the still unused bands except when the band itself is being processed. The final low count is $q+2S_0+e=i-r-2l$, as required in (4).

## 8. Using the projections on actual inputs

We explain the allocation of dimensions, in particular why the choices using (7) are allowed.

At an input (3) take the simultaneous decomposition on all the selected bands in Sections 5 and 6.2, whether or not they will all be used. For each tuple of lengths in the ambient decomposition use the rules of Sections 5 and 6. The full steps and the additional band are determined by that tuple, and each possible final partial group has the weight specified in Section 5.3. The sum of weights is at least one on each tuple.

Collect the distinct resulting choices, recording only the following data.

* Keep the full counts and parities and, when present, the partial group and its size. Use the weight for this choice once.
* Keep the band index among the 16 for each used group, and the power and index for the additional band when present.
* For each choice distribute its weight uniformly among all the deletion subsets of the prescribed sizes.

Each choice before taking the deletion subsets imposes the simultaneous projections specified in Sections 6.1 and 6.2. The projected space contains, as further coordinate projections, all the components that produced this choice. Thus the sum of the weights times the **ranks** of these projections is at least the input dimension. To see this without assuming independence of the projected vectors, select scalar coordinates in the simultaneous decomposition giving an isomorphism on the input onto a coordinate space of the same dimension. For each projection its rank is at least the number of selected coordinates it retains. Every selected coordinate is retained with total weight at least one. This also proves the assertion if several tuples yield exactly the same recorded choice. The choices are used on the actual input space, with projected ranks only as lower bounds.

Now fix $i,j$, the upper output list above $T_0$ and one reverse record, including the specific locations of the inserted empty levels for the inverse in (20). This fixes $\Delta$ by the indices $k$, and all band parameters once the indicated indices and the additional power are given. In particular (26), the allocations from Section 7 and the initial ordered donor degrees are fixed. The high entries at most $T_0$ that predate the marks need not yet be known. Neither need the input low profile. The initial map (31) preserves all band projections. At the stage before the first marked split, the ordinary high multiset and low profile determine a unique original input for the fixed data. Indeed only the upper list has changed. This justifies summing the projected ranks of those inputs after (31).

During the steps of Section 4 the current profile determines the original bracket count in each band by subtracting the numbers of insertions already made there. Thresholds are consequently known even when individual peaks have not been recovered. Use (14) for whole bands and (15) for bands occupying successive donors. At a fixed output grade of any step the choice of $x$ and the peak list determine a single preceding grade. Already merged spaces there are taken in their span, and the leading map on them is common. Formula (29) applies at every such step. Once every band has been used, the resulting rank is at most the sum of actual dimensions of (4) with this upper list. This proves that, at fixed data, the sum of the projected input ranks is bounded by this output sum times
$$
                   (32P/a)^l\, A_0(Z)^{-1}
                                 \exp(-52R+54\Delta/a+q_*) .                \tag{32}
$$
Here we used (24), (25) and removed any projections with zero insertions. All images used in this argument lie in actual leading grades by (8), (9). We never apply an insertion to an isolated Schur projection of a kernel vector in place of the vector.

## 9. Summing the bounds

Within (32) the numerical factor involving the marks satisfies
$$
                        (32P/a)^l \exp(54\Delta/a)\le 2^{-75l}\le2^{-150}.
$$
Indeed $a/P\ge2^{120}$, $\Delta/a\le l/2$ and $27<40\log 2$. Thus this uniform estimate applies even though $\Delta$ can vary among the individual inverse choices of empty levels. For fixed counts, parities, partial data and output upper list, sum the weights for those inverses by (20). The resulting factor is at most $e^R$. The remaining cost for the $q_*$ used groups, including the choice of band among 16 for each group, is at most
$$
                 (16e)^{q_*}\exp(-51R).
$$
Here $e$ in $16e$ denotes the base of natural logarithms. There are at most $\sum_F t_F+1$ used groups. By (21), including at most $2^{t_F}$ parity choices per group, the sum of this last cost over all full counts and parities is at most
$$
         16e\ \prod_{F=1,2,4,\ldots}(1-32e\,2^{-51F})^{-1}<100.              \tag{33}
$$
For example the logarithm of the product is bounded by twice the sum of $32e\,2^{-51F}$, which is less than $1/100$. The partial group and its size multiply the bound by at most $1+32g$ as in Section 5.4. This includes the possibility of no deletion. The number of choices of the additional power and band is one for $Z<2^{20}$ and at most $16(1+\log_2 Z)$ otherwise.

It remains to sum over $j$, or equivalently $z=i-j$. For $8\le z<2^{20}$ the total use of the output dimension is bounded by
$$
                   2^{-150}\cdot100\cdot2^{20}(1+32\cdot2^{20})<1/8 .
$$
For $z\ge2^{20}$ we have $z\le Z^2$ since $i\le m\le d\le a^2$. Thus (25) gives $A_0(Z)^{-1}\le z^{-20}$. The contribution is at most
$$
                2^{-150}\cdot100\sum_{z\ge2^{20}}
                         (1+32z)\,16(1+\log_2 z)\,z^{-20}<1/8 .
$$
Together with Section 5.1 this proves $C_i\le K_i/2$ for the entire upper bound (3). The output sums for different upper lists at fixed $i$ are disjoint grades of (4). Consequently
$$
                        T-S\ge S-f(a,a)\ge0 .
$$
This proves (1) and (2). $\square$

## 10. An example and the remaining restrictions

For $n\ge1$ take
$$
 \begin{gathered}
        a=2^{127}n,\quad b=2a,\quad h=a-a/2^{51},\qquad v=2n ,\\
           m=v+v(b-v),\quad \mu=(m,v^{h-2}),\quad
           d=v(h-1+b-v),\qquad \lambda=(ab-d,\mu).
 \end{gathered}
$$
This is a legal partition satisfying (2), with $m>b$. In particular the height defect grows linearly, the second row grows quadratically and the gap grows linearly. Eventually neither height alternative of the [preceding all-gap theorem](../all-gap-tail/Proof.md#1-the-result) holds.

In the translation model of Section 2, take a determinant on $h$ of the $a$ sites with rows the constant one and the first $h-1$ letters. Raise it to the even power $v$. Use $2v$ of these sites in $v$ disjoint pairs. Multiply by the $(b-v)$th power of the first-letter difference on each pair and average over all $a$ sites. The result is highest of type $\mu$, translation invariant, and has individual cap $b$. It is nonzero by the even powers on real inputs.

Indeed select one endpoint from each pair. In the product before averaging, the component of degree $b$ in each selected endpoint is nonzero. The determinant can be linear simultaneously at those endpoints since there is an unselected site to give the constant row. The differences use their full selected powers. For every permuted term, this simultaneous top component is zero or nonnegative on real inputs, by writing the term as a square with individual cap $b/2$. Hence it remains nonzero on averaging. It follows that $C_b>0$, and Section 9 gives $T>S>0$.

The height bound in the proof controls the sum (7) and the number of active positions. The prefix bound leaves space for the bands, for the upper degrees to move and for both marks of a donor. The argument does not give these resources for general diagrams. Its numerical constants are sufficient conditions only.
