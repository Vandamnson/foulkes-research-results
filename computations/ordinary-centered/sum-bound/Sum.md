# Ordinary Foulkes comparison through the sum of the two degrees

## 1. Statement

[Proof guide](README.md) · [Further range](Larger.md) · [Review](REVIEW.md)

**Theorem.** Suppose $a\ge3$, $b\ge2a+1$, and $\lambda$ is a partition of $ab$. In characteristic zero,

$$
 d=ab-\lambda_1\le a+b
 \quad\Longrightarrow\quad
 [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].                    \tag{1}
$$

This is a comparison of the full multiplicities at all heights. Together with the [earlier proposed bound](../triple-degree/Comparison.md) it gives the range $d\le\max(3a,a+b)$ for $b\ge a\ge3$. The proof below of (1) is independent of that earlier argument.

The idea is to remove both degree caps in the character calculation. The error terms cancel in pairs up to $d=a+b$. It remains to compare two spaces of relations on centered sites. We give each group of relations on $b$ sites a separate profile of power-sum degrees on $a$ sites. In each profile a degree-$a$ factor supplies relations with the other factors. A collision of profiles at the last degree requires two independent subspaces inside one profile.

## 2. Removing both caps

Use an alphabet $V$ large enough for the tail $\rho=(\lambda_2,\lambda_3,\ldots)$, of size $d$. Write $V_j=\operatorname{Sym}^j V$. Let

$$
 R=\operatorname{Sym}\Big(\bigoplus_{j\ge2} V_j\Big),\qquad
 P_n=\operatorname{Sym}\Big(\bigoplus_{2\le j\le n} V_j\Big).
$$

We reserve $p$ without an argument for a count of boxes later in the proof. A generator $p(f)$ for $f\in V_j$ has degree $j$ and evaluates as the sum of $f$ over the sites. The sites are centered, meaning their vector sum is zero. Thus $p(V_1)=0$. Write $A_n$ for the invariant ring of $n$ centered sites under permutation of the sites, with no cap on individual degrees. Let

$$
 I_n=\ker(R\to A_n),\quad J_n=(p(V_j):j>n)\subset R,\quad
 K_n=\ker(P_n\to A_n).
$$

Both evaluation maps are onto. Indeed before centering the distinct-site sums on lists of positive-degree monomials span the invariants. They are the evaluations of

$$
 M(f_1,\ldots,f_l)=
 \sum_{\pi\vdash[l]}\prod_{C\in\pi}(-1)^{|C|-1}(|C|-1)!
                             \,p\Big(\prod_{i\in C}f_i\Big).        \tag{2}
$$

This follows by inclusion-exclusion, or by multiplying the previous sum by the last power sum and subtracting all collisions. In the formal ring with degree-one generators included, these expressions are triangular with unit diagonal in the number of factors. The lists of length at most $n$ give an orbit basis up to nonzero scalars. After setting the linear power sums to zero, the longer lists still span $I_n$. Taking invariants commutes with this quotient by averaging. To eliminate generators of degree greater than $n$, use (2) with more than $n$ linear arguments. Its single-factor term has nonzero coefficient, and all other factors have smaller degrees. In particular

$$
                         [K_n]=[P_n]-[A_n]=[I_n]-[J_n].           \tag{3}
$$

Brackets denote characters. All uses of differences are in a fixed degree.

**Cancellation lemma.** For $d\le a+b$ and $\lambda=(ab-d,\rho)$ dominant, the ordinary target multiplicity minus the source multiplicity is

$$
                 [s_\rho]\big([K_a]_d-[K_b]_d\big).                \tag{4}
$$

To see this, first include linear generators and use uncentered sites. In homogeneous degree $e$, let $B_{n,m}(e)$ count the monomial orbits with at most $n$ positive sites and degree at most $m$ at each. This is the coefficient character with first-letter power $nm-e$ in $h_n[h_m]$ on one extra letter and $V$. By the Weyl alternant for the first letter, the multiplicity is the coefficient of $s_\rho$ in

$$
                \sum_{i=0}^d (-1)^i [\wedge^i V]\, B_{n,m}(d-i).
$$

Indeed the first-letter factors in the Weyl denominator are $\prod_{v\in V}(1-v/x)$ in alphabet notation. The corresponding operation on uncapped invariants removes the mean, a free copy of the linear variables. For $e\le n+m$, every orbit containing a site of degree $>m$ has at most $n$ positive sites. Thus the loss from imposing the cap is the same as in the unrestricted orbit algebra. Before centering, that algebra is polynomial on generators of all positive degrees, and the forbidden orbits span exactly the ideal of generators above degree $m$ by (2). Alternation removes the free linear variables there as well, leaving $[J_m]_d$. Thus the character to test is $[A_n]_d-[J_m]_d$. Taking the difference for $(n,m)=(b,a),(a,b)$ proves (4).

There are no relations $K_b$ for $d\le b$. Henceforth write

$$
               d=b+1+e,\qquad 0\le e\le a-1,\qquad
               \rho=(d-p,\nu),\quad p=|\nu|.
$$

We compare $K_b$ and $K_a$ directly. In particular, $p$ counts boxes below the first row of the **tail**.

## 3. What must be supplied

Separate the letter $x$ from the alphabet $Y$ of remaining letters. For a degree-$d$ representation, retain at $x$-degree $d-p$ the space killed by all raising operators from $Y$ into $x$. Its character on $Y$ records the multiplicities of $(d-p,\nu)$ as coefficients of $s_\nu$. This follows by imposing the remaining highest equations on $Y$. The operation is additive on characters by complete reducibility.

We use the following description for a product of symmetric powers, allowing symmetries of equal slots. Represent a factor of degree $j$ by forms at a slot with coordinates $(x_i,y_i)$, and dehomogenize by $w_i=y_i/x_i$. The raising equations say that the resulting polynomial is invariant under translating all the vectors $w_i$ together. If one distinguished slot has degree $r$, evaluation at $w_0=0$ is therefore injective on this space. Its inverse on the image replaces the other $w_i$ by $w_i-w_0$. For $p\le r$ this works on every polynomial of marked degree $p$ obeying the individual slot bounds. For $p>r$ we still have the upper bound by that polynomial space. The rule applies with all permutations among the other slots.

Index profiles by lists of counts $n_m\ge0$ for $m\ge1$ with

$$
           \sum_m m n_m=e,\qquad L=\sum_m n_m,\qquad
           r=b+1-L,\qquad
           B(n)=\bigotimes_m \operatorname{Sym}^{n_m}(V_{m+1}).
$$

The $L$ slots of this tensor product will be called the original slots. A slot of size $m+1$ has allowable marked degrees $0,\ldots,m+1$. A choice of marked degrees means a multiset at each slot size. If $l_{m,j}$ of the size-$m+1$ slots have marked degree $j$, the associated space on $Y$ is

$$
                  \bigotimes_{m,j}
                \operatorname{Sym}^{l_{m,j}}(\operatorname{Sym}^j Y).
                                                                    \tag{5}
$$

Here $\operatorname{Sym}^0 Y$ has dimension one.

**For $p\le a$.** The required character for $K_b$ is exactly the sum of (5) of total marked degree $p$ subject to two rules.

* A size-two slot may have marked degree zero or two.
* At least one slot has its full size as marked degree.

For the calculation put $H_j=\bigoplus_{i=0}^j\operatorname{Sym}^i Y$, and let $\mathcal S(u^m W)=\sum_{l\ge0}u^{ml}[\operatorname{Sym}^l W]$. In uncentered degree $d-i$, an orbit on more than $b$ positive sites consists of nonsingletons with total excess $f=\sum m n_m\le e-i$ and $d-i-f-L$ singleton sites. The latter supply one symmetric power of degree at least $b+1-e\ge a$. Thus after removing the first row the other slots contribute unrestricted $H_{m+1}$ at marked degrees through $a$, even in the presence of the alternating factor $\wedge^i V$. For this last assertion, any polynomial functor $F(V)$ attached to a distinguished factor $V_R$, $R\ge p$, contributes $F(1+Y)$ in marked degree $p$ by horizontal Pieri and branching. Indeed the intermediate diagram interlaces $(d-p,\nu)$, and its first part is at most $d-R\le d-p$.

The excess bound gives a factor $1/(1-u)$. Alternation for centering gives $\sum_i(-u)^i [\wedge^i(\mathbf1\oplus Y)]$. Together they cancel the marked degree one in the size-two factor. For $I_b$ the result in marked degree $p$ is therefore the corresponding part of

$$
          [u^e]\ \mathcal S\big(u(\mathbf1\oplus\operatorname{Sym}^2 Y)\big)
                   \prod_{m\ge2}\mathcal S(u^m H_{m+1}).           \tag{6}
$$

For $J_b$ there can be only one high generator, since $d<2(b+1)$. Its residual degree runs from zero to $e$. Removing its first row gives the marked degree $p$ part of

$$
                [u^e]\ \frac{1}{1-u}
                           \prod_{m\ge2}\mathcal S(u^m H_m).
$$

This is precisely the portion of (6) with no fully marked slot. Subtraction by (3) proves both rules.

**For $p>a$.** It suffices to supply the corresponding part of

$$
                         \sum_n [V_r\otimes B(n)].                  \tag{7}
$$

Indeed $K_b$ is an image of $I_b$ after eliminating the high powers on $b$ sites. Every list of length greater than $b+1$ in degree $d$ has a linear argument, since $d<2(b+1)$. Remove that argument in the collision recursion for (2). Its separate power sum is zero, leaving only lists shorter by one. At length $b+1$ the nonsingletons have excess exactly $e$, giving (7). For each profile we may use the upper bound by all spaces (5) at degree $p$. Since $p>a>L$, at least one slot carries two or more marks. In one case below we keep the sharper tensor (7).

## 4. Relations supplied by a largest slot

Filter $P_a$ first by number of power sums, taking the lowest order of a relation. Within an order take profiles of **larger** sum of squared slot sizes first, breaking ties arbitrarily. Take the associated graded of $K_a$ for this finite filtration in degree $d$. It has the same total character as $K_a$. In each profile we can label slots and pass to coinvariants for permutations of equal sizes.

**Pair lemma.** On any pair of sizes $a,t$ with $2\le t\le a$, every Pieri summand $(a+t-j,j)$ with $j\ge2$ belongs to the graded relation space, also after multiplication by the other factors and projection to the profile. For $t=a$ one need only consider even $j$.

Here is a proof using a single tree from the [pair calculation](../moment-deformation/Jets.md). Use $j$ edges at one central vertex, with a separate leaf at each edge, and put $x\otimes y-y\otimes x$ on each edge. Multiply incident letters at the center into one argument. Add $a+t-2j$ individual arguments $x$ and apply (2) multilinearly. There are $a+t-j+1>a$ arguments since $j\le t$. The one-factor term vanishes by alternation. Express any high generator in the remaining terms by low generators using Section 2. A high generator has order at least two after this substitution, so at order two we just omit every split with a size greater than $a$.

At the split $a,t$ all edges have to cross the two slots. The resulting vector is proportional to
$(x_1y_2-y_1x_2)^j x_1^{a-j}x_2^{t-j}$. Up to a nonzero factor its coefficient is

$$
             \frac{(t-1)!}{(t-j)!}
                       +(-1)^j\frac{(a-1)!}{(a-j)!}.
$$

Indeed when the center is on the first side, the two factorials in (2) are $(a-j)!$ and $(t-1)!$, with $\binom{a+t-2j}{a-j}$ choices for the unpaired letters. The reverse assignment gives the other term. This is nonzero for the stated summands. All other unordered splits have strictly smaller sum of squares. The displayed vector generates the desired pair summand. Multiplying the relation by the other factors keeps the strict inequality on profiles. This proves the lemma.

In particular, any product containing two two-by-two minors between the same pair of slots of sizes $a,t$ lies in the relation space of the profile. Indeed those minors contribute two exterior squares, so the first part for the pair is at most $a+t-2$ by Pieri. We will often realize the minors by using two entries of $w_i-w_0$ and then homogenizing against a slot of size $a$.

**A dimension consequence with one additional slot.** Suppose the profile contains a distinguished size-$a$ slot, a size-$t$ slot distinct from the other sizes and smaller than $a$, and $L<a$ original slots of sizes below $a$. For $p>L$ its relation space contains in character at least the corresponding part of

$$
                          V_{a+t}\otimes B(n).                     \tag{8}
$$

To prove this, in addition to the relations, quotient by the summands with $j\ge1$ on the distinguished pair $a,t$. We claim the resulting space has no type with $p>L$. We show this before imposing the symmetries on the original slots. Products of column minors span the highest vectors of shape $\rho$ and of the prescribed slot degrees. This follows from the Young symmetrizer construction, by antisymmetrizing columns and then mapping the letters to their slots. A column of height $h$ uses $h$ distinct slots and the first $h$ letters. It contributes $h-1$ to $p$.

A minor using both distinguished slots is zero in this quotient by expansion in those slots. A product with two minors using the size-$a$ slot and the same original slot is zero by the pair lemma. Thus the sum of $h-1$ on columns containing the size-$a$ slot is at most $L$ in any surviving product. Fewer than $a$ of its occurrences are then in nonsingleton columns. Use a singleton from that slot and a nonsingleton column missing it, which exists because $p>L$. Laplace expansion with a repeated first row replaces a slot of this column by the distinguished size-$a$ slot and moves the displaced slot to the singleton. In each term the indicated sum strictly increases. Iteration proves the claim.

This quotient calculation also works after imposing the original slot symmetries. Consequently the relation space surjects onto the $j=0$ summand of the pair in the indicated types, which proves the character bound (8). This argument does not require the $j=0$ summand itself to consist of relations.

## 5. Assigning distinct profiles

For each list $n$ in Section 3, keep the $L$ original sizes and split the remaining degree $r=b+1-L$ into additional sizes. Write $r=qa+t$, $0\le t<a$. Use

$$
 \begin{array}{c|l}
   t=0& q\text{ copies of }a\\
   2\le t<a & q\text{ copies of }a\text{ and one }t\\
   t=1 & q-1\text{ copies of }a,\ \text{one }a-1,\ \text{one }2 .
 \end{array}                                                       \tag{9}
$$

Since $r\ge a+3$, at least one extra size is $a$ in every case. The number of factors is $L+\lceil(b+1-L)/a\rceil$. As $L$ increases by one this increases by one, except that it remains constant when the old $t$ is 1. For a fixed $L$ one recovers the original sizes by multiset subtraction. At a possible tie between $L$ and $L+1$, the additional sizes for $L+1$ include one more $a$ than those for $L$. An original size $a$ requires $e=a-1$ and $L=1$. Thus the only possible overlap is between that single size and the original pair $a-1,2$. We give the single size its own construction below.

### At most $a$ marks

First assume all original sizes are below $a$. Use the spaces (5) prescribed by (6) after subtraction. On each slot replace $w_i$ by $w_i-w_0$ for one extra slot of degree $a$. Homogenize in the prescribed sizes, using pure $x$ powers on unused slots, and symmetrize equal slots. There is enough degree since $p\le a$. The result is killed by the raisings into $x$ and is equivariant in the marked letters. A fully marked original slot has at least two entries, so the pair lemma puts the result in the relation space.

These maps are jointly injective in this profile. Set the marked coordinates on every slot of size $a$ to zero and dehomogenize. The original polynomial returns, multiplied in each equal-size symmetric algebra by the fixed pure $x$ factors from (9). Multiplication by those fixed factors is injective in a polynomial ring. This also proves independence when a smaller extra slot happens to have an original size.

### More than $a$ marks

An original slot of size $a$ alone cannot supply this many marks. For the other lists, we have the following possibilities.

* If $q=1$, then $r=a+t$ and $t\ge a+2-L$. Every original size is at most $e-L+2\le a+1-L$. Thus $t$ is distinct and (8) supplies exactly the required bound (7) since $p>a>L$.
* If there are two or more additional slots of size $a$, use two of them for the differences. The total marked degree is at most $e+L\le2a-2$. Choose an original slot with two or more marks and assign two of its entries to the first size-$a$ slot. Distribute the remaining entries between the two slots within their capacities. Each entry from original slot $i$ assigned to slot $j$ is replaced by the corresponding entry of $w_i-w_j$. This is a linear equivariant operation by polarization of each marked symmetric power. Make a fixed choice for each list of marked degrees on labeled slots before symmetrizing equal sizes. The same zero-coordinate test proves joint injectivity. The two selected entries ensure membership by the pair lemma.
* The remaining split is $r=2a+1$, with extra sizes $a,a-1,2$. If $a-1$ is absent among original sizes, use $a$ and $a-1$ as the two recipients. Their capacity is $2a-1$. Assign the selected two entries to the size-$a$ slot. Set both recipient sizes to zero in the marked coordinates for the independence test.
* If $a-1$ occurs among the originals in this last split, its excess is $a-2$. Since $p>a$, the only possibility is the original pair $a-1,2$, $e=a-1$, $p=a+1$. Both originals are fully marked. Assign one entry of the first original to the extra size-two slot and all remaining entries to the size-$a$ slot. The original size-two slot still has two entries paired with the latter. After setting the marked coordinates of the size-$a$ slot to zero, keep just terms with exactly two marked slots. The term using the extra size-two slot has three marked slots, since $a-2\ge1$. What remains is the original polynomial times fixed pure $x$ factors. This works also at $a=3$ with coincident sizes.

In all of these uses of polarization we normalize so that identifying the copies of one original vector gives the identity. Thus no chosen summand vanishes from the symmetrization. Where (8) is used, only the character inequality is needed.

### A single original size $a$

Here $e=a-1$, $L=1$, $r=b$. By the subtraction in Section 3 the only contribution is one copy for $p=a$, $\nu=(a)$. At least two slots of size $a$ are available in the full profile. Select two of them, called $A,B$. There is another slot $C$ of size at least $a-2$. Indeed for $t\ne1$ there are at least three slots of size $a$, and for $t=1$ one can use $a-1$. With just one marked letter, use

$$
                      (w_A-w_B)^2(w_C-w_A)^{a-2}.                 \tag{10}
$$

Homogenize and symmetrize all equal sizes, choosing $C$ of size $a-1$ if $t=1$. This belongs to the relation space and gives a highest vector if nonzero.

For a direct test set one size-$a$ coordinate $w$ to one and all other coordinates to zero. Only assignments putting that coordinate at $A$ contribute. Their common value is $(-1)^{a-2}$, so (10) survives. On the other hand setting **all** size-$a$ coordinates to zero kills (10). It is therefore independent of the low-mark copies in the possible overlapping profile, where the latter test was injective. The high-mark construction there is in a different marked degree.

This supplies every required copy in a separate graded subspace or with the independence test just given. The profile and order filtrations preserve the total character, so $[K_a]_d\succeq[K_b]_d$. The cancellation lemma proves (1).

## Scope of the argument

The first obstruction to the cancellation lemma occurs in degree $a+b+1$. Before centering an orbit may then have both too many positive sites and a site above the degree cap. Also, the excess budget for the profile construction can now produce a slot of size $a+1$. The [further range](Larger.md) keeps both caps and moves the marked entries when there is enough room. It does not require the cancellation in (4). The unrestricted ordinary conjecture remains unresolved here.
