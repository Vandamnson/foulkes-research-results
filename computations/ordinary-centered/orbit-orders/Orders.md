# Orders of minors and ordinary Foulkes multiplicities

Research draft of 20 December 2026. We give two sufficient conditions for the ordinary comparison. The first counts boxes in the first $b$ columns. The second counts only columns taller than $b/2$ and saves one more logarithm. The unrestricted conjecture remains open.

## 1. Two bounds

Work over $\mathbb C$. Let $1\le a<b$, $k=b-a$ and $\lambda\vdash ab$ with at most $a$ rows. A longer partition has zero source multiplicity by Pieri. Put
$$
 \begin{aligned}
 S&=[s_\lambda]h_a[h_b], & T&=[s_\lambda]h_b[h_a],\\
 D_j(\lambda)&=\dim\mathbf S_\lambda(\mathbb C^j),&
 G&=\log\frac{D_b(\lambda)}{D_a(\lambda)} .
 \end{aligned}
$$
Thus $S$ and $T$ are stable Schur multiplicities. Write $y=\log b$, using natural logarithms. Pad the column heights $m_r=\lambda'_r$ with zeros and set
$$
 N=\sum_{r=1}^b m_r=\sum_i\min(\lambda_i,b),\qquad
 W=\#\{1\le r\le b:m_r>b/2\}=\min(b,\lambda_{\lfloor b/2\rfloor+1}).
$$

**Theorem 1.** Take $C=e^{280}$. Each of the following inequalities is sufficient.
$$
 \boxed{\qquad kN\ge C b^2 y^2\qquad\text{or}\qquad kW\ge C b y .\qquad} \tag{1}
$$
In either case
$$
                  T\ge e^{G/2}D_a(\lambda)
                       \ge e^{kN/(4b)}S,\qquad T>0 .                 \tag{2}
$$

At any fixed limiting ratio $b/a>1$, a counterexample would have only $O(b\log^2 b)$ boxes in its first $b$ columns. Outside the first $O(\log^2 b)$ rows all boxes belong to these columns. In the same regime the number of columns taller than $b/2$ in a counterexample is $O(\log b)$. For $W$ a positive fraction of $b$, even a sufficiently large multiple of $\log b$ for the gap suffices. The constant in (1) is very large. The result concerns growth and gives no practical numerical cutoff.

**Method.** The [earlier interpolation argument](../slot-interpolation/main.tex) used a product of minors that vanished on every unwanted ordering at a special matrix. We permit many nonzero evaluations. A permutation moving a block still gives zero, while a nontrivial permutation inside the blocks gives a strictly higher order in an auxiliary variable. The same minor can then test one digit in many blocks. For the second bound we also estimate the loss in Weyl dimension by summing the costs of deleting individual columns.

## 2. Interpolating the order of the slots

On a $b$ by $b$ matrix $X$ let $[I]$ be the minor on the first $|I|$ rows and the columns $I$, with indices in increasing order. Write $X_\pi$ for the matrix with column $i$ equal to column $\pi(i)$ of $X$. The coordinate highest polynomials of weight $\rho$ realize the slot module $\mathbf S_\rho(\mathbb C^b)$ by matrix Cauchy. A product of initial minors with the column heights of $\rho$ is such a highest polynomial.

**Lemma 2.** Select columns of $\lambda$ forming a partition $\nu$. Let $\mu$ consist of the other columns, so $\mu+\nu=\lambda$ row by row. Suppose we have products $P_\sigma$, one for each $\sigma\in\mathfrak S_b$, with the selected heights and a common slot degree vector $w$ whose entries differ by at most one. If the matrix
$$
                   \big(P_\sigma(X_\pi)\big)_{\sigma,\pi\in\mathfrak S_b}  \tag{3}
$$
is invertible over $\mathbb C(X)$, then
$$
                 T\ge\frac{D_b(\mu)}{b!\,(e(a+1))^b}.              \tag{4}
$$

Indeed $w_i\le a$ by balance and total degree. For a highest polynomial $F$ of weight $\mu$ and slot degrees $a-w_i$, take the $b!$ averages of $P_\sigma F$ over slot permutations. These are target highest vectors. If they all vanish, (3) forces every $F(X_\pi)$ to vanish. This gives a joint injection. The balanced weight $a-w_i$ has maximal multiplicity, since moving one unit from a larger entry to a smaller entry is injective at positive weight on each two-position $\mathfrak{sl}_2$ string. At most $\binom{ab+b}{b}\le(e(a+1))^b$ weights are possible. This proves (4).

**Proposition 3.** Suppose $y\ge10$ and $10^5y\le H\le b/2$, with $H$ integral. There exists an integer
$$
                        t\le e^{260}(b/H)y,                         \tag{5}
$$
depending only on $b,H$. Any list of $t$ sizes between $H$ and $\min(2H,b/2)$ admits products with common balanced slot degrees and invertible matrix (3). One can also replace all the sizes by their complements in $b$.

We prove this in Sections 3 through 6. A test is a set of columns of a prescribed size. It contributes one initial minor. We use a square matrix $Q$ whose allowed entries are distinct indeterminates times nonnegative integral powers of $z$. All other entries are zero. Only the first $u<H$ rows have restrictions. A minor is nonzero precisely when its test admits distinct representatives for these $u$ rows. The order at $z=0$ is the smallest total exponent in such a matching. Indeed later rows are unrestricted with exponent zero. Different full matchings give distinct monomials in the indeterminates, so ties cannot cancel.

## 3. A cycle and extra rows

Take $g$ to be the largest even integer at most $H/32$ and let $d=\lfloor b/(2g)\rfloor$. Then
$$
             H/33\le g\le H/32,\qquad 15b/H\le d\le17b/H,\quad d\ge32 .
$$
Use $2g$ blocks $V_i,E_i$ indexed by $i$ modulo $g$, each initially of size $d$ or $d+1$. Transfer one slot from each of $V_2,\ldots,V_{13}$, giving eight to $V_0$ and four to $V_1$. All sizes now lie in $[d-1,d+9]$. The first $g$ rows have supports
$$
                        D_i=E_{i-1}\cup V_i\cup E_i
$$
with all exponents zero. Sizes range from $3d-1$ to $3d+11$. Different supports intersect in at most $d+1$ slots. Their intersection graph is a cycle, with the largest and second largest supports at the adjacent vertices $0,1$ respectively. Any permutation preserving the family fixes every $D_i$, hence every $E_i=D_i\cap D_{i+1}$ and every $V_i$ setwise.

Use four colors, given by the two letters $V,E$ and the parity of the index. Number slots within each block starting at zero and use their binary words of length $\ell=\lceil\log_2(d+9)\rceil$. Set $q=\lfloor g/1000\rfloor$. We have $\ell\le2y\le q$ and $q\ge g/1100$. In each color split its $g/2$ blocks into consecutive batches of at most $q$ blocks in a fixed order. Number the blocks within a batch starting at zero. There are at most $550$ batches per color.

**The extra rows.** Give each color a separate set of $q+\ell-1$ rows with indices $r=0,\ldots,q+\ell-2$. There are $p=4(q+\ell-1)\le g/100$ extra rows in total. Put $u=g+p$. An extra row sees every slot of its own color at a positive exponent specified in Section 5. It also sees a reserve of whole blocks in the other three colors at exponent zero.

Each reserve uses eight blocks of each other color. All reserves are disjoint and every $D_i$ touches at most one reserved block in total. To realize this, give each extra row its own interval of 64 consecutive indices starting at $64s$ for $0\le s<p$. In that interval use the following offsets, skipping the color of the row.
$$
 \begin{array}{c|l}
 V\ \mathrm{even}&0,2,\ldots,14\\
 V\ \mathrm{odd}&1,3,\ldots,15\\
 E\ \mathrm{even}&16,18,\ldots,30\\
 E\ \mathrm{odd}&33,35,\ldots,47
 \end{array}
$$
A block $V_i$ meets the single cycle row $i$, and $E_i$ meets rows $i,i+1$. These incidence sets are disjoint among the candidates, and the intervals fit since $64p<g$.

For sampling we use only the lists $D_i$ and the reserves. Every slot occurs in at most three of these lists. A matching of the lists has order zero. The extra positive entries are ignored in this sampling step.


## 4. Detecting changes of block

We include the sampling argument to specify its constants. In any family of lists of sizes at least $l\ge12$ and slot incidence at most three, a uniform system of distinct representatives assigns a given slot to a specified list with probability at most $2/l$. Hall's condition follows by counting incidences. For the probability bound, delete the specified list. By induction a possible choice is occupied with probability at most $6/l\le1/2$. Thus the average number of extensions is at least $l/2$, with at most one per system using the specified choice. The assertion includes the one-list case.

For a prescribed test size $m$, draw a uniform system of representatives from the sampling lists and complete it uniformly from the remaining slots. The inclusion probability of any slot is at most $6/(3d-1)+2H/(b-u)\le4H/b$.

**Avoidance estimate.** Suppose $|A|\le3d+11$ and $s=\min_i |D_i\setminus A|\ge1$. The probability of missing $A$ is at least $e^{-240}s/d$. To see this, omit a minimizing row $i_0$. For $i\ne i_0$,
$$
     s+|D_i\setminus A|\ge2(3d-1)-(d+1)-|A|\ge2d-14.
$$
Every other cycle row retains at least $d-7\ge3d/4$ choices, and the same lower bound holds on the reserves since each has at least $24(d-1)$ slots. Delete incidences with $A$ one at a time from the remaining lists. Each deletion retains a fraction at least $1-3/d$ by the probability bound. There are at most $3|A|\le12d$ deletions, so at least $e^{-40}$ of the systems remain. Each of the $s$ available choices for $i_0$ is occupied with probability at most $9/d<1/2$ among these systems. Thus there are at least $s/2$ extensions on average, compared with at most $4d$ originally.

Conditional on avoiding $A$ so far, the completion avoids it with probability $\prod_{j=u}^{m-1}(1-|A|/(b-j))$. Since $|A|/b\le68/H\le1/100$, the negative logarithm is bounded by
$$
   1.03\,(4d)\log\frac b{b-m}
             \le1.03\,(4d)(2\log 2)\frac{2H}{b}<195.
$$
This proves the estimate.

Take $t_0=\lceil100e^{240}dy\rceil$ independent tests. With probability greater than $3/4$, every set of size at most $3d+11$ meeting every test contains a $D_i$. Indeed for a given deficit $s$ there are at most $b^{2s+14}$ candidate exceptions, by choosing a minimizing row, deleting $s$ slots and adding at most $s+12$ slots. Each hits all tests with probability at most $b^{-100s}$.

If all these minors survive at $Q_\pi$, each $\pi^{-1}D_i$ meets every test and contains some $D_{f(i)}$. Iterating the inclusions for the order of $\pi$ gives a member of the family contained in $D_i$. The family is an antichain, so every inclusion is equality. Thus the permutation fixes all blocks setwise. The minors have order zero at the identity.

## 5. Reading many digits in the same minor

For a slot $v$ in block number $i$ of its batch and row $r$ of the same color, use exponent
$$
        1+(q+1)(r-i)^2+\epsilon(v,r-i),\qquad
        \epsilon(v,j)=
        \begin{cases}
        1-\operatorname{bit}_j(v)&0\le j<\ell,\\
        0&\text{otherwise}.
        \end{cases}                                                 \tag{6}
$$
Bit zero is the least significant digit. All extra rows use their own color index. The block number starts anew in each batch.

Fix one batch of a color, a digit $j$ and a slot number $n$ between $0$ and $d+8$. In every block $i$ of the batch containing slot $n$ with bit $j$ equal to one, include that slot in the test. Call it a query and declare row $i+j$ active. This uses distinct rows. No other slot of this color is included, and all reserves of active rows are excluded. Run over all batches, digits and slot numbers, including empty trials. The number of tests satisfies
$$
               t_2\le4\cdot550\,\ell(d+9)\le6000dy.                 \tag{7}
$$
Each slot is queried at most $\ell$ times.

**Completing the test.** The other rows have a matching using only exponent-zero entries outside the forbidden sets. Each cycle row loses at most one block to the color and one more to the reserves, so it retains a whole block. Each inactive extra row has at least sixteen of its reserved blocks left. On these reduced lists the incidence is at most three and the minimum size is at least $d-1$. Choose a uniform system of representatives. Together with the queries these give the first $u$ columns of the test in some order. There are at least
$$
                b-(g/2+24p)(d+9)>0.52b
$$
slots outside the forbidden sets before choosing the representatives, since $0.74g(d+9)/b\le0.74(41/64)$. After using at most $u\le1.01b/64$ of these, more than $b/2$ remain. Complete uniformly to the prescribed size from those remaining. Apart from the queries, each slot has inclusion probability at most $6/(d-1)+4H/b\le5H/b$.

**Minimum order.** Suppose $\pi$ preserves all blocks. Every active row must be matched to a query, since its reserve is absent. There are exactly as many queries as active rows, and the other rows still admit a zero-cost matching because their permitted zero-cost sets are unions of blocks. List the queried block numbers as $i_1<\cdots<i_m$. The active rows in increasing order are $i_1+j,\ldots,i_m+j$.

The unique minimum pairs these lists in order. Indeed the sum of the squared differences is minimized strictly by the ordered pairing. Uncrossing two inverted assignments reduces that sum by twice the product of their positive index differences. The coefficient $q+1$ exceeds the entire possible change in the sum of the $m\le q$ digit penalties.

Consequently the order of this minor at $Q_\pi$ is its order at $Q$ plus the number of queried slots whose images have a zero in digit $j$. Across all tests equality requires every one-bit set in every block to map into itself, hence onto itself. Distinct binary labels force $\pi=1$. The number of tests in (7) saves a factor of order $\ell$ over reading a single slot per group and digit. Assigning one batch to a shifted list of rows is what permits the simultaneous tests.

## 6. Balancing and invertibility

Let $M=t_0+t_2$. Draw the tests independently. A slot has at most $\ell$ deterministic appearances and mean at most $5MH/b$ for the random part. Writing $B=MH/b$, the probability of at least $15B$ random appearances is at most $(e/3)^{15B}$ by the exponential moment bound. Since $B\ge1500y$, a union bound over the slots costs less than $1/4$. We may thus fix a successful first list and a second list with at most $16B$ combined appearances per slot.

Use $t_1=1000M$ further tests for balance and put $t=M+t_1$. By (7) and $d\le17b/H$, we have (5). The size list was arbitrary throughout. Let $w$ be one fixed integer vector rounding the average $A$ of the total number of incidences per slot up or down, with the correct sum.

For each $\sigma$ relabel the first $M$ tests by $\sigma^{-1}$ and fix the additional tests as follows. Reserve representatives of the original sampling lists in each additional test so that its minor has order zero at $Q_\sigma$. This means sampling representatives and pulling them back by $\sigma$. Each slot has probability at most $6/(3d-1)\le0.14H/b$ of a reservation per trial. With $B_1=t_1H/b$, the exponential moment at base two gives probability at most $\exp((0.14-0.22\log2)B_1)$ of reaching $0.22B_1$ reservations. A union bound shows that we can choose the reservations below this limit. This choice is made separately for each $\sigma$.

Let $v_i,z_i$ count earlier appearances and reservations of slot $i$, and let $c_i=w_i-v_i-z_i$. Since $A\ge B_1$, $A\ge1000$ and $v_i\le0.016 B_1$, we have
$$
               c_i\ge0.76A,\quad c_i+z_i\le1.01A,\quad z_i\le0.22A .
$$
Fill the additional tests with distinct unreserved slots to attain these remaining column demands. By integral max-flow it suffices for each subset of $s$ tests that its total additional demand be at most
$$
                         \sum_i\min(c_i,s-z_i(s)),
$$
where $z_i(s)$ counts reservations in that subset. This is the cut criterion in the bipartite graph with unit edges between tests and their eligible slots, source capacities the test demands and sink capacities $c_i$. For $s\le\min c_i$ the displayed sum is $s(b-u)$. For $s\ge\max(c_i+z_i)$ it is the total remaining demand. Between these bounds it is at least $0.54Ab$, while the demand is at most $sb/2\le0.505Ab$. This proves feasibility.

Each resulting product $P_\sigma$ has its strict minimum order at $Q_\sigma$ among all orderings. The first $M$ tests give this by Sections 4 and 5 applied to $\pi\sigma^{-1}$, with a vanished entry assigned infinite order. Additional tests have order zero on the diagonal and nonnegative order elsewhere. Thus in the determinant of (3) at $Q$ the diagonal product is the unique term of least order. Its coefficient is nonzero, proving invertibility over the generic field.

For complements, $Q$ is invertible because the restricted lists have representatives. With $J$ reversing the rows, take $Q^\vee=JQ^{-\mathsf T}$. Complementary minors satisfy $[I^c](Q^\vee)=\pm[I](Q)/\det Q$ and $(Q_\pi)^\vee=(Q^\vee)_\pi$. Hence the strict minima persist and the slot degrees become $t-w_i$, still balanced. This proves Proposition 3.


## 7. The area estimate

Write $\Delta=\log D_b(\lambda)-\log D_b(\mu)$ for the cost of deleting the chosen columns. Weyl dimension gives
$$
 G=\sum_{i=1}^a\sum_{j=a+1}^b\log\left(1+\frac{\lambda_i}{j-i}\right)
               \ge k\sum_{i=1}^a\log(1+\lambda_i/b)\ge\frac{kN}{2b}. \tag{8}
$$
Also $S\le D_a(\lambda)$ by matrix Cauchy. Under either condition (1), $y\ge10$, since $kN\le b^3$ and $kW\le b^2$ make the conditions impossible for $\log2\le y<10$. By (4) it suffices to prove
$$
                         \Delta+3by\le G/2,                          \tag{9}
$$
using $\log(b!)+b\log(e(a+1))\le3by$.

Assume $kN\ge Cb^2 y^2$. Then $a,k\ge C y^2$ since $N\le ab$. Discard columns of height below $h=\lceil10^5y\rceil$ among the first $b$. This costs at most $bh$ boxes. For each remaining column put $x_r=\min(m_r,b-m_r)$. We have $x_r\ge h$ and $x_r\ge(k/b)m_r$. Therefore
$$
                 \sum x_r\ge(k/b)(N-bh)\ge Cby^2/2 .
$$
Group by $H\le x_r<2H$ with $H=2^ih$, $i\ge0$, splitting ordinary and complementary sizes at $m_r=b/2$. There are at most $6y$ groups. Some group contains at least $C(b/H)y/24$ columns, enough for Proposition 3. Select the required $t$.

Multiplication of highest polynomials gives a surjection from the tensor product of the residual module and the exterior powers for the chosen columns onto the slot module of shape $\lambda$. Its image contains a leading product of minors, and the target is irreducible. Hence
$$
       \Delta\le\sum_{\text{selected}}\log\binom b{x_r}
                    \le 2Hty\le2e^{260}by^2.
$$
By (8) this gives (9), proving the first assertion.

## 8. The cost of tall columns

For a column of height $m$ define
$$
                 R_m=\sum_{i\le m<j\le b}
                       \frac{1}{\lambda_i-\lambda_j+j-i}.
$$
For a tall column put $x_r=b-m_r$. The following estimate is the reason one logarithm suffices in the second part of (1).

**Lemma 4.** Summing over the $W$ tall columns among the first $b$, we have
$$
                           \sum_r\frac{R_{m_r}}{x_r}\le10G/k.        \tag{10}
$$
If the selected columns have no consecutive indices in $\lambda$, then $\Delta\le2\sum_{\text{selected}}R_{m_r}$.

**Proof.** In a summand for a column with $x_r=x$, put $d=b-i$ and $s=b-j$. The range is $x\le d<b$ and $0\le s<x$. For $d<2x$, summing $1/(d-s)$ costs at most $2x$ because there are at most $l$ pairs with $d-s=l$ for $1\le l<2x$. After division by $x$ this costs at most two per column.

For $d\ge2x$, let $W_d$ count the tall columns with $x_r\le d$. Every one of the $W$ tall columns with $x\le x_r\le d$ contributes to $\lambda_{b-d}-\lambda_{b-s}$. Write $u_x(d)$ for their number, including all ties. Since $d-s\ge d/2$, summing over $s$ and dividing by $x$ costs at most $2/(d+u_x(d))$. Order the $W_d$ columns by decreasing $x_r$. The number $u_x(d)$ is at least the one-based rank of the column. For each $d$ the total over eligible columns is at most
$$
                2\sum_{j=1}^{W_d}\frac1{d+j}
                      \le 2\log(1+W_d/d).
$$
Now $W_d\le\lambda_{b-d}$. In the exact sum (8), all $k$ denominators for row $i=b-d$ are at most $d$ when this row is nonempty. Thus the far pairs cost at most $2G/k$ in total. Also $N\ge bW/2$, so $2W\le8G/k$. This proves (10).

For the last assertion set $D_{ij}=\lambda_i-\lambda_j+j-i$ and let $n_{ij}$ be the number of selected columns with $i\le m_r<j$. Their indices lie in the interval $(\lambda_j,\lambda_i]$. With no consecutive selections, $n_{ij}\le(\lambda_i-\lambda_j+1)/2\le D_{ij}/2$. The exact cost in Weyl dimension satisfies
$$
       \Delta=\sum_{i<j}-\log(1-n_{ij}/D_{ij})
               \le2\sum_{i<j} n_{ij}/D_{ij}
               =2\sum_{\text{selected}}R_{m_r}.
$$
This accounts for simultaneous deletion.

**Proof of the second assertion of Theorem 1.** Suppose $kW\ge Cby$. We have $k\ge Cy$ and each tall column has $k\le x_r<b/2$. By (10) at least $W/2$ of them satisfy
$$
                          R_{m_r}/x_r\le20G/(kW).
$$
Group these by $H\le x_r<2H$ with $H=2^i k$. Some group has at least $Wk/(8H)$ members, since $\sum_{i\ge0}2^{-i}=2$. Retain the more numerous parity of the original column indices. This leaves at least $Wk/(16H)$ columns, enough for (5). Apply the complementary case of Proposition 3. By Lemma 4,
$$
                      \Delta\le80Ht\,G/(kW)\le80e^{260}G/C .
$$
As $G\ge kW/4$, the estimate (9) follows. This finishes the proof.

## 9. Consequences and scope

**Complete columns near the diagonal.** Combining the tall-column bound with the earlier [comparison at small gaps](../disjoint-transfer/Surplus.md) gives a bound for complete columns, conditional on that draft. For $a>b/2$ the ordinary comparison follows whenever
$$
                            \lambda_a\ge e^{142}\sqrt{b\log b}.
$$
Indeed $\lambda_a\le b$ and $W\ge\lambda_a$. If $\lambda_a\ge13k$, use the earlier result. Otherwise $kW>\lambda_a^2/13\ge Cb\log b$. This application is separate from the proof of Theorem 1.

**Two scales.** Take even $t>0$, $2\le m\le a$ and $t\le b$. Then
$$
               \lambda=\big(ab-(m-1)t,\ t^{m-1}\big)
$$
has positive source multiplicity. Raise the initial minor of the first $m$ slots to power $t$, complete the slot degrees to $b$ by first coordinates and average. Evaluation on generic real points with positive first coordinates gives a positive sum. The weight is exactly $\lambda$.

Take $b$ divisible by four, $t=b/2$ and $y=\log b$. Both examples below work for all sufficiently large such $b$.

* With $a=b/2$ and $m=\lceil y^{5/2}\rceil$, we have $W=0$ and $kN\sim b^2y^{5/2}/4$. This meets the first condition while $kN=o(b^2y^3)$.
* With $k=\lceil y^{3/2}\rceil$, $a=b-k$ and $m=3b/4$, we have $W=b/2$ and $\lambda_a=0$. Here $kW\sim by^{3/2}/2$ but $kN=o(b^2y^2)$. The second condition applies while the first fails.

**Seven slots.** Here is a small example of strict order separation outside the large numerical hypotheses. Number columns from zero to six. With the row index $i$ also starting at zero, give the entry $(i,j)$ coefficient $3+2(7i+j)$ and the corresponding exponent of $z$ in the array
$$
 \begin{pmatrix}
 31&16&18&20&15&26&3\\
 25&27&5&53&22&23&56\\
 53&7&48&5&26&47&45\\
 26&16&25&10&12&26&4\\
 10&56&35&7&8&54&0
 \end{pmatrix}.
$$
Only five rows are used. Take the minors on $256,34,15,024,36$, with each string denoting a subset, and also their five complements. Each slot occurs five times. The [signed determinant calculation](orbit.py) gives finite orders for all $5040$ permutations. The minimum $386$ occurs only at $(3,4,0,2,6,5,1)$ in one-line notation. The next order is $387$. Relabeling places this minimum on the diagonal of each row in (3), giving determinant order $5040\cdot386=1945440$.

The lower bound (2) compares the target with the full dimension $D_a(\lambda)$. For fixed gaps both conditions (1) eventually fail. The proof gives no conclusion in that case and makes no assertion about the rank of the canonical Foulkes--Howe map. The [guide](README.md) and [internal review](REVIEW.md) describe the exact checks.
