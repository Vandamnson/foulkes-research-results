# Any fixed number of columns below two rows in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The proof and earlier inputs await independent mathematical review. No formal verification or numerical onset is claimed. The unrestricted conjecture remains open.

## 1. Results

In characteristic zero let $b\ge a$ and let $\lambda=(ab-B-p,B,\nu)$ be a partition with $p=|\nu|$. Pad by zeros and put
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** For every fixed positive integer $d$, for all sufficiently large $a$ depending on $d$, and for every $b\ge a$,
$$
             \boxed{\qquad \lambda_3\le d\quad\Longrightarrow\quad S\le T .\qquad} \tag{1}
$$
There is no additional bound on the second row, number of rows or gap. In particular, along any sequence of failures with $a\to\infty$ one must have $\lambda_3\to\infty$. Sections 11–12 allow growing width near rectangles. Section 13 gives an exact first coefficient for a family at odd widths.

Here is the more precise comparison. Set $\nu'=(h_1,\ldots,h_d)$ and $M=\sqrt B$. Write $N(\rho)=\sum_i(i-1)\rho_i$. For a step index $a+1\le n\le b$ and $0\le c\le d$, let
$$
 \begin{aligned}
  \mu_c&=(h_{c+1},\ldots,h_d),&
  \beta_c(n)&=(n-2-h_c,\ldots,n-2-h_1),\\
  R_c(n)&=n-|\mu_c|-|\beta_c(n)|.
 \end{aligned}                                                                   \tag{2}
$$
For odd $j$ from $1$ to $d$, set
$$
 \begin{aligned}
  B_j(n)&=j+N(\mu_j)+N(\beta_j(n))+\binom{(R_j(n))_+}2
                            +{\bf1}_{j=1}(n-2-h_1),\\
  B_\ast&=\max\big(\{B_1(a+1)\}\cup\{B_j(b):3\le j\le d,\ j\ {\rm odd}\}\big),
 \end{aligned}                                                                   \tag{3}
$$
with $r_+=\max(r,0)$.

**Theorem 2.** Fix $d$ and positive constants $\xi,C$. Along any sequence with
$$
 \begin{gathered}
       a\to\infty,\qquad 0<b-a=o(a),\qquad h_1\le a-2,\qquad p\ge\xi a,\\
                       a/(C\log a)\le M=o(a),
 \end{gathered}                                                                   \tag{4}
$$
one eventually has
$$
     T\ge S,\qquad T>S\ \Longleftrightarrow\ B\ge B_\ast,\qquad
                   T-S=1\ \text{ if }\ B=B_\ast .                             \tag{5}
$$

The thresholds agree in the critical range with the odd widths in the [quadratic-scale column calculation](../column-profile/Profile.md#11-where-the-inequality-is-strict). The parameter $B/a^2$ here tends to zero.

**Reduction of Theorem 1.** On a sequence of failures Pieri gives $h_1\le a-2$ and thus $p\le da$. The [fixed relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [column profile](../column-profile/Profile.md#1-statements) results give $b-a=o(a)$ and $B=o(a^2)$, using $\lambda_3=o(a)$ and $p\le da$ for the latter. The [linear area theorem](../linear-area/Area.md#1-results) gives $p\ge\xi a$ for some $\xi>0$. The [third row estimate](../distributed-shear/Comparison.md#1-the-result) gives $\lambda_3+64\lceil80 M\log a\rceil+1>a$. Hence (4) holds with $C=10^4$ and (5) gives a contradiction.

**Idea.** In the [three-column argument](../triple-boundary/Triples.md) every site using more than two transverse letters is exterior. Starting with four letters a symmetric site can use more than two and be repeated arbitrarily often at scalar level zero. Here all subset types are retained. We choose the columns to measure by deficits so that the empty type in those coordinates has a large optimizing count. A rounding argument on subsets then gives a genuine Schur component comparable with the largest monomial. The correction for two crossing factors per letter can be estimated in either parity. When the empty type itself records the change of orientation, we need an estimate on the change of the correction, since the desired difference may be a small fraction of a single coefficient.

## 2. The exact character and its positive groups

Put $f=a+b-n$ and write $F(n,f)$ for the multiplicity in $h_n[h_f]$ at $(nf-B-p,B,\nu)$. Then
$$
     T-S=\sum_{n=a+1}^b(F(n,f)-F(n-1,f+1)).                                     \tag{6}
$$
All first rows are legal since $nf\ge ab$. We call the orientations new and old in that order. We work along arbitrary sequences of steps, passing to subsequences as needed. In particular $n,f\sim a$.

Use positive letters $U$ of length $d-c$ and deficit letters $Y$ of length $c$, with $x=(U,Y)$. Let $s_i=-1$ on $U$, $s_i=1$ on $Y$, and put $m=f-c+1$, $e=c\bmod2$. For $I\subseteq[ d ]$ put $x_I=\prod_{i\in I}x_i$ and $m_I=m+\sum_{i\in I}s_i$. Use the notation
$$
 \begin{aligned}
 A_l&=1+q+\cdots+q^{l-1},&
 Q_l&=\prod_{j=1}^l(1-q^j),\\
 H_l(w)&=\prod_{j=0}^{l-1}(1-wq^j)^{-1},&
 E_l(w)&=\prod_{j=0}^{l-1}(1+wq^j).
 \end{aligned}
$$
Write $K_l^0(t),K_l^1(t)$ for their respective coefficients of $w^t$, extended by zero outside their supports. Define
$$
 \begin{aligned}
  \mathcal A&=\prod_{I:\ |I|\equiv e\ (2)}H_{m_I}(zx_I)
                     \prod_{I:\ |I|\not\equiv e\ (2)} E_{m_I}(zx_I),\\
  P&=\prod_i(1+x_i)(1+q^{s_i}x_i),&
  W&=\prod_{u\in U,y\in Y}(1-uy).
 \end{aligned}
$$
In the next extraction the shapes are $\mu=\mu_c$ and $\beta=\beta_c(n)$.
$$
 F(n,f)=[z^n q^{B-c}s_\mu(U)s_\beta(Y)]
                         \ (1-q)\mathcal A\, W/P .                             \tag{7}
$$
This follows from the [mixed character identity](../mixed-center/Mixed.md) and [transposition](../column-profile/Profile.md#3-transposition-and-moving-the-circles). The two ordinary binary letters, excess and deficit have total length $2+h_{c+1}+n-2-h_c\le n$ for $c>0$, with $h_{d+1}=0$. For $c=0$ use $2+h_1\le n$. The transpositions send each site to a subset, toggling exterior parity for each chosen letter. The determinant shift contributes parity $e$ and changes the second index to $B-c$. The two binary crossings per letter give $P$ and the contractions between the two transposed alphabets give $W$.

Call a subset a type, with occupation its exponent of $z$. The empty type has count $k$. The type consisting of all $Y$ letters alone is called pure, with count $r$. Its scalar is $K_{f+1}^0(r)$ even if $c=0$, when $r=k$. The simultaneous change of $n$ and $\beta$ in (6) matches a new list with pure count $r$ to the old list with count $r-1$. All other counts and transverse multiplicities agree. The old term is absent for $r=0$. At $c=1$ the pure group is the single deficit letter and its shape is the row $(r)$. A change in a finite alphabet length must still be accounted for on the scalar side.

**Positive groups.** Group types with the same pair of cardinalities $(i,j)$ on $U,Y$. Their common transverse space is
$$
             V_{ij}=\bigwedge^i U\otimes\bigwedge^j Y .
$$
We also use the letters for the underlying spaces. By Cauchy, at count $l$ the group is a sum over partitions $\rho$ of $l$ with length at most $\dim V_{ij}$ of
$$
        \mathbf S_\rho V_{ij}\ \text{ with scalar }\
        s_\rho[A_{m-i+j}]\ \text{ or }\ s_{\rho'}[A_{m-i+j}]                    \tag{8}
$$
in symmetric or exterior parity respectively. Transverse tensor products are decomposed in $U,Y$. There are only polynomially many lists counting multiplicities, since $d$ is fixed and the dimensions in (8) are polynomial by the dimension formula. Each scalar shape has bounded width or bounded height. Its initial power is $N$ of that shape and its initial coefficient is one whenever it fits the alphabet.


## 3. Scalar estimates

Here and below the length of each scalar alphabet is $a+o(a)$. Put $q_0=\exp(-1/L)$, $t=1/L$ and use $|q|=q_0$. We collect the estimates needed from the [scalar calculation](../triple-boundary/Triples.md#3-scalar-estimates-used-in-the-proof). Write $Z$ for a product of boundedly many scalar factors of (8) after removing their initial power $q^{E_0}$. The total size is $O(a)$. Until specified otherwise the heights of all scalar shapes are $o(a)$.

**Scalar coefficient estimate.** If one row has length at least a fixed positive multiple of $a$ and $K\to\infty$, $K=o(a^2)$, choose $L\asymp\sqrt K$ with mean $-\partial_t\log Z(e^{-t})=K$. With $V=\partial_t^2\log Z(e^{-t})\asymp L^3$,
$$
 [q^K](1-q) Z(q)
       \sim q_0^{-K}(1-q_0)Z(q_0)/\sqrt{2\pi V}.                                \tag{9}
$$
One may use a specified $L\asymp\sqrt K$ if the mean misses by $o(L^{3/2})$. The integral in absolute value has the same order. A multiplier equal to $D(1+o(1))$ on $|\arg q|\le L^{-7/5}$ and bounded by $D L^{O(1)}$ elsewhere multiplies (9) by $D(1+o(1))$, for positive real $D$. We call that small arc central.

For clarity, the proof uses
$$
 s_\rho[A_l]=q^{N(\rho)}
               \prod_{\square\in\rho}
        \frac{1-q^{l+\operatorname{ct}(\square)}}{1-q^{\operatorname{hook}(\square)}}. \tag{10}
$$
The hooks have bounded multiplicity. A long row gives all lengths on $[L,2L]$ apart from boundedly many omissions for $1\ll L=o(a)$. The inverse hooks give mean comparable to $L^2$, variance comparable to $L^3$ and third logarithmic derivative $O(L^4)$. On a disk of radius $t/2$ the log numerator is $O(a e^{-a/(3L)})=o(L)$, so its derivatives have smaller orders by Cauchy's inequality. These bounds give the asserted radius by continuity. At angle $\theta\in[-\pi,\pi]$ the normalized product has modulus at most
$$
                 C_1\exp\{-c_1 L\min(1,L^2\theta^2)\}.                          \tag{11}
$$
Indeed sum $1-\cos(j\theta)$ on the indicated interval of hooks and use the quadratic bound, Riemann sum and geometric sum for small, bounded away from zero and large $L|\theta|$, respectively. The numerator costs $\exp(o(L))$ globally and $\exp(o(L^3)\theta^2)$ for $|\theta|\le t/4$. Taylor expansion on bounded $\sqrt V\theta$ intervals gives (9). For any supported shapes, even allowing large heights, $Z(q_0)\le\exp(O(L))$ when $L\ge1$ by the inverse hook bound.

**Changes of shape and alphabet.** For bounded length $g$, set $H_i=\rho_i+g-i$. Formula (10) gives
$$
 s_\rho[A_l]=q^{N(\rho)}
         \prod_{i<j}(1-q^{H_i-H_j})
         \prod_i\frac{Q_{l-g+H_i}}{Q_{H_i}Q_{l-i}}.                              \tag{12}
$$
Removing a box costs $O(e^{g/L})$ in the real ratio for $L\ge1$, $L=o(a)$, since changed differences cost at most two. If $|\rho|=o(L)$ it costs $O(|\rho|/L)$, also for $s_{\rho'}[A_l]$. For the transpose, hooks are unchanged, the numerator uses negated contents and the initial exponent changes by at most $|\rho|$. Increasing $l$ by one in (10) costs a factor $1+O(q_0^{a-o(a)})$ on the whole circle when the heights are $o(a)$. Telescope along boundedly many rows or columns. As a series this change starts at degree $a-o(a)$.

For $r\le(1-\eta)a$ with fixed $\eta>0$,
$$
      \frac{K_{f+2}^0(r-1)}{K_{f+1}^0(r)}=\frac{1-q^r}{1-q^{f+1}} .              \tag{13}
$$
Thus for matching lists without any extra multipliers the new minus old product is the new product times $q^r(1+o(1))$ on the whole circle when $L=o(a)$. The additional terms after factoring $q^r$ start at degree at least $\eta a-o(a)$. This works also for $r=0$. The index for (9) is
$$
                           K=B-c-E_0-r.                                        \tag{14}
$$

## 4. Critical odd widths

Pass to extended limits of $R_j(n)/M$ for all odd $j$. If any limit exceeds $\sqrt2$, both multiplicities in this step vanish eventually. If a limit equals $\sqrt2$, the step difference is eventually nonnegative, strictly positive exactly for $B\ge B_j(n)$, with value one at that index.

To prove this use $c=j$. For a term of (7) let $u$ be the total degree provided by $W/P$, counting both letters of each mixed numerator. Counting sites and transverse letters gives
$$
 k=R_j(n)+u+\sum_{|I|\ge2}(|I|-1)l_I ,                                        \tag{15}
$$
where $l_I$ is the occupation of type $I$. The empty type is exterior. The inverse factors can save at most $u=O(a)$ in the scalar exponent. Hence a contributing term has $\binom k2\le B+O(a)$, also on the old side by the pure matching. This gives vanishing above $\sqrt2$. At equality, writing $R=R_j(n)$, all terms have $k\sim R$ and $k-R=o(M)$. If $j>1$ then $r=o(M)$. At $j=1$ we have $h_1=(p+R-2)/2$, so $r\le n-2-h_1\le(1-\eta)a$ for some $\eta>0$. All scalar heights are $o(a)$ and a singleton group has a long row, since the total singleton degree is $n-o(a)$. Thus both orientations fit all relevant alphabets.

We give the details controlling signs. First match across (6) and apply (13). Call a list with $u=0$ a base. Restore the $u$ letters of a crossing term to their singleton groups in the new orientation and reduce $k$ by $u$. The restored exterior order is at least $R$. For $j=1$ the pure count increases by the number of deficit letters restored. In (8) the factors of $W/P$ at a given multidegree in the two alphabets and given Laurent power are signed sums of characters bounded, term by term, by tensor powers of the defining spaces. This follows by expanding the two symmetric series per alphabet and the exterior series on $U\otimes Y$. Use Pieri paths to add the letters to each singleton shape. The bounding multiplicities are then sums of the enlarged base multiplicities over these paths. One can distribute the original multiplicity in proportion to these bounds before scalar extraction. The number of inverse paths and choices of crossing factors and powers at fixed restored list is at most $C_d^u$ for $u\ge1$.

Including (13) the least exponent in a distributed term exceeds that in the receiving base by at least $u(R-O_d(1))$. Indeed the initial singleton powers, pure shift and Laurent shift change by $O_d(u)$. The exterior powers gain at least $uR$. If the base index $K$ is negative it receives no contribution, and if bounded nonnegative only the base contributes. At these bounded indices there are at least two hooks of length one, from the exterior and singleton groups, so multiplication by $1-q$ leaves positive coefficients up to any fixed index for large $a$.

For $K\to\infty$ we have $K=o(B)$, so $L=o(M)$ in (9). On the base radius each increase of the exterior count from $v$ to $v+1$ costs
$$
             \frac{q_0^v-q_0^m}{1-q_0^{v+1}}\le2e^{-R/L},\qquad v\ge R.
$$
Other real ratios cost $C_d^u e^{O_d(u/L)}$ by (12)–(13). For the absolute integral use (11) on the long row of the contributing term itself. The factor $|1-q|/(1-q_0)$ costs at most $1+L|\theta|$. Thus the distributed terms together are $o(1)$ relative to the base by a geometric sum. This proves the sign.

The unique minimizing base has $k=R$, only singletons outside the empty type, and singleton shapes $\mu_j,\beta_j(n)$. Its pure count is zero except at $j=1$, where it is $n-2-h_1$. Any increase $v$ of $k$ removes at most $2v$ singleton letters by (15). The changes in their initial exponents and in $r$ can save only $O_d(v)$ by containment, against at least $vR$ extra exterior cost. This gives the threshold and the value one in (3).


## 5. Choosing coordinates in the interior

Assume now that all the limiting ratios $R_j(n)/M$ for odd $j$ are strictly less than $\sqrt2$, allowing $-\infty$. We prove that the step difference is strictly positive. Constants in the estimates can depend on these limits, $d,\xi,C$.

Let $\gamma_0=1/(1000(d+1)^2)$ and $\gamma_i=\gamma_0/(40d)^i$. Among the $d+1$ intervals
$$
                     [a^{1-\gamma_i},a^{1-\gamma_{i+1}}),\qquad 0\le i\le d,
$$
choose one containing none of the $d$ numbers $n-2-h_j$. After a subsequence its index and the number $c$ of these numbers below it are fixed. Put $\gamma=\gamma_i$, $\omega=\gamma/(40d)$. Use this $c$ in (7), and write $b_i$ for the coordinates of $(\mu,\beta)$. Then
$$
                |\beta|\le d a^{1-\gamma},\qquad
                         n-b_i\ge a^{1-\omega}\quad\text{for all }i             \tag{16}
$$
eventually. This choice is made on the new side and retained on the old side.

**A positive product.** Ignore the factors $W/P$, the two alternants and $1-q$. At $q_0=e^{-t}$ allow nonnegative real occupations $l_I$, subject to
$$
       \sum_I l_I=n,\qquad \sum_{I\ni i}l_I=b_i,\qquad
       l_I\le 2a,\quad l_I\le m_I\ \text{ for exterior types}.                 \tag{17}
$$
Interpolate the logarithm of each scalar coefficient linearly in its count between consecutive integers. Write $w_I$ for this log coefficient. Define
$$
             H_\circ=\min_{t>0}\left((B-c)t+\max_{(17)}\sum_I w_I(l_I;t)\right). \tag{18}
$$
The consecutive ratios at integer $l$, from $l$ to $l+1$, are respectively
$$
               \frac{1-q_0^{m_I+l}}{1-q_0^{l+1}},\qquad
               \frac{q_0^l-q_0^{m_I}}{1-q_0^{l+1}}.                             \tag{19}
$$
The log slopes are strictly decreasing.

**Lemma 3.** The minimum exists at $L=1/t\asymp M$, with $H_\circ\asymp M$. Every maximizing array there has exterior counts $O(M)$, mean scalar degree $B-c+O(a)$, and
$$
                           k=l_\varnothing\ge a^{1-\gamma/4}.                   \tag{20}
$$

**Proof.** The convex hull of cube vertices of parity $e$ is the unit cube cut by the inequalities that the sum of coordinate distances to each opposite-parity vertex be at least one. Indeed maximize a linear functional on the cube. If the best vertex has the wrong parity, the best correct vertex loses the minimum absolute coefficient. The indicated inequality forces at least this loss at every point of the cut cube. This proves the description by separation, including ties.

Apply this to $(b_i/n)_i$. If it lies in the hull, only symmetric types are needed for (17). Otherwise choose a violated vertex and give each of its neighbors occupation equal to the distance in the changed coordinate before dividing by $n$. The remaining count at the vertex itself is $n$ minus the sum of these distances. Undoing the $c$ flips sends the vertex to an odd subset of the original coordinates. Distances differ by at most two per coordinate from those computed with costs $n-2-h_i$ inside this subset and $h_i$ outside. For fixed size $j$ the least of these latter sums occurs at the first $j$ indices. Thus the required exterior count is at most $\max_{j\ {\rm odd}}R_j(n)+2d$. In particular it fits. In either case a feasible array has interpolated initial cost at most $(1-\delta_0)B$ for a fixed $\delta_0>0$. One symmetric count has size comparable to $a$.

The value at $t=1/M$ is $O(M)$ by the inverse hook bound. The preceding feasible array gives a lower bound $\delta_0 Bt/2$. For small $t$ its long symmetric rectangle also supplies at least $c_2\min(1/t,a)$ to the log after removing initial powers, by taking subsets of the first $\lfloor c_3\min(1/t,a)\rfloor$ parts for small fixed $c_3>0$. This proves the claims about (18) by continuity. At the minimizing scale each exterior initial cost is $O(B)$ in a maximizing array by the same upper bound on normalized products.

The mean is minus the $t$ derivative of the interpolated log product. The maximum in (18) can be taken over finitely many vertices after subdivision into unit boxes. At the minimum the extreme active derivatives bracket zero for the whole objective. Any two maximizers differ by at most one in every count, by strict decrease of successive log slopes and concavity along their segment. By (19) a unit change alters the mean by $O(a)$, proving the asserted mean estimate.

There are positive radii $\zeta,R_i$ such that tilting the individual counts by
$$
                         \Theta_I=\zeta\prod_{i\in I}R_i
$$
makes each $l_I$ separately maximizing for $w_I(l)+l\log\Theta_I$. Indeed the constraints in (17) have dual multipliers for the site and letter totals by linear programming duality, using the hypographs of the piecewise linear functions. They can be taken of size $O_d(\log a)$ in log coordinates. The inequalities on the slopes have fixed integer coefficient matrix and right hand sides $O_d(\log a)$ by (19). Intersect with a closed orthant containing a solution and take a vertex.

We have $\Theta_I=O(1)$ for every $I$ by the forward ratios in (19), since exterior maximizers are $O(M)$ and no upper endpoint is active. Also for $l_I\gtrsim a^{1-\omega}$ we have $\Theta_I\gtrsim a^{-\omega}$ by the backward ratios, using adjacent integers for fractional counts. For every coordinate $i$, (16) gives such a type omitting $i$. Adjoining $i$ to it shows $R_i\lesssim a^\omega$. Some occupation is comparable to $a$ and thus has $\Theta_I\gtrsim1$, giving $\zeta\gtrsim a^{-d\omega}$. If $k<M$ the forward ratio in (19) for the empty group is at least $c_4 M/(k+2)$. Maximality therefore gives $k+2\gtrsim M a^{-d\omega}$, which implies (20). This completes the proof.

## 6. Rounding to a Schur component

A bound on the total weight space would not by itself give a lower bound for a Schur coefficient. Here one can preserve almost the entire scalar mass in a single constituent.

**Lemma 4.** There is a nonnegative integral array satisfying (17) within bounded distance, depending only on $d$, of a maximizer in Lemma 3. Within each group $(i,j)$ its counts weakly increase when replacing a chosen index by an earlier unchosen one in the same alphabet. The product in (8) for the partitions of sorted counts in those groups contains the required pair of Schur shapes.

**Proof.** Among maximizers minimize the sum of the squared occupations. Take two indices $i<j$ in one alphabet. For each subset $A$ omitting both, consider $l_{A\cup\{i\}}-l_{A\cup\{j\}}$. The sum of these differences is $b_i-b_j\ge0$. If one is negative, another is positive, and moving both a little toward zero preserves the constraints, weakly increases the log product and decreases the sum of squares. The two functions in each pair agree since subset sizes in each alphabet agree. This proves the required order for real counts.

Round down all counts on subsets of size at least two. Let $b'_i$ denote their incidence totals. They are at most $b_i$. We need $b-b'$ weakly decreasing separately in each alphabet, to serve as the singleton counts. For each adjacent pair the excess
$$
                         b'_i-b'_{i+1}-(b_i-b_{i+1})
$$
is bounded above by $2^d$, since before rounding the singleton counts already had the right order. For a positive excess remove one entire level of the rounded counts. More explicitly, at some positive integer level $l$ the subsets with count at least $l$ contain $i$ more often than $i+1$, by summing over levels. Subtract one from every count in that level set. This preserves the ordering of counts. Each level set is closed under moving an index earlier in its alphabet, so its incidence totals are weakly decreasing in both alphabets. The operation decreases the chosen excess by at least one and increases no other excess. At most $d2^d$ operations suffice. Now assign the residual to singletons and adjust the empty count for the total. Every change is bounded in terms of $d$, and (20) ensures nonnegativity. The exterior upper bounds have ample slack.

For each $(i,j)$ sort its basis subsets in decreasing order of the integral counts, resolving ties by an order compatible with moving indices earlier. Write $\rho$ for this list of counts. The initial segments of the basis are stable under upper triangular matrices on the two alphabets. Hence the highest line of $\mathbf S_\rho V_{ij}$ for this ordered basis is a highest line for the product of their general linear groups. Its weight is the incidence vector of the counts. Tensoring these lines gives highest weight $(\mu,\beta)$ by (17). This proves the lemma.

**Scalar size of this list.** Rounding costs at most a polynomial in $a$ by (19), and alters the mean by $O_d(a)$. The same estimates hold when replacing the row or column products within each group by the scalar of (8). In (12) compared with the individual row products only boundedly many factors $1-q^j$ or their inverses remain, apart from $q^{N(\rho)}$. For the transpose compare the numerators with individual columns. Each string is shifted by a bounded integer, and the hooks equal those of $\rho$. The initial power for columns is unchanged. The remaining factors have indices $O_d(a)$ and logarithmic derivatives $O_d(a)$ at this radius. Thus the resulting positive scalar product, multiplied by $q_0^{-(B-c)}$, is at least $a^{-C_0}e^{H_\circ}$ for some fixed $C_0$. It has a long symmetric row and its mean after removing initial powers is comparable to $B$ by Section 3. Consequently (14) has $K\asymp B$ and the radius of Lemma 3 is accurate to $O_d(a)=o(M^{3/2})$ for this list.


## 7. A finite inverse in either parity

We work with the empty and singleton groups of $\mathcal A$ including $1/P$, before multiplying by any other groups or by $W$. Fix their combined site count. Include the alternant in each of $U,Y$. For a singleton shape $\tau$ on a block of $g$ letters write $H_i=\tau_i+g-i$ in its local indices, and $F=m+s_i$ for its alphabet length. Combine the two blocks of indices into $H$. The empty count $k$ is the fixed site count minus $\sum H_i$ plus the two alternant degrees. Write
$$
    u_i=q^{H_i},\qquad v=q^k,\qquad X=q^m,\qquad
    \Delta(u)=\prod_{\text{same block }i<j}(u_j-u_i).
$$
For the scalar product before division by $P$, (12) and its transpose give the alternated coefficient
$$
               \mathcal B(H,k)\Delta(u),\qquad
    \mathcal B=K_m^e(k)\prod_{\text{blocks}} C_{F,g}\prod_i b_i(H_i).            \tag{21}
$$
Here the last product runs over all letters. With empty products understood the factors in a block are
$$
 \begin{array}{c|c|c}
  & b_i(h) & C_{F,g}\\ \hline
 e=1 & K_{F-g+1}^0(h)&
            q^{-\binom g3}\prod_{i=1}^g Q_{F-g}/Q_{F-i}\\[2pt]
 e=0 & q^{-(g-1)h} K_{F+g-1}^1(h)&
            q^{\binom{g+1}3}\prod_{i=1}^g Q_{F+i-1}/Q_{F+g-1}.
 \end{array}                                                                    \tag{22}
$$
In the second row use $N(\tau')=\sum_i\binom{\tau_i}2$ and the contents $i-j$ in original coordinates. Formula (21) extends by alternation to unsorted nonnegative indices. Negative indices have coefficient zero.

Set
$$
   k_0=\lceil a^{1-\gamma/2}\rceil,\qquad D_0=\lceil\sqrt{aM}\rceil,\qquad
   \ell=a^{-\gamma}.
$$
The next construction is the same on every circle with $L\asymp M$. Enlarging fixed constants in the range of $L/M$ causes no change in the construction.

**Lemma 5.** For any fixed $A>0$ we can replace the alternated empty and singleton product including $1/P$ by a polynomial in $x$ at each site count with the following properties.

* Its coefficients are zero for $k<k_0$, and also for $e=0$ if any $H_i>D_0$. At the retained indices they are
$$
                     \mathcal B(H,k)\Delta(u)\,\mathcal C(u,v,X;q).             \tag{23}
$$
The multiplier is symmetric within the blocks, analytic as a function of $q$ on the annulus of circles used here and polynomially bounded there.
* After all extractions in either orientation of (6), using this replacement has additive error at most $a^{-A}\exp(H_\circ)$.
* On a central arc put $a_i(u)=1-Xu$ for $e=1$ and $a_i(u)=u-X$ for $e=0$. Then
$$
 \mathcal C(u,v,X;q)=\mathcal C_0(u,v,X)(1+O(a^{-1/2})),\qquad
 \mathcal C_0=\prod_i\left(\frac{a_i(u_i)(1-v)}
                                   {(1-X)(1-u_i v)}\right)^2.                 \tag{24}
$$
The value of $\mathcal C_0$ at $q_0$ is positive and bounded below by $a^{-2d\gamma-o(1)}$. For the retained indices used with $c=0$ and $k\ge k_0+1$, $k\le(1-\eta)a$ for fixed $\eta>0$, we also have on that arc
$$
 \mathcal C(u,v/q,qX;q)-\mathcal C(u,v,X;q)
             =o(q_0^k)\,\mathcal C_0(u,v,X).                                    \tag{25}
$$

**Construction.** Multiplication by $x_i$ corresponds to $T_i:(H,k)\mapsto(H-\mathbf e_i,k+1)$ on arrays of coefficients. Conjugate $P(T)$ by $\mathcal B$ to obtain $\mathcal P$. Each $T_i$ now acts by shifting $u_i\mapsto u_i/q$, $v\mapsto qv$, with the following multiplier evaluated before the shift.
$$
 \begin{array}{c|c}
 e=1 & \displaystyle\frac{1-u_i}{1-u_i q^{F-g}}\frac{v-X}{1-qv}\\[6pt]
 e=0 & \displaystyle\frac{q^g(1-u_i)}{u_i-q^{F+g}}\frac{1-Xv}{1-qv}
 \end{array}                                                                    \tag{26}
$$
This follows directly from (19) and (22). The numerator vanishes when a shift would cross $H_i=0$ or the upper end of the empty exterior group. In these formulas write $q^{F\pm g}=X q^{s_i\pm g}$. Set all shifts and bounded powers of $q$ equal to one while keeping $X$ fixed. The resulting multiplication operator $P_0$ is exactly $\mathcal C_0^{-1}$. For example in even parity the common numerator is
$$
               (u_i-X)(1-v)+(1-u_i)(1-Xv)=(1-X)(1-u_i v).
$$
With $E=\mathcal P-P_0$ and fixed integer $J$ to be chosen, set
$$
      G=P_0^{-1}\sum_{j=0}^{J-1}(-E P_0^{-1})^j\Delta,\qquad
      \mathcal C=G/\Delta .                                                      \tag{27}
$$
Then $\mathcal P G-\Delta=-(-E P_0^{-1})^J\Delta$. Permutation covariance makes $G$ alternating in each block. Use $\mathcal B G$ on the indicated indices and zero elsewhere. For fixed site count, $k\ge k_0$ leaves only finitely many nonnegative $H$. This defines the polynomial.

**Bounds for the construction.** For $L\asymp M$ we have $k_0/M\to0$ and $|v|\le1-10\ell$ at the retained indices eventually. Allow $|v|\le1-5\ell$, $|u_i|\le1+2\ell$. In even parity require also $|u_i|\ge q_0^{D_0}/2$. For $X$ use $|X|\le1/8$ in odd parity and $|X|\le q_0^{D_0}/8$ in even parity. The actual $X$ is well inside since $m\sim a$ and $D_0=o(a)$. Moreover $q_0^{-D_0}=a^{o(1)}$ by (4).

On these domains the absolute value of $P_0^{-1}$ is $O_d(\ell^{-2d})$. Use nested domains losing a fixed fraction depending on $d,J$ of each radial margin at each stage. On the central arc $|1-q|\le a^{-1+o(1)}$. By (26) a single multiplier costs at most $a^{o(1)}\ell^{-1}$, and its difference from the frozen one costs at most $a^{-1+o(1)}\ell^{-2}$. The shift applied to a bounded function differs from the identity by at most $a^{-1+o(1)}\ell^{-1}$ times its sup norm by Cauchy's estimate. Factoring the difference of the two products of $2d$ operators therefore gives
$$
     \|E\|\le a^{-1+o(1)}\ell^{-(2d+1)},\qquad
     \|E P_0^{-1}\|\le a^{-1+o(1)}\ell^{-(4d+1)} .                              \tag{28}
$$
These norms are from a larger to the next smaller domain. The residual can have arbitrary inverse polynomial accuracy by choice of $J$. Also $G-P_0^{-1}\Delta$ has norm at most $a^{-1+o(1)}\ell^{-(6d+1)}$. Outside the central arc rotations preserve the domains and modulus changes cost $O_{d,J}(1/L)$. This gives polynomial bounds there, allowing dependence on $J$.

Division of an alternating function by $\Delta$ costs $O_d(\ell^{-d(d-1)/2})$ on a slightly smaller domain. For each linear factor, use ordinary division for separated arguments and the maximum principle on a circle of radius comparable to $\ell$ about the second argument for nearby ones. The even inner margin is much larger than $\ell$. Repeated division is legitimate since the remaining diagonals still give zeros. These bounds hold also on a neighborhood with margins comparable to $\ell$ in $u,v,X$. In particular the zeros from coincident arguments are removable. All denominators in (26) and (27) stay nonzero on the specified annulus after substitution in the retained range.

The lower bound for $|\mathcal C_0|$ follows from the same domains, since $|a_i(u_i)|\gtrsim q_0^{D_0}$ and $|1-v|\gtrsim\ell$. With $\gamma\le1/(1000(d+1)^2)$, the division estimate proves (24). The main fraction varies by relative $o(1)$ on the central arc since all exponents are $O_d(a)$ and $a L^{-7/5}=a^{-2/5+o(1)}$. For (25) the analytic bound $\|\mathcal C\|\le O_d(\ell^{-2d})$ on the smaller domain gives first derivatives in $v,X$ bounded by $O_d(\ell^{-2d-1})$. The displacement in (25) is at most $a^{-1+o(1)}q_0^k$, since $m>k$. Dividing by the lower bound in (24) proves (25). This derivative estimate retains the factor $q_0^k$ even when it is smaller than the relative error in (24).


## 8. Error after coefficient extraction

We finish Lemma 5. Use the common scalar radius of Lemma 3 for this error estimate. Fix the site count first, including the other groups so that the total is $n$ or $n-1$. Take the coefficient of $x^{(\mu,\beta)+\delta}$ after multiplying by both alternants, where $\delta$ lists $g-1,\ldots,0$ on each block. Use the corresponding old shape when necessary.

**Moving the letter circles.** Start with the small circles of (7) and move to the $R_i$ given by (17)–(20). Perturb their logarithms by $O(a^{-3})$ to keep each radial pole of $1/P$ at log distance at least $a^{-4}$. The product $1/P$ then costs at most a fixed polynomial on all these circles. Movement of the circles is justified after scalar extraction as follows.

At one pole, pair the types containing its index with the corresponding types omitting it. Their lengths differ by one, with opposite parity. At $x_i=-1$ every pair reduces to a single factor with scalar level $f+O_d(1)$, possibly an inverse. At $x_i=-q^{-s_i}$ they reduce to single factors of level zero or $-1$. For example the two products with lengths $l,l+1$ at a deficit pole are $H_l(zZ)E_{l+1}(zZx_i)$ and $E_l(zZ)H_{l+1}(zZx_i)$. At $-1$ these become $1-zZq^l$ and $(1+zZq^l)^{-1}$, and at $-q^{-1}$ replace $q^l$ by $q^{-1}$. For a positive pole the second length is $l-1$, giving level $l-1$ or zero.

The factor $1-q$ cancels the companion denominator up to a Laurent monomial. The alternant in the same block and $W$ across blocks cancel one denominator for each other letter. Thus at the fixed site count every remaining monomial has scalar exponent $nf+O_d(a)$ or $O_d(a)$ before the remaining inverse factors. In each other letter there is just one such factor. Its required exponent is $O_d(a)$ by the extracted degrees and the finite site coefficient, whether expanded in positive or negative powers on its current circle. The scalar exponent stays in the same two ranges. Neither contains $B-c$ by (4), so each crossed residue integrates to zero. We can move one circle at a time. The replacement polynomial itself has no crossed poles.

**Real bounds.** Normalize by the extracted letter and scalar radii. Multiplying and dividing by the appropriate power of $\zeta$ at fixed site count, (18) and individual maximality bound each positive monomial product by $e^{H_\circ}$ in the new orientation. Perturbations cost bounded factors. A bounded number of shifts of counts or exponents costs at most a polynomial, since all the radii and their reciprocals are polynomially bounded. This includes replacing the new orientation by the old. The change of alphabet by a bounded number of levels costs at most a polynomial by the Gaussian product formulas, even near the ends. For a count present only in an extended exterior alphabet, compare with the nearest endpoint of the shorter one by (19). The upper bound $2a$ is inessential since all counts here are at most $n+O_d(1)$.

In particular $\mathcal B$ in (21) costs only a fixed polynomial times the corresponding positive product, using scalar counts $H_i$ on the singleton groups with bounded length changes. These $H_i$ differ by bounded amounts from the counts before the alternants. The factors $C_{F,g}$ have only boundedly many uncanceled factors and the extra scalar powers in (22) have exponents $O_d(a)$, which cost a polynomial by (4). The same bounds on absolute values hold for complex $q$ on the circle by positivity of the individual $K$ polynomials and these explicit extra factors.

**Residual.** At fixed combined site count subtract $P$ times (23) from the alternated numerator for the empty and singleton groups. Multiply the residual by the other groups and $W$, then divide by $P$ on the perturbed circles. This is the exact error. The finite shifts in (26) preserve the combined site count. At retained indices the residual is $\mathcal B(\mathcal P G-\Delta)$, using zero at the ends as in (26). Indeed lowering $H_i$ and increasing $k$ stays inside the cutoffs until an actual endpoint is crossed. The central estimate (28) now gives arbitrary inverse polynomial accuracy. The polynomial costs outside that estimate are independent of $J$. There are only polynomially many count indices, and the bounded polynomials $W$ and the alternants cost at most fixed powers of $a$.

For indices below $k_0$, the numerator and any shifted term involved in the residual have empty count at most $k_0+2d$. Their tilted masses are exponentially small relative to the individual maxima. On $[2k_0,4k_0]$ the successive log slopes (19) drop by at least $c_5/k_0$ per step, since $k_0=o(M)$, for either parity. The maximum is beyond this interval by (20), giving a cost at most $\exp(-c_6 k_0)$ up to polynomials. Negative empty counts in the numerator give zero. In even parity any term beyond a singleton cutoff has an exterior count at least $D_0-O_d(1)$. The exterior log slopes drop by at least $1/L$ per step and their maximizers are $O(M)$. Thus the cost is at most $\exp(-c_7D_0^2/L)$ up to polynomials. All these estimates persist under the bounded changes for the old orientation. Polynomial factors depending on $J$ are harmless here.

Off the central arc there is a count at least $a/2^{d+1}$ in any product with the required total, allowing bounded shifts. If exterior, its tilted mass has exponential saving by the same slope argument. If symmetric, its Gaussian rectangle has both sides comparable to $a$ and (11) gives exponential saving in a positive power of $M$. This applies also to (22) with the changed lengths. It absorbs the polynomial bounds in Lemma 5. The error assertion follows.

We will use the estimates on small counts once more. In (23) one may omit terms with $k\le 3k_0$, even after splitting the bounded product $W$ into its homogeneous pieces. Their whole contribution still satisfies the arbitrary precision estimate just proved, by the real bounds and the slope argument. This permits bounded variations of a common lower cutoff away from $k_0$.


## 9. Comparison of the lists

After Lemma 5, the polynomial in (23) is alternating. It can be divided by the two alternants, and (23) at the strictly decreasing indices within each block gives precisely the Schur coefficients. Hence we can combine all groups by (8) with nonnegative integral transverse multiplicities.

**Mixed numerator.** If both blocks are present, group $W$ with the mixed pair space $V_{11}=U\otimes Y$. If $\rho$ denotes the partition on that space after including $W$, its scalar comes from summing over $\pi\subseteq\rho$ with $\rho/\pi$ a vertical strip of size $j$. Indeed $W$ is the alternating sum of the exterior powers of $V_{11}$, so this is Pieri on that space. The term has sign $(-1)^j$, scalar $s_\pi[A_m]$ if $e=0$ or $s_{\pi'}[A_m]$ if $e=1$, and saves $j$ sites, which increases the empty count from $k$ to $k+j$. The transverse multiplicity for $\rho$ is unchanged. Take only $j=0$ if one block is absent. We refer to the $j=0$ data as a base. Use $k$ for its empty count throughout this section.

We retain bases with $k\ge2k_0$ in new coordinates, including all their strips on both sides. The discarded terms have actual empty count below $3k_0$ since $j\le d^2$. At fixed $j$ and actual empty count the deletion applies to the whole expansion of that degree of $W$, so the final bound of Section 8 applies directly. In even parity keep the singleton cutoff of Lemma 5. It agrees across the two orientations, since for $c=0$ the pure count is empty and for even $c\ge2$ it is outside the singletons. In odd parity there is no singleton cutoff.

For $c>0$ the pure group contributes $r$ copies of every deficit coordinate. Thus $r\le d a^{1-\gamma}$ by (16). The same upper bound holds for $|\rho|$ by total deficit degree when $V_{11}$ occurs. For $c=0$ each nonempty site carries at most $d$ letters and $p\ge\xi a$. This gives $r=k\le(1-\eta)a$ for some fixed $\eta>0$ in that case too.

**Large residual index.** Use (14) with the initial exponent $E_0$ of the uncorrected new base. Fix a small positive $\delta_1$ and consider $K\ge\delta_1 B$. Every exterior group has size $O_d(M)$ because the sum of its squared column lengths is $O_d(B+a)$ by its initial cost. Thus all alphabet lengths fit on both sides for large $a$. A symmetric group has size comparable to $a$ and its scalar shape has a long row. Use the radius (9) for the new base, so $L\asymp M$.

Let $D_\circ$ denote the value of (24)'s main fraction at $q_0$ on this base. In the new and old products the change in the multiplier must be estimated before using (9).

* If $c=0$, the old multiplier is evaluated at $(u,v/q,qX)$ and (25) applies. By (13) the difference relative to the uncorrected new scalar product is $q^r D_\circ(1+o(1))$ on the central arc. In this calculation the alphabet-length error $O(q_0^{a-o(a)})$ is $o(q_0^r)$ since $r\le(1-\eta)a$ and $a/L\to\infty$.
* If $c>0$, $r=o(L)$ and thus $q_0^r=1+o(1)$. The old pure ratio is $o(1)$ on the central arc, including the case that the old term is absent. The main fraction there changes by relative $o(1)$ across the orientations. Only $X$ and, at $c=1$, the single deficit $u_i$ change, by bounded powers of $q$. All denominators and numerators in (24) used for relative comparison have moduli at least $\ell a^{-o(1)}$ up to constants. This again gives $q^rD_\circ(1+o(1))$.

The multiplier divided by $q^rD_\circ$ has at most polynomial cost elsewhere, since $q_0^{-r}\le a^{O(1)}$ and $L=a^{1-o(1)}$. It follows from (9) that the difference for $j=0$, before the common transverse multiplicity, is equivalent to
$$
                     D_\circ\,q_0^{-K}(1-q_0)Z(q_0)/\sqrt{2\pi V} .             \tag{29}
$$
All equivalents here are uniform over the indicated lists. Equivalently each assertion holds along every sequence of such lists with the fixed bounds of the argument.

When $j>0$ we necessarily have $c>0$. At $q_0$ the scalar of the mixed pair group costs at most $a^{-j\gamma+o(1)}$ relative to the base by (12) and $|\rho|\le d a^{1-\gamma}$. Each added empty site costs at most $O(1+L/k_0)\le a^{\gamma/2+o(1)}$ by (19). The change of $v$ by $q^j$ in (24) changes the main fraction by relative $o(1)$ on the central arc. These bounds also hold on the old side relative to the new base, with an additional bounded cost for (13) and the other lengths. For absolute integration one uses (11) on the long row in each term, positivity for the other scalar factors and the polynomial bound for the multiplier off the central arc. Since $q_0^r\sim1$ for these lists, the total cost relative to (29) is $O_d(a^{-\gamma/2+o(1)})$. This proves positivity including the signed terms.

In particular the list of Lemma 4 is retained. Its exterior counts are $O(M)$ and its empty count satisfies (20) up to bounded rounding. At $\delta_1$ sufficiently small it has $K\ge\delta_1 B$ and can use the common radius in (18). By the scalar estimate of Section 6 and (29), it supplies at least
$$
                              a^{-C_2}e^{H_\circ}                              \tag{30}
$$
for some fixed $C_2$ independent of $A,J$ in Lemma 5. This includes the possible factor $q_0^r$, bounded below by an inverse polynomial.

**Small residual index.** For $K<\delta_1 B$ integrate on the circle $L=\sqrt{\delta_1 B}$, which is possible by the annulus in Lemma 5. Use the same formal initial exponent $E_0$ even when a shape does not fit. If an old exterior group fits only in the longer alphabet, that exponent is still its initial cost. Unsupported terms have value zero. The pure row has no initial cost, and a bounded strip and the corresponding change of $k$ can alter the initial exponent by only $O_d(a)$. Hence on either side the real products and polynomial multiplier bounds, summed over all such lists and multiplicities, cost at most
$$
                 a^{C_3}\exp(C_4\sqrt{\delta_1}\,M).
$$
Indeed $(B-c-E_0)/L\le\sqrt{\delta_1}M+r/L$, the additional $O_d(a/L)$ costs only a polynomial for fixed $\delta_1$, and the normalized hook products cost $\exp(O_d(L))$. Here $C_4$ is independent of $\delta_1$. This argument needs no regularity at $q=0$ of the multiplier.

Choose $\delta_1$ small enough in view of $H_\circ\gtrsim M$ and (30), then take $A>C_2+2$ in the error estimate. Enlarging the fixed interval of radii in Lemma 5 to include these circles preserves all its estimates. This proves strict positivity at every interior step.

## 10. The endpoint comparison

For two distinct odd indices the sum of their $R_j(n)$ is bounded above by $O_d(1)$. Indeed the two subsets differ in at least two coordinates, each contributing $n-2$ to the sum of the distances in (2). Also $R_1$ is constant in $n$ and $R_j$ decreases by $j-1$ per step for $j\ge3$.

Take subsequences so that the ratios at $b$ have extended limits. If all are strictly below $\sqrt2$, the step at $b$ is positive and every other step is nonnegative by Sections 4 and 9. In this case $B>B_\ast$ eventually. If one ratio is strictly above $\sqrt2$, both endpoint multiplicities are zero by Section 4 throughout the interval and $B<B_\ast$.

If a ratio tends to $\sqrt2$, only that width can control the threshold at $b$, since all nonquadratic terms in (3) are $O_d(a)$. At $j=1$ the step thresholds are strictly increasing in $n$, so the unique minimum is at $a+1$. For $j\ge3$ the thresholds decrease strictly up to $b$, since $R_j(n)\ge R_j(b)\to\infty$ and the linear terms have bounded increments. Every earlier step has this same critical limit or a larger one after taking a subsequence. In the latter case the step vanishes and its threshold exceeds $B$. In either case Section 4 gives the assertion at each step, with difference one at the unique minimizing step if $B=B_\ast$. All uniform step claims follow by selecting an offending index and passing to extended limits if necessary.

Summing (6) proves (5), and the reduction in Section 1 proves (1).

## 11. An estimate independent of the width near rectangles

The constants so far depend on $d$. There is a complementary estimate with absolute constants, obtained by using ordinary transverse alphabets and summing all removal paths. Here $d$ is unrestricted. Put $g=b-a>0$ and assume $\ell(\lambda)\le a$. At a positive integer width $c$ define
$$
       D_n=\sum_{i=3}^n|\lambda_i-c|\quad(n=a,b),\qquad
                   D_b=D_a+gc.                                                 \tag{31}
$$
The additional zeros through $b$ are part of this definition.

**Theorem 6.** There are absolute constants $\epsilon,\kappa>0$ such that along sequences with
$$
            a\to\infty,\qquad M=\sqrt B\to\infty,\qquad M=o(a),\qquad D_b\le\epsilon M,       \tag{32}
$$
the following hold eventually.

* For odd $c$ both multiplicities are zero.
* For even $c$ both are positive and
$$
                       T/S\ \ge\ (\kappa M/D_b)^{gc}>1.                          \tag{33}
$$

In particular for some absolute $\epsilon_1>0$, for all sufficiently large $a$ and all $b>a$ the ordinary comparison holds if $D_b\le\epsilon_1 a/\log a$ for some positive integer $c$, with no condition on $B$ or $c$. To see this, on a sequence of failures use the [short third row result](../moving-center/Center.md#1-statement) with $\lambda_3=o(a)$ to obtain $M=o(a)$. Indeed $c\le D_b$ and $\lambda_3\le2D_b$. The [third row estimate](../distributed-shear/Comparison.md#1-the-result) gives $\lambda_3+64\lceil80M\log a\rceil+1>a$, hence $M\ge a/(10^4\log a)$ eventually. Choose $\epsilon_1\le\epsilon/10^4$. This contradicts Theorem 6.

**The mixed formula without transposition.** Use $(n,f)=(a,b)$ or $(b,a)$. Let $\alpha$ be the partition of positive differences $\lambda_i-c$ below the first two rows and $\beta_n$ the reversed list of positive deficits $c-\lambda_i$ there through $n$. Thus $\beta_b=(c^g,\beta_a)$. Use ordinary alphabets $U,Y$ for these two shapes. By (32), $c,g\le D_b=o(a)$ and $B>c$. The [mixed formula](../mixed-center/Mixed.md), with the binary letters separated on the positive side, gives the coefficient of $z^n q^{B-c}s_\alpha(U)s_{\beta_n}(Y)$ in
$$
 (1-q) \prod_{u\in U}(1-u)(1-u/q)\prod_{y\in Y}(1-y)(1-qy)
                 \prod_{u,y}(1-uy)\quad\mathcal A_{\rm ord}.                   \tag{34}
$$
For $\mathcal A_{\rm ord}$ use all pairs $(i,j)$ of nonnegative degrees. Each group is the symmetric algebra for even $c$, exterior algebra for odd $c$, on
$$
        z\,A_{f-c+1-i+j}\otimes V_{ij},\qquad
            V_{ij}=\operatorname{Sym}^i U\otimes\operatorname{Sym}^j Y .
$$
Only $i+j\le D_b$ is needed and all alphabet lengths are $a+o(a)$. The two transverse lengths plus two are at most $n$. Equivalently apply the ordinary binary Weyl factors to the first two positive letters in the mixed formula, without applying any involution. For odd $c$ at least $n-D_b$ empty sites are exterior. The required scalar degree is impossible since $\binom{n-D_b}2>B+D_b$. This proves the odd assertion.

**Positive bases for even width.** Use Cauchy as in (8) with these ordinary spaces. First omit all the finite products in (34) except $1-q$. A base consists of the nonempty group shapes and empty count $k$, with a multiplicity obtained by extracting the required transverse Schur characters. Its scalar before $1-q$ is
$$
      K_{f-c+1}^0(k)\prod_{i+j>0}s_{\rho_{ij}}[A_{f-c+1-i+j}],\qquad
             k=n-\sum_{i+j>0}|\rho_{ij}| .                                     \tag{35}
$$
The total size of the nonempty scalar shapes is at most $D_b$ and $k\sim a$. The initial exponent $E_0$ is at most $D_b^2/2$.

For sufficiently small absolute $\epsilon$, (9) holds for each base at index $B-c-E_0$ with $L\asymp M$ and absolute comparison constants. Indeed the long empty rectangle supplies the mean and variance lower bounds and all angular decay. The other factors have nonnegative coefficients. On the disk of radius $1/(2L)$ in the log variable each extra box contributes $O(L^j)$ to derivatives of orders $j=1,2,3$ by (10) and the geometric series, uniformly in the hook and numerator lengths. Their total costs are $O(D_b L^j)$. With $E_0\le\epsilon^2 B/2$, small and large constant multiples of $M$ again bracket the required mean. This gives (9) and absolute integral upper bounds at any $L\asymp M$, the latter with no mean hypothesis. All base coefficients are eventually positive.


**All removal paths.** If $\sigma$ is obtained by removing one box from $\tau$ of size $h\le D_b$, let $f^\tau$ denote the number of standard tableaux. For $l=a+o(a)$ at our radii,
$$
                  \frac{s_\sigma[A_l]}{s_\tau[A_l]}
                  \le \frac{C_5 h}{L}\frac{f^\sigma}{f^\tau}
                    \quad\text{at }q_0.                                        \tag{36}
$$
Indeed the initial shift costs at most $\exp(h/L)$ and the missing numerator costs at most two. The removed hook gives $1-q_0$. Each hook decreasing from $j$ to $j-1$ costs at most $j/(j-1)$ since $(1-e^{-x})/x$ decreases. The product of these last ratios is $h f^\sigma/f^\tau$ by the hook formula. This proves (36) with an absolute constant for $\epsilon\le1$ at the indicated radii. By branching, the sum of the ratios over all successive removals of $v$ boxes is at most $(C_5 D_b/L)^v$. There is no factor for the number of rows.

Restore the transverse letters from the omitted products in (34) to the singleton groups $(1,0),(0,1)$ in that orientation, decreasing the empty count accordingly. It stays at least $n-D_b$. As in Section 4, exterior powers of the two defining spaces or their tensor product are bounded by the ordered letters, so Pieri paths distribute all terms among bases. For $v$ letters the number of choices of degrees from the five products is at most $C_6^v$ for $v\ge1$, with scalar powers bounded in absolute exponent by $v$. Sum over the inverse paths by (36) in both alphabets. The empty ratios cost at most $2^v$ by (19). The absolute integral bound for each assigned term on its receiving radius uses the empty rectangle. By (9) the sum of these costs relative to each receiving coefficient is bounded by
$$
                     C_7\sum_{v\ge1}(C_8 D_b/M)^v .                             \tag{37}
$$
Thus by choosing $\epsilon$ small we may use a relative error at most $1/4$ in each orientation. There is a positive base using only singletons and the empty group. In particular both multiplicities are positive.

**Comparing the two sets of bases.** Map a source base to a target base by prefixing $g$ rows of length $c$ to its deficit singleton shape $\rho_{01}$. This shape fits since $\rho_{01}\subseteq\beta_a$. The other nonempty shapes stay fixed and the empty count drops by $(c-1)g$. This is an injection preserving the transverse multiplicity. Indeed the skew diagram $(c^g,\beta_a)/(c^g,\rho_{01})$ is just $\beta_a/\rho_{01}$ translated down by $g$ rows. Pairing the remaining deficit character with its skew Schur function therefore gives exactly the old coefficient. This applies separately to each positive character. One may do the calculation in symmetric functions before finite specialization, since (34) only extracts the given shapes.

At the receiving radius use (36) successively in reverse, dropping a ratio $f^\sigma/f^\tau\le1$ on removal. In the target alphabet the enlarged shape gains at least $(L/(C_5D_b))^{gc}$. For all nonempty shapes together, decreasing the alphabet lengths by $g$ costs a factor at most $\exp(O(gD_b/L))$ in the reciprocal ratio. Indeed each box changes the log numerator by $O(g/L)$ since every numerator length is $a-o(a)$ or larger. The two sides of the empty rectangle decrease by $g,(c-1)g$ in some order, with reciprocal cost at most $2^{gc}$ by (19) and symmetry of the rectangle. The absolute integral estimate on this same circle bounds the old coefficient above, while (9) bounds the new one below. Thus each receiving coefficient exceeds or equals its source coefficient times $(\kappa_0 M/D_b)^{gc}$ for an absolute $\kappa_0>0$, absorbing the constant in the integral comparison. Sum over the injection and apply (37) on both sides. This proves (33) after reducing $\kappa$ and then $\epsilon$.

## 12. A relative formula with growing width

For even $c$ under (32), now suppose $D_b=o(\sqrt M)$. Put $H(\tau)=\prod_{\square\in\tau}\operatorname{hook}(\square)$ and let
$$
       P_n(q)=K_{f-c+1}^0(n-D_n),\qquad
       D_n=|\alpha|+|\beta_n|,\qquad (n,f)=(a,b),(b,a).
$$
Choose $q_0=e^{-1/L}$ so that the mean of $P_a$ alone is $B-c$. Then $L\asymp M$.

**Theorem 7.** With all scalar functions on the right evaluated at $q_0$,
$$
 \frac TS\sim
 \frac{P_b}{P_a}
 \left(\frac{A_{a-c}}{A_{b-c}}\right)^{|\alpha|}
 \frac{A_{a-c+2}^{|\beta_b|}}{A_{b-c+2}^{|\beta_a|}}\,
 \frac{H(\beta_a)}{H(\beta_b)} .                                                \tag{38}
$$
The shapes, gap and width can all vary subject to the stated hypotheses. For fixed even $c$, fixed $g$ and $\nu=(c^{a-2})$ this gives $T/S\sim L^{gc}/H((c^g))$. The comparison for this last shape alone was also studied by a [finite argument](../marked-line/Constant-tail.md).

**Proof.** In each orientation the base using only singletons and the empty group dominates. To see this, in (35) expand the groups with $i+j\ge2$ before Cauchy and bound symmetric powers by tensor powers. If those sites have total transverse degree $v$, there are at most $v/2$ of them. Their scalar factor on the real circle costs at most $(C_9 L)^{v/2}$ since each contributes one scalar alphabet. The transverse rows can be bounded by ordered letters. The number of ordered degree lists and splits into the two alphabets is at most $C_{10}^v$ by compositions. Restore the letters to the singletons and use (36). The empty factor changes by at most $2^v$, giving relative cost at most $(C_{11}D_b/\sqrt L)^v$ when summed over the paths, by the same integral argument as for (37). Thus all such groups together have relative cost $o(1)$. The signed terms are negligible by (37).

The two remaining scalar products are
$$
                 P_n\,s_\alpha[A_{f-c}]\,s_{\beta_n}[A_{f-c+2}] .
$$
The singleton factors change the mean by $O(D_b L+D_b^2)=o(L^{3/2})$ and the variance by $O(D_b L^2)=o(L^3)$. Changing either side length of a Gaussian rectangle by one changes the mean by $O(L)$ and the variance by $O(L^2)$ by its two uncanceled factors. The side lengths of $P_b$ differ from those of $P_a$ by at most $D_b$. Therefore (9) applies at the same radius to both products with asymptotically equal variances. For $|\tau|\le D_b$, $l=a+o(a)$, (10) gives uniformly
$$
                   s_\tau[A_l]\sim A_l^{|\tau|}/H(\tau).
$$
Indeed the initial shift, hook ratios to their linear approximations and content shifts in the numerators have total logarithmic error $O(D_b^2/L)=o(1)$. Taking the ratio proves (38).

**Scope.** The two arguments have different limitations. In (1) the number of subsets and the loss on dividing by the alternants depend on a fixed width. In (33) the geometric series (37) requires small total deviation relative to $\sqrt B$. Neither argument treats arbitrary growing width and unrestricted deviations. The ordinary conjecture remains unresolved here.

## 13. An exact first coefficient at odd widths

At finite degrees even the first strict inequality can occur earlier than an extrapolation of (3). Here is a calculation allowing the width to grow. It uses only the character identity and finite representation theory.

**Theorem 8.** Let $d\ge3$ be odd, $b=a+1$, $a\ge t+d$, and take
$$
   \nu=(d^t,(d-1)^{a-2-t}),\qquad R=t+3-d\ge3,\qquad d\le2R+2 .
$$
Put $\Phi(v)=\binom v2$ for nonnegative integers and define
$$
 \begin{aligned}
   C(u)&=d+\Phi(R+u)+\Phi(u)+\Phi(d-2u),
                       &&0\le u\le\lfloor d/2\rfloor,\\
   B_T&=\min_u C(u),& B_S&=d+\Phi(t+2).
 \end{aligned}                                                                   \tag{39}
$$
As the legal second row $B$ increases, the first positive $T$ is at $B_T$ with value the number of minimizing integers. The first positive $S$ is at $B_S>B_T$ with value one. In particular $T-S$ first becomes positive at $B_T$. The minimum can be computed from
$$
                         C(u+1)-C(u)=R-2d+6u+3 .                               \tag{40}
$$
At $(a,d,t)=(32,7,12)$ the strict comparison starts at $53$ instead of $C(0)=56$. At $(25,7,9)$ the minimizing values are $1,2$ and the first gain is two.

**Proof.** Use $c=d$ in (7). There are only deficit letters. For the source the deficit shape is a row of length $a-2-t$ and the least empty exterior count is $t+2$. Its scalar length is $a-d+2$, large enough since $a\ge t+d$. At that count only singletons remain, with initial coefficient one. For the target the required shape is the hook
$$
                  \beta=(A,1^{d-1}),\qquad A=a-1-t .
$$
The minimal possible empty count ignoring the shape is now $R$. The two indices in (39) are legal since $2B_S+p=(t+2)^2+(d-1)a\le a(a+1)$ and $B_S-C(0)=(d-1)(R-1)>0$.

Let the singleton shape be $\tau$, the pair group have count $v$ and shape $\rho\vdash v$ on $\bigwedge^2Y$, and write $u=\rho_1$ with $u=0$ when $v=0$. Denote the counts of larger types by $z_i$ for $3\le i\le d$ and the total number of letters from $1/P$ by $J$. Put $x=v-u+J$. Then
$$
              k=R+u+x+\sum_{i\ge3}(i-1)z_i .
$$
The pair group can contribute at most $v+u$ rows. Indeed applying the symmetric function involution sends $s_\rho[e_2]$ to $s_\rho[h_2]$, by applying it to $p_l[e_2]=(p_l^2-p_{2l})/2$ for each $l$. In a semistandard filling of $\rho$ by quadratic monomials, the square of the first letter can occur at most $u$ times. Every other monomial uses the first letter at most once. Hence the first row after transposition is at most $v+u$. All other groups contribute at most their degrees to the number of rows. Thus $\ell(\tau)\ge w$ where
$$
              w=\left(d-2u-x-\sum_{i\ge3} i z_i\right)_+ .
$$
The scalar initial cost before adding $d$ is at least
$$
                         \Phi(k)+\Phi(u)+\Phi(w).                              \tag{41}
$$
Here $N(\rho')\ge\Phi(u)$ for the pair group and $N(\tau)\ge\Phi(w)$ for singletons. The crossing factors have no negative scalar powers in these coordinates.

Minimize (41) over all nonnegative integers $u,x,z_i$ without further constraints. A minimum exists since $k$ bounds these variables on cost sublevels. If $x>0$, replacing one $x$ by one $u$ keeps $k$ fixed and lowers $w$ by one when positive. Hence $w\le u+1$ at a minimum. Simply deleting one $x$ now saves $k-1$ at cost at most $w$, impossible since $R\ge3$.

If $z_i>0$, replace one such unit by two $u$ and $i-3$ units of $x$. This preserves $k$ and gives $w\le 2u+2$ by minimality. Replacing it instead by one $u$ and $i-3$ units of $x$ reduces $k$ by one at cost at most $u+w$. Therefore $w\ge k-1-u\ge R+1$. Together these imply $2u\ge R-1$ and $d\ge w+2u+3\ge2R+3$, excluded by hypothesis. Only $u$ remains. Values above $\lfloor d/2\rfloor$ increase the cost since the last remaining singleton height at the endpoint is one. This proves the claimed minimum.

At equality $x=0$ implies $J=0$ and $\rho=(u)$. We must have $\ell(\tau)=d-2u\ge1$ and $\tau=(A,1^{d-1-2u})$ by containment and size. The skew shape $\beta/\tau$ is a column of length $2u$. The constituent $\bigwedge^{2u}Y$ occurs once in $\operatorname{Sym}^u(\bigwedge^2Y)$, by the tensor power Pieri rule and the nonzero wedge product, symmetric in the pairs. Thus the transverse multiplicity is one. All scalar factors fit since $k=R+u\le t+1\le a-d+1$ and the singleton and pair alphabets are longer. Each minimizing $u$ supplies one unit with no crossing sign. This proves the theorem.
