# A uniform comparison at the even half-height boundary

Research draft of 25 December 2026, developed with OpenAI Codex. This is a proposed proof. The argument and its project inputs await independent mathematical review and formal verification. We work over $\mathbb C$.

## 1. Results

Fix $r\ge2$. Put $b=a+g$, $g\ge1$, $d=r+g$ and $c=b+r-1$. Take $c$ **even**. For $\lambda\vdash ab$ with at most $a$ parts, pad to length $a$ and set
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
   E=\sum_{i\le a-r}(c-\lambda_i)_+,\qquad
   h=\#\{i\le a-r:\lambda_i>c\}.
$$
A longer partition has $S=0$ by Pieri.

**Theorem 1.** There are constants $\eta_r,C_r>0$ and $a_r$ depending only on $r$ such that for all $a\ge a_r$ and **all** $g\ge1$ of the indicated parity,
$$
          \boxed{\qquad E+(a-2h)_+\le\eta_r a
                     \quad\Longrightarrow\quad T\ge S .\qquad}     \tag{1}
$$
Under the same hypothesis $T\ge C_r a^5 S$ whenever $b\le a^2$. In fact for suitable choices of the constants and of $g_r$ we have
$$
 \begin{array}{ll}
 g_r\le g\le 2e^{280}\log b &\Longrightarrow\quad T\ge a^{d^3}S,\\
 g>2e^{280}\log b,\quad b\le a^2 &\Longrightarrow\quad T\ge e^{ga/8}S .
 \end{array}                                                       \tag{2}
$$
Logarithms are natural. The constants and onset in (1) are nonexplicit.

The [fixed-gap theorem](../paired-sites/Proof.md#1-statement) allowed the constants to depend on $g$. Here the key range is $g$ increasing arbitrarily slowly with $a$. The [lift](Lift.md) uses separately normalized row positions and tracks a common nonzero scalar through two projections. This allows the [interpolation argument](Forms.md) to impose the core and row conditions despite a growing core. [Section 6](#6-an-explicit-nonvanishing-result) gives a separate finite nonvanishing criterion for $S$.

The ordinary Foulkes conjecture remains open in this work. In particular, small $E$ alone gives a [uniform result at odd width](../wide-sites/Proof.md#1-results). The even case here still needs control of $h$.

## 2. Reductions

The second line of (2) follows from the [orders of minors bound](../orbit-orders/Orders.md#1-two-bounds), as in the [large-gap reduction](../wide-sites/Proof.md#2-reduction-to-several-long-rows-of-the-transpose), which works for both parities. Indeed for $E\le a$ we have $N_b=\sum_i\min(\lambda_i,b)\ge(a-r)b-E\ge ab/2$ eventually. If $g\ge b/4$ and $b\le a^2$, then $gN_b\ge b^2\sqrt b/8\ge e^{280}b^2\log^2 b$ eventually. For $g<b/4$ we have $\lambda_{\lfloor b/2\rfloor+1}\ge b/2$ eventually, since otherwise at least $b/4-O_r(1)$ counted rows each lose more than $b/2$ boxes. In the latter case the second order criterion applies. For $b>a^2$ use [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98).

For the first line of (2) suppose there are failures with
$$
 a\to\infty,\quad g\to\infty,\quad g\le2e^{280}\log b,\quad
 E+(a-2h)_+=o(a),\qquad S>0,\quad T<a^{d^3}S .                      \tag{3}
$$
It suffices to exclude such sequences. If no uniform allowance, onset and lower gap threshold worked one could take $a,g\ge j$ and allowance $1/j$ for each $j$. In (3), $b\sim a$, $d=O(\log a)$ and every fixed polynomial in $d$ is $o(a)$.

Eventually the last $r$ rows $\delta$ are below $c$. Otherwise the total excess over $c$ is at most $ab-(a-r+1)c=(r-1)(d-1)$, contradicting $h\ge a/2-o(a)$. Write $\Delta=|\delta|$. Through row $a-r$ let $\alpha,\beta$ be the positive excesses and deficits in decreasing order. Put
$$
       \tau=\alpha',\qquad \tau_1=h,\qquad
              J=|\tau|=a+r(d-1)+E-\Delta .
$$
Use the [even transposed model](../paired-sites/Proof.md#2-the-two-families) with core dimension $t=r,d$ and site count $n=a,b$, respectively. Its free supercommutative generators
$$
       \operatorname{Sym}^{t-1+i-j}F\otimes
           \operatorname{Sym}^j W\otimes\bigwedge^i Y,\qquad
      i,j\ge0,\quad j\le t-1+i                                    \tag{4}
$$
have parity $i\bmod 2$. Use highest types $\beta,\tau$ on $W,Y$ of dimensions $\ell(\beta),\ell(\tau)$. Take the joint kernel of the [three operator families](Lift.md#1-the-assertion), tensor with $\mathbb S_\delta F$ and take core special linear invariants. This gives $S,T$ respectively, since $t+\ell(\alpha)+\ell(\beta)\le n$ on the original alphabets. The total core degree including the auxiliary tensor is $tc$.

## 3. The source space

Call a site pure when $j=0$. Use
$$
       G_t=\binom{2t-2}{t-1},\qquad D_t=\binom{2t-1}t,\qquad
       B_t=\binom{2t}{t+1}
$$
for the core dimensions on pure sites with $i=0,1,2$. In a source monomial of weight $\tau$, the first row letter $y$ occurs on $h$ sites. Write $s_1$ for the number with $y$ and $i=1$. By exterior multiplication on the pure ones $s_1\le D_r+E$. Counting row letters gives
$$
 \Delta+\sum_{y\text{ absent}} i+
      \sum_{y\text{ present},\,i\ge3}(i-2)
                    =a-2h+r(d-1)+E+s_1 .                           \tag{5}
$$
In particular $h\sim a/2$, $\Delta=o(a)$ and $J\sim a$. Outside pure empty sites and pure pairs containing $y$, both site count and total row degree are $O_r(1+d+E+(a-2h)_+)$, since a nonpure site uses a deficit and $i\le3(i-2)$ for $i\ge3$.

On the rows after $y$, the pure pairs containing $y$ give a polynomial ring with $B_r$ core coordinates per row. Cauchy and then Pieri on the other row positions show that $\sum_{i>1+B_r}\tau_i=o(a)$. Here the highest vector of type $\tau$ is highest also on the later rows with type obtained by dropping the first part, and we can decompose by the site counts used in (5). Pass to a subsequence with limits for $\tau_i/a$ through index $1+B_r$. Let $l$ be the number of positive limits after the first, so
$$
    1\le l\le B_r,\qquad \tau_{l+1}\asymp a,\qquad
      \sigma=(\tau_{l+2},\ldots),\qquad H=|\sigma|=o(a).
$$
Split $Y=\langle y\rangle\oplus Z\oplus V$, $\dim Z=l$, $U=\langle y\rangle\oplus Z$, with $V$ for $\sigma$.

Set aside $n_p$ pure empty sites $p$ and $n_q$ pure pairs $q$ on $y\wedge Z$. On the $n_0=a-n_p-n_q$ residual sites, including the auxiliary tensor, consider the free spaces with the following conditions.

* Keep highest types $\sigma,\beta$ on $V,W$, a fixed count $u\le(l+1)D_r$ of pure linear sites on $U$ and total $U$ degree $J-H-2n_q$.
* If $l\ge2$ fix $y$ degree $h-n_q$ and **all individual weights** on $Z$. If $l=1$ retain highest type $(h-n_q,\tau_2-n_q)$ on $U$, since each $q$ transforms by the determinant there.

Use only choices compatible with the full weights in the free source. Let $N$ be the largest such dimension and take counts attaining it. There are polynomially many choices in $a$ of bounded exponent depending only on $r$, and the $p,q$ monomials use at most $G_r+lB_r$ variables. Ignoring all other equations gives
$$
                               S\le a^{O_r(1)}N .                    \tag{6}
$$
By (5) and the bound $H$ on pairs on $y\wedge V$, the sum of the residual site count, row and deficit degrees and old core degree including auxiliary is bounded by
$$
                  M=C(r)(1+d+E+(a-2h)_++H)=o(a)
$$
for some fixed $C(r)$. In particular $n_p,n_q\sim a/2$.

## 4. Filling the empty sites

Apply the [lifting lemma](Lift.md#1-the-assertion). Its torsion-free module $\mathcal H$ over the target polynomial ring $\mathbb C[p,q]$ contains $N$ vectors independent over its field. They lie in a core submodule $L_0$ of spread $O_r(M+d^3)=o(a)$, using their core span. Their common site count is $n_0-z+L_p+l L_q$, with $L_p,L_q=o(a)$ and
$$
        z=J-H-h-n_q\ \text{for }l\ge2,\qquad z=0\ \text{for }l=1 .
$$
All further operations through Section 5 take place in the leading components in $\mathcal H$.

For $l\ge2$ we need to add row type
$$
            \kappa=(\tau_2-L_q,\ldots,\tau_{l+1}-L_q)
$$
from the $q$ variables since the vectors transform by $\det_Z^{L_q}$. Each entry also contributes one $y$, giving final $y$ degree $h-n_q-z+lL_q+|\kappa|=h$. For $l=1$ the vectors are already highest on $U$ of type $(h-n_q+L_q,\tau_2-n_q+L_q)$. Put $\kappa=(n_q-L_q)$ for this case. The $q$ factors add this many determinants of $U$. In both cases
$$
             |\kappa|=n_q+z-lL_q,\qquad \kappa_l\asymp a .
$$
Consequently the missing number of empty sites is
$$
                             X=n_p+g-L_p\sim a/2 .
$$

Inside $R^p_X=\operatorname{Sym}^X(\operatorname{Sym}^{d-1}F)$ take a core submodule $P_X$ of at least half the dimension and of spread $o(a)$. Indeed, the [Casimir trace calculation](../generic-ground/Ground.md#4-how-much-of-a-symmetric-power-has-small-spread) now gives mean eigenvalue
$$
             \frac{(d-1)^2(2d-1)}{d}\,\frac{X(X+G_d)}{G_d+1}.
$$
The first factor is the eigenvalue on highest weight $(d-1,0,\ldots,0)$. For a traceless generator, its eigenvalues on the symmetric power are the sums over uniform weak compositions of $X$ on $G_d$ coordinates. The average square is the single-factor average square times $X(X+G_d)/(G_d+1)$ as in the cited calculation. The Casimir dominates half the squared spread. Keeping eigenvalues at most twice the mean gives the claim, since $d^2/X\to0$ and $d^2/G_d\to0$.

Put $L_1=P_X L_0$. It has spread $o(a)$ by the tensor product bound and
$$
              \dim L_1\ge \tfrac12 N\binom{X+G_d-1}{G_d-1}.        \tag{7}
$$
Indeed a relation among the products with the $N$ field-independent vectors would be a polynomial relation over the empty variables. At this point the core degree $e$ is common, including the auxiliary tensor, and satisfies
$$
                       e+(d+1)|\kappa|=dc .                        \tag{8}
$$
This follows equally from the final count $(d-1)b+J-E+\Delta=dc$.

## 5. Filling the pairs

For $l\ge2$ choose the common step $w$ in [Section 4 of the interpolation argument](Forms.md#4-consequences). It is divisible by $d$ and polynomially bounded in $d$. On the first $i$ rows of $q$ we have a nonzero core invariant of highest row type $(w^i)$ for every $1\le i<l$. Split the differences by
$$
 \kappa_i-\kappa_{i+1}=w m_i+e_i,\qquad 0\le e_i<w,\qquad
 \mu_l=0,\qquad \mu_i=\sum_{j=i}^{l-1} e_j .
$$
Use the auxiliary row representation
$$
      A=\det_Z^{\mu_1}\otimes(\mathbb S_\mu Z)^*,\qquad
      \nu_i=\mu_1-\mu_{l+1-i}
$$
of highest weight $\nu$ and polynomially bounded degree. Set
$$
          t=l\kappa_l+|\mu|,\qquad L=L_1\otimes A,\qquad
          m=lL_q+|\nu| .
$$
For $l=1$ simply use $t=\kappa_1$, $L=L_1$, $m=0$ and omit the row group. In both cases $t\asymp a$ and $m=o(a)$. Also $e+(d+1)t$ is divisible by $d$ by (8), since $|\kappa|-t$ is divisible by $d$. For $l\ge2$ we have $m+t=l(L_q+\kappa_l+\mu_1)$.

Use [the module estimate](Forms.md#4-consequences) for degree $d+1$ forms in $d$ variables with $k=l$. Torsion-freeness over the $q$ subring persists on tensoring with $A$. The required estimate on $t$ holds eventually since the spread of $L$ and $m$ are $o(a)$ and all fixed polynomials in $d$ are $o(a)$. Thus the dimension of simultaneous special linear invariants in $\mathbb C[q]_t L$ is at least
$$
                   \frac{\dim L_1}{(e+1)^{d^2}(m+1)^{l^2}} .        \tag{9}
$$
For $l\ge2$, duality and the scalar degree make this a lower bound on the number of independent row highest vectors of type $(L_q+\kappa_l+\mu_i)_i$ in the core invariants of $\mathbb C[q]_t L_1$. Multiply them by the reserved invariants of weights $(w^i)$ to the powers $m_i$. These are highest on the full $Z$ since only the first $i$ rows occur. Multiplication is injective by torsion-freeness. The final type is exactly $(\tau_2,\ldots,\tau_{l+1})$. For $l=1$ every degree-$t$ multiplier gives the required determinant shift on $U$.

The prescribed additions between rows have already been imposed in $\mathcal H$, so these highest vectors give the full type $\tau$. Equivariant splitting back to solutions now gives (9) as a lower bound for $T$. Since $G_d\ge d^5$ eventually,
$$
       \binom{X+G_d-1}{G_d-1}
       \ge\binom{X+d^5-1}{d^5-1}\ge(X/d^5)^{d^5-1}
       \ge a^{(d^5-1)/2}
$$
eventually. The losses in (6), (7) and (9) total at most $a^{O_r(1+d^2)}$ by (8). This contradicts (3).

Thus the first line of (2) holds with uniform constants. Take a positive minimum of the allowance there, one, and the allowances of the [fixed-gap theorem](../paired-sites/Proof.md#1-statement) for the finitely many $1\le g<g_r$. Take a common onset and a common positive lower constant for the $a^5$ gain there. Both gains in (2) dominate $a^5$ eventually. Section 2 covers the remaining large $b$. This proves Theorem 1. $\square$

## 6. An explicit nonvanishing result

Here $r=3$, $g\ge1$, $b=a+g$ is even and $c=b+2$. Let $\beta$ be any partition into even parts, including the empty partition, with $E=|\beta|$ and $\beta_1=0$ in the empty case. Put
$$
                   h=(a+3g+6+E)/2 .
$$

**Proposition 2.** If
$$
                       a\ge 3g+50+2E+3\beta_1,                     \tag{10}
$$
then the partition
$$
        \lambda=((c+2)^h,c^{a-3-h-\ell(\beta)},
                     c-\beta_{\ell(\beta)},\ldots,c-\beta_1,0^3)
$$
has $S>0$. In fact
$$
        S\ge\left\lfloor\frac{a-3g-50-2E-3\beta_1}{12}\right\rfloor+1 .       \tag{11}
$$

The expression for $h$ is integral. We have $h+\ell(\beta)\le a-3$ by $\ell(\beta)\le E/2$ and (10), and $\beta_1<c$. The size is $(a-3)c+2h-E=ab$.

**Proof.** Use (4) in dimension three with rows $U=\langle y_1,y_2\rangle$ of type $(h,h)$ and with no auxiliary tensor. Write
$$
     P_{ij}=[x_i x_j\,;\,1],\qquad
     q(f)=[f\,;\,y_1\wedge y_2],\quad f\in\operatorname{Sym}^4 F .
$$
For the deficits take the symmetric matrix of all empty entries on $F\oplus W$. For each $j\le\ell(\beta)$ take its leading principal minor of size $3+j$ to the power $(\beta_j-\beta_{j+1})/2$, with missing parts zero. Their product $D_\beta$ is killed by $A$ since adding core rows and columns to the deficit rows and columns preserves the determinants. It is highest of weight $\beta$ by the same operation within $W$. It is core special linear invariant, has no row letters and uses $E/2+3\beta_1/2$ sites. It is nonzero on the identity matrix.

To impose the six core contractions $B_{i,a_0}$ on pure variables, invert $\det P$ and define the odd entries
$$
    T_{i,a_0}=\frac15\sum_{j,k}(P^{-1})_{jk}
                          [x_i x_j x_k\,;\,y_{a_0}],
          \qquad 1\le i\le3,\quad 1\le a_0\le2 .
$$
Then $B_{m,b_0}T_{i,a_0}=\delta_{mi}\delta_{a_0b_0}$. Indeed differentiating the first core position gives the trace $3$ and the other two positions give one each. These entries transform as $F\otimes U$ by inverse matrix contraction. Apply
$$
                \mathcal P=\prod_{i,a_0}(1-T_{i,a_0}B_{i,a_0})
$$
to any polynomial in $p,q$ (here $p$ denotes all entries of $P$). Each factor projects to the corresponding kernel. Different factors commute by the odd signs and the displayed derivatives. The product is equivariant for the core and row groups. For example it extracts the term of degree zero in the $T$ variables in the expansion with coefficients in the joint kernel. Indeed one successively writes $f=(1-T_i B_i)f+T_i B_i f$ for the six indices, obtaining such an expansion, unique by applying products of the contractions and the projection. Both the kernel and the span of the $T$ variables are stable. Equivalently the projection has kernel the ideal of those variables and is the identity on the joint kernel.

Multiplying by $(\det P)^6$ clears all denominators, since each of the six factors contributes at most one and the contractions kill $P$. The result at zero pure linear entries is the original polynomial times $(\det P)^6$. The projection preserves site degree and the row representation. It uses no deficits, so $A,C$ vanish on its output.

We need core invariants of bidegree $(X,h)$ in $(p,q)$, with
$$
 \begin{aligned}
        X&=a-h-E/2-3\beta_1/2-18\\
         &=(a-3g-42-2E-3\beta_1)/2\ge4 .
 \end{aligned}
$$
Indeed $D_\beta$ and the determinant clearing cost the indicated site counts. We have $X\le h$ and $X\equiv h\pmod3$. Use three invariant polynomials.

* $A_p$ uses three quadratic sites with two ordered determinants, one on each position across the three sites.
* $A_q$ uses three quartic sites with four ordered determinants in the same way.
* $B_0$ uses two quadratic and two quartic sites. Each of four ordered determinants takes one position from each quartic and a third from a quadratic, using the first quadratic twice and the second twice.

Insertion of the alternating tensor on every indicated triple makes each polynomial core special linear invariant. On diagonal points taking values $p_i,q_i$ on the respective pure powers and zero otherwise, $A_p,A_q$ are six times the products of their three values, and
$$
                       B_0=2\sum_i p_i^2\prod_{j\ne i}q_j .
$$
Indeed the two quartics must have distinct labels and both quadratics must have the remaining label. All four signs agree. Hence $B_0^3/(A_p^2 A_q^2)$ is nonconstant, already for all $q_i=1$ and variable $p_i$.

Take all integers $m$ with $0\le2m\le X$ and $2m\equiv X\pmod3$. The polynomials
$$
                     B_0^m A_p^{(X-2m)/3} A_q^{(h-2m)/3}            \tag{12}
$$
are independent since successive quotients are the nonconstant rational function just exhibited. The smallest possible $2m$ is at most four and the step is six, giving at least $1+\lfloor(X-4)/6\rfloor$ choices. Apply $(\det P)^6\mathcal P$ and multiply by $D_\beta$. Independence follows on setting the pure linear variables to zero, since the extra factors are common nonzero polynomials. The result has $a$ sites, row character $\det_U^h$, deficit highest type $\beta$, all three operator equations and core special linear invariance. This proves (11). $\square$

For example let $g$ equal $\lfloor\log a\rfloor$ or that integer plus one to make $b$ even. Take $\beta=(2^m)$ with $2m/a\to\rho$ for any fixed $0<\rho<\min(\eta_3,1/4)$. Condition (10) holds eventually. Then $S$ grows at least linearly in $a$, $h>a/2$ and the first line of (2) applies eventually. Both the number of short rows above the three zeros and the gap tend to infinity. The size criterion (10) is for the source alone.
