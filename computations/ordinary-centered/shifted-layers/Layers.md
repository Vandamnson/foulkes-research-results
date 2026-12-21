# Shifted layers and ordinary Foulkes multiplicities

Research draft of 20 December 2026. We propose a bound with one logarithm for the area of a possible counterexample in the first $b$ columns. The main construction uses columns of different heights in a single interpolation matrix. Independent review and formal verification are pending.

## 1. The area bound

Let $1\le a<b$, $k=b-a$, $y=\log b$ and $\lambda\vdash ab$ with at most $a$ rows. A partition with more rows has zero source multiplicity by Pieri. Over $\mathbb C$ write
$$
 \begin{aligned}
 S&=[s_\lambda]h_a[h_b], & T&=[s_\lambda]h_b[h_a],\\
 D_j(\lambda)&=\dim\mathbf S_\lambda(\mathbb C^j),&
 G&=\log\frac{D_b(\lambda)}{D_a(\lambda)} .
 \end{aligned}
$$
Write $m_l=\lambda'_l$, using zero columns as needed. The area we measure is
$$
                  N=\sum_{l=1}^b m_l=\sum_i\min(\lambda_i,b).
$$

Also put
$$
       W=\#\{l\le b:m_l>b/2\},\qquad
       M=\sum_{l\le b,\ m_l\le b/2}m_l .
$$

**Theorem 1.** There is an absolute constant $C$ such that
$$
 \boxed{\quad kN\ge C b^2\log b
 \quad\Longrightarrow\quad T\ge e^{G/2}D_a(\lambda)
                      \ge e^{kN/(4b)}S,\quad T>0.\quad}             \tag{1}
$$
The same conclusion holds if $\min(M,G)\ge Cb\log b$. The latter condition can be useful for long rows even when the gap is too small for the area test.

The [preceding draft](../orbit-orders/Orders.md) obtained the area condition with $(\log b)^2$ and a separate one-logarithm bound for columns taller than $b/2$. We use its interpolation lemma, its construction for a single range of heights and its tall-column estimate. Our proof of (1) does not specify a numerical cutoff.

At a fixed limiting ratio $b/a>1$, a counterexample would have $N=O(b\log b)$. In particular, at most $O(\log b)$ rows could extend beyond column $b$, and the remaining rows together would contain $O(b\log b)$ boxes. If $N$ is a positive fraction of $b^2$, a sufficiently large multiple of $\log b$ for the gap suffices. Since $N\le ab$, (1) by itself gives no comparison for bounded gaps at large $b$.

**The idea.** A product of initial minors can distinguish an ordering of the slots by its order of vanishing. We arrange slots in layers. A test takes one copy of each symbol, moving across layers by an amount given by a digit of the symbol. The resulting equalities add up to a sum of squares. This permits an alphabet growing with the available heights. To use the gain across many scales, we assign separate groups of slots to separate heights. Large minors must also use the rows built for the smaller ones. We give these rows exactly enough slots and keep track of the extra degrees they consume.

## 2. The cost of interpolation

For a $b$ by $b$ variable matrix $X$, let $[I]$ denote the minor on its first $|I|$ rows and the columns $I$, in increasing order. Write $X_\pi$ for the matrix with column $i$ equal to column $\pi(i)$ of $X$. Select some columns of $\lambda$, leaving a diagram $\mu$. Each selected height prescribes the size of one set $I$, called a test. We seek products of these minors $P_\sigma$, one per permutation, with a common vector of slot degrees whose entries differ by at most one, and with
$$
                 (P_\sigma(X_\pi))_{\sigma,\pi\in\mathfrak S_b}
                 \quad\text{invertible over }\mathbb C(X).         \tag{2}
$$

**Facts used from the preceding draft.** By [Lemma 2](../orbit-orders/Orders.md#2-interpolating-the-order-of-the-slots), such products give $T\ge D_b(\mu)/(b!(e(a+1))^b)$. Indeed, multiplying a residual highest polynomial of the complementary degrees by each product and averaging gives a joint injection by (2). The residual degrees are balanced, hence their weight space has maximal dimension. The two factors in the denominator bound the number of averages and the number of weights. Matrix Cauchy and Weyl dimension give
$$
 S\le D_a(\lambda),\qquad G\ge k\sum_{i=1}^a\log(1+\lambda_i/b)
                          \ge kN/(2b).
$$
Consequently it suffices on any sequence with $G/(by)\to\infty$ to obtain (2) with
$$
        \Delta=\log D_b(\lambda)-\log D_b(\mu)=O(by).                \tag{3}
$$
Indeed $\log(b!)+b\log(e(a+1))=O(by)$ and then $T\ge D_b(\lambda)\exp(-O(by))$.

By [Proposition 3](../orbit-orders/Orders.md#2-interpolating-the-order-of-the-slots), for large $b$ and integral $10^5y\le H\le b/2$, some $t\le e^{260}(b/H)y$ works for any $t$ heights in $[H,\min(2H,b/2)]$, giving (2). We will use this fact for two preliminary reductions. Also the conclusion of (1) already holds if $kW\ge e^{280}by$, where $W$ counts heights above $b/2$ in the first $b$ columns.

For a height $m$ put
$$
             R_m=\sum_{i\le m<j\le b}
                   \frac1{\lambda_i-\lambda_j+j-i}.
$$
If no two selected indices are consecutive in the original diagram, then $\Delta\le2\sum_{\text{selected}}R_{m_l}$ by [Lemma 4](../orbit-orders/Orders.md#8-the-cost-of-tall-columns). In fact each denominator decreases by the number of selected indices in $(\lambda_j,\lambda_i]$, at most half the denominator. The bound follows from $-\log(1-x)\le2x$ for $0\le x\le1/2$.

**Lemma 2.** For any $n$ positive columns with $1\le n\le b$,
$$
           \sum_l R_{m_l}/m_l\le 2n+2\log\binom{b+n}{n}.
                                                                    \tag{4}
$$
If all have height at least $H$, at least half satisfy
$$
            R_{m_l}/m_l=O\big(1+\log(b/\max(n,H))\big).
                                                                    \tag{5}
$$

**Proof.** For a column of height $m$, terms with $j\le 2m$ cost at most $2m$ before division, since at most $d$ pairs straddle $m$ at distance $d$. For fixed $j>2m$, the denominator is at least $j/2$ plus the number of listed heights in $[m,j)$. Sort listed heights below $j$ in decreasing order. The count is at least the one-based rank, including the benefit of all ties. Summing over $i$ and dividing by $m$ leaves at most $2/(j+\mathrm{rank})$. The sum over columns is at most $2\log(1+n/j)$. Summing over $j$ gives (4). Using just $j/2$ gives the individual bound $O(1+\log(b/H))$. Combine this with (4), $\binom{b+n}n\le(e(b+n)/n)^n$ and the bound of twice the mean for at least half the list.

We will also use
$$
                         \sum_{l:\ 1\le m_l\le E}R_{m_l}\le Eb .    \tag{6}
$$
For each $i<j$ with $i\le E$, at most $\lambda_i-\lambda_j$ columns contribute the reciprocal of the same denominator.

## 3. Interpolation at several heights

The next statement is independent of the partition. It uses a real parameter $u\to\infty$ with $u\le y$ and integers
$$
               L=\lfloor e^{u/8}\rfloor,\qquad
               r=\left\lceil\frac{y}{\log L}\right\rceil.
$$
Thus $r$ is of order $y/u$ and $r=o(y)$. All estimates in the construction are uniform in the groups.

**Proposition 3.** There are absolute constants $J,B,K$ with the following property for all sufficiently large $u$. Split $b$ slots into groups of positive sizes $b_i$. Give the groups increasing integral scales $H_i$, and put $d_i^{\ast}=b_i/H_i$. Assume
$$
 H_i\ge y e^u,\qquad d_i^{\ast}\ge e^{u/2},\qquad
 H_{i+1}\ge J H_i,\qquad d_{i+1}^{\ast}\le d_i^{\ast}/J .                  \tag{7}
$$
For each $i$ supply at least $\lceil 2Brd_i^{\ast}\rceil$ test sizes in $[H_i,2H_i]$. Also supply sizes between one and $E=\lfloor H_1/128\rfloor$ of total sum in $[Kby,2Kby]$. Then we can use a sublist from each group and all the small sizes to obtain the balanced products of (2).

We prove this in Sections 4 through 8. Constants are chosen independently of $b,u$. We take $J$ sufficiently large for the geometric sums below, $B$ sufficiently large compared with the costs of the prescribed tests, then $K$ sufficiently large for the final balancing. Increasing the lower threshold for $u$ is allowed after making these choices.

**How the orders are used.** At a special square matrix $Q$, each allowed entry is a distinct indeterminate times $z^p t^s$, with nonnegative integral exponents. Other entries are zero. Compare orders $(p,s)$ lexicographically. A minor has the least order of a matching of its rows to its columns, or infinite order if there is no matching. Distinct matchings use distinct monomials in the indeterminates. Products add orders. We will arrange a unique minimum in each row of (2), at $\pi=\sigma$. This gives a unique determinant term of least order and proves invertibility.

## 4. The matrix

Within a group write $H=H_i$, $D=d_i^\ast$,
$$
                q=\lfloor H/2048\rfloor,\qquad h=32q .
$$
Divide its slots equally up to rounding into eight colors $c=0,\ldots,7$. In each color form $d$ complete layers of $h$ slots and possibly one partial layer. A slot has a layer number $j$ starting at zero and a symbol $x$ between zero and $h-1$. The partial layer $j=d$ uses an initial segment of the symbols. Uniformly $d=(8+o(1))D$. We have
$$
                 L=o(D),\qquad Ly=o(Dr),\qquad rL=o(q).
                                                                    \tag{8}
$$
These follow from $D\ge e^{u/2}$, $H\ge ye^u$ and $r$ of order $y/u$.

The last $L$ complete layers and the partial layer are special. Name the first three of these complete layers the anchors $0,1,2$, using their order within the last $L$. All other complete layers before the last $L$ are ordinary. Every symbol has $(8+o(1))D$ ordinary copies in a color. We use 40 classes across the entire matrix.

* First come eight ordinary classes in color order.
* Then in each color come four special classes, one for each anchor and one for the remaining special slots.

The same class in different groups has the same rank, numbered from $0$ to $39$. The first $E$ rows of $Q$ allow every slot, with primary exponent equal to its class rank and secondary exponent zero.

**Rows of a group.** Give group $i$ the $17h$ consecutive rows ending at position $H_i$, supported only on its own slots, with primary exponent zero. Every row outside these lists and the first $E$ rows is unrestricted with both exponents zero. The first list begins after $E$, and each later list begins after $2H_{i-1}$, since $17h\le17H_i/64$ and $J$ is large. Thus a test of group $i$ sees exactly the constrained lists through $i$ and the first $E$ rows.

Choose two auxiliary colors $P(c),P'(c)$. For $c\ge2$ these are the next one and the next two in the cycle $2,3,4,5,6,7$. For each of $c=0,1$ take $P(c)=2$ and $P'(c)=3$. In color $c$ the ordinary symbol of a slot is $x$. Its second label is $x$ except on anchors $1$ and $2$, where it is respectively $\tau(x)$ and $\eta(x)$, for
$$
               \tau=(0\ 1\ \cdots\ h-1),\qquad \eta=(0\ 1).
$$

* For each $c,x$ a row $R_{c,x}$ sees all slots with color $c$ and symbol $x$, and all slots of color $P(c)$. A row $R'_{c,x}$ uses the second label and $P'(c)$ instead. These $16h$ rows have secondary exponent zero.
* The remaining $h$ rows are divided into 16 banks, one for each color and each half of its symbol interval. Bank $\ell$ has $2q$ rows $B_{\ell,s}$, $0\le s<2q$. Number banks from zero. Each row has a reserve of all copies of symbol $2q\ell+s$ in three distinct colors in $\{2,\ldots,7\}$, excluding its own color $c$ and every $f$ there with $P(f)=c$ or $P'(f)=c$. At most three colors are excluded. Reserves are disjoint and have exponent zero.

Away from its reserve, $B_{\ell,s}$ sees just the slots in its own color and half. Put $x_0=x\bmod q$. The secondary exponent on such a slot is
$$
                 1+(q+1)(s-x_0)^2+\epsilon .                       \tag{9}
$$
For $s-x_0=pL+v$ with $0\le p<r$ and $0\le v<L$, take $\epsilon=1$ if digit $p$ of the layer number $j$ in base $L$ differs from $v$, and zero otherwise. For all other differences set $\epsilon=0$. Digit zero is the units digit. The $r$ digits suffice since $L^r\ge b$ and the symbols and layer numbers are less than $b$.

## 5. Recovering the symbols

Describe the tests for the identity ordering. A label test for $R_c$ has exactly $h$ slots of color $c$ in the current group, with each symbol once, and no slots of color $P(c)$ there. A test for $R'_c$ uses the second labels and excludes $P'(c)$. We call the specified $h$ slots the queries. Each test will use only earlier groups and its own group. Section 7 fills it to the prescribed size.

Suppose a permutation preserves classes and gives a nonzero product. We first show inductively that it preserves groups. Suppose earlier groups are preserved. In an $R_c$ test each of its $h$ rows needs a current-group slot of color $c$, since the auxiliary color cannot occur there. All $h$ queries must therefore stay in this group, and their images must have all symbols once. Our tests cover every slot by such queries. This proves the induction, beginning with the first group. The analogous assertion about second labels now holds in each $R'_c$ test. Only color preservation and the coverage by $R_c$ tests were needed to fix groups.

In each group and color make the following tests.

**Complete layers and anchors.** Take every complete layer as an $R_c$ test. The image symbols in layer $j$ give a permutation $\rho_j$ of the symbols, regardless of the destination layers. For each consecutive pair among the last $L$ complete layers and each of the $\lceil\log_2 h\rceil$ binary digits, use an $R_c$ test taking the symbols with bit one in the first layer and those with bit zero in the second. Since the images give all symbols, the two permutations have identical images of each bit set. They are equal. Write $\rho$ for the common permutation.

For anchor pairs $(0,1)$ and $(0,2)$ repeat the bit tests using second labels and $R'_c$. Classes preserve each anchor within the group and color. On the three anchors the induced permutations of second labels are $\rho,\tau\rho\tau^{-1},\eta\rho\eta^{-1}$. The bit tests make these equal. Any permutation commuting with the cycle is a power of it, and for $h>2$ only its identity power preserves the transposed pair $\{0,1\}$. Thus the last $L$ complete layers have their symbols fixed.

**Shifted layers.** Let $v(x)$ be one of the $r$ base-$L$ digits of $x$. For each $s=0,\ldots,d-1$ take the $R_c$ test querying symbol $x$ from layer
$$
                            j=(s-v(x))\bmod d .
$$
Here and below residues use the least nonnegative representative. Each test sees all symbols once after permutation. Sum the changes of their digit values, weighting test $s$ by $s$. The result is
$$
 0=\sum_{j,x}\big((j+v(x))\bmod d\big)\big(v(\rho_j(x))-v(x)\big).
$$
A wrap is possible only in the last $L$ layers, where the difference already vanishes. We can drop the reduction modulo $d$. The terms weighted by $j$ sum to zero in each layer. Since $\rho_j$ preserves the sum of the squared digits, what remains is
$$
              0=-\frac12\sum_{j,x}\big(v(\rho_j(x))-v(x)\big)^2 .
                                                                    \tag{10}
$$
Doing this for all digits fixes every symbol in every complete layer.

**Partial layer.** Use all its slots, completed to a transversal by the missing symbols from anchor zero, as an $R_c$ test. Do the same for each subset cut out by a binary bit one in the partial layer. The already fixed symbols in the anchor force the partial symbol set and each bit subset to map onto itself. This fixes the symbols pointwise. In particular the promised coverage of all positions holds.

## 6. Recovering the layers

Split the $h$ symbols in each color into 32 consecutive batches of size $q$. For each batch, each layer meeting it and each digit $p$ of the layer number, make a digit test. Its queries are the slots of that layer in the batch. If $v$ is the digit in question, declare active the rows in that bank with indices
$$
                        s=x_0+pL+v
$$
for the queried symbols. These lie below $2q$ by (8) and are distinct. Exclude the entire reserves of these rows from the current group in this test. Within the queried color and half take only the queries.

Once groups, colors and symbols are fixed, each active row has to use a query. Their numbers agree. The increasing matching of indices $s$ to residues $x_0$ minimizes the sum in (9) uniquely. Indeed uncrossing a pair decreases the sum of squares by at least two, and the bit penalties can change by at most two. The increasing matching has the same square terms as at the identity. At the identity all its penalties vanish. Equality for this test requires the layer digit at every query to be unchanged. Other rows can only add nonnegative secondary orders.

The fillings will realize zero secondary cost on all other rows at the identity. Consequently, among class-preserving permutations with finite order, equality in the secondary bound across all tests requires every layer digit to be fixed. Together with Section 5 this determines every slot.

**Counts.** In one group the number of tests specified so far is
$$
                  O(D+Ly+Dr+y)=O(Dr).
$$
There are eight colors and 32 batches per color. A given ordinary slot is queried $O(r)$ times, once in its complete layer, once per shift digit and once per layer digit. A special slot is queried $O(y)$ times, since a layer has at most two neighbors in the chain and only the three anchors have extra duties. The separate bound for special slots is important when the number of layers is small relative to $y$.

## 7. Filling the tests

For each prescribed test assign any available size in its group. We specify distinct representatives at the identity for the rows requiring them. All added positions in this section are ordinary unless explicitly designated as queries or chosen by the final degree completion.

**Earlier groups.** From each earlier group take exactly one representative per row of its list. Normally use own symbols for both label families and one reserve for each bank row. For a label test targeting color zero in the current group, use the following rule in every earlier group. Write $z$ for the excluded color, either 2 or 3.

* For the same label family in color zero take its $h$ own symbols. For the other family in color zero use its auxiliary color. For color $z$ use both auxiliary colors. All other label rows use own symbols.
* Choose the reserves avoiding $z$. This uses no color zero. Thus exactly $h$ slots in this earlier group belong to the union of colors zero and $z$.

When using a whole auxiliary color for $h$ representatives take one per symbol. The only contribution of earlier groups to any large test is this prescribed number of positions.

**Current group, label tests.** Match the targeted family to its queries and the other family of the same color to its auxiliary color. For the excluded color use both auxiliary colors. Neither is the targeted color, since the successive forward steps on the six-cycle add to at most four. The other label rows use own symbols. Give each bank row a reserve avoiding both the targeted and the excluded colors. For the $E$ dense rows and for the remaining positions take ordinary color zero if $c\ne0$, ordinary color one if $c=0$. Each such test has secondary order zero at the identity. Its primary order there is zero for $c\ne0$ and exactly $E$ for $c=0$. For the latter assertion all slots in colors zero and $z$ are needed by the targeted family in the current and earlier groups.

**Current group, digit tests.** Use the increasing matching for the active rows. Every inactive bank row has a reserve outside $c$ whose symbol index is different from all the active reserve indices. A label family with auxiliary color $c$ uses own symbols, which are untouched by the excluded reserves by construction. Each other family uses its auxiliary color, choosing $h$ positions outside the forbidden symbols. At most $q$ of the $h$ symbols are forbidden there, so two copies per available symbol suffice for this family. Give the dense rows $E$ ordinary slots of color zero. If $c=0$ take these in the opposite half of the symbol interval from the queries. Fill out the test with ordinary color one when $c=0$, and zero otherwise. The identity has primary order zero and exactly the specified secondary cost.

**Availability.** Each test uses fewer than $H$ places for the constrained rows including the $E$ dense rows. The extra positions may serve all unrestricted rows. In the stated choices each ordinary color and symbol needs at most an absolute constant of representatives per test. For example a label family uses at most two, a reserve at most one across all bank rows, and the freely chosen positions can be spread evenly over at least half of the $h$ symbols of the indicated color. Here $2H/h$ is bounded. For a fixed ordinary color and symbol there are $(8+o(1))D$ copies. Cycling through them for these additions gives load $O(r)$ per ordinary position from the prescribed tests of its own group. Indeed label tests add nothing in the queried color, and digit tests use only the opposite half for additions in that color.

**Additional tests.** Put $A=Br$. In each group take further tests until the total number of places in its own tests assigned to the current group first reaches $A b_i$. The places for earlier groups were subtracted in counting towards this total. Each increment is between $0.99H_i$ and $2H_i$ for $J$ large. The prescribed tests use $O(rb_i)$ places, below the target for $B$ large. Thus all tests of group $i$ together number at most $1.1 A d_i^\ast$ for sufficiently large $u$. This is within the supply.

For each additional test use the normal earlier-group rule. In its current group reserve the own symbols for both label families, one reserve per bank row and $E$ ordinary slots of color zero for the dense rows. These reservations have order zero and need at most three copies of any ordinary color and symbol, since the bank reserves avoid zero and $E\le h$. Spread these reservations cyclically, leaving all other places free. The load from these current-group reservations is at most
$$
                  1+\frac{3(1.1)AD}{(8+o(1))D}<0.44A
$$
for $B$ large. All reservations for later groups together add at most $0.01A$ at any slot by increasing $J$ and then $B$. Indeed their number of tests is at most $1.1AD/(J-1)$ and the earlier-group rule uses a bounded number per ordinary color and symbol per test. These choices of $J$ only use absolute bounds. The mean number $a_i$ of final large-test incidences per slot of group $i$ is now determined, including the still free places. We have
$$
                     A\le a_i\le 1.02 A .                           \tag{11}
$$
The overshoot is at most $2H_i/b_i=2/D$ and the later groups add at most $0.01A$ to the mean.

**Degree targets.** Fix an absolute constant $C_0\ge1$ bounding the number of appearances in the prescribed color-zero label tests of each ordinary slot by $C_0r$ and of each special slot by $C_0y$. Include the earlier-group appearances in this count. This bound is independent of $B$ because only the prescribed tests are counted and $\sum_{j>i}d_j^{\ast}\le D/(J-1)$. Increase $C_0$ also to bound all prescribed appearances within a slot's own group. Take $B$ sufficiently large that $C_0r\le0.001A$.

Set the target incidence $v_x$ in the large tests for a slot $x$ in special class number $s=1,\ldots,32$ to $\lceil 20 C_0 (s+1)y\rceil$. Altogether these contribute $O(Ly/D)=o(r)$ to the mean within each group. In ordinary color $c$ of group $i$ use
$$
                  a_i+(c-3.5)A/20+\theta_i ,                       \tag{12}
$$
rounding up or down separately at each slot. Choose the common shift $\theta_i$ so the unrounded total in the group, including special slots, is exactly $a_i b_i$. Such a shift is $o(A)$ because the ordinary proportions are $1/8+O((L+1)/D)$ and the special contribution is $o(r)$. We can round with the same total by rounding up the required number of nonintegral entries. For $B$ and $u$ sufficiently large the ordinary targets lie between $0.8A$ and $1.22A$. By (11) successive ordinary classes are separated across all groups by at least $0.02A$. The gaps to and between special classes are at least $10C_0 y$ since $r=o(y)$.

**Completing the degrees.** In one group let $c_x$ be the target minus all incidences already committed at $x$. These numbers are nonnegative, at least $0.3A$ for ordinary slots and at most a fixed multiple of $y$ for all slots. Fill the free places in additional tests of this group, avoiding repeats within a test. For a set of $s$ such tests let $z_x$ count those already reserving $x$. The integral flow criterion requires that their total free demand be at most
$$
                         \sum_x\min(c_x,s-z_x).                     \tag{13}
$$
Indeed use edges of capacity one from tests to available slots and capacities $c_x$ to the sink. Minimizing a cut on the slot side gives (13). Total demand equals $\sum_x c_x$ by the choice of targets.

For $s\le0.3A$, the ordinary slots alone supply at least $s b_i/2$ since they have proportion tending to one and at most $2H_i$ are reserved per test. For $0.3A<s\le C_2 y$ the right side is at least a fixed positive multiple of $A b_i$ by restricting to $\lfloor0.3A\rfloor$ tests. The demand is at most $2H_i C_2 y=o(A b_i)$ by (7) and $y/A=O(u)$. Choose $C_2$ large enough to bound $v_x/y$ uniformly. For $s>C_2 y$ we have $c_x+z_x\le v_x<s$, so all remaining capacity is available. Integral flow completes all groups. The additional tests still have order zero at the identity.

## 8. Relabeling and the strict minimum

Let $w$ be a fixed integer vector, balanced up to one, of total sum equal to the sum of the sizes used. For the product indexed by $\sigma$, pull every large test back by $\sigma^{-1}$. In the original coordinates of the design, the required incidences of the small tests at $x$ are now
$$
                         n_x=w_{\sigma^{-1}(x)}-v_x .
$$
All are between $Ky/2$ and $3Ky$ if $K$ is large enough, since the small sizes have sum in $[Kby,2Kby]$ and $\max v_x=O(y)$. They are realizable by the same integral flow criterion with no forbidden entries. For $s\le Ky/2$ the capacity is $bs$. For $Ky/2<s\le 3Ky$ it is at least $bKy/2$, exceeding $sE$ since $E=o(b)$. Above this range the full capacity is available. Pull these small tests back as well. The resulting slot degrees are exactly $w$, common to all products.

At $Q_\pi$ the effective permutation of the design is $\gamma=\pi\sigma^{-1}$. Signs from sorting columns do not affect orders. A small test sees only the dense rows, so its primary cost is the sum of the class ranks of its image slots. Write $p(x)$ for the rank of $x$. The primary change from the small tests is
$$
                     \sum_x n_x\big(p(\gamma x)-p(x)\big).         \tag{14}
$$
At each cut between successive classes there are equally many slots crossing in each direction. The contribution of this cut to (14) is at least the upward count times the gap between the least $n_x$ below the cut and the greatest one above. The bounds on $v_x$, allowing one for the rounding of $w$, make this gap at least $0.02A-1$ between ordinary classes and $10C_0y-1$ at every other cut.

Only the color-zero label tests can lower their primary cost. For such a test, let $U$ be the union of colors zero and the excluded color $z$ in all groups. At the identity exactly as many positions belong to $U$ as there are rows of the targeted family of color zero through the current group. Those rows always need that many distinct slots of $U$. Every rank-zero slot also belongs to $U$. Consequently at most the increase in the number of positions in $U$ can be used for rank-zero dense entries in a finite matching. The saving from $E$ is bounded by the number of positions in the test changing class. This argument holds even for permutations mixing the groups.

Charge half the gap at a cut to each slot crossing it, in either direction. Every ordinary slot changing class receives more than $C_0r$ and every special one changing class more than $C_0y$, by the choices of $B$ and $u$. Thus (14) strictly exceeds all possible savings whenever a class changes. If classes are preserved, there are no savings. Nonzero evaluations then preserve groups and symbols by Section 5. The digit tests of Section 6 attain their joint least secondary order only when the layers are preserved as well. The identity attains every stated bound, including the primary bound in each color-zero label test. This proves the unique minimum at $\pi=\sigma$, and with it Proposition 3.

## 9. Finding the groups in a diagram

The construction has a consequence independent of a lower bound on the gap.

**Proposition 4.** For some absolute $C_3$, whenever $W\le b/2$ and $M\ge C_3by$, one has
$$
                      T\ge D_b(\lambda)\exp(-C_3by)>0.
$$

**Proof.** If this fails, take successively larger values of $C_3$ tending to infinity and counterexamples to the displayed bound. Then
$$
               W\le b/2,\qquad M/(by)\longrightarrow\infty,
               \qquad T/D_b(\lambda)<\exp(-C_3by).                 \tag{15}
$$
In particular $b\to\infty$ and $a/y\to\infty$. We pass to subsequences when necessary. Conditions (2) and (3) together contradict (15) by Section 2.

**Two preliminary reductions.** There cannot be a positive fraction of $b$ columns in the first $b$ with heights between $H_0$ and $b/2$ if $H_0/y\to\infty$. By (4) at least half of these would have $R_m/m=O(1)$. Take $H_0$ integral and group the good columns into intervals $[H,2H)$ with $H=2^jH_0$. Some interval has at least $c b H_0/H$ members for a fixed $c>0$, since $\sum_{j\ge0}2^{-j}=2$. Retain the more numerous parity of the original indices. The one-range result of Section 2 gives (2), and nonconsecutive deletion gives (3), contradicting (15). It follows that
$$
                          m_b=O(y),\qquad M=o(ab).                  \tag{16}
$$
Indeed if $m_b/y$ is unbounded use $H_0=m_b$ on a subsequence, discarding at most $b/2$ tall columns. If $M\ge c ab$ then a positive fraction of the first $b$ columns have heights between $ca/2$ and $b/2$, applying the same argument.

For every fixed $F>2$ the heights between $b/F$ and $b/2$ account for $o(M)$ boxes. Otherwise a bounded number of dyadic intervals contain a positive fraction of $M$, and one has a number of columns growing faster than $y$. Their individual $R_m/m$ are bounded in terms of $F$ by the proof of Lemma 2. Again parity and the one-range result give (3). Heights at most $Fy$ also account for $o(M)$ by (15).

**A common range of logarithms.** Divide the remaining short columns among dyadic intervals $[H,2H)$, $H$ a power of two, still cutting off at $b/2$. Let $n_H$ count the columns in each interval. The preceding reductions allow us to retain intervals of total $\sum n_H H\ge M/4$ on which $\min(H/y,b/H)$ tends uniformly to infinity. For clarity, impose a lower cutoff tending to infinity sufficiently slowly, increasing it past each fixed value only once the discarded area among the short columns is at most $M/4$.

Group these intervals by a dyadic real parameter $u=1,2,4,\ldots$ according to
$$
                   u\le\log\min(H/y,b/H)<2u .
$$
There are $O(u)$ intervals in a group, since either $\log(H/y)$ or $\log(b/H)$ lies in this range. The sum of $r=\lceil y/\log\lfloor e^{u/8}\rfloor\rceil$ over the occupied groups is $O(y)$ by geometric summation, as the least $u$ tends to infinity. Since $M/(by)\to\infty$, we can choose one group with
$$
                         \frac{\sum n_H H}{b r}\longrightarrow\infty .
                                                                    \tag{17}
$$

**Spacing.** First remove intervals in this group contributing less than $1/u^2$ of its total. This loses a vanishing fraction. Among the survivors keep an interval if $n_H\sqrt H$ is strictly greater than every value to its right in order of increasing $H$, retaining the last one. Each dropped interval can be assigned to a retained interval $H'>H$ with $n_H\sqrt H\le n_{H'}\sqrt{H'}$. Its contribution $n_H H$ is then at most $\sqrt{H/H'}$ times $n_{H'}H'$. The geometric series shows that an absolute positive fraction remains. Take the heaviest residue class of the dyadic exponents modulo a fixed integer $s$ with $2^{s/2}\ge 4J$. This preserves (17) and ensures that successive retained heights grow by at least $2^s$ while their counts drop by at least $2^{s/2}$.

Write $H_i,n_i$ for these retained scales and counts, $P=\sum_i n_i H_i$. Choose integral group sizes by rounding $b n_i H_i/P$ up or down with sum $b$. Each unrounded size is at least $b/u^2$. Hence
$$
                  d_i^{\ast}=(1+o(1))\,b n_i/P,\qquad
                  d_i^{\ast}\ge(1-o(1))e^u/u^2 .
$$
The hypotheses (7) hold. Also $n_i/(r d_i^{\ast})\to\infty$ uniformly by (17).

**Selection and cost.** At least half the columns of each interval have $R_m/m=O(u)$ by (5). Indeed $b/H_i\le e^{2u}$ suffices, and in the other case $H_i/y\le e^{2u}$ and
$$
                  b/n_i=O(u^2 H_i/r)=O(u^3 e^{2u}).
$$
Retain one parity of the original indices within each interval. To avoid a different parity at a boundary, discard also the first and last original indices in each interval before taking parity. This costs at most two columns there. We still have more than $\lceil 2Br d_i^{\ast}\rceil$ available for every group. The total cost of any selection within these quotas, with nonconsecutive indices, is
$$
                    O\left(\sum_i u H_i r d_i^{\ast}\right)
                            =O(urb)=O(by).                          \tag{18}
$$

Finally (16) shows that all columns after the first $b$ have height at most $E=\lfloor H_1/128\rfloor$ for large $u$, and their total area is at least $ab-aW-M\ge(1/2-o(1))ab$. By (6), those of cost $R_m>8m$ have area at most $Eb/8\le ab/8$ since $H_1\le a$. Discard column $b+1$. Choose the parity of greater remaining area and take columns until the area first reaches $Kby$. This is possible since $a/y\to\infty$. The overshoot is at most $E$ and the cost is $O(by)$. These indices are also separated from the preceding selections.

Proposition 3 now gives (2), and (18) with the small-column estimate gives (3). This contradicts (15) and proves Proposition 4.

## 10. Comparing the multiplicities

**Proof of Theorem 1.** Suppose the ratio $kN/(b^2y)$ or the ratio $\min(M,G)/(by)$ tends to infinity along failures of the claimed conclusion. In either case $G/(by)\to\infty$. We have the elementary upper bound
$$
 \begin{aligned}
 G&\le k\sum_{i=1}^a\log\left(1+\frac{\lambda_i}{a+1-i}\right)\\
  &\le ka\log\left(\frac{e(b+(a+1)/2)}{a}\right)\le 3kb .
 \end{aligned}
$$
Here the second line uses the arithmetic mean of the numerators $\lambda_i+a+1-i$ and $a!\ge(a/e)^a$. The last inequality follows from $a\le b$ and $a\log(b/a)\le b/e$. Thus $k/y\to\infty$. The earlier tall-column criterion implies $kW=O(by)$ along these failures, so $W=o(b)$. Also $M/(by)\to\infty$. This is immediate for the second ratio, and for the first use
$$
                 kM\ge kN-kbW\ge kN-O(b^2 y).
$$
Proposition 4 now gives $T\ge D_b(\lambda)\exp(-C_3by)\ge D_b(\lambda)e^{-G/2}$ eventually. This contradicts failure. The two ratios are therefore bounded on failures, which gives a uniform $C$ in Theorem 1.

**A rectangle at two gaps.** Take $a=m^2$, $\lambda=((mb)^m)$, meaning $m$ equal rows of length $mb$. Then for all large $m$ we have $W=0$, $M=N=bm$ and
$$
                  G\ge km\log(1+m),\qquad
                  D_b(\lambda)\ge(1+m)^{m(b-m)}
$$
by the factors in Weyl dimension across the end of the rectangle. For $b$ even, $S\ge1$. Indeed in $m$ slots the $b$th power of the determinant is symmetric. It gives a highest vector of weight $(b^m)$ in $\operatorname{Sym}^m(\operatorname{Sym}^b\mathbb C^m)$. Its $m$th power in the same symmetric algebra is nonzero and has weight $\lambda$.

* Let $k$ be the least integer at least $m\sqrt{\log m}$ with $b=a+k$ even. Here $kN/(b^2y)\to0$ but $\min(M,G)/(by)\to\infty$. The second comparison in Theorem 1 applies.
* Let $m$ be odd and $k=1$. Proposition 4 gives $\log T\ge m(b-m)\log(1+m)-C_3by$. This gives large target multiplicity at the adjacent degree. The estimate alone does not compare $T$ with $S$ here.

## 11. Scope

The estimate uses ordinary multiplicities and makes no assertion about the rank of the canonical Foulkes–Howe map. The proof supplies existence of uniform constants without computing numerical cutoffs. The earlier tall-column condition follows in order of magnitude from (1), since $N\ge bW/2$. The earlier explicit constant remains available.

For an illustration of the change in the area test, take $n$ even, $b=3n$, $a=2n$ and $m=\lceil(\log b)^{3/2}\rceil$. Use $m-1$ rows of length $b$ below a first row of length $(a-m+1)b$. Then $N=bm$, $W=0$ eventually, and $kN/(b^2y)=m/(3y)\to\infty$ whereas $kN/(b^2y^2)\to0$. Here $S\ge1$ by multiplying the determinant power above by the $(a-m)$th power of a highest vector of $\operatorname{Sym}^b\mathbb C^m$. This example compares the area tests alone.

The small-area regime and the general comparison at fixed gap remain open in this work.
