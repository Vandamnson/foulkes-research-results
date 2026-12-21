# A height bound from the second row in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The arguments and their dependencies await independent review and formal verification.

We propose a restriction on the height of a possible counterexample. If the second row has length at least a fixed positive multiple of the square of the smaller degree, then the height must be at least a fixed positive multiple of that degree. The proof treats the permutation sums on the boxes below a finite set of leading rows. It permits a linear number of such boxes, with no prescribed small constant on their total.

## 1. The comparison

For $1\le a<b$ and $\lambda\vdash ab$ write
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
$$
over $\mathbb C$. Write $\ell$ for partition length, and pad by zeros as needed.

**Theorem 1.** For every $\delta>0$ there are $\epsilon>0$ and $a_0$ such that for all $a\ge a_0$ and every $b>a$,
$$
       \boxed{\qquad \lambda_2\ge\delta a^2,\qquad \ell(\lambda)\le\epsilon a
                                 \quad\Longrightarrow\quad S\le T .\qquad}    \tag{1}
$$
Equivalently, along any sequence of counterexamples of height $o(a)$ with $a\to\infty$, the second part is $o(a^2)$. There is no effective value for $\epsilon$ or $a_0$ here.

We explain the reduction. In a counterexample with $\lambda_2\ge\delta a^2$, [the preceding linear deviation bound](../thin-classes/Thin.md#1-the-comparison) gives $\sum_{i=3}^b|\lambda_i-c|=O_\delta(a)$ for some $c\ge0$. At height $o(a)$ the zeros imply $bc=O_\delta(a)$, so
$$
                         p=\sum_{i\ge3}\lambda_i=O_\delta(a).
$$
By [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) we can assume $b<a+p$, so $b/a$ is bounded. The [earlier comparison with two large rows](../large-leading-rows/Theorem.md#1-statement) excludes $o(a)$ boxes after any fixed number of rows. It consequently suffices to prove the following assertion, which also gives a limiting ratio.

**Theorem 2.** Suppose $a\to\infty$, $\ell(\lambda)=o(a)$, and along the sequence
$$
     b/a\to R\ge1,\quad \lambda_2/a^2\to v\in(0,R/2],\quad
             p/a\to M<\infty,\quad \lambda_{i+2}/a\to t_i\quad(i\ge1)
$$
with $R$ finite. Put $D=M-\sum_i t_i$. Suppose $D>0$ or there are infinitely many positive $t_i$. Then $T>0$ eventually. If $b-a\to\infty$ then $S=o(T)$. If $b-a=g\ge1$ is fixed, then
$$
                         S/T\ \longrightarrow\
                  \exp\big(g(\log z+G(ze^{-w}))\big)<1 ,                       \tag{2}
$$
with $z,w,G$ defined in Section 2.

To obtain (1), failure of uniform constants would give a sequence with $a\to\infty$, $\ell(\lambda)/a\to0$ and $S>T$. Pass to subsequences with the displayed limits and fixed or divergent gaps. If $D=0$ with finitely many positive limits then the omitted area after those rows is $o(a)$. The reduction and Theorem 2 exhaust the possibilities. The unrestricted comparison remains open in this work.

**Example.** At $b=a+1$ put $\lfloor\sqrt a\rfloor$ rows of length $\lfloor C\sqrt a\rfloor$ after the first two and split the remaining boxes as evenly as possible between those two. For every fixed $C>0$, $D=C$, $v=1/2$, and the list of positive $t_i$ is empty. When $C=1$ the limit in (2) is about $0.72972$, even at this limiting tie. Indeed $w=0$ and the two scalar equations are $z/(1-z)+z(e^{d_0}-1)=1$ and $ze^{d_0}d_0=1$. The proof will also permit, for example, rows of length $\lfloor a/2^i\rfloor$ for all $i\ge1$ until the first zero, with no other lower rows. In that case $D=0$ and there is no fixed last positive limit.

**Plan.** Section 2 defines the positive parameters. Sections 3 through 5 give a group algebra estimate and its limiting values. Sections 6 through 9 use an exact integral to recover the coefficient including the factors in the Weyl denominator. Sections 10 and 11 finish the comparison.

## 2. The limiting parameters

Use a count radius $z>0$, a real number $w$, and radii $x_i\in(0,1)$ for the positive $t_i$, with $\sum_i x_i<\infty$. Use $d_0>0$ for $D>0$, and set $d_0=0$ otherwise. Define
$$
 \begin{aligned}
    C_l&=\exp(\mathbf1_{l=1}d_0)\prod_i(1-x_i^l)^{-1},
       &G(u)&=\sum_{l\ge1} C_l u^l/l,\\
    A_l&=\int_0^1 C_l (ze^{-ws})^l\,ds,
       &A&=A_1 .
 \end{aligned}
$$
Require $z\max(1,e^{-w})<1$. The equations are
$$
 \begin{aligned}
     R&=\sum_l A_l, &v&=\int_0^1 s\sum_l C_l(ze^{-ws})^l\,ds,\\
     t_i&=\sum_l A_l\,x_i^l/(1-x_i^l), &D&=A d_0 .
 \end{aligned}                                                               \tag{3}
$$

**Existence and bounds.** First truncate the positive list. Minimize $\int_0^1 G(ze^{-ws})\,ds$ minus its prescribed linear form in $\log z,-w,\log x_i,\log d_0$, omitting the last variable if $D=0$. The respective coefficients are $R,v,t_i,D$. In the two endpoint logs the penalties have positive coefficients $R-v,v$ and both logs are negative. The other penalties are nonnegative except possibly $-D\log d_0$. If an endpoint log has absolute value at least $d_0/4$ this last penalty is absorbed for large $d_0$. Otherwise the first summand grows at least as $e^{3d_0/4}$. Thus a minimum exists in the closure, using lower semicontinuity. The terms with $x_i\to1$ diverge at bounded endpoint logs. An endpoint at zero has infinite inward gain per unit displacement by the term $-\log(1-ze^{-ws})$. The minimum is interior, with strictly positive Hessian by the linear span of the monomial exponents and the varying integration coordinate. Its equations are (3).

Uniformly in the truncation, $w\ge0$ by $v\le R/2$ and the spatial mean, and $w\le R/v$ for $w>0$ by the mean under the first exponential density. The unit contribution $C_l\ge1$ in the count keeps $z$ away from one, since $\int_0^1 ze^{-ws}/(1-ze^{-ws})\,ds$ diverges there at bounded $w$. As $C_l\le C_1$, $A$ is bounded below by a positive constant. Hence $d_0$ is bounded and
$$
                A x_i/(1-x_i)\le t_i\le R x_i/(1-x_i).
$$
In particular $x_i\asymp t_i$, all $x_i$ are bounded away from one, and $C_1$ is bounded. This also bounds $z$ away from zero. Pass to a diagonal limit. The summability of the $t_i$ gives convergence of the products and hence (3). The solution is unique. For two solutions the differences of the corresponding logs are bounded. On their log segment the pressure has strictly positive second derivative in any nonzero difference direction by the same span argument. Termwise differentiation is valid by summability and the pole gap. Its first derivative has the same value at the endpoints by (3), which precludes distinct solutions.

**Where to separate the rows.** Retain the two largest rows and $k$ further rows with $t_i>0$. With a finite list retain all, possibly none. With infinitely many positive values take $k$ as large as necessary with $t_k>t_{k+1}$. Then $x_k>x_{k+1}$ by (3). Write
$$
       \nu=(\lambda_{k+3},\lambda_{k+4},\ldots),\qquad m=|\nu|,\qquad
       \mu=D+\sum_{i>k}t_i,\quad y_0=d_0+\sum_{i>k}x_i,\quad u_0=A y_0 .
$$
Thus $m/a\to\mu>0$, and $y_0,u_0\asymp\mu$, uniformly in these choices of $k$. The largest row of $\nu$ divided by $a$ tends to $t_{k+1}$, which can be made arbitrarily small. Its height is $o(a)$. The proof chooses $k$ before sending $a$ to infinity. Constants required to choose $k$ will use the bounds just proved and will be independent of the smallest retained radius.

## 3. A sum of permutations with no marked fixed points

We give an estimate for Schur coefficients that is useful when the number of boxes is comparable to the degree parameter $a$. Put $f^\gamma=\dim[\gamma]$ for the Specht dimension, $d_\gamma=f^\gamma/|\gamma|!$, and
$$
   \mathcal{P}_\gamma(F)=d_\gamma^{-1}[s_\gamma] e^{p_1}F,\qquad
   B=\sum_{\rho} a^{1-|\rho|} b_\rho p_\rho,\qquad
                \sum_{|\rho|=l}|b_\rho|\le C^l .                              \tag{4}
$$
Here $p_j$ are power sums. In $B$ only nonempty partitions with every part at least two occur. Fixed points in the exponential $e^{p_1}$ are allowed. All series can be truncated to the extracted degree.

**Lemma 3.** Fix $C,C_0$. For each sufficiently small $\epsilon>0$ there is $\delta>0$ such that for all large $a$, for $|\nu|\le C_0 a$ and $\max(\nu_1,\ell(\nu))\le\delta a$, the scalars
$$
                         F_\gamma=\mathcal{P}_\gamma(e^B)
$$
are nonzero for $\gamma\subseteq\nu$, and $|F_\gamma/F_{\gamma-\square}-1|\le\epsilon$ at every removable box. Thus the log continued from $B=0$ has modulus at most $2\epsilon |\gamma|$. These statements hold throughout the complex coefficient bounds. We can require the estimates also with $B$ replaced by $\zeta B$, $|\zeta|\le2$, by enlarging $C$.

Use a unitary realization of $[\nu]$. For a subset $A$ of its labels let $F_A$ be the central element of $\mathbb C[S_A]$ acting by the scalars in the lemma on the types in the restriction. We use the explicit expansion from [the disjoint subset identity](../mixed-deletions/Factorization.md#1-two-expansions-on-subsets). On a set of $l$ labels put the block weight
$$
          a^{1-l} l!\sum_{\rho\vdash l} b_\rho\,\operatorname{Av}(\rho)
$$
where the average is uniform on the given cycle type. Sum the products on disjoint unordered blocks of size at least two, including the empty family. Unused labels are fixed. Indeed multiplication of the exponential series distributes the blocks over the labels, and the normalized trace of a fixed permutation is its character divided by $f^\gamma$. This is (4) by the Frobenius formula.

We will use two representation theoretic bounds. The sum of transpositions $(i\,j)$ over $j\in A$ for $i\notin A$ has norm at most $W=\max(\nu_1,\ell(\nu))$ by the [Jucys–Murphy eigenvalue formula](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/b6d691dc-6d91-4be5-a5a4-530b84762fa5/content#page=32), after relabeling. On a subset of $l$ letters, the average of a fixed-point-free class has norm at most
$$
                         (2eW/l)^{l/3}\quad\text{if }l>2eW,                   \tag{5}
$$
for all sufficiently large $l$. Indeed each restricted shape $\gamma$ lies inside $\nu$ and $f^\gamma\ge(l/(2eW))^l$ by the hook length formula. Use the fixed-point-free character bound $|\chi^\gamma(\pi)|\le(f^\gamma)^{2/3}$ for large $l$ from [Larsen and Shalev, as stated by Shalev in Theorem 1.2(i)](https://ems.press/content/serial-article-files/46123#page=7).

## 4. The recurrence at a distinguished letter

For a permutation $\pi$ on $j$ named positions, and optionally an additional distinguished letter $i$ outside $A$, define
$$
           M_\pi(A)=\sum_{\phi:[j]\hookrightarrow A}
                      \pi_\phi F_{A\setminus\operatorname{im}\phi} F_A^{-1}.    \tag{6}
$$
Here $\pi_\phi$ uses the injected labels and keeps $i$ as named. We use (6) only when the indicated inverses have already been obtained. A fixed distinguished letter can be dropped. Let $e(\pi)$ be $j$ minus the number of cycles on ordinary positions alone, including singletons. This equals the transposition length, also when the distinguished letter is present.

Fix $U>4(C_0+1)$ and a small constant $s>0$. We prove, simultaneously up to any size of $A$ at which inverse deletion ratios have norm at most two,
$$
                  \|M_\pi(A)\|\le (Ua)^j s^{e(\pi)}.                          \tag{7}
$$
In this assertion the inverse bound must hold for all subsets of the allowed size and smaller. All estimates are in the given representation. Take the maximum $L$ of one and the normalized left sides in (7), over all such sizes and all patterns. Patterns longer than the available set have sum zero.

**Removing ordinary singletons.** Fix the label of a singleton and compute the remaining sum on the smaller set. Restoring the final denominator costs a factor two, by multiplication on the right by $F_{A\setminus\{x\}}F_A^{-1}$. Thus the normalized result is at most $(2C_0/U)L$. For a nonempty pattern without a moving distinguished letter, select any ordinary position, fix its label and treat it as distinguished on the smaller set. This also leaves $e(\pi)$ unchanged and gives the same bound. Consequently a maximum above one must have a moving distinguished letter and no ordinary singleton.

**Many positions.** Fix a small $\alpha>0$. When $j\ge\alpha a$ first fix the image set, and within it the labels in the cycle containing $i$. Conditional on these sets the two permutation averages are independent class averages, one a single full cycle including $i$, the other consisting of the remaining cycles. Uniformly labeling the first cycle with $i$ fixed gives the uniform full cycle. At least one average acts on $\ge j/2$ letters, and (5) applies there for sufficiently small $\delta$. The last two factors in (6) depend only on the image set and cost at most $2^j$ by deletion. Hence the normalized bound is at most
$$
            (2 C_0/(U s))^j (4e\delta/\alpha)^{j/6}<1                         \tag{8}
$$
on decreasing $\delta$ sufficiently. This use of a character bound is on a whole class, even for the cycle through $i$.

**Few positions.** Take $1\le j<\alpha a$ and write $\pi=(i\,x)\pi^-$ with $x$ the predecessor of $i$ and $\pi^-$ the pattern on the other positions and $i$. Put $J_i(A)=\sum_{b\in A}(i\,b)$. Then
$$
 \begin{aligned}
 J_i(A) M_{\pi^-}(A)
   ={}&M_\pi(A)+\sum_{b\text{ in }\pi^-\!,\ b\ne i} M_{(i\,b)\pi^-}(A)\\
      &+\sum_{\rho} a^{1-|\rho|} b_\rho
           \sum_{l\in\rho} l\, M_{\pi(l,\rho)}(A).
 \end{aligned}     \tag{9}
$$
The first sum is over named ordinary positions. In the second sum each part is counted with multiplicity. To obtain $\pi(l,\rho)$, extend the distinguished cycle of $\pi^-$ by $l$ positions and add the closed cycles of $\rho$ except for the selected part.

Indeed the transposition can hit an already named position, an unused fixed point of the block expansion on the complement, or a point of a new block. The fixed point gives $M_\pi$. In a block of size $h$ first name the point hit, then the other $h-1$ points in all orders. Divide by $(h-1)!$ for these orders. The proportion for a particular part of size $l$ is $l/h$, which gives the factor $l$ after multiplying by $h!$. The transposition splices that cycle to the distinguished one. The remaining factors in (6) stay on the right throughout, so the argument needs no general commutation of intersecting subgroups.

The left side of (9) costs at most $\delta L/(U s)$ in the normalization of (7). A collision lowers the transposition length from that of $\pi$ by at most two, so the first sum costs at most $\alpha L/(U s^2)$. For a block of size $h$ the number of ordinary positions increases by $h-1$ relative to $\pi$. The increase of the transposition length is $h-\ell(\rho)\ge h/2$, since splicing merges distinct cycles. The final sum therefore costs at most
$$
                       L\sum_{h\ge2} h C^h U^{h-1}s^{h/2}.                    \tag{10}
$$
Choose $s$ small, then $\alpha$ small and finally $\delta$ small. The three bounds sum to less than $L$, contradicting a maximum above one. This proves (7).

**Completing the induction.** Starting at the empty set, insert a new letter $i$. The ratio $F_{A\cup\{i\}}F_A^{-1}$ is the identity plus the sum over blocks containing $i$. For a part $l$ of $\rho$ containing $i$ use (6) with $l-1$ positions in the distinguished cycle and the other parts as closed cycles. The coefficient is $a^{1-|\rho|}l b_\rho$ by the counting above. The norm of the sum is bounded by (10) with $L=1$. Choose $s$ so small that this is at most $\epsilon<1/2$. This gives invertibility and the bound two for the next inverse ratios. For each branching edge the two operators act by the scalar ratio on its summand, and all subshapes occur under restriction. Summing the logs along any chain proves Lemma 3. The choices allow $s$ to be arbitrarily small at the cost of decreasing $\delta$.

## 5. Limits of marked cycles

We need actual limiting scalars even for a small fixed positive limiting width. Use $m/a\to\mu>0$, $\ell(\nu)=o(a)$, $\nu_i/a\to r_i$, $D=\mu-\sum r_i$, as for the lower shape of Section 2, where $r_i=t_{k+i}$. Use $r_i$ only for positive limits. Assume the coefficients in (4) converge termwise to $b_\rho^\infty$ and write
$$
          B_\infty(P)=\sum_\rho b_\rho^\infty P_\rho,\qquad
              P_\rho=\prod_{l\in\rho}P_l .
$$
Here the coordinates start at $l=2$. We may further decrease the bound on the width in Lemma 3. There is a small solution determined by
$$
  R(x)=\frac{x}{1+\sum_{l\ge2}l\,R(x)^{l-1}\partial_l B_\infty(P)},
                  \qquad P_l=\sum_i R(r_i)^l\quad(l\ge2).                     \tag{11}
$$
For every fixed closed pattern $\pi$ with no singletons the scalar of $a^{-j}M_\pi$ on $[\nu]$, $j$ its size, tends to $\prod_{l\in\pi}P_l$. In particular
$$
       \frac1a\,\partial \log F_\nu\ \longrightarrow\
                       \sum_\rho (\partial b_\rho^\infty)P_\rho               \tag{12}
$$
for any analytic parameter with locally uniform bounds and coefficient convergence. The derivative on the right holds the $P_l$ fixed. Indeed differentiation marks one block in the disjoint expansion. Its contribution is the coefficient derivative times the closed sum on labeled injections, with no extra factorial. The bound (7) justifies summation by choosing $s$ small.

Here are details establishing (11). Multiply $B$ and $B_\infty$ by $\zeta$, $|\zeta|\le2$. In (11) replace $B_\infty$ by $\zeta B_\infty$. Solve for $R(x)/x$ near one, including its value one at zero, for $0\le x\le\delta$. On the sup-norm ball $|R(x)/x-1|\le1/2$, $|P_l|\le C_0 2^l\delta^{l-1}$ and the difference of two $P_l$ has the same bound times $l$ times the sup distance of the quotients. The sum in the denominator is $O(\delta)$ with Lipschitz constant $O(\delta)$. Indeed each selected part contributes a factor bounded by a constant to its size times $\delta^{l-1}$ and the other parts give the same powers. Sum by (4) and $|\rho|-\ell(\rho)\ge|\rho|/2$. Iteration gives the analytic solution, uniformly also on a slightly larger interval for $x$ if necessary.

**Distribution of the removed box.** For a shape $\gamma$ obtained by deleting boundedly many boxes from $\nu$, put a mass $f^{\gamma-\square}/f^\gamma$ at the content of each removable box divided by $a$. Here content means column minus row. The resulting measures converge to
$$
                       \mu^{-1}\left(D\,\delta_0+\sum_i r_i\delta_{r_i}\right). \tag{13}
$$
To check this, let $h=\ell(\gamma)$, $b_i=\gamma_i+h-i$. The mass for row $i$ is
$$
         \frac{b_i}{|\gamma|}\prod_{j\ne i}\left(1-\frac1{b_i-b_j}\right)
$$
by the hook formula, with zero for a forbidden deletion. In a fixed positive tied limiting group, factors from outside tend uniformly to one because there are $o(a)$ and each distance is at least a fixed multiple of $a$. The sum over the group of the internal products is its cardinality, by the coefficient at infinity of $\prod_j(1-1/(t-b_j))$ over that group. The remaining mass accumulates at zero by taking arbitrarily small positive cutoffs avoiding limiting entries. This proves (13).

**Identification of the limits.** On the branch from $\gamma$ to $\gamma-\square$, a pattern with a distinguished letter acts by a scalar when the ordinary set has size $|\gamma|-1$. Indeed (6) commutes with this subgroup by relabeling, and branching is multiplicity free. If the content divided by $a$ tends to $x$, the claimed limit of the normalized scalar with $h$ ordinary letters in the distinguished cycle and closed list $C'$ is
$$
                           R(x)^h\prod_{l\in C'}P_l .                          \tag{14}
$$
When $h=0$ the distinguished letter is fixed. We also claim that $F_{\gamma-\square}/F_\gamma$ tends to $R(x)/x$. All claims allow bounded extra deletions before starting.

To see the equations, divide (9) by $a^j$. At fixed size the collision terms vanish by (7). The transposition sum on the left acts by the box content. Thus if $U(h,C')$ denotes the candidate limit, it must satisfy
$$
 \begin{aligned}
     x U(h,C')={}& U(h+1,C')\\
       &+\zeta\sum_\rho b_\rho^\infty\sum_{l\in\rho}l\,
                        U(h+l,C'\cup(\rho\setminus l)).
 \end{aligned}                                                               \tag{15}
$$
The insertion identity at the end of Section 4 gives the reciprocal of the proposed deletion ratio as one plus
$$
          \zeta\sum_\rho b_\rho^\infty\sum_{l\in\rho} l\,
                                     U(l-1,\rho\setminus l).
$$
These two equations hold for (14) by (11). For a closed pattern select one position in a cycle of size $l\ge2$. Summing its label first and taking normalized trace gives $|\gamma|/a$ times the branching average of the distinguished expression with $l-1$ positions in its cycle, multiplied **inside** that average by the deletion ratio. This follows by restoring $F_{\gamma-\square}F_\gamma^{-1}$ on the right of (6). In the limit (13) gives the required factor $\sum_i R(r_i)^l$ since the point zero contributes nothing.

For rigor these computations determine limits coefficient by coefficient in $\zeta$. At each order first determine the deletion ratio by the insertion identity using strictly lower orders. Then induct on the number of ordinary positions. The empty expression is one. For a closed pattern the branching average uses one fewer ordinary position. For a moving distinguished letter (15) uses one fewer position at the same order and the other terms at strictly lower orders. The vanishing collision terms may have singletons and are bounded by (7) without requiring their limits. The sums at lower orders converge uniformly by (7), (10) and Cauchy's estimate. Convergence in the branching averages is uniform over the boxes in the sense that the error at their actual scaled contents tends uniformly to zero. Otherwise pass to a subsequence of offending boxes with convergent contents, and use the induction just described and continuity of (14). Scaled negative contents tending to zero are evaluated at zero for this purpose. The same argument permits each fixed number of preliminary deletions. Finally the uniform analytic bounds on $|\zeta|\le2$ give convergence at $\zeta=1$. All limiting assertions are locally uniform for analytic coefficient families, by the same proof or compactness on smaller neighborhoods.

## 6. An exact coefficient integral

For outer rank $n$ and inner degree $f$ take $(n,f)=(b,a)$ or $(a,b)$. Use the retained letters $X=(1,x,X_1,\ldots,X_k)$ and write $x=e^{\kappa/a}$, $\kappa=-w$ at the limiting target point. The remaining alphabet is $Y$. Let $p_l=p_l(Y)$. Put
$$
 \begin{aligned}
 H_f(z,X;p)&=\sum_{l\ge1}\frac{z^l}{l}\sum_{j=0}^f
          h_{f-j}(X^l)\,[t^j]\exp\left(\sum_{i\ge1}p_{il}t^i/i\right),\\
 C_X(Y)&=\prod_{X'\in X,\ Y'\in Y}(1-Y'/X') .
 \end{aligned}                                                              \tag{16}
$$
The exponential of $H_f$ is the generating series for outer symmetric powers. The coefficient of $z^n$ in
$$
             [s_\nu(Y)]\, C_X(Y)e^{H_f(z,X;p)}
$$
still requires multiplication by $\prod_{i<j}(1-X_j'/X_i')$ on the ordered retained letters and extraction of $x^{\lambda_2}\prod_i X_i^{\lambda_{i+2}}$. This is the Weyl formula with the first degree forced by homogeneity.

Set $p_1=y$ temporarily, and split
$$
 H_f=H_f^0(y)+\sum_\rho h_{\rho,f}(y)p_\rho,\qquad
          H_f^0(y)=H_f(z,X;y,0,0,\ldots).
$$
Only parts at least two occur in the sum. Use the positive measure $d\Gamma_m(t)=e^{-t}t^m\,dt/m!$ on $t>0$. With $u=t/a$ put
$$
 \begin{aligned}
    B_f &= \sum_\rho h_{\rho,f}(y)(y/t)^{|\rho|}p_\rho,
       &b_{\rho,f}&=a^{-1} h_{\rho,f}(y)(y/u)^{|\rho|},\\
    C_f'&=\exp\left(-\sum_{l\ge2}\frac{p_l(X^{-1})}l
                                              (y/t)^l p_l\right).
 \end{aligned}
$$
The exact lower coefficient is
$$
       f^\nu [y^m]\int
            e^{H_f^0(y)-y p_1(X^{-1})}\,
                     \mathcal{P}_\nu(e^{B_f} C_f')\,d\Gamma_m(t).              \tag{17}
$$
Indeed for a monomial $p_\rho$ of degree $j\le m$ with no ones, $\mathcal{P}_\nu$ supplies $(m)_{\downarrow j}\chi^\nu(\rho,1^{m-j})/f^\nu$. Integrating $t^{-j}$ cancels the falling factorial. The extra $y^j$ restores the degree before extracting $y^m$. Higher degrees vanish. All identities hold termwise before analytic evaluation.

**Uniform coefficient bounds.** Take parameters at the radii of Section 2 with $X_i=x_i$ on retained small rows, $y=y_0$, $u=u_0$ and real $\kappa=-w$. We also allow the corresponding source parameters from (3) with interval $[0,R]$ and count one in place of $[0,1]$ and count $R$. This uses the same proof, with $v\le R/2$. Below we use $f/a\to L$ equal to the appropriate interval length. On nearby radii the pure product has a fixed gap from its pole, the sum of the secondary radii is bounded and each stays below $1-c$. These conditions apply to all phases. For the pure product the pole condition is $|z|\max(1,|x|^f)<1-c$.

The coefficient sum $\sum_{|\rho|=j}|h_{\rho,f}(y)|$ is at most $a C^j$ for $j\ge2$. In (16) a term of positive remaining degree $j$ uses $l\le j$. The two leading letters cost at most $C^l a$ by geometric counting and the remaining choices sum to a bounded product of geometric series. With $l=1$ sum the singleton terms by $e^{|y|}$. With $l\ge2$ the power-sum coefficients of each $h_i$ sum to one. This proves the bound. For $t\ge c_1 m$ with any fixed $c_1>0$, $|y|/u$ is bounded independently of $k$ and (4) holds. All estimates hold also when varying any two secondary letters on small fixed absolute discs, keeping the sum bounded and the pole gap. In particular no inverse smallest radius occurs in the estimates for $B_f$.

When $g=b-a=o(a)$ the difference of the two $b_{\rho,f}$ at identical letters is bounded in the same norm by $(g/a)C^j$. For a single increase in $f$, the difference of the complete functions omits the letter one. Fix the exponent of the second letter from the total and sum the remaining geometric series, giving $C^l$ instead of $C^l a$. The zero convention at negative degree permits the same statement at the cap. The pure difference is $O(g)$ by the pole gap. For the latter, the retained secondary powers at $l$th powers are summed geometrically, and the factor from the second letter times $|z|^l$ is bounded by $(1-c)^l$.

## 7. The crossing factors and the ends of the integral

The inverse letters in (17) can be large even when $k$ is fixed. We separate the estimates that depend on them from those that determine the width permitted by Lemma 3.

**A majorant.** For $t\ge c_1 m$ write the amplitude
$$
                  E_f=e^{-y p_1(X^{-1})}
                              \mathcal{P}_\nu(e^{B_f} C_f')/F_\nu ,
                       \qquad F_\nu=\mathcal{P}_\nu(e^{B_f}).
$$
For each fixed retained list this is locally bounded, uniformly also on the full phase tori at nearby radii. Indeed rewrite $C_f'$ as the product of the elementary factors $C_X((y/t)Y)$ and $\exp((y/t)p_1(X^{-1})p_1(Y))$. Multiplying by $e_j(Y)$ removes a vertical strip, and $p_1(Y)$ removes one box at a time. The ratio $F_\xi/F_\nu$ on any resulting subshape costs at most $2^{|\nu|-|\xi|}$. The sum of the ratios $d_\xi/d_\gamma$ after a single-box removal is $|\gamma|$. For all vertical strips we have
$$
    \sum_{j\ge0} z'^j\sum_{\gamma/\xi\ \text{vertical},\ |\gamma|-|\xi|=j}
                     d_\xi/d_\gamma
               \ \le\ \prod_i (1-z'\gamma_i')^{-1}                         \tag{18}
$$
coefficientwise, by [the elementary strip bound after transposition](../short-suffix/Dual.md#2-a-single-inverse-factor). Here $\gamma'$ is the transpose. For $z'=C_k/a$ the right side is bounded since $\ell(\nu)=o(a)$ and $|\nu|=O(a)$. This works at any fixed multiple of that radius. Thus tails in the total crossing degree are uniformly summable with any fixed exponential weight. All constants here may depend on $k$.

**Limit of the amplitude.** Expand $C_f'$ in powers of $y/t$ at fixed crossing degree. Each monomial in the power sums marks a closed pattern in (6) upon multiplication by $e^{B_f}$ and application of $\mathcal{P}_\nu$, divided by $F_\nu$. This follows by the same labeling count as for (12). By Section 5, if the limiting $P_l$ satisfy $(y/u)^l P_l=\sum_{i>k}x_i^l$ at the positive parameters, then
$$
    E_f\ \longrightarrow\
              \prod_{X'\in X_\infty}\left(e^{-d_0/X'}
                             \prod_{i>k}(1-x_i/X')\right),\qquad
               X_\infty=(1,1,x_1,\ldots,x_k),                              \tag{19}
$$
where for each retained letter the product over omitted letters is taken inside the outer product. Indeed the exponential in $C_f'$ starts in degree two and the outside singleton term supplies $y_0=d_0+\sum_{i>k}x_i$. The finite separation $x_k>x_{k+1}$ and summability give strict positivity, using just the two unit letters when $k=0$. The hypothesis of this calculation will be verified in Section 8. The majorant gives convergence on a small complex neighborhood as well, by convergence degree by degree. The explicit positive value in (19) is asserted at the limiting real point.

**The gamma tails.** We give details to avoid imposing a lower bound on $\mu$ uniformly in $k$. Let $m/a=\mu_a$ and $|y|\asymp\mu_a$. At the ends $t<c_1m$ and $t>c_2m$ we claim an absolute bound on the integral in (17), before extraction and without $f^\nu$, of
$$
                    C_k\exp(H_f^0(|y|;\text{real radii})-c m) .               \tag{20}
$$
Here $c$ may be taken as large as any prescribed fixed constant by first choosing $c_1$ small, $c_2$ large and the permitted width small. The choices use bounds on $|y|/\mu_a$, the pole gap, the sum and maximum of the secondary radii, and an upper bound on $\mu_a$. They are independent of the smallest secondary radius.

Evaluate the homogeneous terms of $e^{B_f} C_f'$ first at $t=m$. For the part from $e^{B_f}$ in degree $h$, the absolute bound on any subshape is given by
$$
                 [v'^h]\exp\left(a\sum_{l\ge2}(C\mu_a v')^l\right) .         \tag{21}
$$
Indeed at most $m^h$ injections are used and $|y|/m\le C/a$. Through degree $m$ the total costs $e^{C' m}$ by testing a small fixed radius. If $h\ge m/4$ the total can be made $\le e^{-C''m}$ for any fixed $C''$. For sufficiently small $\mu_a$ test $v'=c_3/\sqrt{\mu_a}$. For the remaining $\mu_a$ bounded below, the average on the $h$ selected labels is a fixed-point-free class average, so (5) gives the saving for sufficiently small width. This is uniform in the subshape. For $C_f'$ use the absolute vertical-strip and single-box sums as in (18) without any ratio of $F$'s. Their total is bounded by $C_k$ even with an arbitrary fixed exponential weight in the degree, so degree at least $m/4$ gives the same saving, with a $k$-dependent prefactor.

For total degree $j$ the remaining multiplier on integrating over a set $I$ of $t$ values is
$$
     \int_I (m/t)^j d\Gamma_m(t)
           =m^j(m-j)!/m!\ \Gamma_{m-j}(I)\le e^m\Gamma_{m-j}(I).
$$
For $j\ge m/2$ use the previous saving. For $j<m/2$ the two gamma tails cost $e^{-C''m}$ with arbitrarily large exponent by the choices of $c_1,c_2$, using the exponential moment $(1-s)^{-(m-j+1)}$ for $s<1$. This proves (20). On the retained interval (4) now has a fixed constant, so Lemma 3 can be applied by choosing $k$ sufficiently large when the list is infinite.

## 8. The stationary point including the omitted rows

We use this section for the target, and for the source when $b/a\to1$. Thus $f/a\to1$, $n/a\to R$. Work in the log variables for $z,X_i,y,u$ and the spatial variable $\kappa=a\log x$. Write
$$
 \begin{aligned}
  \mathcal{H}(p)&=\int_0^1\sum_{l\ge1}
       \frac{(ze^{s\kappa})^l}{l}
       \prod_{i\le k}(1-X_i^l)^{-1}
                           \exp\left(\sum_{j\ge1}p_{lj}/j\right)ds ,\\
  \mathcal{H}^0(y)&=\mathcal{H}(y,0,0,\ldots).
 \end{aligned}                                                              \tag{22}
$$
In the first line $p_1=y$. Then $H_f^0/a\to\mathcal{H}^0$ and $h_{\rho,f}/a$ converges to the coefficient of $p_\rho$ in (22). For fixed remaining degree these are Riemann sums over the second exponent divided by $a$, with at most a fixed offset in the cap for each fixed secondary list of exponents. The omitted tails of the geometric and exponential series are uniformly summable. The convergence holds locally with derivatives. The limiting $B_\infty(P)$ of (4) in this application is $\mathcal{H}(p)-\mathcal{H}^0(y)$ with $p_l=(y/u)^l P_l$ for $l\ge2$.

At the parameters in Section 2 with $u=u_0,y=y_0$ we claim that (11) gives
$$
                         R(t_i)=A x_i\quad (i>k).                              \tag{23}
$$
Here $R(\cdot)$ is the function in (11), distinct from the aspect ratio $R$. Substitute these values for the positive omitted limits. Since $y_0/u_0=1/A$, we have $p_l=\sum_{i>k}x_i^l$ for $l\ge2$. The exponential in (22) then restores exactly the omitted factors of $C_l$, including $e^{d_0}$ when $l=1$. At these values,
$$
              \partial_{p_j}\mathcal{H}=\frac1j\sum_{l\mid j} A_l .
$$
Thus $\partial_{p_1}\mathcal{H}=A$, and
$$
       A x_i+\sum_{j\ge2}j(A x_i)^j\partial_j B_\infty
             =\sum_{j\ge1}x_i^j\sum_{l\mid j} A_l=t_i .
$$
This is (11) on the omitted list and $Ax_i/t_i=1+O(x_i)$ uniformly. The contraction proof of (11) applies on just the list as well, so (23) follows. This proves the assumption for (19).

**Gradient.** Define the finite exponent before the retained Weyl shifts by
$$
   \Phi=H_f^0+\log F_\nu-n\log z-\lambda_2\kappa/a
        -\sum_{i\le k}\lambda_{i+2}\log X_i-m\log y
                               +m\log u-a u.                                 \tag{24}
$$
From (12), derivatives of the first two terms divided by $a$ at the indicated parameters converge to the derivatives of (22) with the $P_l$ held fixed. In $z,\kappa,X_i$ these give exactly (3). The derivative in $\log y$ is
$$
            y_0 A+\sum_{j\ge2} j p_j\partial_{p_j}\mathcal{H}
              =u_0+\sum_{i>k}(t_i-A x_i)=\mu .
$$
The derivative in $\log u$ is the negative of the sum after $y_0 A$, and the term $m\log u-au$ cancels it after normalization. Thus $\nabla\Phi/a\to0$ there. The same limit calculations hold locally for derivatives of the normalized log correction by (12).

**Curvature and uniformity in the cutoff.** For any fixed small $\epsilon_1>0$ we may require $|\log F_\nu|\le\epsilon_1 m$ throughout fixed neighborhoods of the parameters including all phases with $c_1 m\le t\le c_2 m$. Apply Lemma 3 taking $k$ large enough or using width $o(a)$ after the last positive limit. For $\kappa$ on the complex angular strip it is the real part that is bounded. In the log variables the second differential of $\log F_\nu$ in a real direction $h$ is bounded in modulus by
$$
      C\epsilon_1 m\left(h_z^2+h_\kappa^2+h_y^2+h_u^2+
                                      \sum_{i\le k} x_i h_i^2\right).         \tag{25}
$$
Use Cauchy's estimate in fixed discs in the four main coordinates, and in absolute rather than log discs in any one or two $X_i$ by Section 6. This gives a factor $O(x_i)$ for a single log index and $O(x_i x_j)$ for two distinct ones. Use $\sum_i x_i\le C$. All these radii and constants are independent of $k$. The derivative in $\log u$ is bounded by $C\epsilon_1 m$ on the same region, with the usual slightly larger initial neighborhoods.

The second differential of $H_f^0/a$ on the real locus, in the phase variables before multiplication by $\mathrm i$, is bounded below by
$$
             c\left(h_z^2+h_\kappa^2+\mu h_y^2+\sum_{i\le k}x_i h_i^2\right).
$$
Keep the degree-one count terms with zero or one secondary letter or one singleton $y$, and let the second exponent range from zero to $\lfloor a/2\rfloor$. The mean square of $h_z+j h_\kappa/a$ controls both entries, and its translates by $h_i$ and $h_y$ then give the other squares by the bounded total weight. The $\log u$ diagonal from (24) is $-a u$, comparable in magnitude to $m$. Thus (25) with small $\epsilon_1$ gives a positive phase block of the real log Hessian and a strictly negative remaining diagonal. This suffices for nonsingularity by the Schur complement, also with mixed derivatives. The constants in choosing $\epsilon_1$ are independent of $k$. After fixing $k$, all the parameters in these lower bounds are positive constants. The inverse function theorem, or a contraction using the limiting derivative at the center, now yields a unique nearby real stationary point tending to the stated parameters. The bounded linear shifts used below preserve this conclusion.

## 9. Relative inversion, including ties

Write $h=k+3$ for the number of angular variables and $e=\binom{k}{2}$. Absorb the following linear shifts into the exponent,
$$
        \Phi^\sharp=\Phi+\frac{1+e}{2a}\kappa-\sum_{i\le k}(k-i)\log X_i .
$$
Use centered coordinates
$$
       \widetilde z=z x^{f/2},\qquad
       \widetilde X_i=X_i x^{-1/2},\qquad \widetilde y=y x^{-1/2}.
$$
They leave the angular Jacobian in the scaled variables unchanged. By homogeneity the retained leading letters in this chart are $x^{-1/2},x^{1/2}$. The nonlinear part of $\Phi^\sharp$ is even in $\kappa$ and symmetric in the $\widetilde X_i$, since these changes of chart preserve every term of (16) with the accompanying powers of $y/u$. The coefficient of $\kappa$ in the linear part is $(\lambda_1-\lambda_2+1)/(2a)$ by total degree. The remaining alternant and amplitude are
$$
 \begin{aligned}
     V&=-2\sinh(\kappa/(2a))\prod_{i<j}(\widetilde X_i-\widetilde X_j),\\
     L_f&=u E_f\prod_i(1-X_i)(1-X_i/x).
 \end{aligned}                                                               \tag{26}
$$
Indeed $1-x=-2 x^{1/2}\sinh(\kappa/(2a))$ and the secondary Vandermonde supplies $x^{e/2}$. The factor $u$ arises from $du=u\,d\log u$.

Let $P_\ast$ denote the stationary point of $\Phi^\sharp$. Write $H$ for the Hessian of $\Phi^\sharp/a$ there in centered log coordinates including $\kappa$, with last coordinate $\log u$, and let $J=\operatorname{diag}(\mathrm i,\ldots,\mathrm i,1)$. Then, for the target and also for the source if $b/a\to1$,
$$
 [s_\lambda]h_n[h_f]\ \sim\
    \frac{f^\nu a^m}{(2\pi)^h m!}
          \left(\frac{2\pi}{a}\right)^{(h+1)/2}
     \frac{e^{\Phi^\sharp(P_\ast)} V(P_\ast)L_f(P_\ast)}
          {\sqrt{\det(-J H J)}} .                                             \tag{27}
$$
The determinant is real positive. The angular block of $-JHJ$ is positive definite, the remaining diagonal is positive and the mixed entries are imaginary. Its Schur complement is positive. By (19) the amplitude has positive limit. The remaining factors are positive for all sufficiently large parameters as shown below.

**Localization.** Work first in the chart with leading letter one. Take angular coordinates $\theta_z,\theta_i,\theta_y$ in $[-\pi,\pi]$ and $\phi=a\arg x$ with principal argument. The drop in the real part of $H_f^0$ from its zero-phase value is at least
$$
 c a\left(\theta_z^2+\min(1,\phi^2)+
                    \sum_i x_i\theta_i^2+\mu\theta_y^2\right).                \tag{28}
$$
All coefficients are nonnegative. Keep the modes used after (25). On consecutive indices $j=0,\ldots,\lfloor a/2\rfloor$ the mean squared chord of the phases $\theta_z+j\phi/a$ controls $\min(1,\phi^2)$ by the geometric sum for large $|\phi|$, by compactness of its limiting integral for bounded $|\phi|$ away from zero and by the variance of $j/a$ near zero. For $|\phi|\le1$ the triangle inequality then controls the chord of $\theta_z$ too. Applying the triangle inequality to the translates by $\theta_i,\theta_y$ and summing with their weights gives (28).

For $|\phi|\le1$ the real change of $\log F_\nu$ at fixed $u$ has zero linear term at zero phases and is bounded using (25) along the phase segment. For larger $|\phi|$ use the absolute log bound. These costs absorb into (28) by the choice of $\epsilon_1$. On the retained gamma interval the real exponent at zero phase decreases by at least $c m|\log(u/u_\ast)|^2$ from its stationary point, by (25) and the gamma term. The crossing amplitude is bounded for fixed $k$ and the retained Weyl factors are bounded. At either end (20) suffices since the loss from evaluating $m\log u-au$ at $u_\ast\asymp m/a$ instead of its maximum is $O(m)$ with uniform constant, and $\log F_\nu=O(\epsilon_1 m)$. This justifies extending only the local calculation to the Gaussian limit. For fixed $k$ even the smallest retained radius and $\mu$ are fixed positive numbers when present.

**Division at equal limiting parameters.** At a tie $v=R/2$ the limiting $\kappa$ is zero. Subtract the derivative equations at the stationary point and its reflection in the centered chart. By the even nonlinear part, $\kappa_\ast$ is negative and
$$
           -\kappa_\ast=\frac{\lambda_1-\lambda_2+1}{2a^2 H_0},
$$
where $H_0$ is the average second derivative of the normalized nonlinear part along that reflection segment. It has a strictly positive limit. For $v<R/2$, $\kappa$ has strictly negative limit. Within each group of equal limiting secondary parameters the identical transposition calculation gives
$$
       \log(\widetilde X_{i,\ast}/\widetilde X_{j,\ast})
          =\frac{\lambda_{i+2}-\lambda_{j+2}+j-i}{a H_{ij}}\qquad(i<j),
$$
where $H_{ij}$ averages the normalized Hessian on the vector $(e_i-e_j)/\sqrt2$ along the transposition segment. The limits are strictly positive. The distinct limiting secondary radii are strictly ordered by (3). Thus $V(P_\ast)>0$ with at most polynomial loss.

For detail on relative errors use centered coordinates in a fixed ball near the limiting stationary point. Rescale displacements by $J/\sqrt a$. For a variable complex center $P$ near this limit subtract the linear Taylor polynomial of the exponent at $P$ before exponentiating. On the ball of scaled radius $a^{1/16}$ the Gaussian approximation to the integral with amplitude $a V L_f$ is
$$
       \frac{(2\pi)^{(h+1)/2} a V(P)L_f(P)}
                          {\sqrt{\det(-J H(P) J)}}+O(a^{-1/2}).
$$
Indeed the third derivative bound for the normalized exponent gives error $O(\|t\|^3/\sqrt a)$ at scaled displacement $t$, with uniform Gaussian domination. The amplitudes and fixed derivatives are bounded on smaller neighborhoods by Section 7 and (26). The square root uses its positive value at the real point. The discarded annulus at the actual center is exponentially small in $a^{1/8}$ by (28) and the gamma bound.

The error is holomorphic and alternates under permutations within tied groups and, at a leading tie, under reflection of $\kappa$. The linear part of the exponent was removed, the ball is invariant and $L_f$ is symmetric. Divide by the product of the tied log differences and by $\kappa$ at a leading tie. The quotient retains the uniform error bound on a smaller ball. Indeed it has removable singularities on all the hyperplanes, and on a small complex circle in a direction separating them all, every divisor has modulus bounded below. Apply the maximum principle, using centers sufficiently close to the limiting point. The product of these divisors is comparable in modulus to $a V(P_\ast)$ there at the stationary point. This proves relative convergence. Finally $d\arg x$ supplies $1/a$ in the scaled angular chart and the gamma substitution supplies $a^{m+1}/m!$. These factors and (17) give (27).

## 10. Bounded and sublinear gaps

Suppose $g=b-a=o(a)$. We claim
$$
             \log(S/T)=g(\log z+G(ze^{-w}))+o(g).                             \tag{29}
$$
In this section $z,w$ on the right are the limiting target parameters. Use the two stationary points in the chart with leading letter one. At identical parameters the changed terms of the exponent in (24), including the shift to $\Phi^\sharp$, are precisely
$$
        g\log z,\qquad H_b^0-H_a^0,\qquad
                         \log F_\nu^{\,b}-\log F_\nu^{\,a},                    \tag{30}
$$
where the superscripts identify inner degree. On a fixed complex neighborhood their sizes and first derivatives are $O(g)$. For the last assertion interpolate the coefficients of $B_f$ linearly between the endpoints. Differentiate the log using the marked closed sums of Section 5 at each point. The coefficient differences are bounded by $(g/a)C^j$ in degree $j$, so (7) and $e(\pi)\ge j/2$ give a summable bound for the derivative divided by $g$. Cauchy's estimate gives the first derivatives in the common parameters. The logarithms use continuation from zero and are real at real radii. Consequently the stationary points differ by $O(g/a)$ by the common nonsingular limiting Hessian. Testing the source at the target point changes its critical value by $O(g^2/a)=o(g)$.

**One added degree.** In (16), changing $f$ by one at fixed letters replaces each $h_{f-j}$ in the increment by the complete function at the higher index with the unit letter omitted. At any fixed remaining degree the second exponent divided by $a$ tends to one after fixing secondary exponents. Thus the per-degree limit of the difference of (16) is
$$
        \mathcal{L}(p)=\sum_{l\ge1}
               \frac{(ze^{-w})^l}{l}\prod_{i\le k}(1-x_i^l)^{-1}
                          \exp\left(\sum_{j\ge1}p_{lj}/j\right).
$$
This applies to the singleton part and coefficientwise to the other power sums, uniformly over the $g$ steps by Section 6. For the change of the log correction in (30), the interpolated coefficients have the same limits at every interpolation parameter. The derivative formula (12), now applied to the differences scaled by $a/g$, therefore adds to the singleton difference exactly the terms of $\mathcal{L}$ in the other power sums at $(y_0/u_0)^l P_l=\sum_{i>k} x_i^l$. The summable bound just proved permits termwise passage to the limit. The last two differences in (30) together divided by $g$ tend to $G(ze^{-w})$.

The two amplitudes in (27) have the same positive limit. The Hessians have the same limit by (12), and the alternants have ratio tending to one by the two curvature formulas of Section 9. In particular the shifted integer differences in those formulas are identical even for equal parts. This proves (29).

**Strict sign.** The function $G$ can be written
$$
             G(u)=\sum_{\alpha}-\log(1-u x^\alpha)+B_0 u,
                \qquad B_0=(e^{d_0}-1)\prod_i(1-x_i)^{-1}.                   \tag{31}
$$
The sum runs over finitely supported nonnegative lists, including zero. It converges for $0<u<1$. Besides the unit term there is a nonzero contribution by the hypotheses of Theorem 2. Write $G(u)=-\log(1-u)+G_1(u)$. The [interval argument at the square](../large-leading-rows/Interval.md#3-a-strict-derivative-at-the-square) permits the linear term as well. For clarity let $A'=e^{-w}<1$. From (3) at $R=1$,
$$
         G_1(z)-G_1(A'z)=\log\frac{1-z}{A'(1-A'z)}>0.
$$
In particular $z<1/(1+A')$. Since $G_1(A'z)\le A'G_1(z)$,
$$
 \log z+G(A'z)\le
      \frac{(1-A')\log z+A'\log((1-z)/A')-\log(1-A'z)}{1-A'}<0 .
$$
The last step is strict weighted arithmetic-geometric mean. For $w=0$ let $h_0=z/(1-z)<1$. We have $G_1(z)\le z G_1'(z)=1-h_0$, giving $\log z+G(z)\le\log h_0+1-h_0<0$. This establishes (2) and decay for divergent sublinear gaps.

## 11. A positive limiting relative gap

Now $R>1$. Keep $w,x_i,d_0$ from the target. Write
$$
         U(L,N)=\min_{0<z'<1}
                  \left(\int_0^L G(z'e^{-ws})\,ds-N\log z'\right).
$$
Then
$$
                           U(1,R)>U(R,1).                                     \tag{32}
$$
We detail the extension of [the interval comparison](../large-leading-rows/Interval.md) to (31). Multiply the arguments of the nonunit terms by $\tau\in[0,1]$, including a factor $\tau$ on the linear term. Both minimizers $z_T,z_S$ are unique and interior by the count equations, and at $\tau=0$ the minima agree. For $w>0$ put $A'=e^{-w}$, $B'=e^{-wR}$, $K=(1-B')/(1-A')$. At $\tau=0$ the two radii are $(1-B')/(1-A'B')$ and $(1-A')/(1-A'B')$. Equality of the minima follows by differentiating in $R$ using $1-B'z_S=z_T$ and equality at one. At $w=0$ use continuity, with $K=R$.

For $\tau>0$ one has $z_T>K z_S$. For $w>0$ each logarithmic term of weight $x'$ in (31) contributes
$$
       s'=\log\frac{1-A'z_T x'}{1-z_T x'}
$$
to $w$ times the target count. At $z_T/K$ its contribution to $w$ times the source count is $F(s')$, where
$$
    F(s)=-\log\left(1-\frac{1-e^{-s}}{1+C(1-e^{-s})}\right),\qquad
                        C=\frac{A'-B'}{(1-A')(1-B')}.
$$
One has $F(0)=0$, $F'(s)=1/((1+C(1-e^{-s}))(1+C(e^s-1)))$, and $F(wR)=w$. Thus $F$ is strictly concave and strictly subadditive on positive inputs. A linear term contributes the same amount to both scaled counts at these trial radii, exceeding $F$ of its contribution when positive. Summation gives a trial source count greater than one. At $w=0$ use contributions $s'=z_T x'/(1-z_T x')$ and $F(s)=s/(1+(1-1/R)s)$, with $F(R)=1$. This proves the strict radius comparison in both cases.

Differentiate the two minimized values in $\log\tau$. This gives the nonunit counts. Termwise the target counts are strictly larger because
$$
        z_T^l\int_0^1 e^{-lws}\,ds>
                         z_S^l\int_0^R e^{-lws}\,ds\qquad(l\ge1).
$$
Indeed the ratio of the longer to shorter integral is at most $K$. Summability and the pole gap justify these derivatives. This proves (32) by continuity at zero.

**Applying the strict margin.** Put $\Delta=U(1,R)-U(R,1)>0$. We explain why an arbitrarily small bound on the log correction suffices here even when the list of positive limits is infinite. Use the target stationary point for the lower bound (27). For the source take the same limiting spatial and singleton radii and the count minimizer of $U(R,1)$, using absolute values in (17). The pole gaps and the bounds required in Sections 6 and 7 hold for both choices uniformly in $k$. Define
$$
          G_k(u)=\sum_{l\ge1}\frac{u^l}l
                   \exp(\mathbf1_{l=1}y_0)\prod_{i\le k}(1-x_i^l)^{-1}.
$$
At fixed $k$, $H_f^0/a$ has the corresponding interval limit with $G_k$ in each case. If the list is finite $G_k=G$ for the full list. Otherwise $G_k\to G$ uniformly on the required compact intervals.

The factor $f^\nu$ and the price terms for the second, secondary and singleton degrees cancel on the log scale after dividing by $a$ and passing to the limit at fixed $k$. We may use limiting radii in these price terms since $k$ is fixed. The source gamma integral has total mass one. In the target (27) the normalized gamma density at $u_0$ has log divided by $a$ tending to
$$
                  -\mu\big(u_0/\mu-1-\log(u_0/\mu)\big)
$$
by Stirling. This is zero for the full finite list. In the infinite case it tends to zero as $k$ increases, since $t_i=A x_i+O(x_i^2)$ and hence $u_0/\mu\to1$. For either coefficient the retained gamma interval incurs at most $\epsilon_1 m$ in absolute log correction, and (20) suffices for the rest of the source. The remaining factors cost at most $o(a)$ in log at each fixed $k$, using (19) and (27) on the target.

Choose $\epsilon_1$ small in terms of $\Delta$ and the upper bound for $m/a$, then choose $k$ sufficiently large with strict separation in the infinite case. For the finite list the lower width is $o(a)$ and permits any such $\epsilon_1$. The preceding bounds give $\limsup a^{-1}\log(S/T)\le-\Delta/2$, with $\log 0=-\infty$. This proves Theorem 2 and completes the proof of (1).

**Scope.** The height restriction is used in (13) and (18). Columns of length comparable to $a$ may change both calculations. The argument does not cover the full range $\lambda_2=o(a^2)$ at sublinear heights. The constants in (1) cannot be obtained by letting $\delta$ tend to zero in this argument.

**A consequence for the first row.** In (1) we can replace the hypothesis on $\lambda_2$ by $ab-\lambda_1\ge\delta a^2$, adjusting the constants. Indeed in any sequence of counterexamples of height $o(a)$, [the absolute deviation bound at index three](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives $\sum_{i=3}^b|\lambda_i-c|=O(a^{3/2})$ for some $c\ge0$. The padded zeros give $bc=O(a^{3/2})$. Thus $ab-\lambda_1=\lambda_2+O(a^{3/2})=o(a^2)$ by (1). The same sequence argument as in Section 1 supplies the uniform constants. This holds even for $b/a$ unbounded.
