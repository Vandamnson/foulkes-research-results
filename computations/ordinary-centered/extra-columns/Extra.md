# Extra boxes beyond fixed columns in ordinary Foulkes multiplicities

Research draft of 21 December 2026, in characteristic zero. The proof and earlier inputs await independent mathematical review.

## 1. The comparison

Let $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$, and write $h_i=\nu'_i$ for the heights below the first two rows, padding by zeros. Use $h$ with a plethysm argument for a complete homogeneous symmetric function. Logarithms are natural and $x_+=\max(x,0)$. Put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                 t_d=\sum_{i>d}h_i=\sum_{i\ge3}(\lambda_i-d)_+ .
$$

**Theorem 1.** For each fixed positive integer $d$ there are $\epsilon_d>0$ and $a_d$ such that for every $b\ge a\ge a_d$,
$$
               \boxed{\qquad t_d\le \epsilon_d\max\{\sqrt B,a/\log a\}
                                        \quad\Longrightarrow\quad S\le T .\qquad} \tag{1}
$$
There is no condition on the lengths of the first $d$ columns, the number of additional columns or the distribution of the $t_d$ boxes. In particular the uniform allowance $\epsilon_d a/\log a$ works at every second row. The constants and onset are implicit. The unrestricted ordinary conjecture remains open.

[Fixed columns](../fixed-columns/Fixed.md), denoted F, treated $t_d=0$. [Beyond two columns](../deficit-strips/Strips.md), denoted D, gave the uniform allowance for $d=2$ and an extension to even $d$ under a bound on the total number of missing boxes in the first $d$ columns. Here we keep just the columns of intermediate height as positive letters in the fixed-dimensional estimate. We will need a lower bound on the number of times each such letter occurs alone. This is what permits exchanging it for an extra letter without losing control of the signs.

**Example.** Take $a$ divisible by four, $b=a+1$, $v=\lfloor a/(\log a)^2\rfloor$ and $B=\lfloor a^2/(\log a)^2\rfloor$. Use the tail
$$
                           \nu=(4+v,4^{3a/4-1}).
$$
The first four columns omit $a-8$ boxes in total relative to height $a-2$. Both their lengths and the number of additional columns tend to infinity. Theorem 2 below gives a strict gain eventually.

For the more precise result assume $\ell(\lambda)\le a$, since otherwise $S=0$ by Pieri. For $a<n\le b$ and $j$ odd with $1\le j\le d$, write
$$
 \begin{gathered}
 \mu_j=(h_{j+1},h_{j+2},\ldots),\quad
 \beta_j(n)=(n-2-h_j,\ldots,n-2-h_1),\\
 R_j(n)=n-|\mu_j|-|\beta_j(n)|,\qquad N(\rho)=\sum_i(i-1)\rho_i,\\
 H_j(n)=j+N(\mu_j)+N(\beta_j(n))+
                      \binom{R_j(n)_+}2+{\bf1}_{j=1}(n-2-h_1),\\
 H_\ast=\max\big(\{H_1(a+1)\}\cup\{H_j(b):3\le j\le d,\ j\ {\rm odd}\}\big).
 \end{gathered}                                                               \tag{2}
$$
All columns, including those beyond $d$, occur in $\mu_j$.

**Theorem 2.** Fix $d$ and positive constants $\xi,C$. Suppose along a sequence that
$$
   \begin{gathered}
     a\to\infty,\qquad 0<b-a=o(a),\qquad \ell(\lambda)\le a,\qquad p\ge\xi a,\\
                   a/(C\log a)\le M=\sqrt B=o(a),\qquad t_d=o(M).
   \end{gathered}                                                              \tag{3}
$$
Eventually
$$
             T\ge S,\qquad T>S\ \Longleftrightarrow\ B\ge H_\ast,\qquad
                              T-S=1\ \text{if }B=H_\ast .                       \tag{4}
$$

**Deduction of Theorem 1.** If (1) fails, choose failures with $a\to\infty$ and $t_d=o(\max\{M,a/\log a\})$. By the [fixed relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) estimates, $0<b-a=o(a)$ and $M=o(a)$, so $t_d=o(a)$. The [two-box comparison](../slot-complex/Slots.md#1-main-result) permits assuming $p\ge a$. Since $\lambda_3\le d+t_d=o(a)$ the [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) forces $M\ge a/(10^4\log a)$ eventually. Now $t_d=o(M)$, giving (3), contradicting Theorem 2. The earlier asymptotic comparisons are used only in this deduction.

## 2. Separating the columns

Assume (3). Write $P(n,f)$ for the ordinary multiplicity at $(nf-B-p,B,\nu)$ on $n$ sites of degree $f$. Use the exact steps
$$
           T-S=\sum_{n=a+1}^b \big(P(n,f)-P(n-1,f+1)\big),\qquad f=a+b-n .      \tag{5}
$$
Call these two orientations new and old. First rows are legal since $nf\ge ab$, $B=o(a^2)$ and $p=O_d(a)$. We work along arbitrary sequences of steps, passing to subsequences. First consider the interior, where for some fixed $\delta>0$,
$$
                          \max_{j\le d,\ j\ {\rm odd}} R_j(n)
                                           \le(\sqrt2-\delta)M .              \tag{6}
$$
Use subsequences on which $h_i/M$ and $(n-2-h_i)/M$ have extended limits for $i\le d$. Let $s$ count the first $d$ columns for which $h_i/M$ has positive limit, and $c$ those for which $(n-2-h_i)/M\to0$. These are initial segments with $0\le c\le s\le d$. We have $h_1\gtrsim a$, so $s\ge1$.

Use three alphabets $X,Y,Z$ with target shapes
$$
 \begin{array}{c|c|c}
        &\text{shape}&\text{number of letters}\\ \hline
  X&\alpha=(h_{c+1},\ldots,h_s)&s-c\\
  Y&\beta=(n-2-h_c,\ldots,n-2-h_1)&c\\
  Z&\tau=(h_{s+1},h_{s+2},\ldots)&\ell(\tau).
 \end{array}                                                                   \tag{7}
$$
Empty blocks are allowed. Thus $|\beta|+|\tau|=o(M)$ and every entry of $\alpha$ is between $\kappa M$ and $n-\kappa M$ for some fixed $\kappa>0$. We use these same alphabets on the old side, decreasing $\beta$ by $(1^c)$.

**Exact extraction.** Set $m=f-c+1$, $e=c\bmod2$, $A_l=1+q+\cdots+q^{l-1}$. For nonnegative $i,j,h$ use
$$
               V_{ijh}=\bigwedge^i X\otimes\bigwedge^j Y\otimes\bigwedge^h Z,
                 \qquad l_{ijh}=m-i+j-h .
$$
Take the full symmetric algebra on $z A_{l_{ijh}}\otimes V_{ijh}$ when $c+i+j+h$ is even, and the full exterior algebra otherwise. Use only nonzero $V_{ijh}$, for which $l_{ijh}=a+o(a)$. Multiply all these characters by $(1-q)W P^{-1}D$ where
$$
 \begin{aligned}
 W&=\prod_{x\in X,y\in Y}(1-xy),&
 P&=\prod_{x\in X}(1+x)(1+x/q)\prod_{y\in Y}(1+y)(1+qy),\\
 D&=\prod_{w\in Z}\frac{\prod_{x\in X}(1-w/x)\prod_{y\in Y}(1-wy)}
                                    {(1+w)(1+w/q)} .
 \end{aligned}                                                                 \tag{8}
$$
Extract the three Schur types (7), site degree $z^n$ and scalar level $q^{B-c}$. This is $P(n,f)$ by [F (7)](../fixed-columns/Fixed.md#2-the-exact-character-and-its-positive-groups). Indeed the positive alphabet there is $(X,Z)$ in that order. Splitting its alternant gives the factors $1-w/x$. On $X$ one uses rational characters, with the ordinary alternating coefficient formula for dominant integral weights. On $Z$ series are taken in nonnegative degrees. This separation of the alternant is essential.

**Lists.** By Cauchy a group has a diagram $\rho$ on $V_{ijh}$, count $|\rho|$ and scalar $s_\sigma[A_{l_{ijh}}]$ where $\sigma=\rho$ in symmetric parity and $\sigma=\rho'$ otherwise. The transverse character is $\mathbf S_\rho V_{ijh}$. The group $000$ is empty, in the sense that it uses no transverse letters. The group $0c0$ is pure, giving copies of $\det Y$ with symmetric parity and alphabet length $f+1$. Its count $r$ is the empty count $k$ when $c=0$. At fixed other data the new pure count $r$ matches the old count $r-1$ by the determinant shift. The old term is absent at $r=0$. Writing $G_l(v)=h_v[A_l]$, the ratio is
$$
                     \frac{G_{f+2}(r-1)}{G_{f+1}(r)}
                                  =\frac{1-q^r}{1-q^{f+1}} .                 \tag{9}
$$
Use zero for the left side at $r=0$. Every other alphabet length increases by one on passing to the old orientation.

Fix all diagrams with $h>0$ and a term of $D$, retaining its sign separately. Such diagrams use $o(M)$ sites in total. Including any scalar monomial of the term, their scalar product has the form
$$
  D_0(q)=q^v\prod_\lambda s_{\sigma_\lambda}[A_{l_\lambda}],\qquad
     |v|+\sum_\lambda|\sigma_\lambda|=o(M),\qquad l_\lambda=a+o(a).             \tag{10}
$$
Write $D_0^+$ for the old product with all lengths increased by one. Here and below alphabet estimates are uniform over the factors. Section 3 establishes a comparison on the remaining fixed number of letters in the presence of (10). Section 7 uses that estimate to sum over the signs of $D$.

## 3. The fixed number of letters with extra scalar factors

Use only the groups $ij0$, with site count $N_0\sim a$ and target shapes $\lambda,\eta$ on $X,Y$. In Sections 3 through 7, $\lambda$ is a local label on $X$. Keep $m\sim a$ as in Section 2. Let $b_i$ be the entries of $\lambda,\eta$ in their respective blocks, including zeros. Assume
$$
 \begin{gathered}
       \kappa M\le b_i\le N_0-\kappa M\quad(i\in X),\qquad |\eta|=o(M),\\
       b_1\ge\kappa a\quad\text{if }c=0,\\
       N_0-\sum_{i\in I}(N_0-b_i)-\sum_{i\notin I}b_i
           \le(\sqrt2-\delta)M\qquad (c+|I|\ {\rm odd}) .
 \end{gathered}                                                               \tag{11}
$$
Here $I$ ranges over subsets of the $s$ letter positions. Constants in (11) may be smaller than in Section 2.

Let $\mathcal D$ be the new minus old coefficient after including $(1-q)W/P$ and $D_0$ or $D_0^+$, at $q^{B-c}$. The old data are $N_0-1,m+1,\lambda,\eta-(1^c)$. When a deficit entry would be negative the old coefficient is zero. This is a character calculation, with no need for the site and scalar degrees to be the endpoints of a plethysm comparison.

A base is a list on the groups $ij0$ supplying the specified site count and labels, ignoring $W/P$. Write $m_\rho$ for its transverse multiplicity, $Q$ for its new scalar including $D_0$ but excluding $1-q$, and $E$ for the initial exponent of $Q$. Define
$$
    K=B-c-E-r,\qquad
       w(Q,r)=M^{-5/2}\inf_{u>0}\left(e^{(B-c-r)u} Q(e^{-u})\right).            \tag{12}
$$
Let $\sigma_X$ denote the transverse diagram on $X$ of the singleton group $100$, padded to $s-c$ rows. At parameter $\epsilon$ use the tests
$$
     k\ge\epsilon M,\qquad (\sigma_X)_i\ge\epsilon M\quad(1\le i\le s-c),
                          \qquad K\ge\epsilon B .                             \tag{13}
$$
Use only lists fitting the alphabets and write $W_\epsilon$ for the sum of $m_\rho w(Q,r)$ passing these tests.

**Lemma 3.** Under (3), (10) and (11), for sufficiently small fixed $\epsilon>0$,
$$
                        0<W_\epsilon\asymp\mathcal D\asymp W_{2\epsilon}.        \tag{14}
$$
Only the bounds on $M,a$ in (3) are needed here. Constants can depend on the fixed number of letters and margins. The estimate is uniform along sequences satisfying these bounds. The infimum in (12) for retained lists occurs at $u=1/L$ with $L\asymp M$.

We give the details of the changes to [F, Sections 5 through 9](../fixed-columns/Fixed.md#5-choosing-coordinates-in-the-interior). In particular we need lower bounds of order $M$ on the singleton counts. Also, residues removed in F can now reach the desired level through $D_0$.

**The optimization.** For a subset $I$ use the scalar alphabet of length $m_I=m-|I\cap X|+|I\cap Y|$. Let $K_I(v)$ be its complete or elementary symmetric function of order $v$ according to the parity of $c+|I|$. At $q=e^{-u}$ interpolate $\log K_I(v)$ linearly between consecutive integers on its support. Put
$$
 \begin{aligned}
 \mathcal H=\min_{u>0}\bigg((B-c)u+\log D_0(e^{-u})+
                   \max_l \sum_I\log K_I(l_I)\bigg),\\
       \sum_I l_I=N_0,\qquad \sum_{I\ni i}l_I=b_i,\qquad
         0\le l_I\le N_0,\qquad l_I\le m_I\ \text{in exterior parity}.
 \end{aligned}                                                               \tag{15}
$$
The upper bound $N_0$ on symmetric counts is redundant. In taking slopes we allow symmetric counts to $2a$ so this bound adds no multiplier.

Write $D_0=q^{E_D}\widehat D$. By (10), $|E_D|=o(B)$. On $L=1/u\asymp M$, the first three log derivatives in $u$ of $\widehat D$ cost $o(M)L^i$ in orders $i=1,2,3$, also on a disk of radius $u/2$. Indeed each box contributes one hook and one content factor by
$$
               s_\rho[A_l]=q^{N(\rho)}
                 \prod_{x\in\rho}\frac{1-q^{l+\operatorname{ct}(x)}}{1-q^{h(x)}}. \tag{16}
$$
Here $h(x)$ is hook length and $\operatorname{ct}(x)$ column minus row. The bound follows by differentiating the geometric series. In particular $\log\widehat D(e^{-u})$ varies by $o(M)$ between any fixed positive multiples of $1/M$.

The minimum in (15) occurs at $u_\circ=1/L_\circ$ with $L_\circ\asymp M$ and
$$
      \log\widehat D(e^{-1/M})+c_1M\ \le\ \mathcal H\
                                  \le\ \log\widehat D(e^{-1/M})+C_1M .          \tag{17}
$$
Indeed the parity hull calculation of [F, Lemma 3](../fixed-columns/Fixed.md#5-choosing-coordinates-in-the-interior) gives a feasible array with at most one nonzero exterior count, at most $(\sqrt2-\delta)_+ M$ by (11). If the normalized marginals are outside the convex hull of symmetric vertices, put the excess at the violated vertex and distribute the balance among its neighbors according to the distances in the individual coordinates. The initial cost is at most $(1-\delta_0)B$ for fixed $\delta_0>0$, and one symmetric count is comparable to $a$. Its normalized log is at least $c_2\min(1/u,a)$ for small $u$ by taking subsets of the first small constant times $\min(1/u,a)$ parts in its rectangle. At $u=1/M$ every normalized subset product costs at most $\exp(C_2 M)$ by summing inverse hooks. For $u<1/M$, $\widehat D$ can only increase. For $u>1/M$ the loss in its log is at most $o(B)(u-1/M)$ by its mean at $1/M$ and convexity. These comparisons prove (17) and the radius bounds.


Every maximizing array at $u_\circ$ has exterior counts $O(M)$ by (17) and the initial binomial cost. Its total mean, including $D_0$, is $B-c+O(a)$. As in F, on subdivision at integer counts this is a finite maximum of smooth convex functions. At the minimum the active derivatives bracket zero. Two maximizing arrays differ by at most one per coordinate by strict decrease of the successive slopes and concavity on the joining segment. The mean change per unit is $O(a)$ by the ratios below.

## 4. Occupation of the singleton groups

The argument applies uniformly to all admissible data in (11). At the optimizing radius write $q_0=e^{-1/L_\circ}$. Consecutive real scalar ratios $K_I(l+1)/K_I(l)$ are
$$
         \frac{1-q_0^{m_I+l}}{1-q_0^{l+1}},\qquad
         \frac{q_0^l-q_0^{m_I}}{1-q_0^{l+1}}                                  \tag{18}
$$
in symmetric and exterior parity, respectively. There are positive numbers $\zeta,R_i'$ with logs of order $O(\log a)$ in absolute value such that the counts of an optimum individually maximize
$$
                   \log K_I(l)+l\log\Theta_I,\qquad
                             \Theta_I=\zeta\prod_{i\in I}R_i' .
$$
Use multipliers for the linear constraints on the piecewise linear hypographs, as in F (17)–(20). For the size assertion the supporting slope inequalities have a fixed matrix and right sides $O(\log a)$ by (18), since all exterior optima are $O(M)$. Intersect with a closed orthant containing a solution and use a vertex. Zero marginals pose no difficulty.


**A uniform lower bound.** We have $\Theta_I\lesssim1$ for every $I$ by the forward ratio at the optimum, and $\Theta_I\gtrsim1$ whenever $l_I\gtrsim M$ by the backward ratio. These statements use the adjacent integers at fractional counts. For each $i$ some subset of count $\gtrsim M$ omits it by (11) and $s$ fixed. Adjoining $i$ shows $R_i'\lesssim1$. For $i$ in $X$ some subset of count $\gtrsim M$ contains it, giving $R_i'\gtrsim1$ by deletion. Some count is comparable with $a$, so $\zeta\gtrsim1$ as well. By (18) the forward ratio tends to infinity at $l=o(M)$. Consequently, with a fixed $\kappa_1>0$,
$$
                   l_\varnothing\ge\kappa_1 M,\qquad
                            l_{\{i\}}\ge\kappa_1 M\quad(i\in X).                \tag{19}
$$

There is an exponential loss, relative to the individual tilted maxima, if one of these counts is below $\kappa_1 M/4$. Indeed on $[\kappa_1 M/3,2\kappa_1 M/3]$ the log ratios decrease by at least a constant times $1/M$ per step. Summing the excess slopes gives a loss of order $M$ in the log. Likewise an exterior count beyond $C_3 M$ for sufficiently large fixed $C_3$ loses order $M$, using the $1/L_\circ$ decrease of the exterior log ratios. These conclusions persist with bounded shifts of the counts or the length parameters, up to polynomial factors by (18) and the Gaussian product. They apply to both orientations, which differ by bounded shifts.

**Rounding.** There is a base satisfying (13) for all small fixed $\epsilon$, with
$$
                w(Q,r)\ \ge\ a^{-C_4}\exp(\mathcal H).                          \tag{20}
$$
Here are the details. Apply the ordering and rounding argument of [F, Lemma 4](../fixed-columns/Fixed.md#6-rounding-to-a-schur-component) to the maximizing arrays. Minimize the sum of squares on them. Moving an index earlier within a block weakly increases the count, since an opposite pair of strict differences could be equalized a little. Round down the nonsingleton nonempty counts. If the remaining degrees in a block violate order at adjacent positions, the rounded counts have a larger degree difference there than prescribed. Some positive integer level of the counts has strict drop there. Remove that entire level. A level is closed under moves to earlier positions, so all degree differences there are nonnegative. This reduces the violation without increasing any other, and there are only boundedly many corrections since the original errors per position were bounded. Assign the remaining degrees to the singletons and balance the site sum at the empty group. Equation (19) guarantees room. All changes are bounded.

Within each group sort counts decreasingly, resolving ties compatibly with moves to earlier positions. The resulting diagram has a highest line of exactly the required block weights because each initial segment of the ordered subset basis is invariant under upper triangular changes of letters. Tensoring these lines produces the required pair of shapes. In particular the rows of $\sigma_X$ are the ordered positive singleton counts. Each scalar uses a bounded number of rows in symmetric parity or columns in exterior parity.

At $u_\circ$ rounding changes the log by $O(\log a)$ and the mean by $O(a)$. Replacing the individual row or column products by each group scalar has the same costs by [F (12)](../fixed-columns/Fixed.md#3-scalar-estimates) and its transpose. In the hook and content products only boundedly many factors remain after cancellation, with the initial power differing by $O(a)$. A symmetric count is comparable with $a$, giving a long row in some scalar shape. After removing the initial exponent its mean alone is $\gtrsim B$ at $u_\circ$, so $K\gtrsim B$ by the total mean estimate and $r=O(a)=o(B)$. We have $r\le|\eta|$ for $c>0$ and $r=k\le(1-\kappa_2)a$ for $c=0$, since at least $b_1$ sites are nonempty. Thus $q_0^r$ costs at most a polynomial.

To pass to the infimum in (12), the mean differs from $B-c-r$ at $u_\circ$ by $O(a)$. On a fixed relative neighborhood the variance is $\asymp M^3$, by the long row, bounded hook multiplicities on the other fixed groups and (10). Thus the minimizer lies within $O(a/M^3)$ and the log loss is $O(a^2/M^3)=o(1)$. This proves (20).

In fact for any base with $K\ge\epsilon B$, all exterior counts are $O(M)$ by their initial powers, as their scalar shapes have bounded width. Some symmetric count is therefore comparable to $a$. The same variance bounds apply on every interval $L\asymp M$. On these intervals the normalized mean has bounds $c_5 L^2$ and $C_5 L^2+o(M)L$, by the long row and the inverse hook sums as in [F, Section 3](../fixed-columns/Fixed.md#3-scalar-estimates). The contribution of (10) is included in the last term. Taking small and large fixed multiples of $M$ brackets $K$, proving the assertion on the infimum.

## 5. Inverting the crossing factors on the fixed letters

We specify the approximation and its errors because a term in (10) can supply more than $B$ scalar levels. Throughout this section an error of size $a^{-A}\exp(\mathcal H)$ in the final coefficient is allowed for arbitrarily large fixed $A$. We can use any fixed interval of radius parameters $L\asymp M$ including $L_\circ$ and all the other radii needed in Section 6.

At fixed combined site count take the polynomial of the empty and singleton groups, including the two block alternants, before division by $P$. Use the ordinary Vandermonde alternants with shifts $g-i$ for local position $i$ in a block of size $g$. Let $H_i$ be the exponents after the shifts, and $k$ the remaining empty count, determined by the combined count and the $H_i$. Put
$$
        u_i=q^{H_i},\qquad v=q^k,\qquad T_0=q^m,\qquad
                 \Delta=\prod_{\text{same block }i<j}(u_j-u_i).
$$
By [F (21)–(22)](../fixed-columns/Fixed.md#7-a-finite-inverse-in-either-parity), the alternated coefficient is $\mathcal B\Delta$ with a symmetric prefactor $\mathcal B$ in each block. This extends to unsorted nonnegative indices. We replace the result after division by $P$ by an alternating polynomial with coefficients $\mathcal B\Delta\mathcal C$ on the indices satisfying (21) and zero elsewhere. The cuts are
$$
          k\ge\epsilon M,\qquad H_i\ge\epsilon M\ (i\in X),\qquad
                       H_i\le C_3 M\ (\text{all }i,\ e=0).                    \tag{21}
$$
Take $\epsilon$ sufficiently small relative to (19), and $C_3$ sufficiently large. For odd $c$ the empty count also obeys its exterior upper bound. A bounded change in any of these cuts at the lower or upper limits in (21) is harmless by Section 4.

Here is the construction with these cuts. Write $s_i=-1$ on $X$, $+1$ on $Y$, and $F=m+s_i$. After conjugation by $\mathcal B$, multiplication by the $i$th letter sends the multiplier function to its value at $u_i/q,qv$ times
$$
 \begin{cases}
 \displaystyle\frac{1-u_i}{1-u_i q^{F-g}}\frac{v-T_0}{1-qv},&e=1,\\[4pt]
 \displaystyle\frac{q^g(1-u_i)}{u_i-q^{F+g}}\frac{1-T_0v}{1-qv},&e=0 .
 \end{cases}                                                                  \tag{22}
$$
This is F (26), directly from the two consecutive scalar ratios. The zero at $H_i=0$ handles the lower endpoint, and $v=T_0$ handles the last empty exterior count. Form $\mathcal P$ by applying both factors of $P$ in each variable with these operators. Replacing the shifts and bounded powers of $q$ by one, keeping $u_i,v,T_0$ fixed, gives multiplication by $\mathcal C_0^{-1}$, where
$$
       \mathcal C_0=\prod_i\left(\frac{a_i(1-v)}
                                   {(1-T_0)(1-u_i v)}\right)^2,\qquad
       a_i=\begin{cases}1-T_0u_i,&e=1,\\ u_i-T_0,&e=0.\end{cases}               \tag{23}
$$
Put $E_1=\mathcal P-\mathcal C_0^{-1}$ and set
$$
         \Delta\mathcal C=
              \mathcal C_0\sum_{i=0}^{J-1}(-E_1\mathcal C_0)^i\Delta.            \tag{24}
$$
Here $J$ is a sufficiently large fixed integer.

**Uniform bounds.** On the stated circles in (21), $|v|$ is bounded away from one, $|u_i|\le1$, and $|u_i|$ is bounded below by a positive constant for $e=0$. Also $|T_0|=o(1)$. Thus all denominators in (22)–(24) and the factors $a_i$ have fixed margins on slightly larger radial domains. They may be chosen independently of any fixed $J$ for large enough $a$, since the shifts change moduli by $1+o(1)$. On $|\arg q|\le L^{-7/5}$ the operator $E_1$ between nested domains has norm $O_J(1/M)$ by the Cauchy estimate for shifts, since $|1-q|=O(1/M)$. The product in $\mathcal P$ has fixed length. The residual $\mathcal P(\Delta\mathcal C)-\Delta$ is therefore $O_J(M^{-J})$ there. On the whole circle the construction is bounded by a constant depending on $J$.

The alternating numerator in (24) is divisible analytically by $\Delta$. On a smaller domain division costs only a constant. Use ordinary division for arguments separated by a fixed distance and the maximum principle on a fixed small circle about a coincident argument for the other pairs, as in F, Section 7. In particular $\mathcal C$ and its first derivatives in $u_i,v,T_0$ are bounded, and on the central arc
$$
                    \mathcal C=\mathcal C_0+O_J(1/M).
$$
At the real point $\mathcal C_0\asymp1$ and its variation on that arc is $o(1)$ since $aL^{-7/5}=o(1)$. The resulting coefficients are analytic on the scalar annulus used here, with the same cuts and $J$ throughout.

**Residues from moving the letter circles.** To bound the error in replacing the exact quotient, move the fixed letter circles from small radii to the $R'_i$ of Section 4 on the scalar circle $L_\circ$. Perturb the log radii by $O(a^{-3})$ to have log distance at least $a^{-4}$ from the poles. Only a polynomial cost results. As in [F, Section 8](../fixed-columns/Fixed.md#8-error-after-coefficient-extraction), consider one letter at a time. Its poles in (8) are $-1$ and $-q^{-s_i}$. Pair the subset products with and without this letter. At $-1$ each pair reduces to a single factor, direct or inverse, at a scalar level $f+O_d(1)$. At $-q^{-s_i}$ it reduces to one level $0$ or $-1$. For example on an $X$ letter the lengths are $l,l-1$, and substituting $-q$ cancels levels $1,\ldots,l-1$. On a $Y$ letter they are $l,l+1$, and substituting $-q^{-1}$ leaves level $-1$.

At the pole the factor $1-q$ cancels the companion denominator up to a signed monomial. The same-block alternant and $W$ across blocks cancel one denominator for every other letter. Thus at the fixed site count only polynomially many monomials remain before the inverse factors on the remaining letters. Each remaining letter has just one inverse binomial. At any desired exponent its Laurent coefficient is zero or a signed scalar monomial, on either side of that pole. The needed exponents are $O_d(a)$. The residue after all letter extractions, excluding (10), is therefore a sum of $a^{O_d(1)}$ signed monomials of scalar levels at least $-O_d(a)$. The choices of Laurent expansions depend on the radii alone, so this estimate describes a Laurent polynomial also when subsequently evaluated at another scalar radius.

Multiply this polynomial by (10) or its old version. Unlike the fixed-width calculation, these residues need not vanish by degree. At $L=C_6 M$ with $C_6$ large and fixed, their total contribution to the extracted coefficient is at most
$$
       a^{O_d(1)}\widehat D(e^{-1/M})\exp\big(M/C_6+o(M)\big).
$$
Indeed $a/M=O(\log a)$, $|E_D|=o(B)$ and the variation of the normalized small product is as in Section 3. The old length change costs $\exp(o(1))$ by (16). Choose $1/C_6<c_1/2$ in (17). This proves an exponential saving. The polynomial replacement itself has no letter poles.


**Residual integral.** On the moved circles put the exact polynomial numerator minus $P$ times the replacement over $P$, keeping $W$. Normalize by the extracted weights and insert $\zeta$ for the site degree. At $L_\circ$ each product is then bounded by $a^{O_d(1)}e^{\mathcal H}$ by the separate maxima in Section 4. The constant in the polynomial exponent can be chosen independently of $J$. To see this for $\mathcal B$, use F (21)–(22). The individual counts are $H_i$ in place of the row lengths, with bounded changes of alphabets. The normalizing factors are bounded products of powers $q^{O_d(a)}$ and boundedly many $1-q^l$ or their inverses, each polynomially bounded. Endpoints can be compared to the nearest supported count. The alternants and $W$ change the weights by bounded amounts. There are polynomially many indices on these fixed letters, and $D_0$ is bounded by its own real value. These bounds also apply in the old orientation.

On the central arc the residual estimate following (24) absorbs all those polynomial factors by choosing $J$ large enough. At a cut in (21) where a shift meets a discarded term, or outside the cuts, the uncorrected bound already saves $\exp(-\Omega(M))$ by Section 4. Only bounded shifts arise when multiplying by $P$. Off the arc every product has a count comparable to $a$ since there are boundedly many subsets. In exterior parity this costs exponentially by Section 4. A symmetric count of that size supplies a Gaussian rectangle with both sides comparable to $a$, giving a saving $\exp(-\Omega(M^{1/5}))$ by [F (11)](../fixed-columns/Fixed.md#3-scalar-estimates). These bounds also apply to the shifted lengths in $\mathcal B$. This proves the claimed error estimate. By the same argument moving any cut (21) by a bounded amount, or by a sufficiently small fixed fraction of $M$, gives only negligible error. For $k$ one can do this separately at each homogeneous degree of $W$.

## 6. A positive sum on the fixed letters

After (24), divide by the two alternants. This gives the original empty and singleton Schur coefficients multiplied by $\mathcal C$ at the shifted row lengths. Group $W$ with $V_{110}=X\otimes Y$. As in [F, Section 9](../fixed-columns/Fixed.md#9-comparison-of-the-lists), for the diagram $\rho_{110}$ sum over deletion of vertical strips of size $j$ with sign $(-1)^j$ and increase the empty count by $j$. Indeed $W$ supplies the exterior powers of that space, and Pieri applies before specialization. The transverse coefficient remains the same. When one block is absent only $j=0$ is used. The strips have bounded size and $|\rho_{110}|\le|\eta|=o(M)$. Use the cuts on the new base counts before any deletions and match all the old terms by (9). The bounded changes of the empty cutoff are allowed by Section 5. For $c=1$ the change in the pure singleton affects only $Y$, where there is no lower cutoff and in this parity no upper cutoff.

Suppose $K\ge\epsilon B$. Put $q_0=e^{-1/L}$ at the infimum (12), so $L\asymp M$. For $j=0$, the uncorrected extraction at the displaced exponent is
$$
       [q^{B-c}](1-q)q^r Q(q)
              \sim q_0^{-(B-c-r)}(1-q_0) Q(q_0)/\sqrt{2\pi V}
                    \asymp w(Q,r),                                            \tag{25}
$$
where $V\asymp M^3$ is the log variance. This follows by [F (9)–(11)](../fixed-columns/Fixed.md#3-scalar-estimates). The extra factors in (10) add $o(M)L^i$ to the log derivative bounds and have modulus at most their real value. A fixed group with a long row supplies the angular decay. Equivalently, use the quadratic expansion on $|\arg q|\le L^{-7/5}$ with third derivative $O(M^4)$, and exponential decay elsewhere.

For the matched difference at $j=0$, the same equivalent holds with the additional multiplier $\mathcal C_0$ of (23) at the real point. We verify the relative error.

* For $c>0$ we have $r=o(M)$, so $q^r=1+o(1)$ and the old pure ratio is $o(1)$ on the central arc. The correction is bounded there. This includes the missing old term when $r=0$.
* For $c=0$ the pure factor is the empty one. The correction changes from $(u_i,v,T_0)$ to $(u_i,v/q,qT_0)$. Its derivative bound from Section 5 gives a change $O((q_0^k+q_0^m)/M)=o(q_0^k)$ on the central arc, since $k\le(1-\kappa_2)a$. By (9) this precision suffices even for small $q_0^k$.

In both cases the change of the other scalar lengths gives a relative error $o(q_0^r)$ on the central arc. In each fixed group telescope the changed contents along the bounded number of rows or columns. Its remaining exponents are at least $a-o(a)$ since all exterior counts are $O(M)$. For (10) sum $O(L^{-1}e^{-(a-o(a))/L})$ over $o(M)$ boxes. Use $a/L\to\infty$ and $a-r\gtrsim a$. On the complement use the bound on $\mathcal C$ and $q_0^{-r}\le a^{O(1)}$ against the long row decay.

A nonempty strip requires $c>0$ and costs $o(1)$ relative to (25). Indeed removing a box from a shape of size $v=o(M)$ on an alphabet of length $a+o(a)$ costs at most
$$
             C_7\,\frac vL\frac{f^{\sigma^-}}{f^\sigma}                       \tag{26}
$$
in the real scalar ratio, where $f^\sigma$ is the number of standard tableaux of the scalar shape and $\sigma^-$ is the shortened shape. This is [D (20)](../deficit-strips/Strips.md#4-the-interior-lists), by (16). It also applies after transposition. The added empty count costs a bounded factor per box by (18), since $k\ge\epsilon M$. The absolute integral has the same prefactor order $(1-q_0)M^{-3/2}$ as (25) by the unchanged long row or the corresponding one with a bounded shift. There are boundedly many strips.


**Small remaining indices.** For $K<\epsilon B$ use $L=\sqrt\epsilon M$. Compute $E$ formally by (16) even if a new shape fails to fit while the old one fits. Unsupported terms have value zero. A bounded strip with its empty shift alters the initial exponent by $O_d(a)$, and the pure row has initial exponent zero. After this power is removed each fixed group costs at most $\exp(O_d(L))$ by bounded hook multiplicities. This applies on either side. There are polynomially many lists including multiplicities on the fixed letters by the dimension formula. The total absolute bound is
$$
       a^{O(1)}\widehat D(e^{-1/M})
                     \exp\big((C_8+1)\sqrt\epsilon M+o(M)\big).
$$
Indeed $(B-c-E)/L\le\sqrt\epsilon M+r/L$, $a/L=O_\epsilon(\log a)$ and the normalized small product varies as in Section 3. The constant $C_8$ can be chosen independently of $\epsilon$. The correction is bounded on this circle. Changing radii here and for (25) uses only the annulus in Section 5.

Choose $\epsilon$ small enough for (17) and (20) to dominate this error, then $A>C_4+2$ for the inverse estimate. In ordered indices the smallest shifted $X$ exponent is the last row of $\sigma_X$. The upper cutoff is redundant for $K\ge\epsilon B$ on increasing $C_3$, by the exterior initial cost. Thus the remaining terms are precisely those of (13), up to the negligible cutoff errors. By (23) and (25) their matched sum is comparable to $W_\epsilon$. We can use the same proof with $2\epsilon$. This proves Lemma 3.

## 7. Returning the extra letters

We now restore the groups that use $Z$. Set $t=|\tau|=o(M)$. Expand the four parts of $D$ in (8) at degrees $u_0,u_1,v,w$ respectively. Suppressing the sign $(-1)^u$ and the scalar $q^{-u_1}$, the character is
$$
 \begin{gathered}
      \operatorname{Sym}^{u_0} Z\otimes\operatorname{Sym}^{u_1}Z
          \otimes\bigwedge^v(X^\vee\otimes Z)
          \otimes\bigwedge^w(Y\otimes Z),\\
                          u=u_0+u_1+v+w\le t .                                 \tag{27}
 \end{gathered}
$$
Fix (27) and the transverse diagrams for all groups with $h>0$. Let $A$ be their tensor product with (27), and $N_0$ the remaining new site count. Take $D_0$ in (10) with the shift $-u_1$. For each pair of polynomial labels $\lambda,\eta$ the coefficient multiplying the conditional difference of Section 3, apart from the sign, is
$$
   \dim\operatorname{Hom}_{X,Y,Z}\left(
   \mathbf S_\alpha X\otimes\mathbf S_\beta Y\otimes\mathbf S_\tau Z,\
         A\otimes\mathbf S_\lambda X\otimes\mathbf S_\eta Y\right).               \tag{28}
$$
The subscript denotes the product of general linear groups. On the old side the same dimension applies by subtracting a determinant from both $Y$ labels. All old summands are obtained this way by adding a determinant to their polynomial label. If $\eta-(1^c)$ has a negative entry the old summand is absent. In particular this holds whenever $\beta-(1^c)$ has a negative entry, since $\eta\subseteq\beta$.

**Checking the hypotheses.** If (28) is positive, $|\lambda_i-\alpha_i|\le t$ for every $i$. Each of the $n-N_0$ sites in the fixed diagrams uses at most one exterior power of $X$, changing each part by at most one by Pieri, and the $v$ dual factors can each lower a part by at most one. Here $n-N_0+u\le t$. Thus the bounds on individual parts and their distances from $N_0$ in (11) hold with a reduced margin, as does the large first entry condition for $c=0$.

For the last test of (11), first replace $N_0$ by $n$ and the labels by $\alpha,\beta$, at cost $O_d(t)$. Flip the coordinates belonging to $Y$. This changes the parity condition to an odd subset of the first $s$ columns, with distances now measured using the $h_i$ and $n-2-h_i$ up to $O_d(1)$. At a fixed odd cardinality $j$ the least sum of distances uses the first $j$ columns since heights decrease. Restoring the distances to zero in the remaining columns costs $t$. Hence the left side is at most $R_j(n)+O_d(t+1)$, as needed by (6).

**Combining the positive sums.** Apply Lemma 3 to each pair before summation. Use the lower bound by $W_\epsilon$ at $u=0$ and the upper bound by $W_{2\epsilon}$ for $u>0$, with common constants. These bounds are uniform over the choices just made by (10), (11) and the subsequence formulation of the lemma. Expand the sums back into lists on all groups. For fixed diagrams, all the tests and scalar weights are independent of the intermediate labels. Thus summing their transverse multiplicities against (28) gives exactly the multiplicity of the target triple in the full transverse product including (27). This step introduces no dimension factor.

Call a full list at $u=0$ an unsigned list. There is positive mass among the retained unsigned lists. Indeed place $\tau$ on group $001$ and take no other groups using $Z$. This choice fits, and (28) is positive at $\lambda=\alpha,\eta=\beta$, so (20) applies.

**Moving the boxes.** Consider now a retained list with $u>0$. In (27) bound the representations by ordered tensor powers of their defining spaces. Move $v$ copies of $X^\vee$ to the singleton $100$, $u_0+u_1+v$ copies of $Z$ to $001$, and $w$ copies of $Y\otimes Z$ to $011$. On $100$ the dual Pieri rule deletes one box at each step. All rows are at least $2\epsilon M$ initially and $v=o(M)$, so all intermediate diagrams remain polynomial. In each of the other two groups Pieri adds one box at a time, before any specialization of the space. The resulting diagrams, with paths counted, bound the original transverse multiplicity by the sum of the unsigned multiplicities. Reduce $k$ by $u-v$ to keep the same site count. The only change of pure order is this same reduction when $c=0$.

These unsigned lists pass (13) at $\epsilon$. Indeed the small groups still have total size at most $t$. The change in initial exponent at each box is $O_d(M)$ by (16). In the fixed groups a changed scalar shape has bounded height in symmetric parity and height $O_d(M)$ in exterior parity by $K\ge2\epsilon B$. All shapes fit. The total change of $K$ is $O_d(uM)=o(B)$ including the shifts. The empty count and all rows of the positive singleton lose at most $u=o(M)$.

**Summing back over paths.** Fix a receiving unsigned list, and use its minimizing $1/L$ in (12). This gives an upper bound for the infimum of every list assigned to it. Consequently we need only compare the real products $q_0^r Q(q_0)$ at $q_0=e^{-1/L}$, $L\asymp M$. Read each path in reverse.

* Each deletion in $001$ or $011$ costs at most $C_9(t/M) f^{\sigma^-}/f^\sigma$ by (26), also for transposed scalar shapes. By the ordinary branching rule the dimension ratios sum to one over all single deletions. Their products sum to at most one over any prescribed length of reverse paths in each group.
* For $100$, adding back a box costs a bounded factor. Use [F (12)](../fixed-columns/Fixed.md#3-scalar-estimates) or the corresponding hook denominator for the transpose. The bounded number of changed difference factors cost at most two each. The new inverse hook product also contributes $1/(1-q_0^{H_i+1})$ with $H_i\ge\epsilon M$ for a changed row. The new content numerator and change of initial power cost at most one. The number of choices is bounded by $d$.
* The empty additions have bounded cost by (18) since $k\ge\epsilon M$. The monomial and pure shifts together cost at most $\exp(2u/L)$.

There are at most $4^u$ degree choices. For each such choice all the unchanged diagrams and the original empty count are fixed by the receiving list. Thus the total scalar weight of all the paths to it, relative to its weight, is at most
$$
                         \sum_{u\ge1}(C_{10}t/M)^u=o(1).                      \tag{29}
$$
The same holds after multiplication by the receiving multiplicity. This bounds the total absolute contribution with $u>0$ by a vanishing fraction of the positive contribution. It proves strict increase at every interior step.


## 8. The first strict gain

It remains to treat the boundary. Pass to a subsequence on which the ratios $R_j(n)/M$ in (2) have extended limits. Two different odd indices have $R_i(n)+R_j(n)\le4$, since their subsets differ in at least two coordinates and each such coordinate contributes $n-2$ to the sum of the distances. Thus at most one odd $j$ can have limit at least $\sqrt2$.

**The boundary calculation.** For this $j$ use [D, Sections 6 through 8](../deficit-strips/Strips.md#6-the-boundary-lists) with reference width $j$, positive target $\mu_j$ in a single block and deficit target $\beta_j(n)$. We give the details of applicability, since both singletons may now have several long rows. Put $R=R_j(n)$ and $F_0=f-j+1$. The empty shape is a column of height $k$. For a term using $u$ letters in crossings, counting both letters of a mixed pair, [D (27)](../deficit-strips/Strips.md#6-the-boundary-lists) gives
$$
                  k=R+u+\sum_{i+l\ge2}(i+l-1)|\rho_{il}| .                     \tag{30}
$$
Here $\rho_{il}$ is the diagram of the group using $i$ positive and $l$ deficit letters. For the old side first increase the pure order by one. The scalar Laurent shift from the crossings is bounded below by $-u$. Since $u=O_d(a)=o(B)$ and the empty cost is $\binom k2$, both orientations vanish if the limiting ratio exceeds $\sqrt2$.

Suppose the limit is $\sqrt2$. Every potentially contributing term has $k-R=o(M)$, so $u$ and the total number of letters on nonsingletons are $o(M)$. In particular the two singletons together have size $\sim a$. They are in symmetric parity and their shapes lie inside the two target diagrams. The deficit singleton has at most $j$ rows, and in the positive singleton all rows beyond the first $d$ have total size at most $t_d=o(M)$. Every scalar height is $o(a)$, all alphabets fit, and all content numerator exponents are at least $a-o(a)$. These observations also hold after restoring the crossing letters to the two singletons by the Pieri paths of D, decreasing $k$ by $u$.

The pure count is $o(M)$ for $j>1$. For $j=1$ it is at most $n-2-h_1\le(1-\kappa_3)a$ for a fixed $\kappa_3>0$, by $p\ge\xi a$ and $p\le dh_1+t_d$. In particular after factoring $q^r$ the matched multiplier from (9) and the other alphabet changes is one up to degree $\kappa_3 a-o(a)$. Write $E$ for the new initial exponent of a base without crossings and $K=B-j-E-r$. Each crossing term starts at least $u(R-o(M))$ levels after its receiving base. Each extra empty site costs at least $R$, deletion from either singleton saves at most $d+t_d$ in initial exponent, and pure and Laurent shifts save at most $2u$ together.

For the same reason the unique first base has $k=R$ and just the two singleton groups outside the empty group. Indeed at $k=R+v$ in (30) for a base, at most $2v$ letters are outside the singletons, whose removal saves at most $2v(d+t_d+1)$ including pure shifts. The first base has transverse multiplicity one and starts at $H_j(n)$ in (2). For $0\le K<R/2$ there are no crossing charges. The factor $1-q$ cancels one empty hook, and a nonempty singleton supplies a further hook of length one. All remaining factors through this index are inverse hooks, giving a positive coefficient, one at zero.

**Larger remaining indices.** For $K\ge R/2$ we have $K=o(M^2)$. The scalar estimates [D (31)–(34)](../deficit-strips/Strips.md#7-a-scalar-estimate-at-the-boundary) still apply. Here are the checks on their uniformity.

* The empty rectangle has sides $k\sim\sqrt2 M$ and $F_0-k\sim a$. It gives the same angular bound, mean and variance estimates when $1\ll L=o(M)$. Hooks in each of the first $d$ rows of either singleton are distinct within the row. The remaining boxes there and in all nonsingletons together number $o(M)$. Thus the upper bounds on the mean and variance are still $O_d(L^2+ML)$ and $O_d(L^3+ML^2)$, with the same third derivative estimate as in D. The total number of content factors is $O_d(a)$.
* In the range $L\ge M^{1/4}$ the empty rectangle ratio telescopes. For the other alphabet changes outside the pure factor use coefficientwise positivity of the change and (16), as in D (21). The relative cost after dividing by $q_0^r$ is $O_d((1+a/L)e^{-(a-r-o(a))/L})=o(1)$. This estimate retains the complex empty rectangle in the absolute bound, including off the central arc. In the smaller range the error for the inverse hook approximation is $O_d(a e^{-(a-r-o(a))/L})$ relative to the real inverse product. Since $a-r\gtrsim a$, this is negligible even compared with the loss $\exp(-o(M/L))$ in D (34). The nondecreasing coefficients there use the surviving singleton hook.

It follows that every such base has strictly positive matched contribution before the crossings. At its radius $q_0=e^{-1/L}$, $L=o(M)$, the cost of a crossing term relative to the base is at most the ratio of their real new products, including pure and Laurent shifts, times $\exp(o(M/L))$. For the normal estimate this last factor includes the variance loss $O_d(\sqrt{1+M/L})$. For the smaller range it includes the concentration loss of D (34).

**Single deletions on the positive side.** As in [D, Section 8](../deficit-strips/Strips.md#8-paying-for-all-crossing-terms), each additional empty site costs at most $2e^{-R/L}$. The deficit singleton costs at most $C_d e^{d/L}$ per deletion summing over choices. For the positive singleton split the current shape into the rows longer than $t_d$ and a remaining diagram $\omega$ of size at most $(d+1)t_d$.

A deletion in a longer row has at most $d-1$ hooks above it, each costing at most two. The changed hooks in the same row telescope to at most $(1-q_0)^{-1}$, cancelled by the removed hook. The content costs at most two. With the initial power, all such choices cost at most $C_d e^{d/L}$. For a deletion in $\omega$, the hooks above that block cost at most $2^d$. Apply the hook ratio argument of (26) within $\omega$, keeping the initial exponent. Summing the branching ratios gives the bound
$$
              2^{d+1}e^{(d+|\omega|)/L}(1-q_0)|\omega|.
$$
This argument can be repeated after each deletion, with the same size bounds. Thus the combined singleton cost per letter is $\exp(o(M/L))$, also allowing the pure and Laurent factors $e^{2/L}$. The bounded exponential count of the crossing degree choices from D is absorbed as $M/L\to\infty$. The total cost relative to the receiving base is bounded by
$$
                   \exp(o(M/L))\sum_{u\ge1} e^{-u(R-o(M))/L}=o(1).
$$
This proves nonnegativity at the boundary, strict gain precisely at $B\ge H_j(n)$ and gain one at equality.

**Summing the steps.** For every $j$ we have $N(\mu_j)+N(\beta_j(n))=O_d(a+t_d^2)=o(B)$. Thus in the interior $B$ exceeds all the indices, and in the two other regimes only the identified $j$ can matter. These conclusions are uniform over the steps by passage to subsequences.

Take limits at $b$. If all ratios are below $\sqrt2$ in the limit, the last step gains and $B>H_\ast$, since $R_1$ is constant. If one is above, that same index stays above throughout and $B<H_\ast$. In the critical case that index has $R_j(n)\gtrsim M$ throughout. All the other indices are then $o(B)$ in (2). For $j=1$ the index $H_1(n)$ increases by one per step. For $j\ge3$, $R_j(n)$ drops by $j-1$ per step and the bounded increase of $N(\beta_j(n))$ cannot offset the decrease of the binomial. Hence the minimum is attained at the unique endpoint specified for that $j$ in (2). At equality only this step gains. This proves (4) and completes the argument.

## 9. A finite test using the two largest row indices

Formula (4) is asymptotic. At $a=17$, $b=18$, $d=5$ and
$$
                            \nu'=(15,15,15,15,14,1)
$$
it would predict a first gain at $93$ from $j=1$. The first gain is at $70$. We give a finite proof, sharpening the separation estimate of [D, Proposition 6](../deficit-strips/Strips.md#9-a-finite-formula-at-the-first-gain). The improvement uses the fact that in a given group each site uses distinct positions in each alphabet.

Take any odd $1\le j\le\nu_1$ and any step $a<n\le b$, with $\ell(\nu)\le a-2$ and $\nu_1\le B\le(ab-p)/2$. Write $\mu=\mu_j$, $\beta=\beta_j(n)$, $l=\ell(\mu)$, $R=R_j(n)$, $H=H_j(n)$ and
$$
                        F=f-j+1,\qquad r_0={\bf1}_{j=1}\beta_1 .
$$
Form a multiset by joining the following lists, with the first list empty for $l=0$.
$$
                (0,1,\ldots,l-1),\qquad
                (i-1+{\bf1}_{j=1})_{1\le i\le j}.
$$
Let $D_\ast$ be the larger of $l$ and the sum of the two largest entries, padding with zero if needed. Set
$$
                       e_\ast=\min\{R-D_\ast-1,\ F-R-r_0\}.                    \tag{31}
$$

**Proposition 4.** If $e_\ast\ge0$ and $B\le H+e_\ast$, the new minus old multiplicity at this step equals
$$
               [q^{B-H}]\frac{1-q}{
                  \prod_{i=1}^R(1-q^i)
                  \prod_{x\in\mu}(1-q^{h(x)})
                  \prod_{x\in\beta}(1-q^{h(x)})}.                              \tag{32}
$$
It is zero below $H$, one at $H$ and positive through this range above $H$ whenever the indices are legal. This assertion has no asymptotic inputs.

**Proof.** Use the unsplit pair of alphabets of Section 8. The assumptions imply $F\ge R+r_0$, $R\ge l+1$ and $R\ge j$. Every nonzero group therefore has positive alphabet length. At $v=k-R=0$ the two singleton diagrams must be $\mu,\beta$ and the empty count must be $R$. Their starting exponent is
$$
                          E_0=\binom R2+N(\mu)+N(\beta).
$$
All three shapes fit. Their content numerator exponents are at least $F-R+1$, since the positive singleton has length parameter $F-1$ and the deficit singleton has parameter $F+1$. By (9) the difference after removing the initial power has multiplier $q^{r_0}$ up to errors starting at degree $F-R+1$. As $H=j+E_0+r_0$, this gives (32) through the required range. A hook of length one from the empty column cancels $1-q$. Another comes from $\beta$, which is nonempty since $n>a$.

For $v>0$ first match both orientations by (9), adding a pure site to represent terms first seen on the old side. Write $r$ for the resulting new pure count, and $E'$ for the formal new starting exponent including any crossing monomial. Use the sum of initial exponents even for unsupported shapes. Then
$$
                   E'\ge E_0+v(R-D_\ast),\qquad
                   E'+r\ge E_0+r_0+v(R-D_\ast).                               \tag{33}
$$
Indeed the empty cost increases by at least $vR$. Bound all other groups outside the singletons by ordered copies of their defining spaces, and all crossings by their individual letters. For a nonzero transverse multiplicity there is a Pieri path from the remaining singleton shapes to $\mu,\beta$. Each nonsingleton site supplies vertical strips in the two blocks of combined size $m\ge2$. The saving in singleton exponents is the sum of the row indices minus one for these boxes. When $j=1$ include also one per deficit box for the possible loss of pure order. Thus the $m$ entries are drawn without replacement from the displayed multiset for this site. Their sum is at most $(m-1)D_\ast$ since the two largest cost at most $D_\ast$ and so does each further entry. Each crossing letter costs at most $D_\ast$, including a possible Laurent loss of one on a positive letter. A deficit crossing has nonnegative scalar exponent. This proves (33) by (30), since the other group initial powers are nonnegative.

For completeness, if $E'\le E_0+r_0+e_\ast$, then (33) gives $v\le r_0+e_\ast\le F-R$. The empty count fits. Every nonsingleton shape has height at most $v$ and length parameter at least $F-l$. The singleton heights are at most $l$ and $j$ respectively, so all shapes fit. Every non-pure numerator has exponent at least $F-R-v+1$, including the empty one. By (9) the difference starts no earlier than
$$
                      E'+\min(r,F-R-v+1).
$$
The first alternative exceeds $E_0+r_0+e_\ast$ by (33) and (31). So does the second, since $R-D_\ast\ge1$ and $F-R\ge r_0+e_\ast$. For larger $E'$ neither side can contribute. This completes the proof.

In the example above $j=5$ gives $\mu=(1)$, $\beta=(2,1,1,1,1)$, $R=11$, $F=13$ and $D_\ast=7$. Thus $H=70$ and $e_\ast=2$. The first three gains are $1,3,8$. The earlier test in D has allowance $11-2\cdot5-2=-1$ before imposing the alphabet constraint. The failure of the asymptotic maximum here comes from the large value of $N(\mu_1)$ at a width far from the relevant boundary.


## 10. Finite checks and scope

The [split calculation](separate.txt) separates all sites using extra letters, straightens the two remaining labels and compares with the unsplit extraction at 254 multiplicities. The [path calculation](restore.txt) compares direct characters with the three Pieri operations in Section 7 at 4,108 labels. The [pole calculation](poles.txt) tests the two cancellations of Section 5 at 89,568 coefficients, using rational arithmetic.

The [first coefficient calculation](edges.txt) checks (32) at 2,871 step indices on 176 choices of a step and tail. It includes 279 positive coefficients outside the earlier range of D. A separate set of six endpoint comparisons includes the example of Section 9. The [review](REVIEW.md) describes the checks and their shared inputs.

The sign estimates use $t=o(M)$ in (29), and boundedly many intermediate columns in the preceding optimization and inverse. No uniformity as $d$ grows is claimed. The finite checks do not verify the asymptotic estimates.
