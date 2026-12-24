# An even length and its two neighbors in ordinary Foulkes multiplicities

Research draft of 23 December 2026. All multiplicities are in characteristic zero. This argument and the project estimates used in it await independent mathematical review.

## 1. Statement

For $b>a$, $\lambda=(A,B,q,\ldots)\vdash ab$, append zeros and put
$$
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
  U=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
$$
Use natural logarithms. For a positive even integer $r$ write
$$
 d_r=\sum_{i=4}^a|\lambda_i-r|,\qquad
 m=\sum_{i=4}^a(|\lambda_i-r|-1)_+ .
$$

**Theorem 1.** For some absolute $\epsilon>0$ and all sufficiently large $a$, for any $b>a$,
$$
             \boxed{\quad d_r\le\epsilon a,\quad m\le\epsilon U
                               \quad\Longrightarrow\quad S\le T.\quad}       \tag{1}
$$
The width $r$ may grow. In particular a total of $\epsilon a$ unit deviations split in any proportion between the two sides is allowed. Larger deviations are charged for their remaining boxes at scale $U$. The thresholds are unevaluated. The unrestricted conjecture remains open.

The [one-length estimate](../ternary-completion/Steps.md#1-results) permits $d_r\le\epsilon U$ for even $r$. The [two-length estimate](../ternary-pairs/Pairs.md#1-statement) covers a large group on one side. Here both sides can have order $U$ or more when $U=o(a)$. We remove one column from each of the two diagrams of deviations. A site can use either column, both or neither. The first two alternatives give distinct choices, while the last two give multisets. Their two counts are linked by one of the distinct products. The proof will separate a regime where the unit letter in one multiset is decisive from a regime where both counts can be conditioned together.

## 2. Reduction and grouping

Suppose there are failures along a sequence with $a\to\infty$, $d_r=o(a)$ and $m=o(U)$. The height is at most $a$ by Pieri. Let $H,J$ count respectively the entries strictly above and below $r$ among rows four through $a$. Then $d_r=H+J+m$. By [the two-length comparison, equation (28)](../ternary-pairs/Pairs.md#8-examples-and-scope),
$$
                   H,J\gtrsim U,\qquad U=o(a).
$$
As usual $f\lesssim g$ means $f\le Cg$ along the sequence and $\asymp$ denotes both bounds. The reduction in [Section 2 of the grouped comparison](../ternary-completion/Steps.md#2-restrictions-on-a-sequence-of-failures) up to its (3) uses only $d_r=o(a)$. Indeed the height is $a-o(a)$, $g=b-a=o(a)$ and $r\le\lambda_a+d_r<6g+d_r=o(a)$. The area below row two is at most $q+ar+d_r$ and at least $(a-3)r-d_r$, which suffices there. We obtain
$$
 \begin{gathered}
      A\sim a^2,\quad a^2/(\log a)^2\lesssim B=o(a^2),\qquad
      a\lesssim q=o(B),\qquad r=O(a^{4/5}(\log a)^5),\\
      M=B-r\sim B,\quad Q=q-r\sim q,\qquad
      W=(MQ)^{1/3}\asymp U=o(a),\quad r=o(W),\\
      X=M/W,\quad Y=Q/W,\qquad XY=W,\quad Y\to\infty,\quad
           a/W=O(Y),\quad Y=o(X),\quad X=o(a).
 \end{gathered}                                                               \tag{2}
$$
Every quantity in (2) and its reciprocal is at most polynomial in $W$. In particular $a/X=(a/W)Y$ grows faster than $Y$.

At the two neighboring odd lengths, the distances through row $a$ are $a-3\mp(H-J)+m$ at $r\pm1$, respectively. Apply the [product interval, Theorem 2](../ternary-completion/Steps.md#1-results) at the smaller distance, using $r+1=o(a)$. Its count is $3+|H-J|-m$. If this is nonpositive then $|H-J|=o(W)$. Otherwise the product must exceed $(2/9+\eta_{1/2})(3+|H-J|-m)^3$. Hence
$$
               \limsup |H-J|/W<(9/2)^{1/3}.                                  \tag{3}
$$

Fix the parts after the first. Divide $g$ into $I=\lceil gW/(ar)\rceil$ positive parts $e$ as evenly as possible. From $(a,b)$ use steps
$$
    (n,c+e)\longrightarrow(n+1,c),\qquad
       e=O(ra/W),\qquad Ir\le r+gW/a=o(W),\quad n,c\sim a.                    \tag{4}
$$
The first part adjusts to each new size, legally by (2). At the end, multiplication by pure highest vectors increases the outer degree to $b$ at fixed inner degree $a$.

At an endpoint of outer degree $l$ let $h,j$ be the two counts through row $l$. Let $\gamma,\eta$ be the positive and reversed negative deviations from $r$ after deleting their respective first columns, and $D=|\gamma|+|\eta|$. Put
$$
                      A_0=l-h,\qquad s_0=h-j .
$$
For any step use unsubscripted data at the target and subscript $S$ at the source. Then
$$
 \begin{gathered}
  h_S=h=H,\quad j_S=j-1,\quad \gamma_S=\gamma,\quad
                 \eta=(r-1,\eta_S),\\
  A_{0,S}=A_0-1,\quad s_{0,S}=s_0+1,\quad
  D=m+(l-a)(r-1)=o(W),\\
  W\lesssim\min(h,j),\quad h+j=o(a),\quad
  \limsup |s_0|/W<(9/2)^{1/3}.
 \end{gathered}                                                               \tag{5}
$$
Here the size formula uses the corresponding $l$ at either end. We will prove $P_T>0$ and $P_S/P_T\to0$ for the two multiplicities along every sequence of chosen steps.

## 3. Exact extraction of two columns

At either endpoint use its own data, with $d$ equal to inner degree minus $r$. Write
$$
 \mathcal T=(1,x,u),\qquad \Delta=(1-x)(1-u)(1-u/x),\qquad
       \mathcal H_d=\{x^v u^i:v,i\ge0,\ v+i\le d\},\quad H_d=\sum_{t\in\mathcal H_d}t .
$$
Take empty alphabets at negative caps. For a variable $v$ define
$$
     G_d(v)=\prod_{t\in\mathcal H_d}(1-vt)^{-1},\qquad
     V_d(v)=\prod_{t\in\mathcal H_d}(1+vt),\qquad G_d^+(v)=(1-v)G_d(v)
$$
for $d\ge0$, and use $G_d=V_d=1$ at negative caps. Set
$$
 \begin{gathered}
      v=zw/p,\quad
      C=\prod_{\tau\in\mathcal T}
          (1+p/(z\tau))^{-1}(1+w\tau/p)^{-1},\\
      F_d=G_d(z)G_d(w)V_{d-1}(p)V_{d+1}(v).
 \end{gathered}
$$
Use small alphabets $P,L$ for $\gamma,\eta$ and put
$$
 \begin{aligned}
 \mathcal A={}&\prod_{i\in P,\tau\in\mathcal T}(1-i/\tau)
        \prod_{j'\in L,\tau\in\mathcal T}(1-\tau j')
        \prod_{i\in P,j'\in L}(1-ij')\\
 &{}\cdot\prod_{\xi=z,w}\left(
        \prod_{i\in P}(1+\xi i/p)^{-1}
        \prod_{j'\in L}(1+p j'/\xi)^{-1}\right),\\
 B_d={}&[s_\gamma(P)s_\eta(L)]\,\mathcal A
      \prod_{\substack{i,j'\ge0\\i+j'>0}}\prod_{b'\in h_i[P]h_{j'}[L]}
                     F_{d+j'-i}(zb',wb',pb') .
 \end{aligned}                                                               \tag{6}
$$
In $F$ the three arguments are in the order $z,w,p$, so the fourth becomes $vb'$. All products in the small alphabets can be truncated at degree $D$.

**Lemma 2.** The exact multiplicity equals
$$
    [x^M u^Q z^{A_0} w^j p^{s_0}]\,
                    \Delta(1-w/z)C F_d B_d .                                  \tag{7}
$$
Use any radii $0<u<x<1$, $0<z,w<1$, $p>0$ avoiding the six crossing equalities $p=z\tau,w\tau$.

**Proof.** Start with the [mixed character identity](../mixed-center/Mixed.md) at even base $r$, using letters $\mathcal T$ for the first three rows. Apply [the column extraction rule (10)](../ternary-pairs/Pairs.md#3-an-exact-column-identity-in-both-directions) on both deviation alphabets. Use markers $p/z,w/p$ for the two columns, keeping the small alphabets unscaled. On each cycle a site using just one marker receives the exterior sign. Using both gives the symmetric sign and weight $z(p/z)(w/p)=w$. Using neither gives weight $z$. The two insertion factors and the two contractions with the opposite small alphabet give the second line of $\mathcal A$. The mutual contraction has unchanged power sum signs because each sign occurs twice. It gives $1-w/z$. The leading roots give $C$. Since $z^l(p/z)^h(w/p)^j=z^{l-h}p^{h-j}w^j$, this proves (7) initially at small marker radii.

### 3.1. Six crossing residues

Restore the first variable and use homogeneous letters as in [the single column calculation](../ternary-pairs/Pairs.md#31-reversing-any-crossing). At $p=-z\tau$ the factors with denominators $1+zi/p$ and $1+p j'/z$ cancel the small roots involving $\tau$. The other small factors involving $w$ depend on $w/\tau$ and its inverse. For every small monomial at cap $f$, the product $G_f(zb')V_{f-1}(pb')$ leaves only multiset letters omitting $\tau$. The product $G_f(wb')V_{f+1}(vb')$ leaves only distinct letters omitting $\tau$, weighted by $-wb'/\tau$. This includes $b'=1$ in $F_d$. The opposite crossing at the same letter cancels $1-w/z$. The opposite crossings at other letters depend on $w/\tau$. The factor left over from $\Delta$ and the same-side crossings has $\tau$ exponent at most zero by [equation (11)](../ternary-pairs/Pairs.md#31-reversing-any-crossing). Thus extracting $w^j$ and including $p^{-s_0}$ gives $\tau$ exponent at most $-j-s_0=-h$.

At $p=-w\tau$ interchange $z,w$ in these site and small-root cancellations. The same-letter factor again cancels $1-w/z$. The other factors now depend on $z/\tau$ or its inverse, apart from the same-side Laurent correction which contributes at most two powers of $\tau$. Extracting $z^{A_0}$ and including $p^{-s_0}$ gives exponent at most $2-A_0-s_0=2-l+j<0$. Neither crossing can supply the prescribed positive exponent. These homogeneity arguments work on either side of every other crossing.

For generic fixed $z,w$ radii the $p$ circle can therefore be changed freely after the other integrations. To vary the two multiset radii inside $(0,1)$, use locally a $p$ radius avoiding all six equalities. Such choices overlap by the preceding independence. One may avoid coincident crossing moduli by taking limits on circles disjoint from all poles. This proves the lemma. $\square$

## 4. Bounds for the remaining Schur coefficient

Use
$$
 x=e^{-s/X},\qquad u=e^{-t/Y},\qquad s,t>0,\qquad z,w,p>0                       \tag{8}
$$
on any fixed compact box in these five positive parameters. The bounds for $B_d$ alone need no upper restriction at one since $B_d$ is Laurent polynomial. Put
$$
      L_f=(z+w)H_f+pH_{f-1}+(zw/p)H_{f+1},\qquad
      f_\pi=\dim[\pi]/|\pi|!
$$
for symmetric group dimension. Uniformly at either cap,
$$
         B_d=f_\gamma f_\eta L_{d-1}^{|\gamma|} L_{d+1}^{|\eta|}
                        \exp(E_d),\qquad |E_d|\lesssim D(D+1)/W.              \tag{9}
$$
The exponent is real on the box and analytic with the same bound in a fixed complex neighborhood in $s,t,\log z,\log w,\log p$. Each addition of one box to $\eta$ changes $E_d$ by $O((D+1)/W)$ with $D$ the upper size. The real log of $B_d$ changes by $O(D(e/X)e^{-c_1 a/X})$ when the cap increases by $e$. On the whole phase torus $|B_d'|\le B_d\exp(o(W))$, where primes denote phased evaluations.

Here are the checks for [the two-color logarithm proof](../ternary-pairs/Pairs.md#4-the-two-remaining-partitions). A block of size $b'$ in the log of (6) has cycle length $l\mid b'$ for a site, with at most four choices of product. Each scalar costs at most $C^{b'}W$ since the powered geometric sums are $O(XY)$ and $z,w,p$ and their inverses are bounded. The complete functions have power sum norm one. A block from $\log\mathcal A$ costs at most $C^{b'}$. The ordinary singletons give exactly $L_{d-1}$ and $L_{d+1}$, comparable in modulus with $W$ on a small complex neighborhood. Normalizing by these singletons and multiplying by the two label factorials gives the block bounds $O(1/W)$ for the error at size one and $b'!C^{b'}W^{1-b'}$ at size $b'\ge2$. The central element and its ratios upon deleting one label are therefore controlled exactly as in that proof, including the global absolute bound. For the cap change each powered sum gains at most $C^{b'}eY\exp(-c_1 a/X)$ by summing diagonals, as $u/x\le e^{-c_2/Y}$. The same linear interpolation and Cauchy estimate apply since $(e/X)e^{-c_1 a/X}=o(1)$ by (2), (4).

## 5. Two choices of principal product

Take a subsequence where either
$$
             \mathrm{I}:\quad a/X=O(\log X),\qquad\text{or}\qquad
             \mathrm{II}:\quad (a/X)/\log X\to\infty .
$$
Since $Y=o(X)$, $\log X\asymp\log W$. At each endpoint the following table gives the principal product $F$, the prefactor $C_0$ and the inverse monomial $R_0$. Omit $\Delta$ in the table. All entries use that endpoint's data.
$$
\begin{array}{c|c|c}
   &\mathrm{I}&\mathrm{II}\\ \hline
 (z,w) &(z,y)&(1,y/x)\\
 v&zy/p&y/(xp)\\
 F&G_d(z)G_d(y)V_{d-1}(p)V_{d+1}(v)&
      G_d^+(1)G_d^+(y/x)V_{d-1}(p)V_{d+1}(v)\\
 C_0 &(1-y/z)C & C\\
 R_0 &x^{-M}u^{-Q}p^{-s_0}z^{-A_0}y^{-j}
      &x^{-(M-j)}u^{-Q}p^{-s_0}y^{-j}
\end{array}                                                                   \tag{10}
$$
Use $0<y<1$ and in I also $0<z<1$. In II, $G_d^+(y/x)$ has a unit letter after removing the factor $y$ from each letter, since $x$ was the largest nonunit. Its convergence follows from $u<x$. The second column of products, for II, is the contribution at the pole $z=1$ in (7). The factor $1-w/z$ cancels the **other** unit denominator at this pole. Section 6 will justify retaining this term and bound the error.

### 5.1. Existence of real radii

Choose a stationary point of $\log(R_0 F B_d)$ at the target. We show it exists on a fixed compact box in the positive variables of (8), with $y$ and, in I, $z$ interior below one. In II the variables are $s,t,p,y$, and in I there is the further variable $z$. Subtract $\log(f_\gamma f_\eta W^D)$, leaving $O(D)=o(W)$ from the small coefficient by (9). At $s=t=p=1$, $y=j/(j+1)$ and in I $z=A_0/(A_0+1)$ the remaining value is $O(W)$. Indeed each unit costs $O(\log a)$ and the nonunit geometric log sums cost $O(XY+X+Y)$ by the logarithmic series. For the shifted multiset use the ordinary quadrant on terms divisible by $x$ and $u^i/x\le e^{-ti/(2Y)}$ for $i\ge1$. The distinct products are bounded by summing their letters. Also $j/X=o(W)$ by (2), (5).

To see coercivity restrict $z\ge1/2$ in I and write $P=\log p$, $L=\log y-P$ so $P+L\le0$. In units of $W$ the two linear terms are
$$
                  -(h/W)P-(j/W)L .
$$
By (5), for some $c_3>0$ and $b_0<(9/2)^{1/3}$ they are bounded below by
$$
             -b_0\max(0,P,L)+c_3(-P-L).
$$
Uniformly on any fixed box, the spatial terms are $s+t+o(1)$ in these units, the $z$ term is nonnegative and the first multiset contributes at least $c_4/(st)+o(1)$ by its first power sum. The two distinct products together contribute at least
$$
      \frac{\mathcal I(e^P/2)+\mathcal I(e^L/2)}{st}+o(1),\qquad
                \mathcal I(v)=\int_0^\infty q'\log(1+v e^{-q'})\,dq' ,
$$
by quadrant summation as in [the one-column minimum](../ternary-pairs/Pairs.md#5-a-stationary-point-at-the-target). The sum of these lower bounds has compact sublevel sets. In fact $s+t+c/(st)\ge3c^{1/3}$ and $\mathcal I(e^T/2)\sim T^3/6$ at $+\infty$, controlling the maximum of $0,P,L$. The term $c_3(-P-L)$ then controls both lower endpoints, and $s+t+c_4/(st)$ controls $s,t$. Thus a sufficiently large fixed box excludes its outer faces. In I the face $z=1/2$ is excluded by $A_0/W\to\infty$. The unit factors diverge at $y=1$ and, in I, $z=1$. This proves existence.

Write $\alpha=s/X,\ \beta=t/Y$. In I the two count equations at the minimum imply
$$
          z\to1,\qquad 1-z=o(1-y),\qquad
               (1-y)^{-1}=\exp(o(a/X))=W^{o(1)} .                             \tag{11}
$$
Indeed each distinct count is $O(W)$ and derivatives from $B_d$ are $O(D)$. The mean geometric counts of $G_d(z),G_d(y)$ are thus asymptotic to $a$ and at most $o(a)$ respectively. For a radius $v$ bounded away from zero, the mean excluding the unit from $G_d(v)$ is
$$
      \frac1\alpha\log\frac1{1-ve^{-\alpha}}+O(W).
$$
For the positive powers of $x$ alone compare the decreasing summand with its integral from one to infinity, losing $O(X)$ including the truncation. The other rows cost $O(W)$ by summing the geometric series over positive powers of $u$, or by the [geometric sum bound (12)](../ternary-deviations/Deviation.md). Thus $\log(1/(1-y+1/X))=o(a/X)$. Since $a/X=O(\log X)$, $1-y$ dominates $1/X$, proving the last assertion of (11). For $z$, either $1-z\le 1/X$ or the unit mean is at most $X=o(a)$, forcing $1-z\le C e^{-c_5 a/X}$. This proves (11). In I, $C_0$ at the real radii is positive and $C_0\asymp1-y$. In II it is comparable with one.

## 6. Removing the unit pole in II

Use the real radii just found as reference radii for both endpoints. In II the contribution of the principal product in (10) to each multiplicity is the integral of $\Delta C_0 R_0 F B_d$ over the four phases, with measure $d\theta/(2\pi)$ in each. To avoid poles take the $p$ radius within $O(1/X)$ of the chosen one as specified below. We claim an absolute error at most
$$
                 R_0 F B_d\exp(-c_6 a/X),                                     \tag{12}
$$
where the expression on the right uses the original real radii at that endpoint.

In (7) start instead at $z=\exp(-a^{-2})$, $w_0=\min\{e^{-2/a},y/x\}$. Choose $\log p$ within $20\alpha$ of its reference value so that its distance from the three log moduli of $\tau$ and the three of $w_0\tau$ exceeds $2\alpha$. Such a choice exists by interval lengths. There is no crossing in moving $z$ to $e^{\alpha/2}$, or subsequently in moving $w$ from $w_0$ to $y/x$ in the residue, since $\log((y/x)/w_0)\le\alpha+2/a$. The contour move in $z$ crosses only the simple unit pole. Its contribution has positive sign, with $G_d^+(1)(1-w)G_d(w)$ in place of $(1-w/z)G_d(z)G_d(w)$, giving (10) after $w=y/x$. The last radius change is legal since $w x<1$ throughout. The change of angular variables is unimodular on the torus.

On the outer $z$ circle, the inverse power gives $\exp(-\alpha A_0/2)$, with $A_0\sim a$. In the other inverse powers the log cost relative to (10) is at most $O((j+|s_0|)/X)=o(a/X)$. The small product costs $\exp(O(D/X))$ relative to its real reference value, apart from a possible global phase loss in (9). We detail below why that latter loss does not enter (12). Each distinct product changes its real log by $O(W/X)=o(a/X)$. The two unit denominators and the six crossings are polynomially bounded on the new circles. For the remaining multisets one has
$$
  G_d^+(w_0)\le G_d^+(y/x),\qquad
      \log\frac{G_d^+(e^{\alpha/2})}{G_d^+(1)}
                \lesssim (W+X\log X)/X=o(a/X).
$$
For the last estimate integrate the log derivative, bounding positive powers $x^k$ at the larger radius by $e^{-\alpha k/2}$ and terms with positive $u$ degree by the same half-exponent bound in both coordinates. The mean estimate before (11) applies.

To handle phases put $\vartheta=(\arg p,Y\arg u,X\arg x)$. On the rectangle $[X,2X]\times[Y,2Y]$ the nonunit products at radii $z,w_0$ lose a factor
$\exp(-cW\min(1,|\vartheta|^2+|\arg z|^2+|\arg w|^2))$
in modulus **together with** $V_{d-1}(p)$. Indeed on the rectangle each log loss dominates a constant times one minus the cosine of the letter phase, by boundedness above and below of the letter weights away from zero and, for the multisets, one. Use the [rectangle estimate for the three angles](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters) on each product with its respective count angle. Outside a fixed small ball this absorbs $\exp(o(W))$ in (9). Inside the ball analyticity in (9) gives log modulus increase at most $O(D)$ times the squared norm of the phase vector, since first phase derivatives are imaginary. This is absorbed as well. Thus all polynomial factors can be absorbed by the decay in the inverse power in II. This proves (12).

In I use (7) directly, perturbing $\log p$ by at most $W^{-8}$ to distance at least $W^{-10}$ from all crossing log moduli. In both cases, all subsequent estimates on a fixed central phase box may use the exact stationary radii. To justify this, the rectangle bound just used holds also for (10). In II use $G_d^+(y/x)$ with count angle $\arg y$ and spatial vector $(i/Y,(v-1)/X)$ for $x^vu^i/x$, giving the same bound since the horizontal index is shifted by one. In both cases the real product $R_0 F B_d$ changes by a factor $\exp(O(W/X))$ or less on the short radial segment for $p$ by (5), (9). Outside a fixed small box the rectangle absorbs this, the polynomial crossing bounds and $\exp(o(W))$. On the central box deform the $p$ arc back to its stationary radius. The crossing arguments there are near zero, away from the negative real axis. The short radial ends have exponential loss by the same rectangle. This argument applies to each endpoint separately.

## 7. The shared count

Use the stationary real radii for the target throughout. Parameterize the phases by
$$
     \vartheta=(\arg p,Y\arg u,X\arg x),\qquad
     \omega=(\arg z,\arg y)\text{ in I},\qquad \omega=(\arg y)\text{ in II}.
$$
Write $m_0$ for the number of count angles, two or one. Write $\mathbf y=(z,y)$ in I or $(y)$ in II. Use the corresponding vector $k=(A_0,j)$ or $(j)$ of desired counts. The index $i$ in this section runs over these count angles.

For each count angle the associated multiset in (10) gives independent geometric occupations with probabilities $(1-t')t'^l$ at $l\ge0$, with $t'$ the full letter weight including its count radius. Denote their sum by $Z_i$ with standard deviation $\sigma_i$. In II the multiset $G_d^+(1)$ gives additional independent occupations with no count. The product $V_{d+1}(v)$ gives independent Bernoulli occupations with probabilities $t'/(1+t')$ and sum $L_0$. This count contributes to **each** angle. Keep all these variables independent before adding the common count. Leave the other distinct product $V_{d-1}(p)$ aside. Write $D_0$ for the sum of the occupation vectors for the $\vartheta$ phases of all these random choices. For instance a letter $x^k u^l$ of $G_d(z)$ gives vector $(0,l/Y,k/X)$, and a letter of $V_{d+1}(v)$ gives $(-1,l/Y,(k-\iota)/X)$ with $\iota=1$ in II and $0$ in I. Write
$$
                 Z=(Z_i+L_0)_i,\qquad \mathcal S=\prod_i\sigma_i .
$$
At the target the count equations are
$$
        k=\mathbb E Z+b_0,\qquad
        b_0=\nabla_{\log\mathbf y}\log B_d=O(D).                    \tag{13}
$$
In particular all $\sigma_i$ are at most polynomial in $W$, since a geometric sum of mean $\mu$ has variance at most $\mu+\mu^2$. Denote the corresponding quantities at either cap by a subscript $*$ when necessary.

**Lemma 3.** At both caps,
$$
   \sigma_{i,*}\asymp\sigma_i\gtrsim\sqrt W,\qquad
   \operatorname{Var}(L_{0,*})\asymp W,\qquad
             \sup_l\Pr(Z_*=l)\lesssim 1/\mathcal S.                           \tag{14}
$$
For a vector $l_0$ obtained by rounding each coordinate of $\mathbb E Z$ to a nearest integer,
$$
       \Pr(Z=l_0)\gtrsim 1/\mathcal S,\qquad
       \mathbb E\big[|D_0-\mathbb E D_0|^2\mid Z=l_0\big]\lesssim W .           \tag{15}
$$

**Proof.** The usual rectangle inside the cap has order $W$ letters with weights bounded above and below, away from one for the multiset weights. Added diagonals change each multiset variance by $O(W)$ because they have small weights. The upper bound on the Bernoulli variance follows by summing the letters. The spatial variance trace for every group is $O(W)$. For the geometric groups the count unit has zero vector, including the shifted $x/x$ in II. The other vectors are bounded by a constant times the energy $E$ with the count radius removed, so $E^2e^{-E}/(1-e^{-E})^2\lesssim e^{-E/2}$ suffices. For shifted letters with $k=0$, $l\ge1$, use $\beta l-\alpha\ge\beta l/2$. For the Bernoulli group sum a constant times the letter weights times $1+(k/X)^2+(l/Y)^2$.

The mass functions of $Z_i$ and $L_0$ are log concave, by the complete and elementary symmetric function inequalities. Each has maximum $O(1/\sigma)$ and mass $\gtrsim1/\sigma$ throughout an interval of radius $c_7\sigma$ about its mean, where $\sigma$ is its own standard deviation. For clarity, log concavity gives geometric decay beyond a constant times the reciprocal maximum as in [the single count proof](../ternary-pairs/Pairs.md#61-the-multiset-count). The fourth centered moment is $O(\sigma^4+\sigma^2)$ by independence, since a geometric of variance $v$ has fourth centered moment $v+9v^2$, and a Bernoulli has fourth centered moment at most its variance. Hölder gives an absolute centered first moment $\gtrsim\sigma$. On each side of the mean the corresponding first moment is half this size. Removing distances below a small multiple and above a large multiple of $\sigma$ leaves first moment $\gtrsim\sigma$ on either side. This gives a point of mass $\gtrsim1/\sigma$ on each side at these distances. Log concavity gives the interval assertion.

Condition on $L_0$ to prove the upper bound in (14). For (15) restrict $L_0$ to a sufficiently small fixed multiple of $\sqrt W$ about its mean. This has probability bounded below, and then each required multiset count is in its central interval, including the rounding. This proves the lower bound.

For each multiset let $D_i$ be its contribution to the spatial vector. Uniformly in $l$,
$$
       \mathbb E\big[|D_i-\mathbb E D_i|^2\mathbf1_{Z_i=l}\big]
                                \lesssim W/\sigma_i .                        \tag{16}
$$
If the unit gives at least one quarter of its count variance, condition on all other letters. The unit has zero vector and maximal point mass $O(1/\sigma_i)$. Otherwise split the letters into two groups of comparable count variance, possible since the unit has maximal individual variance. Bound the squared centered norm by twice the sum of the two group squares. For each group use the maximum count mass of the other and the unconditional spatial variance. This proves (16). Conditional on $L_0$, use (16) and the mass maxima for the other multisets. For the Bernoulli contribution condition on all its occupations and use the multiset maxima. The additional uncounted group in II is independent. This gives $O(W/\mathcal S)$ for the unnormalized centered square on the joint event. Division proves (15). $\square$

## 8. The simultaneous coefficient estimate

For either endpoint with the data of (10), put
$$
            \mathcal D_*=\frac{\Delta C_0 R_0 F B_d}{XY}                     \tag{17}
$$
at the common real radii. We claim
$$
      P_T\gtrsim\frac{\mathcal D_T}{W^{3/2}\mathcal S},\qquad
      |P_S|\lesssim\frac{\mathcal D_S}{W^{3/2}\mathcal S}.                     \tag{18}
$$
By (11), (14) and the polynomial bounds, the error (12) and the errors outside the fixed central box in Section 6 are negligible at this scale. Here $\Delta$ also has polynomially bounded reciprocal, since $\beta/\alpha\to\infty$.

### 8.1. Integrating one or two count angles

At either cap denote the count integral after normalization by
$$
 I_*(\vartheta)=\int e^{-\mathrm i k_*\cdot\omega}
     \mathbb E e^{\mathrm i \vartheta\cdot D_{0,*}+\mathrm i\omega\cdot Z_*}
     \frac{C_0' B_d'}{C_0 B_d}\,\frac{d\omega}{(2\pi)^{m_0}}.                 \tag{19}
$$
We use the central box for the last factor, as justified in Section 6. Each multiset characteristic function $T_i(\vartheta,\omega_i)$ satisfies, for every fixed small $\delta>0$ and some $\nu>0$,
$$
   \int_{-\pi}^{\pi} |\omega_i|\, |T_i(\vartheta,\omega_i)|e^{\nu W\omega_i^2}
                        \frac{d\omega_i}{2\pi}
            \lesssim\frac{e^{\delta W |\vartheta|^2}}{\sigma_i\sqrt W}.                \tag{20}
$$
This is [the weighted integral (22)](../ternary-pairs/Pairs.md#62-the-count-angle). The hypotheses are the rectangle of $\asymp W$ letters with bounded vectors and variances bounded above and below by positive constants, and a maximal variance unit of vector zero. The shifted multiset in II has these same properties. In brief, reserve a small fraction of the rectangle for the Gaussian bound. If the unit has comparable variance to the total, its modulus is bounded by $C/(\sigma_i|\omega_i|)$. Otherwise split the remaining letters into two groups of comparable variance and use the squared integral bound from Hölder in the cited proof. Both give (20).

Choose an integer vector $t_*$ within one coordinatewise of the logarithmic count derivatives of $B_d$ at the endpoint in question. At the target take $t_T=k-l_0$ by (13). Define
$$
               \mathcal U(\vartheta,\omega)=e^{-\mathrm i t_*\cdot\omega}
                                         C_0' B_d'/(C_0 B_d).
$$
Write $q_*=(\vartheta,\omega)$ for the phase vector. On a sufficiently small fixed box, for any fixed $\delta_1>0$,
$$
 \begin{aligned}
     |\mathcal U|&\lesssim e^{\delta_1 W |q_*|^2},\\
     |\partial_{\omega_i}\mathcal U|&\le o(\sqrt W)e^{\delta_1 W |q_*|^2},\\
     |\partial_{\omega_1}\partial_{\omega_2}\mathcal U|
                   &\le o(W)e^{\delta_1 W |q_*|^2} \qquad(m_0=2).
 \end{aligned}                                                               \tag{21}
$$
Indeed the exponential times the marked ratio has modulus at most $\exp(O(D|q_*|^2))$, first log derivatives in count angles $O(1+D|q_*|)$ after rounding, and second log derivatives $O(D)$ by (9). The ratio of crossing factors differs from one by $O(W^{o(1)}|q_*|)$, and its first two derivatives cost $O(W^{o(1)})$ by (11) and smoothness of the other denominators. Absorb powers of $\sqrt W|q_*|$ using an arbitrarily small part of the exponent, using $D=o(W)$. This proves (21) without taking a logarithm of a possibly small complex crossing factor.

We show that $\mathcal U(\vartheta,\omega)$ in (19) after removing the rounded phase can be replaced by $\mathcal U(\vartheta,0)$ at an integrated cost
$$
                    o(1)\mathcal S^{-1}e^{\delta' W|\vartheta|^2}                     \tag{22}
$$
for any fixed small $\delta'>0$. For one angle this follows by the first derivative bound, (20) and $\delta_1<\nu$. For two angles decompose the difference into the two single-coordinate differences from zero and the mixed difference
$$
      \mathcal U(\vartheta,\omega_1,\omega_2)-\mathcal U(\vartheta,\omega_1,0)-\mathcal U(\vartheta,0,\omega_2)+\mathcal U(\vartheta,0,0).
$$
For the latter use $|\omega_1\omega_2|$ times the mixed derivative bound and apply (20) twice. For a single-coordinate difference integrate the **other** angle first, conditional on all shared Bernoulli choices. This integral over a period has absolute value at most $C/\sigma_i$ for that other angle by its multiset count mass bound. The remaining phase from the Bernoulli choices has modulus one. Extending to a period costs an exponentially small error by the rectangle bound outside the fixed arc, taking the $\vartheta$ ball and $\delta_1$ small enough. The same extension works for the frozen term. Use (20) for the angle on which the difference depends, taking $\delta,\delta_1$ sufficiently small compared with $\delta'$. This proves (22). It avoids multiplying a small error by an uncontrolled absolute integral in the other angle.

By Fourier extraction the frozen term equals
$$
               \mathcal U(\vartheta,0)\,\mathbb E\!\left[
                   e^{\mathrm i \vartheta\cdot D_{0,*}}\mathbf1_{Z_*=k_*-t_*}\right].
$$
Thus $|I_*(\vartheta)|\lesssim e^{\delta'W|\vartheta|^2}/\mathcal S$ on a small ball. At the target for bounded $\sqrt W|\vartheta|$,
$$
 I_T(\vartheta)= e^{\mathrm i \xi\cdot \vartheta}
       \mathbb E\!\left[e^{\mathrm i \vartheta\cdot D_0}\mathbf1_{Z=l_0}\right]
                             +o(1/\mathcal S),                               \tag{23}
$$
where $\xi$ is the spatial phase gradient of the marked factor at zero, defined by the linear term $\mathrm i \xi\cdot \vartheta$ in its log. The error in that log at $\omega=0$ is $O(D|\vartheta|^2)$ after the linear term, and the crossing ratio tends to one there.

### 8.2. The three other angles

The factor left outside the expectation is $V_{d-1}(p)$, with $\Delta$ and the inverse spatial monomial. By [the distinct product estimate](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters), the normalized modulus of that product is at most $\exp(-c_8 W\min(1,|\vartheta|^2))$, its negative log modulus Hessian at zero is $W\Sigma$ with eigenvalues of $\Sigma$ bounded above and away from zero, and the third log derivatives are $O(W)$ on a small ball. Indeed $p\asymp1$, $XY=W$ and the rectangle in Section 6 lies inside the cap. Use $\delta'<c_8/2$ in the preceding estimates. Since $\Delta'/\Delta=1+o(1)$ for $|\vartheta|\le W^{-2/5}$ and grows at most polynomially elsewhere, this proves the upper estimate in (18). The Jacobian $1/(XY)$ is included in (17).

At the target the three linear phases from the distinct product, marked factor and **unconditional** mean of $D_0$ cancel the inverse spatial monomial by the stationary equations. This includes the exponent $M-j$ in II. Let $\zeta$ have the law of $(D_0-\mathbb E D_0)/\sqrt W$ given $Z=l_0$. Then
$$
       \frac{P_T W^{3/2}}{\mathcal D_T\Pr(Z=l_0)}
        =\frac{\mathbb E\exp(-\zeta^{\mathsf T}\Sigma^{-1}\zeta/2)}
                {(2\pi)^{3/2}\sqrt{\det\Sigma}}+o(1).                         \tag{24}
$$
This follows from (23) on bounded sets of $\sqrt W \vartheta$, Taylor expansion of the remaining product, and the Gaussian Fourier integral against the conditional law. The preceding absolute bounds allow truncation with a uniformly small tail. Lemma 3 and Jensen's inequality bound the numerator below by a positive constant. This proves (18).

## 9. Comparing a step

At the common real radii the ratio of target to source inverse monomials is $p/(zy)$ in I and $xp/y$ in II, both bounded above and away from zero. The crossing factors agree. In (10) changing the cap costs $O(eY e^{-c_9 a/X})=o(r)$ on the log scale, since $eY=O(ra/X)$ by (2), (4). The added diagonals in the shifted product still have degree at least $d-1$ before division by $x$. For the small coefficient the change at fixed shapes costs $O(D(e/X)e^{-c_1 a/X})=o(r)$ by (9).

It remains to add the $r-1$ boxes of $\eta$ in (5). By (9), $L_{d+1}\asymp W$, and branching along the inclusion $\eta_S\subseteq\eta$,
$$
 \frac{\mathcal D_T}{\mathcal D_S}
       \gtrsim \frac{f_\eta}{f_{\eta_S}} L_{d+1}^{r-1}\exp(o(r))
       \ge (c_{10} W/D)^{r-1}\exp(o(r)).
$$
The ratio diverges since $r\ge2$ and $D=o(W)$. Thus (18) gives $P_T>0$ and $P_S/P_T\to0$. If a violating step occurred infinitely often we could select it along such a subsequence. The comparisons and the final multiplications in Section 2 now contradict the failure. This proves Theorem 1. $\square$

## 10. A finite interpretation of the pole

Fix $r$ positive even, $d\ge1$, $B\ge q>r$, a list of $h$ positive deviations and a list of $j$ deficits of size at most $r$ each. Take a partition with first three parts $(A,B,q)$ and the remaining $l-3$ rows given by those deviations from $r$, padding the middle by rows of length $r$. Use the first part for total size $l(d+r)$. Require $l\ge3+h+j$ and $A\ge B$ as usual. Keep $M=B-r,Q=q-r$ and $D$ as in Section 2. Let $P_\infty$ be the coefficient obtained from the pole $z=1$,
$$
  [x^M u^Q w^j p^{h-j}]\,
     \Delta C G_d^+(1)G_d^+(w)V_{d-1}(p)V_{d+1}(w/p)B_d\big|_{z=1}.          \tag{25}
$$

**Proposition 4.** The expression $P_\infty$ is a nonnegative integer and
$$
     l\ge M+Q+h+j+D
          \quad\Longrightarrow\quad [s_\lambda]h_l[h_{d+r}]=P_\infty .       \tag{26}
$$
The formula holds on the principal contours of II as well as with small column markers.

**Proof.** Use $t=p/z$ and $v'=w/p$ as the two marker variables, so the original outer exponent is $l$. Give $x,u,t,v'$ and every small letter degree one. Every root, insertion and contraction monomial outside the site products has nonnegative total degree, including ratios of two letters of the same degree. Each site uses one outer power. Only one site type has transverse degree zero, the unmarked unit, and it can have arbitrary multiplicity. All other sites together therefore use at most $M+Q+h+j+D$ outer powers at the required exponents. To extract the coefficient at or above this bound, remove $(1-z)^{-1}$ and set $z=1$ elsewhere. Since $tv'=w$ there, the mutual contraction $1-w$ removes the other unit and gives exactly (25). This proves (26). Taking $l$ arbitrarily large gives a legal partition eventually because $d\ge1$, proving nonnegativity.

For the contours, first take $w<1$ and $0<u<x<1$. At $p=-w\tau$ the distinct product $V_{d+1}(w/p)$ has a zero from the letter $\tau$. At $p=-1$, $V_{d-1}(p)$ has the unit zero. At $p=-\tau$ with $\tau=x,u$, reinstate $1-w$ and $G_d(w)$ before the cancellation in Section 3.1. The removed unit of $G_d(1)$ does not use $\tau$, so the same argument gives exponent at most $-h$ in $\tau$ and no contribution after the other extractions. Thus one can change the $p$ radius and then vary $w$ locally as in Lemma 2. The proof still applies for $1\le w<1/x$ since $G_d^+(w)$ is regular throughout, using continuity at $w=1$. This proves the claim. $\square$

The cutoff in (26) can be far above the degrees used in Theorem 1. For $l=5,d=2,r=2$ and $\lambda=(8,5,4,3)$, [direct computation](stable.txt) gives multiplicity $1$ and pole value $2$, with cutoff $8$. The error analysis of Section 6 remains necessary.

## 11. Examples and the remaining restriction

For $\nu=1,2$ take
$$
 \begin{gathered}
   b=a+\lfloor a^{3/4}\rfloor,\quad r=2\lfloor a^{1/3}\rfloor,\quad
   M=\lfloor a^2/(\log a)^\nu\rfloor,\quad Q=4a,\\
   h_0=\lfloor a/(\log a)^{1/4}\rfloor,\qquad
   \lambda=(A,M+r,Q+r,(r+1)^{h_0},r^{a-3-2h_0},(r-1)^{h_0}).
 \end{gathered}
$$
The first part gives size $ab$ and these are partitions eventually. Here $m=0$, $d_r=2h_0=o(a)$ but $h_0/U\to\infty$. Every pair of consecutive lengths costs at least $h_0$ boxes. In (2), $a/X\asymp(\log a)^{2\nu/3}$, so $\nu=1$ gives I and $\nu=2$ gives II. The restrictions (2)–(5) hold directly, with $H=J=h_0$ at the source. Thus $T>0$ eventually and $S/T\to0$ by the steps and the final multiplications.

At a positive even base the first box in every nonzero deviation is now allowed at the linear scale. A second box in many rows can still violate (1). For example, replacing the two outside lengths here by $r\pm2$ makes the remaining cost $2h_0\gg U$ at base $r$. The argument does not settle general deviations of total size $o(a)$ about an even length.
