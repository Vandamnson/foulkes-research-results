# Ordinary Foulkes comparison when a common row length occurs often

Research draft, 1 January 2027. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Statements

Write $b=a+g\ge a$, $\lambda\vdash ab$, with
$$
                S=[s_\lambda]h_a[h_b],\qquad
                T=[s_\lambda]h_b[h_a].
$$
The source vanishes at height greater than $a$ by Pieri. Pad to $a$ parts at smaller heights.

**Theorem.** For all sufficiently large $a$, the ordinary comparison $S\le T$ holds if there is an integer $0\le c\le b$ such that
$$
                 \#\{i\le a:\lambda_i\ne c\}
                             \le \tfrac12 a^{1/200}.                 \tag{1}
$$
In particular this permits the common length $a$ or $b$, unbounded gaps, and arbitrary exceptional lengths. There is no explicit onset. We use three earlier research drafts for the reduction, specified below. The unrestricted conjecture remains open here.

The main comparison is independent of those earlier inputs. For $g>0$, write
$$
 \lambda=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-r},
                       c-\omega_r,\ldots,c-\omega_1),
 \qquad s=a-c,\quad u=b-c=s+g ,
$$
where $\alpha,\omega$ have strictly positive parts, with the empty partition allowed. Put
$$
      \beta=(c^g,\omega),\qquad H=p+r+g+|s|,\qquad
       |\alpha|=au+|\omega|,\qquad
       |\alpha|-|\beta|=bs .
$$
A missing part is zero. All terminating decimals in exponents below are exact.

**Proposition.** Uniformly as $a\to\infty$, if
$$
    1\le g,\qquad 0\le c\le b,\qquad H\le a^{0.005},
                         \qquad\omega_{500}\ge a/20,                 \tag{2}
$$
then eventually
$$
                   T\ge \exp(a^{0.97}) S .                \tag{3}
$$
In particular the positive and negative changes may each include arbitrarily small parts. The $500$ large deficits are useful for constructing many distinct monomials with small cost.

**Reduction of the theorem to the proposition.** Suppose $S>T$ along a sequence satisfying (1) with $a\to\infty$. We have $g\ge1$ by diagonal equality. The [polynomial-gap corollary](../corner-response/Proof.md#1-statements) gives $g=a^{o(1)}$, and the [distance bound](../leading-rows/Proof.md#the-proposed-bound) gives
$\sum_{i\le a}|\lambda_i-a|=a^{1+o(1)}$.
Since $a-o(a)$ of the rows have length $c$, it follows that $|s|\le a^{o(1)}$. Thus $H\le a^{0.005}$ eventually. The [fixed-distance polynomial theorem](../fixed-rank-polynomials/Proof.md#the-result) gives $\lambda_{a-499}\le a^{o(1)}$, using only distance $499$ and the bound on $g$. Hence $\omega_{500}\sim a$, contradicting (3).

**Proof strategy.** Subtract $c$ from the site degrees by twisting with a determinant. In this description the source has a simple upper bound by multisets of exponent tuples, with repetitions forbidden in one parity. For the target we remove the incidence equations at the cost of a small set of auxiliary sites. A trace estimate then turns many multisets into highest vectors, and distinct site degrees correct the remaining row lengths. We produce the target multisets by adding $g$ new coordinates to every source tuple. One of the new coordinates records independent choices at many sites.

## 2. Removing the incidence equations

On $n$ pairs of vector variables $(U_i,V_i)$ of dimensions $p$ and $r+g$ respectively, use the usual polynomial row actions. On site indices $U$ uses the defining action of $E=\mathbb C^n$ and $V$ its dual. Put $\epsilon=(-1)^c$. Use the permutation character trivial for $\epsilon=1$, sign for $\epsilon=-1$. Let $J_n(\mu,\nu;t,D)$ count copies of the pair of row types $\mu,\nu$ with this site character and
$$
             \deg U_i-\deg V_i=t,\qquad \deg V_i<D
$$
at every site, allowing $D=\infty$. Dimensions are unchanged by using only $r$ rows for the second alphabet if $\ell\nu\le r$, by Cauchy. In particular the upper bound
$$
                     S\le J_a(\alpha,\omega;u,\infty)               \tag{4}
$$
follows by twisting $\mathbf S_\lambda E$ by $\det_E^{-c}$. The weight then consists of $\alpha$, zeros, and the negatives of $\omega$ in reverse order. This is the Cartan summand of $\mathbf S_\alpha E\otimes\mathbf S_\omega E^*$, with the site weight changed from $(b^a)$ to $(u^a)$ and its permutation character changed by the determinant twist.

On the target use $n=b$ and $\beta$ in place of $\omega$. The corresponding Cartan summand is obtained by restricting to
$$
                         \sum_i U_i V_i^{\mathsf t}=0.               \tag{5}
$$
Indeed when both matrices have full row rank this is one orbit of the site general linear group. Take the $U$ rows to be the first $p$ coordinate vectors, and the $V$ rows the final $r+g$ dual vectors in reverse order. On row-highest polynomials the evaluation functional there has the extremal weights of the two factors, by scaling individual indices. It is nonzero by the products of initial minors. Its orbit therefore spans the dual of the Cartan summand. The restriction with only $U$ required to have full rank has the same image by density, since $V$ varies in the annihilator and $p+r+g\le b$. The resulting multiplicity at site difference $s$ with character $\epsilon$ is $T$.

### Auxiliary sites of one-row types

Let
$$
 f=p+1,\qquad D=\lfloor a^{0.66}\rfloor,\qquad
 L=fD+\mathbf1_{\{\epsilon=-1\}}\binom f2,\qquad L'=L+fs .
$$
These are positive for large $a$ and $L,L'=O(a^{0.665})$. We have
$\alpha_1\ge25a/p$ and $\beta_1=c\sim a$ by (2). Obtain $\alpha'$ from $\alpha$ by deleting the bottom box of each of its rightmost $L'$ columns. Obtain $\eta$ from $\beta$ similarly with $L$ columns. These are partitions, and both deletions are horizontal strips. We claim
$$
                       T\ge J_{b-f}(\alpha',\eta;s,D).              \tag{6}
$$

Use $f$ auxiliary sites $F$, with $x_i,y_i$ the first entries of $U_i,V_i$. On them take the polynomial
$$
  C=\prod_{i\in F}x_i^{D+s} y_i^D
  \begin{cases}
      1,&\epsilon=1,\\
      \prod_{i<j,\ i,j\in F}(x_i y_i-x_j y_j),&\epsilon=-1 .
  \end{cases}
$$
It has row types $(L'),(L)$, the required site character and degree difference $s$. The individual $V$ degrees in each term are at least $D$. Its restriction to (5) on $F$, with $U_F$ of rank $p$, is nonzero. Choose nonzero pairwise distinct $y_i$ summing to zero, set every $x_i=1$, and complete this row to a basis of the annihilator of the $y$ row. Set other $V$ rows to zero. Thus restriction is injective on the irreducible row module generated by $C$.

Tensor that module on disjoint sites with the copies counted on the right of (6). By Pieri every copy supplies the required types $\alpha,\beta$. Project to the character on all sites. To see injectivity after (5), take arbitrary main-site variables and the above auxiliary locus and set
$$
   (U_F,V_F)\longmapsto(tU_F,tV_F+t^{-1}Z_F),\qquad
             U_F Z_F^{\mathsf t}=-\sum_{i\notin F} U_i V_i^{\mathsf t}.
$$
There is always such a $Z_F$. The coefficient of $t^{L+L'}$ in the projection comes only from the given placement of $F$, since replacing any auxiliary site by a main one strictly decreases the total degree there. The surviving translates all agree after their character signs. Evaluation of the tensor product is injective on the indicated locus, proving (6).

## 3. A sufficient family of exponent lists

A target atom is a tuple of nonnegative integers $(v,Y,X)$ of lengths $p,g,r$ with
$$
                  |v|=s+|Y|+|X|.
$$
It represents a site monomial in $U$ and $V$. The coordinates $(Y,X)$ use respectively the first $g$ and the remaining $r$ rows of $V$. Both alphabets are commuting. A list is a multiset of such atoms. At negative sign it must have no repetitions. The corresponding signed orbit sums of monomials form a basis of the character space at fixed row sums. The same description applies to source atoms $(v,X)$ with $|v|=u+|X|$.

Let $n=b-f,\ m=\lfloor a^{0.43}\rfloor$. Call a row active when its original part in $\alpha$ or $\beta$ is at least $a^{0.92}$. The new $Y$ rows are all active. Suppose a collection of distinct target lists of length $n-m$ satisfies all the following conditions.

1. Both site degrees are at most $2a^{0.1}$. Among atoms of multiplicity greater than $2a^{0.1}$, no two differ by moving one unit within one alphabet from one coordinate to another.
2. Inactive rows have sum zero. At each active row the sum is below the corresponding entry of $\alpha'$ or $\eta$ by at least $a^{0.72}$.
3. The unused sizes $W_U,W_V$ in $\alpha',\eta$ are both at least $a^{0.94}$.

**Completion lemma.** If there are $B_0$ such lists then
$$
                           T\ge B_0\exp(-O(a^{0.01}\log a)).         \tag{7}
$$
In particular the multiplicity condition allows arbitrarily many copies of a pure power when the other highly repeated atoms are separated as in condition 1.

**Proof.** Fix a common pair of row sums by pigeonholing, losing at most $\exp(O(H\log a))$ as the total degree is polynomial in $a$. Take the signed orbit sums in the degree-bounded ambient space, with orthogonal monomials of squared norm equal to the product of their exponent factorials. Let $W$ be their span. Write $E_{ij}$ for the infinitesimal action moving one unit from row $j$ to row $i$ in an alphabet. The positive operator
$$
                   P=\sum_{\text{both alphabets}}\sum_{i\ne j}
                                                    E_{ij}^*E_{ij}
$$
has normalized trace on $W$, by orthogonal compression, at most $O(a^{1.31})$.

Indeed consider a unit signed orbit sum and a move $x\to y$ of one atom with $x_j>0$, with multiplicities $m_x,m_y$ before the move. For a fixed $i,j$, distinct moves give distinct multisets. The squared coefficient is bounded by
$$
                        m_x(m_y+1)(x_i+1)x_j.
$$
At positive sign the formula follows by counting forward and backward replacements in the orbit and using the monomial norms. At negative sign a collision vanishes and all permitted moves have $m_x=1,m_y=0$. By condition 1,
$$
          m_x(m_y+1)\le (2a^{0.1}+1)(m_x+m_y).
$$
The map $x\mapsto y$ for each fixed move of coordinates is injective, so summing the last factor costs at most $2(n-m)$. Each $(x_i+1)x_j=O(a^{0.2})$, and there are at most $H^2$ ordered row pairs. This proves the trace bound.

For one alphabet of rank $k$, on weight $w$ in type $\rho$ the operator for that alphabet has eigenvalue
$$
        \sum_{i=1}^k(\rho_i^2+(k+1-2i)\rho_i-w_i^2)
                             \ge\|\rho-w^\downarrow\|^2 .
$$
Add back the diagonal squares to obtain the quadratic Casimir, whose scalar follows by commuting matrix units on the highest vector. The linear term is nonnegative for a partition. The remaining inequality follows by summation by parts since $\rho$ dominates the sorted weight $w^\downarrow$.

Project to pairs of types within distance $a^{0.67}$ of their respective sorted sums. The bad projection has compressed trace $O(a^{-0.03})\dim W$, hence the good projection has rank at least $\dim W/2$ eventually. There are at most $\exp(O(H\log a))$ pairs of types and their dimensions are at most $\exp(O(H^2\log a))$ by the Weyl dimension formula. Thus some such pair $(\sigma,\tau)$ has multiplicity at least the right hand side of (7), adjusting the constant.

For either alphabet the projection can have nonzero image only if the type has length at most the number of active rows. Indeed the projection preserves the common weight, and a weight supported on $k_0$ letters requires a type of length at most $k_0$ by dominance. On the active prefix, coordinatewise upper bounds by a decreasing list survive sorting. Condition 2 now gives $\sigma\subseteq\alpha'$, $\tau\subseteq\eta$.

We have $W_U=|\alpha'|-|\sigma|$, $W_V=|\eta|-|\tau|$ and $W_U-W_V=ms$. Choose $m$ distinct integers $d_j$ of sum $W_V$, within $m+1$ of their mean by taking consecutive integers and adding one on a final segment. Since both unused sizes lie between $a^{0.94}$ and $O(a^{1.005})$, both $d_j$ and $d_j+s$ are strictly above $2a^{0.1}$ and strictly below $D$ eventually. We have
$$
   \mathbf S_{\alpha'}\subset
       \mathbf S_{\sigma}\otimes\bigotimes_j\operatorname{Sym}^{d_j+s},
     \qquad
   \mathbf S_{\eta}\subset
       \mathbf S_{\tau}\otimes\bigotimes_j\operatorname{Sym}^{d_j}.
$$
To see this, for either of the two skew shapes take any Schur constituent. It has the unused size $W_*$ and length at most the rank $k\le H$, so the first $i\le k$ parts have sum at least $iW_*/k$. This dominates the sum of the $i$ largest prescribed site degrees, since $W_*/k\gg W_*/m+m+1$. Thus the Kostka criterion and the Littlewood–Richardson rule give the asserted occurrences.

Place the indicated symmetric powers at $m$ new sites. Project to the required site character on $n$ sites. Extracting the indicated degrees at the new sites recovers the original tensor up to a nonzero scalar since their degrees are distinct and absent on the other sites. The resulting copies are counted by (6). This proves (7). $\square$
## 4. Filling spare positions at positive sign

In a partially constructed list write $Z$ for the number of sites still needed to reach $n-m$. Write $R_U,R_V$ for the sums of the residual capacities in the **active** rows of $\alpha',\eta$ respectively, after reserving $\lceil a^{0.72}\rceil$ at each active row. We use this rule only when all these capacities are nonnegative, no inactive row is used, both partial site degrees are at most $2a^{0.1}$, and all partial multiplicities are at most $2a^{0.1}$.

Suppose
$$
           R_U\ge uZ+a^{0.95},\qquad R_V\ge gZ+a^{0.95}.             \tag{8}
$$
For $s=1,-1$ suppose also that the active capacity in $Y_1$ is at least $Z$. Use the following $Z$ filler atoms, taking pure powers on active coordinates and fixing a deterministic choice whenever several are available.

| $s$ | $U$ part | $V$ part |
|---|---|---|
| $s\ge2$ | pure power of degree $s$ | zero |
| $s=1$ | pure power of degree two | one unit at $Y_1$ |
| $s=0$ | zero | zero |
| $s=-1$ | zero | one unit at $Y_1$ |
| $s\le-2$ | zero | pure power of degree $-s$ |

For $s\ge2$ use $u\ge s$, for $s=1$ use $u\ge2$, and for $s<0$ use $-s\le g$. Pure powers fit by rounding the capacities down to multiples of the needed exponent. This loses at most $O(H^2)$ units, covered by (8). Both unused totals stay at least $a^{0.94}$. Any two distinct filler atoms require at least two unit transfers to go from one to the other. Thus every atom whose multiplicity is now above $2a^{0.1}$ is a filler type, and the conditions of Section 3 hold. The histogram of all the filler atoms costs $O(H\log a)$ in logarithm to record.

## 5. Source lists with few distinct atoms

Use (4) and forget the two row-highest conditions. This bounds $S$ above by the number of signed lists of length $a$ of source atoms $(v,X)$ with totals $\alpha,\omega$. Here and below a signed list means one subject to the appropriate repetition rule. Recording an atom and its multiplicity costs $O(a^{0.005}\log a)$ in logarithm.

Call an atom light if $|v|$ and its multiplicity are at most $a^{0.1}$. Then $|X|\le |v|$ since $u\ge0$. There are $O(a^{0.905})$ distinct nonlight atoms since $|\alpha|=O(a^{1.005})$. A source list is large if it has at least $a^{0.98}$ distinct light atoms. All lists at negative sign are large for sufficiently large $a$, since every atom there has multiplicity one. By recording the distinct atoms, the number of lists which are not large is at most
$$
                            \exp(O(a^{0.985}\log a)).               \tag{9}
$$

At positive sign we give a separate lower bound for $T$. Set $A_0=\lceil a^{0.006}\rceil$. Choose $\lfloor a^{0.988}\rfloor$ distinct target atoms with $Y=0$, the first $500$ coordinates of $X$ in $[A_0,2A_0]$ and the others zero. Put all positive powers in the first $U$ coordinate, of degree $|X|+s>0$. There are at least $a^3$ different atoms from which to choose. The total cost in both alphabets is $O(a^{0.994})$, covered by $\alpha_1\ge25a^{0.995}$ and (2). Both site degrees are below $2a^{0.1}$.

The original totals are $au+|\omega|$, $cg+|\omega|$, with $|\omega|\ge25a$. In each alphabet losing the inactive parts costs at most $Ha^{0.92}\le a^{0.925}$, and the strip deletions and active reserves cost $O(a^{0.725})$ in total. As $Z\le a$ and $|s|g\le H^2$, (8) follows. For $s=\pm1$ the $Y_1$ capacity is at least $c-L-\lceil a^{0.72}\rceil>Z$. Fill as in Section 4. The filler histogram suffices to recover the original selection from the result. The binomial count and (7) give
$$
                       T\ge\exp(a^{0.988}\log a)                     \tag{10}
$$
eventually at positive sign.

## 6. Preparing the large lists

Start with any large source list. Discard all occurrences of nonlight atoms, and all atoms meeting an inactive row. The latter occupy at most $a^{0.925}$ sites. Then discard another $\lfloor a^{0.82}\rfloor$ light occurrences. We may do this so that in every active old row the total removed is at least $a^{0.735}$. Indeed this holds already if the earlier deletions took at least half that row. Otherwise a uniform sample without replacement among the remaining occurrences removes an amount of expectation at least
$$
           \frac{\lfloor a^{0.82}\rfloor}{a}\cdot\frac{a^{0.92}}2 .
$$
Its variance is at most the expectation times $a^{0.1}$, by the individual bound and negative correlation of the selection indicators. Chebyshev's inequality and a union bound over at most $a^{0.005}$ rows give simultaneous success. A deterministic successful choice can be fixed. The remaining list has at least $(1-o(1))a^{0.98}$ distinct atoms.

Let $N$ be its length. Set every $Y$ coordinate equal to one in each retained atom. This gives the correct target balance. The number of filler sites required is $Z=n-m-N\ge0$, and $Z\le a-N$ eventually. The $g$ new rows will have original capacities $c$. We impose the capacity constraints after the changes described next.

### Reserves for distinct fillers

At positive sign skip this step. At negative sign $Z=O(a^{0.925})$. We will need at least $a^{0.934}$ unused units in each of the first $500$ old $X$ rows. We create them by moving at most $a^{0.95}$ units in total to $Y_1$, while keeping the atoms distinct. Use the original parts of $\omega$ for the unused counts in this paragraph.

For each such row $i$ with fewer than $a^{0.934}$ unused units, consider every atom with $X_i>0$. Its candidate move transfers **all** its $X_i$ to $Y_1$. For fixed $i$ the operation is injective since the moved amount is recovered as the new $Y_1$ minus one. Two candidates conflict if they use the same input or have equal outputs. Each conflicts with at most $1000$ others. Select independently with probability $a^{-0.06}$, then delete every selected candidate in a selected conflict. Before conflict deletion the mass selected in each needed row has expectation at least $a^{0.94}/25$ eventually and variance at most $a^{0.1}$ times the expectation. The expected mass lost there to conflicts is at most $1000a^{-0.06}$ times the same expectation. The total expected mass before deletion over all rows is $O(a^{0.94})$. Chebyshev and Markov therefore give all the claims simultaneously. Each moved atom has $Y_1\ge2$ and cannot coincide with an unchanged one.

### An additional reserve and the remaining sites

There are still $(1-o(1))a^{0.98}$ or more distinct unchanged atoms. At most one has $v=0$, since $|v|=u+|X|$. Some $U$ coordinate $l$ is positive on at least $a^{0.975}/2$ of them. On one occurrence of each of $\lfloor a^{0.96}\rfloor$ distinct such atoms decrease both $v_l$ and $Y_1$ by one. These preliminary decreases are injective on the selected atoms. Their $Y_1$ becomes zero. They free $\lfloor a^{0.96}\rfloor$ units at $l$ and at least $\lfloor a^{0.96}\rfloor-a^{0.95}$ net units at $Y_1$ relative to the initial retained list.

The old active rows have at least $a^{0.735}$ unused units before the strip deletions. Each new row before these deletions has at least $c-N\ge\lfloor a^{0.82}\rfloor-|s|$ unused units. The charges $L,L'$ do not affect the required margins at exponent $0.72$.

At positive sign use Section 4. Indeed, before deleting the strips or reserving the active capacities, the unused totals are at least
$$
       (a-N)u+\lfloor a^{0.96}\rfloor,\qquad
                 (c-N)g+\lfloor a^{0.96}\rfloor
$$
respectively. Each discarded source atom contributes at least $u$ in the first alphabet, including when $u=0$. The strip deletions, inactive totals and reserves cost $O(a^{0.925})$. Thus (8) holds, using $Z\le a-N$ and $|s|g\le H^2$. The capacity of $Y_1$ also exceeds $Z$, even with the strip deletion and reserve. All high repetitions may now be handled by the separated pure powers.

At negative sign select $Z$ distinct filler atoms, avoiding every existing atom. Take $Y_1=3$, other $Y$ entries zero, the first $500$ entries of $X$ in $[A_0,2A_0]$ and other entries zero, with all $U$ powers in position $l$ to meet balance. This again gives at least $a^3$ possible atoms before exclusions. Total costs are $O(a^{0.931})$ in both alphabets. The extra reserves at $l,Y_1$ and the $500$ old rows therefore suffice, leaving unused totals at least $a^{0.94}$. The site degree bounds hold since the preliminary moves preserve both degrees or reduce them.

## 7. Choices and decoding

Among the retained distinct atoms where $v_l>0,Y_1=1$, omit those used in the preliminary decreases, including any leftover copies. At negative sign also omit those on which increasing $v_l,Y_1$ by one would meet an existing atom. Only outputs of transfers to $Y_1$ can cause this latter collision since the filler atoms have $Y_1=3$. The increase is injective, so at most $a^{0.95}$ atoms are omitted for this reason.

Take $2j=2\lfloor a^{0.971}\rfloor$ of the remaining distinct atoms by a fixed rule, one occurrence each. At any $j$ of these decrease $v_l,Y_1$ by one and at the others increase both by one. The input pool suffices because $a^{0.975}/2-\lfloor a^{0.96}\rfloor-a^{0.95}>2j$ eventually. Both the balance at each site and the aggregate row sums are preserved. At negative sign all outputs remain distinct. At positive sign the only atoms that can end above the multiplicity threshold in condition 1 of Section 3 are filler types. Indeed apart from fillers the unmodified, decreased and increased entries are separated by $Y_1=1,0,2$, and each changed class is obtained by an injective operation on distinct originals. Site degrees stay at most $2a^{0.1}$. Thus all resulting lists meet the hypotheses of (7).

For each input record the following information.

* The discarded nonlight atoms with multiplicities, the discarded occurrences meeting inactive rows, and the extra sampled occurrences.
* The coordinate $l$, all preliminary decreases with their original atoms, and all transfers to $Y_1$ with their original atoms and the coordinate moved.
* The filler histogram at positive sign, or the list of fillers at negative sign.

There are at most $\exp(O(a^{0.965}\log a))$ records by the counts above. Given the output and record, first subtract the filler multiset, then remove the results of the transfers and preliminary decreases. Within the rest, $Y_1$ decodes the final changes uniquely. This recovers the chosen subset and the original atoms. Restore the recorded occurrences and forget the added $Y$ coordinates to recover the source list. In particular the records do not need to identify a specific occurrence among equal copies.

If $B_1>0$ denotes the number of large source lists, the number of distinct target lists just produced is at least
$$
        B_1\binom{2j}j \exp(-O(a^{0.965}\log a)).
$$
By (7), $T\ge B_1\exp(a^{0.971})$ eventually. This also holds trivially for $B_1=0$. At positive sign, (9) and (10) separately handle the lists that are not large. Taking the larger of the two lower bounds suffices for $T\ge\exp(a^{0.97})S$, without any disjointness assumption.

At negative sign all source lists are large. This finishes (3) in both signs and proves the theorem. $\square$

## 8. What strictness means

For example take $b=a+2$, $c=a$, and for $a>501$ take
$$
                 \lambda=(503a,\ a^{a-501},\ 0^{500}).
$$
Here $\alpha=(502a)$ and $\beta=(a^{502})$, so (2) holds for all sufficiently large $a$. For even $a$ the source is positive. In fact a real highest polynomial of type $\lambda/2$ with site degrees $b/2$ exists by matrix Cauchy and the two-coordinate strings, balancing the weight one step at a time. Squaring and summing over permutations gives a nonzero real sum of squares of the required type.

For odd $a$, both $S$ and $T$ vanish eventually in this family. In the two mixed tensor products from Section 2 the required lists have no repeated atoms. Their numbers of coordinates are bounded and their mean degrees are bounded, so at least half the sites would have to be distinct among a fixed finite set of atoms. This is impossible for unbounded $a$. Thus (3) gives strict inequality whenever $S>0$ in its range, with no universal positivity assertion at negative sign.
