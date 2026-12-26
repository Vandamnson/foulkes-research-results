# Two contributions to logarithmic multiplicity growth

Use the notation and the proposed inputs of [the comparison](Proof.md). This is an asymptotic statement about the ordinary multiplicities, conditional on $S>0$ along the sequence. It does not assume failure of the comparison.

## 1. The formula

Let $t\ge2,m,k$ be fixed, $p=b+m$ of fixed parity, $g=b-a\to\infty$, $f=g+t$, $s=g+m$. Use the split in [Section 2](Proof.md#2-passing-to-separated-sizes), with $E+H$ negligible and $b-\delta_1,\gamma_i,a-\gamma_i\ge a/f^D$ for fixed $D$ wherever applicable. Put
$$
  P_i=\binom{f+s+i-1}{f-1},\qquad
  P=\sum_{0\le i\le k,\ i\equiv p\ (2)}\binom ki P_i,\qquad P\le a .
$$
Thus $f=O(\log a)$ and all $P_i$ for $0\le i\le k$ are comparable to $P$ by the successive ratios. In fact $P\asymp 4^f/\sqrt f$ by the central binomial estimate. Throughout, $\log$ is natural.

Use one of the two cases of [Section 3](Proof.md#3-classification-of-the-retained-columns), with its separation assumptions.

* For the strict case, including the even case $k=0$, take $R=P$ and $h=0$.
* In the tight case at the first $j$ positions $A$, take
$$
       R=jP_{j-1}+(k-j)P_{j+1},\qquad h=(d(A)-a)_+ ,
$$
omitting terms with zero prefactor. Thus $h$ is negligible. The $R$ variables are the commuting coordinates on subsets at distance one from $A$.

**Theorem 2.** Under these assumptions and $S>0$, eventually $T>0$ and
$$
 \boxed{\displaystyle
    \log\frac TS
      =R\log\frac aP+(P-R)\log\left(1+\frac hP\right)
          +O\big(P\log f+(f^2+E+H)\log a\big).}                              \tag{L1}
$$
The constants in the error can depend on the fixed data and the margin exponents. The same estimate holds for $\log T$. The error can dominate close to $P=a$.

For example, if $E+H=0$, $\log P/\log a\to c<1$, $\log(1+h)/\log a\to\theta$ and $R/P\to\rho$, then
$$
 \boxed{\displaystyle
      \frac{\log(T/S)}{P\log a}\ \longrightarrow\
           \rho(1-c)+(1-\rho)(\theta-c)_+ .}                              \tag{L2}
$$
This limit also holds when $E+H=o(P)$. The coefficient $\rho$ exists for fixed case and $j$ since $P_i/P_0\to2^i$. In particular the strict case gives $\log(T/S)\sim P\log(a/P)$ if $E+H=0$ and $\log(a/P)/\log f\to\infty$, even when $c=1$.

## 2. Upper bounds

In the unshifted model discard the later letters first for counting purposes. The choices of sites containing them cost at most $a^{O(E+H)}$ in either orientation. Indeed there are at most $E+H$ such sites. On one with $l\ge1$ later letters the later choices cost at most $a^{O(l)}$, the initial subset has boundedly many choices, and the core dimension is at most $2^{O(f+l)}=a^{O(l)}$ by its binomial formula. Ordering these sites and distributing the letters respects the same bound. In the source all initial dimensions are fixed. Thus
$$
                       1\le S\le a^{O(1+E+H)} .
$$
In the target the initial exterior coordinates have dimension $O(P)$, contributing at most $\exp(O(P))$ choices. At a tight set, summing distances over the $b$ sites gives $d(A)+jg$ exactly. Subtract one per site. Only the exterior and later entries can contribute negatively, and every commuting initial site outside the retained set contributes at least two. Thus there are $O(h+P+E+H)$ such sites, absorbing $O(g)$ in $O(P)$.

Count monomials on the $R$ variables through degree $b$, and on the other $P-R$ variables through this latter bound. Use $\binom{n+d}{d}\le(\mathrm e(1+n/d))^d$. Nonzero $R,P-R$ are comparable to $P$ and $b\sim a$. Using $\log(1+x)\le x$ for the additional cost of $E+H$ proves the upper side of (L1). For the strict case count all $P$ variables through degree $b$.

## 3. Free products in every retained sector

Write $d_l$ for the dimensions of the individual retained sectors, grouped by row size in the interior and by matrix in the tight cases. Their sum is $R$. In the shifted model an original subset $B$ becomes the subset $A\mathbin{\triangle}B$ of deficit and excess letters, reversing the order in the first block. The core degree is
$$
      s+j+|B\setminus A|-|A\setminus B|=s+|B|.
$$
Hence the single matrices have exactly the claimed dimensions. This correspondence counts the free generators only.

In [the completion](Completion.md#3-the-last-exact-weights) take the full polynomial pieces of degree $z=\lfloor u/f^6\rfloor$ in **each** retained sector, in place of the single free degree used there. The interpolation argument only needs their total cost to be small. In the matrix cases subtract $z$ in each length before moving the second remainder modulo $f$ to the coefficient. In the interior write $(1,i)$ for a sector's site and row totals. Each such vector is an integral combination of $(1,i_0),(1,i_1)$, with bounded coefficients, since $|i_1-i_0|=2$ and all $i$ have the same parity. Deduct the combinations for $z$ products per sector from $n_2,n_1$, respectively. The changes are $O_k(z)=o(v)$ so both adjusted lengths remain positive. The second size $i_1$ still uses arbitrary monomials and the size $i_0$ supplies the interpolation. All scalar totals remain exact.

For any $N'$ starting vectors supplied by [the lift](Lift.md), homogeneous together, independent over the retained polynomial field and of negligible cost, the lower bound is now
$$
                     T\ge a^{-O(f^2)}N'
                                  \prod_l\binom{z+d_l-1}{d_l-1}.           \tag{L3}
$$
Indeed the polynomial spaces in the independent sectors multiply injectively on these vectors, and the loss is the same sum of squared dimensions as before. Using the bound $(z/d_l)^{d_l-1}$ gives a logarithmic contribution of at least
$$
                      R\log(a/P)-O(P\log f+\log a).
$$
Here $z\ge a/f^{L+7}$ eventually. The $O(f^2\log a)$ term from (L3) is kept in (L1) to allow arbitrarily slow growth of $g$. It is $o(P\log a)$, and when $\log a=O(f)$ it is even $o(P)$.

## 4. The other commuting variables at a tight set

When $P=R$ use $N'=1$. Otherwise $k\ge3$. The unretained pure commuting coordinates in the relevant chart fall into a bounded number of types with positive even costs $c_l$. Split by subsets of the initial letters if desired.

* At $j=0$ and in the shifted charts the cost is the number of initial letters minus one. There are triples of cost two. The original subsets of distance at least three correspond to these variables by Section 3.
* At $j=1$ the cost is the $Z$ degree minus the $y$ degree in [the pair chart](Lift.md#2-even-reference-before-any-tight-shift). For a subset $B$ this is $|B|-2{\bf1}_{y\in B}=|A\mathbin{\triangle}B|-1$. There are pairs in $Z$ of cost two since $\dim Z\ge2$.

The dimensions of these types sum to $P-R$. The preliminary systems leave all except $O_k(1)$ of these **pure commuting** entries free. In the odd models the only relevant removal is at $UZZ$ for $C_{Z,U}$, with $j$ positions per initial excess letter. In the even model only the bounded internal pair pivots on $Z$ are removed. The final odd pivots and reserved lists concern exterior coordinates. Each remaining dimension $d'_l$ is still comparable to $P$.

Take one source term in the free decomposition with the required later highest types. This is possible by $S>0$. More explicitly, expand in pure initial monomials, leaving a nonzero coefficient on the sites with later letters. It retains the later highest types, since the corresponding group acts only on that coefficient. Choose fixed initial degrees and counts there. Keep those sites and the pure exterior choices as in the lift, recording the exterior counts removed in its first section. The total cost $\Phi$ of the unretained pure commuting factors is nonnegative and even, and
$$
                            |\Phi-h|=O(1+E+H).
$$
Indeed before taking the positive part the total slack is $d(A)-a$ up to $O(E+H+1)$ by the shift identity, or by subtracting twice the first row in the even pair chart. The later sites have total letter cost $O(E+H)$ in either model and the number of pure source exterior entries is bounded.

Discard the pure commuting factors of cost $\Phi$. In the free target chart replace them with all monomials of prescribed counts $n_l$ on the unselected positions of each type, with $\sum c_l n_l=\Phi$. If $\Phi$ grows, each count may be made at least a fixed positive multiple of $\Phi$ eventually. For $d$ types start with $\lfloor\Phi/(2d c_l)\rfloor$ on each and fill the even remainder at cost two.

These are allowed inputs to the lift. Only the total defect is used at $j=0$ or $j\ge2$, and only the $y,Z$ difference and the exterior single order at $j=1$. Both are unchanged where required. Individual initial degrees and site counts may change. They remain negligible, are common across the chosen products, and are completed from the exact target totals in [Section 4 of the lift](Lift.md#4-exact-counts). In particular the later types are untouched. The denominator bounds hold with the new input cost. The coefficient test on the normalized locus now gives independence over the field on the retained variables for
$$
                         N'=\prod_l\binom{n_l+d'_l-1}{d'_l-1}
$$
vectors. Indeed after fixing the retained frame, the chosen later coefficient and remaining exterior factors use none of these free commuting variables. In the shifted chart take the indicated exterior coefficient after the last operators. In the even chart prescribe the free positions in the normalized basis. Each test returns the same nonzero factor times distinct monomials on the remaining free coordinates.

If $h=O(P+E+H)$ the second term in (L1) already fits the error. Otherwise, for $h$ larger than a sufficiently large constant times $P+E+H$, one has $\Phi\ge h/2$, $n_l\gg h$. Again using the elementary lower bound on the binomial coefficients gives
$$
             \log N'\ge(P-R)\log(1+h/P)-O(P+\log a).
$$
The bounded loss of coordinates costs $O(\log a)$. Combining this with (L3) and the source upper bound proves (L1), and division gives (L2). $\square$

## 5. A positive family exhibiting both terms

Put $v=8^n$, $b=24v$, $a=b-n$, $q=6v$, and $0\le w\le v$ integral, $n\ge1$. Take
$$
   \lambda=\big((b+4)^{q+w},\ (b+1)^{2q},\
              b^{a-2-3q-w},\ 6v,\ 6v-4w\big).                            \tag{L4}
$$
All counts and parts are nonnegative and the excess $6q+4w$ pays exactly the bottom deficit. Here $t=2$, $k=4$, $m=0$, $E=H=0$, and $\gamma=(3q+w,q+w,q+w,q+w)$.

**Source positivity.** In the unshifted transposed model the core is binary and the only equations are the eight odd contractions $B$. The pure empty coordinate $e$ commutes. Write $M_{ij}(x)$ for the pair coordinate on rows $i,j$ with core monomial $x$ of degree two, alternating in $i,j$. Use the two polynomials
$$
 \begin{aligned}
   D&=\det(M_{1j}(x))_{2\le j\le4,\ x=X^2,XY,Y^2},\\
   L&=M_{12}(X^2)M_{34}(X^2)-M_{13}(X^2)M_{24}(X^2)
                           +M_{14}(X^2)M_{23}(X^2).
 \end{aligned}
$$
The determinant is highest of row type $(3,1,1,1)$ and core type $(3,3)$. Raising a row to the first one kills the corresponding pair, and the other row operations act by the determinant. On the core use $\det(\operatorname{Sym}^2)=(\det)^3$. The Pfaffian $L$ has row type $(1^4)$ and highest core type $(4,0)$. The polynomial $D^qL^w$ is nonzero in independent pair variables. Its core label is precisely $(3q+4w,3q)=(b-\delta_2,b-\delta_1)$.

Multiply it by $e^{a-3q-2w-8}$ and the product of all eight exterior singles. The exponent is nonnegative. Apply the product of the eight $B$'s. These anticommute, so this gives a solution. The two top exterior powers on the singles and on their dual contraction directions have inverse characters, hence the required highest labels remain. The component with no singles is
$$
                         \pm e^{a-3q-2w}D^q L^w,
$$
since each contraction must hit a different original single and the single-to-empty matrix is $e$ times the identity in dual bases. Thus $S\ge1$.

**Variation of the slack.** Here $f=n+2$, $s=n$, $P=P_0+6P_2+P_4$ and $c=2/3$. The minimum distance at a singleton is $a+2w$ and at a triple is $3a-4q-2w$. For $w=\lfloor v^\theta\rfloor$, $0\le\theta<1$, the first is tight in the sense of the comparison. The retained dimension is $R=P_0+3P_2$. Since $P_2/P_0\to4$ and $P_4/P_0\to16$, (L2) gives
$$
       \lim_{n\to\infty}\frac{\log(T/S)}{P\log a}
            =\frac{13}{123}+\frac{28}{41}(\theta-2/3)_+ .
$$
The same constant $13/123$ holds for $w=0$. At $w=v$ both inequalities are strict with linear margins, giving $1/3$. Thus the second contribution appears once the slack grows faster on a logarithmic scale than the number of variables.

## 6. Outliers beyond every fixed interval

Take $v=4^{n^2}$, $b=24v$, $a=b-n$, $n\ge1$, $w=2\sqrt v$ and
$$
   \lambda=\big(b+4+w,\ (b+4)^{9v-1},\
                   b^{15v-n-5},\ b-w,\ (20v)^3,\ 0\big).
$$
The excess is $36v+w$, equal to the deficit, and there are $a$ parts. Every part is even, so the [product of squared flag minors](../fixed-window/Proof.md#5-positive-source-and-a-growing-outlier) gives $S\ge1$. For $r=K=4$ the cost at $b$ is $2w$, within (1) for any fixed exponent and positive constant eventually. Including one more bottom row adds $4v$ to this cost. At $b+2$ the deficit through row $a-4$ is at least $2(15v-n-4)$.

The normalized column lengths tend to $3/8$ four times. The smallest opposite-parity distance divided by $a$ tends to $7/4$. The strict-case comparison therefore gives $T/S\ge a^{(n+4)^3-O(1)}$ eventually, directly from the two estimates in [Section 4](Proof.md#4-comparison). Here $E+H$ can be larger than $P$, so we make no sharp asymptotic assertion for this choice of $w$. For $w=0$ instead, (L1) gives $\log(T/S)\sim P\log a$.
