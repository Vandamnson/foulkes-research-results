# An interval of row lengths in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work in characteristic zero. This argument and the earlier project results it uses await independent review.

## 1. Statement

For $b>a$, put
$$
 \lambda=(A,B,q,\ldots)\vdash ab,\qquad
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad by zeros. All logarithms are natural. For a nonnegative integer $d$ let
$$
 \begin{aligned}
 U&=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\},\\
 D_d&=\min_{r\ge0}\sum_{i=4}^a
                \big((r-\lambda_i)_++(\lambda_i-r-d)_+\big),
                 \qquad x_+=\max(x,0),
 \end{aligned}
$$
where $r$ runs over integers. Thus $D_d$ measures distance to some interval of $d+1$ consecutive row lengths, counting changes through row $a$.

**Theorem 1.** For each fixed $d$ there exist $\epsilon_d>0$ and $a_d$ such that, for all $b>a\ge a_d$,
$$
                   \boxed{\quad D_d\le\epsilon_d U\quad\Longrightarrow\quad S\le T.\quad}       \tag{1}
$$
The three leading rows and the frequencies in the interval are unrestricted. Its lower endpoint can vary with $\lambda$. The constants are unevaluated.

**Corollary 2.** Every fixed bound on $\lambda_4$ suffices for all sufficiently large $a$ and all $b\ge a$. More generally $\sum_{i\ge4}(\lambda_i-d)_+\le\epsilon_d a/(\log a)^{2/3}$ suffices. Indeed use $r=0$ in (1). The diagonal gives equality.

The [two-length result](../ternary-pairs/Pairs.md#1-statement) treats $d=1$. The [three-length result](../ternary-three/Three.md#1-statement) uses a further bound on total distance to the middle length, which is even in that argument. The [column-area result](../reserved-columns/Reserve.md#1-removing-the-balance-condition) instead bounds the mass in a growing number of initial columns and allows much greater freedom away from those columns.

### 1.1. Approach

Take out columns of intermediate height below the first three rows. Each subset gives either a symmetric or an exterior product over pairs of scalar exponents $(v,i)$. Keep the factors with $i=0$ in the symmetric products separate. Their counts can be very large and their fluctuations need not be Gaussian. Expand precisely these factors in Schur functions. All Littlewood–Richardson multiplicities used to recombine this expansion are nonnegative.

In the remaining product, sites with $i>0$ supply a joint estimate in the two scalar degrees, the number of sites and all column counts. On each significant summand of the Schur expansion, a stationary point for these remaining variables is close to the original one. We use alternation *at this second stationary point* to obtain relative precision even when column heights coincide. A single family of summands near the original means supplies the lower bound needed to discard remote terms.

## 2. Reductions on a sequence of failures

Assume there are failures with $a\to\infty$ and $D_d=o(U)$. We fix a minimizing $r$ at each diagram. It suffices to obtain a contradiction on a further subsequence. Use $\lesssim$ for a constant bound in ratio and $\asymp$ for bounds in both directions along the sequence. All $o$ estimates can be taken along arbitrary sequences of the choices under consideration.

We have $\ell(\lambda)\le a$ by Pieri. The [relative-gap comparison](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second-row comparison](../quadratic-second/Second.md#1-result-and-outline) imply $g=b-a=o(a)$ and $B=o(a^2)$. As in [the one-length reduction](../ternary-completion/Steps.md#2-restrictions-on-a-sequence-of-failures), the [complete-column comparison](../three-blocks/Comparison.md) including the small-gap results used there gives $\lambda_a<6g$. Thus $r\le\lambda_a+D_d=o(a)$. We claim that
$$
                     q\gtrsim a,\qquad
   a^2/(\log a)^2\lesssim B=o(a^2),\qquad q=o(B),\qquad
                     r=O(a^{4/5}(\log a)^5).                                 \tag{2}
$$
Indeed if $q=o(a)$ on a subsequence the [height bound](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum) forces $\ell(\lambda)=o(a)$. Then $r=0$ eventually because missing rows cost at least one for $r>0$. The area $p$ below row two satisfies $p\le q+d\ell(\lambda)+D_d=o(a)$, contradicting the [two-box comparison](../slot-complex/Slots.md#1-main-result). In general $p\le q+a(r+d)+D_d=o(a^2)$, so $A\sim a^2$. The [first-row bound](../binary-minors/Minors.md#1-the-first-row) gives $p<a^{9/5}(\log a)^5$. Use $p\ge (a-3)r-D_d$ and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound), which gives $B+p>a^2/(10^7\log a)^2$, to obtain (2).

### 2.1. Choosing a base and a path

Write $\widehat N=\min(a,(Bq)^{1/3})\asymp U$. Among the $d$ columns at positions $r+1,\ldots,r+d$ below the third row, take subsequences so that the heights and the numbers missing from $a-3$, each divided by $\widehat N$, have limits in $[0,\infty]$. Add to $r$ the number of initial columns with missing count $o(\widehat N)$, obtaining $c$. Omit the final columns of height $o(\widehat N)$. The remaining number of columns is $m\le d$, with heights
$$
      h_1\ge\cdots\ge h_m,\qquad
      \min(h_j,a-3-h_j)\gtrsim\widehat N .
$$
We allow $m=0$. Fix the parity of $c$ and whether $c=0$ by passage to subsequences. Set
$$
  M=B-c,\qquad Q=q-c,\qquad N=\min(a,(MQ)^{1/3}),\qquad
            X=M/N,\quad Y=Q/N,\quad \rho=N/(XY).
$$
Then $N\sim\widehat N$, $0<\rho\le1$, $c=o(N)$ and
$$
 \begin{gathered}
       N\gtrsim a/(\log a)^{2/3},\qquad Y\to\infty,\qquad Y=o(X),\\
           N/X=\rho Y\to\infty,\qquad
          a/X=O((\log a)^2),\qquad a/X=O((N/X)^2).                          \tag{3}
 \end{gathered}
$$
For $N<a$ use $\rho=1$, $Y^3=Q^2/M\to\infty$ and $a/N=O(Y)$. For $N=a$ use $M=o(a^2)$ and $MQ\ge a^3$. On any subsequence with $\rho$ bounded below we have $Y=O((\log a)^2)$ by (3). All scales and their reciprocals are polynomially bounded in $N$.

Divide $g$ as evenly as possible into $\lceil gN/(a(c+1))\rceil$ positive integers $e$. Starting at $(a,b)$ take steps in outer and inner degree
$$
             (n-1,f+e)\longrightarrow(n,f),\qquad
         e=O((c+1)a/N),\qquad (n-a)(c+1)=o(N).                               \tag{4}
$$
Indeed the number of steps times $c+1$ is at most $c+1+gN/a=o(N)$. The first row is adjusted to the total throughout, which is legal by (2). After reaching inner degree $a$, increase outer degree to $b$ by multiplication by pure highest vectors. These maps are injective in the symmetric algebra. There must be a step whose difference is nonpositive. Fix any such step. Put $F=f-c$.

Subtract $c$ from lengths in rows four through $n$. Read positive excesses as a partition and positive deficits in reverse order as $\eta$. After removing the first $m$ columns of the excesses, of heights $h$, let the remainder be $\gamma$. For the old endpoint the same data hold except that $\eta$ is replaced by $\eta_-$, with
$$
         \eta=(c,\eta_-),\qquad D=|\gamma|+|\eta|=o(N).                         \tag{5}
$$
A zero part is ignored. This follows by the choices of columns, $D_d=o(N)$ and (4). The extra row is zero before subtraction since $n>a$.

### 2.2. A quantitative bound at odd widths

For $I\subseteq[m]$ call $I$ symmetric if $c+|I|$ is even, exterior otherwise. There is a fixed $\theta<(9/2)^{1/3}$ such that every exterior $I$ satisfies
$$
       n-\sum_{j\in I}(n-h_j)-\sum_{j\notin I}h_j\le\theta N .                \tag{6}
$$
For a given size the left side is greatest at an initial segment. Put $j=c+|I|$ for such a segment and $d_j=\sum_{i=4}^a|\lambda_i-j|$. Its left side is at most $a-d_j+o(N)$. In fact, for $k=|I|$ and the initial segment, writing $\eta_a$ for the original deficit diagram,
$$
  d_j=|\gamma|+|\eta_a|+\sum_{i\le k}(a-3-h_i)+\sum_{i>k}h_i .
$$
Thus the two quantities differ by $|\gamma|+|\eta_a|+(1-k)(n-a)-3k=o(N)$. For positive $a-d_j$ use [Theorem 2 on the odd product interval](../ternary-completion/Steps.md#1-results) with $\delta=1/2$. Its first condition follows from $j=o(a)$. Since our original comparison fails, $Bq>(2/9+\eta_{1/2})(a-d_j)^3$. When $N=(MQ)^{1/3}$ this gives (6) with room, as $MQ\sim Bq$. When $N=a$ the trivial bound $n/N=1+o(1)$ suffices.

## 3. The exact coefficient

Use $\mathcal T=\{1,x,u\}$ with $\Delta=(1-x)(1-u)(1-u/x)$. Write $y_I=\prod_{j\in I}y_j$. For a nonnegative integer $l$ let
$$
     \mathcal H_l=\{x^v u^i:v,i\ge0,\ v+i\le l\},\qquad H_l=\sum_{t\in\mathcal H_l}t.
$$
Use the empty alphabet at negative caps. Write $G_l(w)=\prod_{t\in\mathcal H_l}(1-wt)^{-1}$, $V_l(w)=\prod_{t\in\mathcal H_l}(1+wt)$, and $Z_{I,l}=G_l$ on symmetric subsets and $V_l$ on exterior ones. Define
$$
 \begin{aligned}
   P_F&=\prod_{I\subseteq[m]} Z_{I,F-|I|}(z y_I),\qquad
     C(y)=\prod_{j=1}^m\prod_{\tau\in\mathcal T}(1+y_j/\tau)^{-1},\\
   \mathcal A&=
      \prod_{p\in P,\tau\in\mathcal T}(1-p/\tau)
      \prod_{r'\in R,\tau\in\mathcal T}(1-\tau r')
      \prod_{p\in P,r'\in R}(1-pr')\\
     &\hspace{8mm}\cdot
       \prod_{j=1}^m\left(\prod_{p\in P}(1+p/y_j)^{-1}
                             \prod_{r'\in R}(1+y_jr')^{-1}\right),\\
   B_F&=[s_\gamma(P)s_\eta(R)]\,\mathcal A
     \prod_{\substack{i,k\ge0\\i+k>0}}\prod_{w'\in h_i[P]h_k[R]}
             \prod_I Z_{I,F-|I|+k-i}(z y_I w') .
 \end{aligned}                                                                 \tag{7}
$$
Here $P,R$ are auxiliary alphabets for $\gamma,\eta$. In the last product take monomials with multiplicities. Truncate at total degree $D$ in the two alphabets. Thus $B_F$ is a Laurent polynomial. The shape arguments are implicit except where they change. Empty sets and alphabets are allowed throughout.

**Lemma 3.** The new multiplicity is
$$
          [x^M u^Q z^n s_h(y)]\,\Delta C(y)P_F B_F .                           \tag{8}
$$
The old one uses $n-1,F+e,\eta_-$ in place of $n,F,\eta$. To take the Schur coefficient use the monomial $y^{h+\partial}$ after multiplying by $\mathcal V(y)=\prod_{i<j}(y_i-y_j)$, where $\partial=(m-1,\ldots,0)$. On circles of positive radii with $0<u<x<1$ and $z y_I<1$ on all symmetric subsets, the integral is valid whenever $y_j$ avoids the three crossing radii $1,x,u$.

**Proof.** Apply the [mixed character identity](../mixed-center/Mixed.md) at base $c$, separating the first three variables as in the [single-column calculation](../ternary-pairs/Pairs.md#3-an-exact-column-identity-in-both-directions). Their shifted lengths are the first row minus $c$, $M$ and $Q$. The lengths of the two deviation partitions before removing columns, plus three, sum to at most the outer degree. Use symmetric functions before specializing the other alphabets. Apply the column insertion rule (10) there successively to the positive alphabet, extracting heights $h_1,\ldots,h_m$. Each insertion adds a letter with power sums $(-1)^{j-1}y_i^j$ in degree $j$ and an inverse factor $\prod_{p\in P}(1+p/y_i)^{-1}$. A later insertion $y_j$ in this inverse gives $1-y_j/y_i$. This supplies the alternant in (8). The leading roots and the mixed contraction give precisely the other inverse factors in (7). At a site each selected letter lowers the cap by one and toggles parity. A cycle of length $l$ therefore has sign $(-1)^{(l-1)(c+|I|)}$. This proves (8) initially at small $y$.

For the change of circles, restore homogeneous leading variables $t_1,t_2,t_3$ with $x=t_2/t_1$, $u=t_3/t_1$ on dehomogenizing at $t_1=1$. Cross the pole $y_j=-\tau$, $\tau=t_i$. Pair each site factor missing $j$ with the one including it. In each pair every scalar monomial divisible by $\tau$ cancels with the other product, leaving only monomials omitting $\tau$. This holds also for the factors marked by $P,R$. The insertion and contraction factors for $y_j$ cancel the small roots involving $\tau$. The two remaining denominators for $y_j$ against leading letters cancel factors of $\Delta$, up to a Laurent monomial of bounded degree. For any $k\ne j$ the factor $1+y_k/\tau$ in the denominator cancels with the alternant factor between $j$ and $k$, again up to a Laurent monomial. Thus the surviving $\tau$ exponent, after taking account of the prescribed column power, is at most $-h_j+O_d(1)$. All prescribed leading exponents tend to infinity, including the first by homogeneity. The residue vanishes after extraction. This argument is valid on either side of the other crossings. One may vary generic radii along a path in the convex region in their logarithms given by the symmetric constraints, crossing one wall at a time. Equivalently take the site coefficient first so that each homogeneous numerator before the crossings is finite. This proves the lemma. $\square$

### 3.1. Estimates for the two smaller diagrams

Use real coordinates
$$
         x=e^{-s/X},\qquad u=e^{-t/Y},\qquad z=\rho e^w,\qquad y_j=e^{v_j}.    \tag{9}
$$
Work on a fixed compact box with $s,t>0$ and bounded $w,v$. We use these coordinates also for complex perturbations. Put $f_\pi=\dim[\pi]/|\pi|!$ for the normalized symmetric group dimension, $f_\varnothing=1$, and
$$
                  L_\pm=\sum_I z y_I H_{F-|I|\mp1}\asymp N .
$$
Uniformly on such a box,
$$
 B_F=f_\gamma f_\eta L_+^{|\gamma|}L_-^{|\eta|}\exp(E_F),\qquad
                        |E_F|=O(D(D+1)/N).                                    \tag{10}
$$
This holds with a real log and analytically on a fixed complex neighborhood. Removing one corner from $\eta$ changes $E_F$ by $O((D+1)/N)$. On a full torus of phases $|B_F'|\le B_F\exp(o(N))$. In particular the nonconstant part of $\log B_F$ has derivatives of any fixed positive order $O(D)$ locally. The same statements hold for the other endpoint and for intermediate shapes.

These are the [two-color logarithm estimates](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows) in the normalization (9). Here are the checks for (7). For a block of $b'=i+k>0$ prescribed labels the log of the product uses cycles $l$ dividing both $i,k$. The scalar numerator is bounded by $C_1^{b'}\rho^l XY$ by the two geometric sums. Complete functions on powered letters have power sum norm one. The roots have log coefficients of norm at most $C_1^{b'}$. Normalizing by $i!k! L_+^{-i}L_-^{-k}$ gives the identity plus an error of norm $O(1/N)$ for singletons, and norm at most $b'! C_2^{b'}N^{1-b'}$ for larger blocks. The finitely many subsets affect only the constants. The sum over label partitions in the group algebra thus has the deletion estimate of [the two-length proof, Lemma 3](../ternary-pairs/Pairs.md#4-the-two-remaining-partitions). To spell out the norm argument, lift each power sum term on a prescribed block to a uniform class average on its two sets of labels. The product over disjoint blocks, summed over label partitions, is central in the group algebra of the two symmetric groups. Its scalar on the two irreducibles is the quotient of $B_F$ by the prefactor in (10), by the power sum character formula and the exponential formula. Write $Z,Z_-$ for these central sums before and after deleting one label, embedding the smaller algebra. In $ZZ_-^{-1}$ expand on the block of the deleted label. If inverse deletion ratios on smaller sets have coefficient norm at most two, blocks of size at least two cost at most
$$
         \sum_{j=2}^D \binom{D-1}{j-1}j! C_2^j N^{1-j}2^{j-1}=O(D/N).
$$
The singleton is within $O(1/N)$ of the identity. This proves invertibility and the inductive bound for $D=o(N)$, starting with the empty set. Restricting to any one-corner branch gives the claimed estimate for the ratio of consecutive scalars. Taking analytic logarithms and summing along a chain gives (10). On the full torus use the absolute block bounds with real normalizing factors, giving the asserted upper estimate.

At the same shapes and at the real radii the change of cap satisfies
$$
       |\log B_{F+e}-\log B_F|
          \lesssim \frac{D e}X\,\exp\{-s(F-D-m)/X\}.                           \tag{11}
$$
Indeed the extra diagonals in each powered sum have total modulus at most $C_3^{b'} eY\exp(-s(F-D-m)/X)$ since $u/x\le e^{-c_1/Y}$. Interpolate the block numerators with a complex parameter on a disk of radius a small constant times the reciprocal of $(e/X)\exp(-s(F-D-m)/X)$. On that disk the singleton and block estimates still hold, giving (11) by Cauchy's estimate for the log including its singleton factors. The disk radius tends to infinity since $e=o(a)$ and $a/X\to\infty$. This proof also works at complex perturbations of size at most an inverse power of $\log N$ with sufficiently large exponent, replacing $s$ by its real part.

## 4. Real radii

We call a site in $P_F$ a ground site when $I$ is symmetric and $i=0$. Write
$$
       K_L(w)=\prod_{\nu=0}^L(1-wx^\nu)^{-1},\qquad
       P_F=T_F\prod_{I\ {\rm symmetric}}K_{F-|I|}(zy_I).
$$
All exterior sites remain in $T_F$. On the real domain $s,t>0$, $zy_I<1$ for symmetric $I$, seek a stationary point of
$$
        \log H_*,\qquad H_*=x^{-M}u^{-Q}z^{-n}y^{-h}P_F B_F .                 \tag{12}
$$
Here and below a vector superscript denotes a monomial. We also write $H_*$ for the value at the chosen point $p_*$.

**Lemma 4.** Along a further subsequence there is such a point on a fixed compact box in the coordinates (9), with $v_1\ge\cdots\ge v_m$. There is no asserted uniform gap between the ground fugacities $z y_I$ and one.

**Proof.** Pass to a limit $\rho_0\in[0,1]$ of $\rho$, distinguishing $\rho=1$ from $\rho<1$ along the sequence. Subtract $\log(f_\gamma f_\eta N^D)-n\log\rho$ from (12) in logarithms and divide by $N$. On fixed boxes the objective is
$$
       s+t-\frac nN w-\sum_j\frac{h_j}{N}v_j+\frac1N\log P_F+o(1).             \tag{13}
$$
At $s=t=1$, $w=-N/a$, $v=0$ this is bounded above by a constant. Indeed exterior log sums cost $O(\rho XY)$, as do symmetric sums for small $\rho$. For $\rho$ bounded below, the finitely many unit letters cost $O(\log a)$, and the nonunit part of a symmetric sum is $O(XY+X+Y)$ by expanding the log and using $(e^u-1)^{-1}\le1/u$.

Here is a lower bound sufficient to exclude the outside faces of a sufficiently large fixed box. Put $P_0=w+\sum v_j^+$ and $I_0=\{j:v_j>0\}$. With $\xi_j=(n-h_j)/N$ on $I_0$ and $h_j/N$ otherwise, the linear terms other than $s+t$ equal
$$
                        -(n/N)P_0+\sum_j \xi_j |v_j|,\qquad \xi_j\ge c_0>0 .
$$
For $P_0\le0$ this controls $|P_0|+\sum |v_j|$ from below up to a constant factor. For $P_0>0$ and $\rho_0=0$ we have $n/N\to1$. If $\rho_0>0$ and $I_0$ is symmetric, $P_0\le-\log\rho$ and positive $P_0$ requires $\rho<1$, whence $n/N\to1$. In the remaining case of exterior $I_0$ and $\rho_0>0$, all its one-letter neighbors are symmetric. Thus $|v_j|\ge P_0+\log\rho$. By (6) the linear terms are at least
$$
                   -\theta P_0+c_0\sum_j(|v_j|-P_0)_+-O(1).
$$
The bounded error uses $\log\rho=0$ when $n/N$ can be unbounded.

For any maximizing subset use its exterior log as a lower bound even if it is symmetric. On every fixed box it contributes at least
$$
 \frac{J(P_0)}{st}+o(1),\qquad
 J(P)=
 \begin{cases}
    \rho_0^{-1}\displaystyle\int_0^\infty u'\log(1+\rho_0 e^{P-u'})\,du',
       &\rho_0>0,\\
    e^P,&\rho_0=0
 \end{cases}
$$
to (13). This follows by quadrant Riemann sums since $F/X\to\infty$, with geometric domination after division by $\rho$. As $P\to+\infty$ and $\rho_0>0$, $J(P)\sim P^3/(6\rho_0)$, by integration of the positive part of $P+\log\rho_0-u'$. Hence $s+t+J(P)/(st)\ge3J(P)^{1/3}$ has limiting slope at least $(9/2)^{1/3}$ in this lower bound. This is strictly larger than $\theta$. For $\rho_0=0$ the growth is exponential. Consequently the lower bounds first confine $P_0,v,w$, then $s,t$ away from zero and infinity, for any prescribed upper bound on the trial cost. More precisely, choose the box using these limiting inequalities with a fixed margin, then take $N$ large in the estimates on that box.

The ground logarithms diverge on any remaining constraint face. Formula (10) thus gives an interior minimizing point, and by permutation symmetry and the order of $h$ we may take the $v_j$ decreasing. $\square$

### 4.1. Local and global bounds

Write $\Lambda=\log N$. In the estimates below $\Lambda^C$ denotes a fixed power, which may increase from line to line. Constants can depend on $d$ and the compact bounds just obtained. An analytic neighborhood of radius $\Lambda^{-C}$ can always be shrunk by increasing $C$.

At any point of the box with the symmetric constraints, $\log T_F$ is analytic within such a neighborhood and its derivatives up to each fixed order are $O(N\Lambda^C)$. For a symmetric site remaining in $T_F$, either $\rho\to0$ and the fugacities are small, or $Y=O(\Lambda^2)$ and the modulus gap is at least a constant times $1/Y$ because $i\ge1$. For the exterior product use that sites of modulus at least $1/2$ have $\nu/X+i/Y=O(1)$, writing $\nu$ for the exponent of $x$. The other sites have a convergent log series. Summing the moduli $O(\rho XY)$ with at most powers of $\Lambda$ in the bounds and applying Cauchy's estimates gives the claim. We use the same estimates at real points moved by $O(N^{-2/5})$ from the constrained box. The ground factors have been removed here.

In these neighborhoods at real points, uniformly,
$$
 \nabla^2\log T_F\succeq c_1 N\,\mathrm{Id},\qquad
 \frac{|T_F(\text{phases})|}{T_F}\le
                 \exp\{-c_2N\min(1,\|\omega\|^2)\}.                            \tag{14}
$$
For the second estimate use principal arguments of $x,u,z,y$, multiplied by $-X,-Y,1,1$ respectively to form $\omega$. The same bounds apply to $F+e$. Indeed take for every subset the rectangle $X\le\nu\le2X$, $Y\le i\le2Y$, contained in every cap by (3). Site variances are comparable to $\rho$, and the vectors
$(-\nu/X,-i/Y,1,\mathbf 1_I)$ there have a uniformly positive average Gram matrix, by passing to the continuous rectangles and using all subsets. Each factor loses at least a constant times $\rho(1-\cos\phi)$ in log modulus for its site angle $\phi$. When either of the first two scaled angles exceeds a sufficiently large constant in absolute value, the geometric sum in that coordinate has normalized modulus at most $1/2$. On the remaining compact set the limiting average loss vanishes only at zero, by the empty and singleton subsets. Near zero use the Gram estimate directly. Other factors can only help.

Multiplication by $B_F$ preserves (14) with smaller constants. For small fixed $\|\omega\|$ its possible log gain is $O(D\|\omega\|^2)$ by (10) and reality. Beyond this use the full torus bound there. Also $\Delta\asymp1/(XY^2)>0$ at these real points by $Y=o(X)$, with bounded log derivatives locally. The same estimates work for the old shape.

## 5. Expanding the ground sites

First we justify two changes to the coefficient integral. We write $B_{F+e}^-$ for the old small coefficient with $\eta_-$.

**Cap and shape estimates.** At real points as in Section 4.1, adding $e$ to the cap of $T_F$ changes its log by
$$
                O\big(\rho e Y\exp(-s(F-m)/X)\big).                            \tag{15}
$$
Sum the added diagonals as for (11), noting that each of their individual weights is $o(1)$. At $p_*$ the same bound holds for the full $P_F$. Both estimates for the added factors hold on the smaller complex neighborhoods with $s$ replaced by its real part. At fixed cap, (10) and branching give for $c>0$
$$
               \left|\frac{B_F^-}{B_F}\right|\le (C_4 D/N)^c .               \tag{16}
$$
Indeed remove the first row of $\eta$ by corner removals, using equal rows from the bottom as necessary. At each removal the normalized dimension ratio is at most the current size, the lost singleton costs $O(1/N)$, and the exponential correction costs $\exp(O((D+1)/N))$. For $c=0$ the ratio is one. In particular the ratio of the old to the new value of (12) at $p_*$ is bounded. This includes $z$ from the change in $n$, since
$$
 \begin{aligned}
  \mathcal E(s)&=(1+N/X)e\exp(-s(F-D-C_5)/X)=o(c+1)                            \tag{17}
 \end{aligned}
$$
for any fixed $C_5$. Use $\rho Y=N/X$, (3), (4), $D=o(N)$ and $F\sim a$. For example $(1+N/X)a/N$ grows at most quadratically in $N/X$, whereas $a/X\ge N/X\to\infty$.

**Polynomial replacement.** In $C(y)$ replace each $(1+q')^{-1}$ by
$$
       \frac1{1+L_0}\sum_{k=0}^{J}\left(\frac{L_0-q'}{1+L_0}\right)^k,
       \qquad J=\lceil\Lambda^6\rceil ,
$$
where $L_0$ exceeds twice the maximum real ratio on an enlarged compact box. Denote the product by $C_J$. It is symmetric in $y$ and is a Laurent polynomial. On a fixed complex neighborhood of the real points the error is $O(\exp(-c_3 J))$, by the geometric series. On the full torus its growth is at most $\exp(O(J))$.

The absolute error in each of the two multiplicities is at most
$$
                            H_*\,\exp(-c_4 J).                                \tag{18}
$$
For this estimate only, move each $v_j$ down by at most $N^{-5}$ to avoid the three crossing radii by at least $N^{-7}$. This is possible without violating any ground constraint. The value of (12) changes by a bounded factor. Indeed the sum of the ground means at $p_*$ is $O(a)$ from its $w$ equation, (10) and nonnegativity of the other unmarked means. The means can only decrease under these shifts. The old value is bounded by the same estimate using (15)–(17). On these circles $C$ costs at most a polynomial globally. Ground factors are bounded by their real values. Use (14) outside the fixed local neighborhood and the geometric error inside it. The alternant and $\Delta$ cost at most a constant. This proves (18). Subsequent extractions with $C_J$ need no crossing restrictions.

### 5.1. Schur expansion and the lists of indices

For each $0\le j\le m$ with $c+j$ even, let $\mathcal Y_j=(y_I:|I|=j)$, $k_j=\binom mj$, and $A_L=(1,x,\ldots,x^L)$. Cauchy's identity gives
$$
       \prod_{|I|=j} K_{F-j}(z y_I)=
       \sum_{\ell(\pi_j)\le k_j} z^{|\pi_j|}
                          s_{\pi_j}(\mathcal Y_j)s_{\pi_j}(A_{F-j}).           \tag{19}
$$
For $j=0$ the partition is a row of size $r_0$, with $s_{\pi_0}(\mathcal Y_0)=1$. Take $r_0=0$ if that index is absent. Write
$$
              l=\sum_j|\pi_j|,\qquad G=\prod_j s_{\pi_j}(A_{F-j}).
$$
Decompose $\prod_j s_{\pi_j}(\mathcal Y_j)$ into characters $s_\sigma(y)$ with nonnegative integer multiplicities. Indeed the alphabets are the weights of the exterior powers of the defining representation of $\mathrm{GL}_m$. Use dominant integral weights $\kappa$ for $\mathrm{GL}_m$ to expand the symmetric Laurent polynomial at a given $z$ degree of $\Delta C_J T_F B_F$. This allows negative last parts by determinant twists.

Use lists $\mathcal L=((\pi_j),\sigma,\kappa)$ with $l\le n$ and $c^h_{\sigma,\kappa}>0$, where $c^h_{\sigma,\kappa}$ is the tensor multiplicity. Weight each list by this integer times the multiplicity of $\sigma$ above, retaining only positive weights. If $m=0$, omit the $y$ variables and use the trivial representation. A new term, before its positive weight, is
$$
       [x^M u^Q z^{n-l}y^{\kappa+\partial}]\,
                       \mathcal V(y)\Delta C_J G T_F B_F .                    \tag{20}
$$
All expansions at fixed site count are finite, since the factors from (7) have nonnegative $z$ powers. We pair the old terms with these same lists as follows.

* When $c>0$, use identical ground shapes with the larger cap and replace $n$ by $n-1$. For $l=n$ this gives zero. In the common integral this shift contributes $z$.
* When $c=0$, pair $r_0\ge1$ with $r_0-1$ at the old endpoint, keeping all other shapes. The exponent $n-l$ stays the same. At $r_0=0$ use zero for the old term. Every old term is thus paired, since the empty subset contributes no $y$ weight.

Write $G_-$ for the corresponding old scalar product, taking it zero for the unpaired new terms. In the case $c>0,l=n$ use the ordinary old integrand with the extra $z$, so its integral is zero.

For every list, $h-\kappa$ is a weight of the representation of highest weight $\sigma$. In a highest vector of weight $h$ take the component of smallest lowering height in the $\kappa$ factor. It is killed by all simple raising operators on that factor, since the raising action on the other factor cannot contribute at smaller height. Thus that component uses the highest weight line in the $\kappa$ factor. This proves the assertion. Consequently $\sigma$ and $\kappa$ have entries $O_d(a)$ in absolute value, and both the number of lists and all multiplicities are bounded by a polynomial in $a$ by the fixed ranks and the Weyl dimension formula. Define the positive function
$$
          H_{\mathcal L}=x^{-M}u^{-Q}z^{-(n-l)}y^{-(\kappa+\partial)}
                                    G T_F B_F .
$$
At $p_*$ it satisfies
$$
             H_{\mathcal L}(p_*)\le C_6 H_* .                                 \tag{21}
$$
Use $y^{h-\kappa}\le s_\sigma(y)\le\prod_j s_{\pi_j}(\mathcal Y_j)$ and (19), with $y^{-\partial}$ bounded.

### 5.2. Principal specializations

For $k=k_j$, pad a partition $\pi$ by zeros to length $k$. For $L=F-j$ or $F+e-j$ the principal specialization formula reads
$$
 s_\pi(A_L)=x^{\sum_i(i-1)\pi_i}
     \prod_{i=1}^k
       \frac{\prod_{t'=1}^{\pi_i}(1-x^{L+1-i+t'})}
            {\prod_{t'=1}^{\pi_i+k-i}(1-x^{t'})}
     \prod_{i<j'\le k}(1-x^{\pi_i-\pi_{j'}+j'-i}).                            \tag{22}
$$
This follows from the Weyl determinant at a geometric progression by separating the zero tail. We use three consequences of (22).

* The modulus on any phase circle is at most the real value, by the tableau expansion. The logarithm is analytic near the positive real $s$ and derivatives of each fixed positive order are $O(N\Lambda^C)$. Indeed each factor $\log(1-e^{-s t'/X})$ has bounded positive-order derivatives on a fixed complex neighborhood there, and $a=O(N\Lambda^C)$. The real logarithm has nonnegative second derivative by positivity of coefficients.
* For fixed shapes the log change from adding $e$ to $L$ is $O_d(e\exp(-s(F-C_5)/X))$, with $C_5$ sufficiently large depending on $d$. Telescope the numerator intervals, retaining at most $e$ terms at each end. This applies locally with the real part of $s$.
* Put $g_k(L)=h_k(A_L)$. For $r_0\ge1$ the exact change of row at $j=0$ satisfies
$$
                 \frac{g_{r_0-1}(F+1)}{g_{r_0}(F)}
                           =\frac{1-x^{r_0}}{1-x^{F+1}}.                      \tag{23}
$$
The remaining cap increase $e-1$ is covered by the preceding bound.

These facts, (11) and (15)–(17) bound the ratio of the two integrands after canceling common factors. Write the multiplier of the new one for the difference as
$$
       W=1-z^{\mathbf1_{c>0}}
                  \frac{G_-}{G}\frac{T_{F+e}}{T_F}\frac{B_{F+e}^-}{B_F}.       \tag{24}
$$
On real points within $O(N^{-2/5})$ of $p_*$, $|1-W|=O(1)$ for all lists. If $c>0$ it is $o(1)$, since $(C_4D/N)^c\exp(O(\mathcal E(s)))=o(1)$ even for growing $c$. The same estimates hold in complex neighborhoods of radius $\Lambda^{-C}$, for sufficiently large $C$, by the analytic estimates above. We use the ratio only locally. Away from those neighborhoods we bound the two terms separately.

## 6. Comparing the individual coefficients

Call a list close if $\|\nabla\log H_{\mathcal L}(p_*)\|\le N^{11/20}$. We will prove that every close list gives a positive difference, and that at least one has enough mass to dominate all errors.

### 6.1. Localization

The Hessian of $\log H_{\mathcal L}$ in a ball of radius $N^{-2/5}$ around $p_*$ satisfies
$$
           c_7N\,\mathrm{Id}\preceq \mathcal H
                        \preceq N\Lambda^C\,\mathrm{Id}                       \tag{25}
$$
by (10), (14) and (22). After the ground expansion only the constraints for $T_F$ and $T_{F+e}$ are needed for moving these circles, and they hold on this ball.

For any list outside the close set, move a distance $N^{-23/50}$ against the unit gradient direction. The log decreases by at least $N^{9/100}-O(N^{8/100}\Lambda^C)$. On the resulting circles the absolute integrals of both terms are bounded by $H_{\mathcal L}$ there times $\exp(O(J))$, by (14), (22), the real ratio bounds after (24) and the bound for $C_J$. In particular the total contribution of these lists with their polynomial weights is
$$
                            O(H_*\exp(-N^{7/100})).                           \tag{26}
$$

For a close list, (25) gives a stationary point $p$ of $\log H_{\mathcal L}$ with $\|p-p_*\|=O(N^{-9/20})$. Minimize on a ball of this latter radius with sufficiently large implied constant, using the lower bound in (25) on its boundary. At $p$ the $v$ gradient of $\log(T_F B_F)$ equals $\kappa+\partial$. The $v_i$ are strictly decreasing, with
$$
                         v_i-v_{i+1}\ge (N\Lambda^C)^{-1}.                    \tag{27}
$$
Indeed compare $p$ to its transposition in any two coordinates of $v$. The symmetric thermal constraints hold along the segment, since every subset log fugacity is bounded above by $O(N^{-9/20})$ for symmetric subsets at both ends. Thus the Hessian estimates for $\log(T_F B_F)$ apply along the segment by the proofs of (10) and (14). Permutation symmetry gives the order using the lower bound, and the upper bound gives the separation since consecutive target differences are at least one. The assertion is empty for $m\le1$.

The $w$ equation at $p$ gives $n-l\gtrsim N$, because the rectangles in (14) supply that many sites in expectation and the log derivative of $B_F$ is $O(D)=o(N)$. For $c=0$, $F=f\ge a$ and $n-a=o(N)$, so $F-r_0\gtrsim N$. In an analytic neighborhood of radius $\Lambda^{-C}$ about $p$ we have
$$
       W=\begin{cases}
                 1+o(1), &c>0,\\
                 x^{r_0}(1+o(1)), &c=0 .
              \end{cases}                                                     \tag{28}
$$
For $c=0$ and $r_0=0$ this is exact. Otherwise (23) leaves $(x^{r_0}-x^{F+1})/(1-x^{F+1})$ in the difference before the extra cap changes. Their error from (11), (15) and (22) is $O(\mathcal E(\Re s))$. Dividing by $|x|^{r_0}$ still gives $o(1)$, since $D=o(N)$, $F-r_0\gtrsim N$, $e=O(a/N)$ and $a/X=O((N/X)^2)$. This proves (28). In particular $W(p)>0$ and $W(p)\ge\exp(-O(\Lambda^2))$. The factor $x^{r_0}$ has log derivative $O(a/X)$, so (28) gives bounds by powers of $\Lambda$ on local derivatives of $W$ relative to its value, after shrinking the neighborhood.

### 6.2. Alternation at the stationary point

**Lemma 5.** Put $b_0=m+3$. For a close list, the difference of (20) and the paired old coefficient, without their common weight, is
$$
 \frac{H_{\mathcal L}(p)\,\Delta(p) C(y(p))\, W(p)\,\mathcal V(y(p))}
            {(2\pi)^{b_0/2}XY\sqrt{\det\mathcal H(p)}}\,(1+o(1)).              \tag{29}
$$
The error is relative, uniformly also at repeated parts of $h$ or $\kappa$.

**Proof.** In the integral at $p$ use $\omega$ as in (14), giving the Jacobian $1/(XY)$. Outside the cube $\|\omega\|_\infty\le N^{-2/5}$, both terms together cost at most $H_{\mathcal L}(p)\exp(-c_8 N^{1/5})$ by the same absolute estimates as for (26), now using the phase loss (14). This is negligible relative to (29) by (25), (27), (28) and the bounds on $\Delta$.

For the cube put $L=\log(G T_F B_F)$ and $A_0=\Delta C_J W$. Write $p'$ for a variable complex point near $p$. Consider the analytic function
$$
 \begin{aligned}
 \mathcal D(p')={}&
 \frac{\sqrt{\det L''(p')}}{(2\pi)^{b_0/2}}
 \int_{\|\omega\|_\infty\le N^{-2/5}}
    \exp\{L(p'+i\omega)-L(p')-i\nabla L(p')\cdot\omega\}\\
 &\hspace{12mm}\cdot\frac{A_0(p'+i\omega)}{A_0(p')}
                      \mathcal V(y(p'+i\omega))\,d\omega .
 \end{aligned}                                                               \tag{30}
$$
At $p$ the subtracted linear term is exactly the target phase. In (30) it varies with the point. This preserves permutation symmetry of the centered exponent. All factors other than $\mathcal V$ are equivariant under simultaneous permutations of the $v$ coordinates and their angles. Thus $\mathcal D$ is alternating. Use the square root positive on real points, continued with positive definite real part of the Hessian.

On a neighborhood of radius $\Lambda^{-C}$, $\Re L''\succeq c_7 N\,\mathrm{Id}/2$ by the local third derivative bounds $O(N\Lambda^C)$ and (25), increasing the exponent in the radius as needed. Equations (18), (28) and the local geometric approximation show that $A_0$ is nonzero there and its local ratios in (30) differ from one by $O(\Lambda^C\|\omega\|)$. Taylor expansion of $L$ costs $O(N\Lambda^C\|\omega\|^3)$ beyond the quadratic. Using the complex Gaussian integral with this Hessian (by analytic continuation from real positive matrices), we obtain uniformly
$$
                      \mathcal D(p')-\mathcal V(y(p'))=O(N^{-1/8}).            \tag{31}
$$
Indeed the cubic error on the cube is $O(N^{-1/5}\Lambda^C)$, the amplitude including the alternant has absolute variation $O(N^{-2/5}\Lambda^C)$, and the normalized integral of the absolute Gaussian is at most a power of $\Lambda$. Extending the Gaussian outside the cube costs exponentially little.

We detail why (31) suffices despite small gaps. Group adjacent $v$ coordinates at $p$ whose gaps are smaller than $\delta_0$, an inverse power of $\Lambda$ much smaller than the analytic radius divided by $10(m+1)^2$. Between groups the real gaps are at least $\delta_0$. In each group, (31)'s left side vanishes on every equality hyperplane by alternation in (30). Hence the quotient by the product of the within-group linear differences is analytic locally on the product of disks containing these groups. This follows by successive division, since vanishing on the next hyperplane persists off the earlier ones and then by continuity on their intersections. Center each group's disks at its first coordinate with distinct radii $(2m+2+j)\delta_0$ for its coordinates $j$. Their product lies inside the neighborhood and contains the point in question. On the product of the boundary circles every within-group difference has modulus at least $\delta_0$. The maximum modulus principle therefore bounds the quotient at $p$ by $O(N^{-1/8}\Lambda^C)$. Dividing also by the other real gaps costs only powers of $\Lambda$, and $e^{v_i}-e^{v_j}$ is comparable to $v_i-v_j$ there. Thus $\mathcal D(p)=\mathcal V(y(p))(1+o(1))$.

Substituting into the coefficient integral and using $C_J(p)=C(y(p))(1+o(1))$ proves (29). $\square$

## 7. A close list of sufficient size

We must still rule out vanishing of the sum of close main terms or excessive loss in (21). We do so by choosing a single list at the original point $p_*$.

### 7.1. Rounding one ground count

Fix a symmetric subset of size $j$, let $L=F-j$, $w'=zy_I<1$ at $p_*$, and define a random count $Z$ by
$$
     \mathbb P(Z=k)=\frac{(w')^k g_k(L)}{K_L(w')},\qquad
     \mu=\mathbb E Z=\sum_{\nu=0}^L\frac{w'x^\nu}{1-w'x^\nu}.
$$
Use $k_0=\lfloor\mu+1/2\rfloor$. From the $w$ equation $\mu=O(a)$, hence $(1-w')^{-1}=O(a)$. We need
$$
 \mathbb P(Z=k_0)\ge a^{-C},\qquad
 \left|\partial_s\log g_{k_0}(L)-\partial_s\log K_L(w')\right|
                                    =O(\Lambda^C),                              \tag{32}
$$
where the count and fugacity are held fixed under differentiation.

The ratio of successive probabilities at $k$ and $k-1$ is
$w'(1-x^{L+k})/(1-x^k)$, decreasing in $k$. Also $Z$ is a sum of independent geometric counts, so $\mathbb E Z^2=O(a^2)$ by summing their variances. If a mode is below $k_0$, the expectation of $(Z-k_0+1)_+$ is at least $1/2$. Cauchy–Schwarz bounds the probability of $Z\ge k_0$ from below by a constant times $a^{-2}$. A cutoff at $a^3$ loses only $O(a^{-4})$ by the second moment. The greatest probability in the remaining interval is at $k_0$. For a mode above $k_0$ use $(k_0+1-Z)_+$ and $Z\le k_0$ the same way. If $k_0$ is a mode, use the second moment cutoff directly. This proves the probability bound.

For the derivative estimate set $\alpha=s/X$ and
$$
            k_*=\frac1\alpha\log\frac{1-w'e^{-\alpha L}}{1-w'} .
$$
This is the integral of the decreasing mean summand from $0$ to $L$. Thus $k_*\le\mu\le k_*+w'/(1-w')$. It is also the maximizer over $k\ge0$ in the identity
$$
 \max_{k\ge0}
 \left(k\log w'+\int_0^k\log\frac{1-e^{-\alpha(L+t')}}{1-e^{-\alpha t'}}\,dt'\right)
            =\int_0^L-\log(1-w'e^{-\alpha v'})\,dv'.                          \tag{33}
$$
Indeed the two derivatives in $\log w'$ equal $k_*$ by stationarity, and both sides tend to zero as $w'\to0$. Differentiating in $\alpha$, with the upper endpoint on the left stationary, gives
$$
 \int_0^{k_*}\big(R(t')-R(L+t')\big)\,dt'
       =\int_0^L\frac{v'w'e^{-\alpha v'}}{1-w'e^{-\alpha v'}}\,dv',
                \qquad R(t')=\frac{t'}{e^{\alpha t'}-1}.                      \tag{34}
$$
The integrands from the log singularity at zero in (33) are integrable and their differentiated versions are bounded for fixed $\alpha>0$. On the right of (34) the integrand rises and falls at most once (differentiate, using $1-w'e^{-\alpha v'}-\alpha v'$ decreasing), and is bounded by $1/\alpha$. Its sum over integer levels therefore differs by $O(X)$ from the integral. Both $R$ terms decrease and are $O(X)$, giving the same sum error on the left with integer endpoint $k_0$. Changing the integral endpoint from $k_*$ to $k_0$ costs at most
$$
 O(X)+O\big((1-w')^{-1} R(k_*)\big)=O(X(1+\log a)).
$$
Here $k_0\ge k_*-1$, $\alpha k_*=O(\log a)$ and
$e^{-\alpha k_*}=(1-w')/(1-w'e^{-\alpha L})=O(1-w')$. By (22) for a row and the definition of $K_L$, the two sums are the negative $\alpha$ derivatives of their logarithms. Divide by $X$ to get (32).

### 7.2. Choosing the characters

Round each ground count this way to $k_I$. At each size $j$ order the subsets by decreasing $y_I$, breaking ties by increasing lexicographic order on the increasing lists of elements. The means are nondecreasing in fugacity, so the $k_I$ in this order give a partition $\pi_j$. Set
$$
                  b_i=\sum_{I\ni i} k_I,\qquad \sigma=(b_1,\ldots,b_m).
$$
The product $\prod_j s_{\pi_j}(\mathcal Y_j)$ contains $s_\sigma(y)$. Indeed every replacement of an index by a smaller one in the exterior basis, if nonzero, gives an earlier subset in the chosen order. The upper triangular group thus preserves the flag in that order. The highest line for the ordered basis in the Schur functor of each exterior power is a highest line for this group upon restriction. Its weight is given by the corresponding counts, and tensoring these vectors gives $\sigma$. This also proves dominance in the presence of ties.

Take $\kappa$ to be the decreasing rearrangement of $h-\sigma$. Then $c^h_{\sigma,\kappa}>0$ by the PRV theorem of Kumar and Mathieu, applied to $\sigma$ and the permutation of $\kappa$ with sum $h$ (see [Montagard, Pasquier and Ressayre, Section 1.1](https://math.univ-lyon1.fr/~ressayre/PDFs/prv_MPR.pdf#page=2)). The choice also works for rational characters by determinant shifts. To quantify the rearrangement, the $v$ equations for (12) give
$$
                  h-\sigma=\nabla_v\log(T_F B_F)(p_*)+O(1).
$$
The vector on the right before the error is decreasing by the segment argument of (27), allowing equality. Sorting therefore changes each entry by $O(1)$. Likewise $n-l=\partial_w\log(T_F B_F)(p_*)+O(1)\gtrsim N$, so $l\le n$. Empty character data cause no conditions.

For each $j$, (22) gives
$$
       \frac{s_{\pi_j}(A_{F-j})}{\prod_{|I|=j}g_{k_I}(F-j)}
                           \ge \exp\{-O(a/X+\log a)\}.                       \tag{35}
$$
Indeed the initial power of $x$ costs $O(a/X)$ in logarithms. Numerator intervals in each row shift by at most $k_j$ places and differ only at their ends, all at indices at least $F-O_d(1)$. The extra denominator factors only help. Each of the boundedly many pair factors is at least $1-x$. The difference of the logarithmic $s$ derivatives of numerator and denominator in (35) is $O(1+a/X)$ in absolute value, by the same cancellations and the bounded derivatives of the elementary log factors.

Combining (32), (35) and the bounded sorting error yields
$$
 \|\nabla\log H_{\mathcal L}(p_*)\|\le\Lambda^C,\qquad
                   H_{\mathcal L}(p_*)\ge H_*\exp(-O(\Lambda^2)).             \tag{36}
$$
Explicitly the $s$ derivative uses (32) and (35), the $t$ derivative is unchanged, and the other derivatives use only the rounding, sorting and $\partial$. For the value, $z^l y^\sigma=\prod_I (z y_I)^{k_I}$ over the symmetric subsets. Thus the quotient in (21) equals the product of the probabilities from (32), the ratios (35), and $y^{h-\kappa-\partial-\sigma}$, which is bounded below by a positive constant. This verifies (36) without a local limit assumption on the ground counts.

### 7.3. Conclusion

The chosen list is close and its shift to $p$ costs $O(\Lambda^C/N)$ in logarithms by (25) and (36). Its contribution (29) is at least $H_*\exp(-O(\Lambda^2))$, since (27) costs at most a polynomial, as do all other factors except possibly $W$, which satisfies (28). All close contributions have the same positive sign. Together they dominate (18) and (26). This proves strict increase at the selected step, contrary to its choice in Section 2.1. The assumed sequence of failures cannot exist. If no constants in Theorem 1 worked, taking $\epsilon_d=1/j$ and $a_d=j$ for successive $j$ would give such a sequence. This proves Theorem 1. $\square$

## 8. How the interval changes the range

Let $d\ge2$ be any fixed **even** integer, for instance six. Set
$$
 \begin{gathered}
       g=\lfloor a^{3/4}\rfloor,\qquad b=a+g,\qquad
       B=\lfloor a^2/(\log a)^2\rfloor,\qquad q=4a,\qquad
       k=\lfloor(a-3)/2\rfloor ,\\
       \lambda=(A,B,q,(r+d)^k,r^{a-3-k}),\qquad
                  r=0\quad\text{or}\quad r=2\lfloor a^{1/3}\rfloor .
 \end{gathered}
$$
Take $A$ for size $ab$ and omit zeros. These are partitions eventually. All $d$ columns extracted at base $r$ have the **same** height $k$. We have
$$
                D_d=0,\qquad D_{d-1}=k,\qquad
                U\asymp a/(\log a)^{2/3}.
$$
Indeed for any interval of width $d-1$ the two endpoint distances sum to at least one, and the interval starting at $r$ attains the claimed minimum. Thus this example is beyond the criterion (1) with any smaller fixed width. For $d=6$ the first choice has bounded fourth row but about $3a$ boxes below the third row. The second has a growing fourth row and order $a^{4/3}$ boxes there. In both cases the three leading rows meet (2).

One can apply the step calculation directly here. Conditions (3)–(5) hold with $c=r,m=d$, no small excess and only the deficits from the added rows. Every odd length has distance at least $a-3$ from the lower list, so (6) holds without the odd-width comparison. In particular $T>S$ eventually. For the growing base we have in addition $S/T\to0$. Indeed for $c>0$ the calculation of the new coefficient alone takes $W=1$ in Lemma 5. Its close terms therefore agree to relative $o(1)$ with those of the difference, uniformly by (28), and the error estimates and lower bound are unchanged. At the first step the old multiplicity divided by the new one tends to zero. The remaining steps are increasing and the final multiplications preserve the comparison.

The theorem does not control general intervals of increasing width. For example, replacing $d$ by $2\lfloor\log a\rfloor$ in the display gives distance at least $k(2\lfloor\log a\rfloor-d_0)$ from every interval of any fixed width $d_0$ eventually. The number of subsets, the character ranks and the degree of the alternant in this proof all depend on the number of extracted columns. The unrestricted ordinary conjecture remains open in this work.
