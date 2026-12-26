# A two-column test without an upper width bound

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed comparison and its project inputs await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Statement

Fix $r\ge2$ and let $b>a$, $g=b-a$, $d=r+g\ge5$ and $c=b+r-2=a+d-2$ odd. Pad $\lambda\vdash ab$ of length at most $a$ to $a$ rows. Let $\delta$ be the bottom $r$ rows, $\Delta=|\delta|$ and put
$$
 E=\sum_{i\le a-r}(c-\lambda_i)_+,\qquad
 J=\sum_{i\le a-r}(\lambda_i-c)_+,\qquad
 H_j=\sum_{i\le a-r}(\lambda_i-c-j)_+ .
$$
Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$, and
$$
 D_t=\binom{2t-2}{t-1},\qquad B_t=\binom{2t-1}t,\qquad
 C_t=\binom{2t}{t+1}.
$$

**Proposition 1.** When $\delta_1<c+2$, positive $S$ forces the finite inequality
$$
   \boxed{\quad H_{C_r+2}
       +\sum_{i\le a-r}(c+2-D_r-\lambda_i)_+
          \le 2\big(2H_2+\Delta-a+B_r-rd\big).\quad}               \tag{1}
$$
In particular $2H_2+\Delta\ge a+r d-B_r$. No smallness assumption enters this implication. [Section 2](#2-a-finite-inequality-at-any-odd-width) gives the general version.

**Theorem 2.** There exist $\eta_r>0$ and $a_r$ such that for all $a\ge a_r$ and all indicated gaps,
$$
             \boxed{\quad E+(2H_2+\Delta-a)_+\le\eta_r a
                                      \quad\Longrightarrow\quad S\le T .\quad}
                                                                    \tag{2}
$$
**For $r=2$ one can omit $E$ in (2).** There is no hypothesis on the largest row or on $\delta_1$ in (2). Longer partitions have $S=0$. The allowance and onset are nonexplicit. Small $E$ with $\Delta$ near or above $a$ was already treated by [the large-bottom argument](../odd-bottom/Proof.md). At small $\Delta$ the new test permits $H_2$ up to about $a/2$. It is a condition on total mass beyond the second column of excess.

The [interval criterion](../odd-interval/Proof.md) allows a fixed number $K\le\binom{2d-4}{d-2}$ of excess columns plus a small error. Here the source equations force a bound involving $C_r+2$ instead. At gap one and $r=4$ those two numbers are $20$ and $58$. We give a positive family that reaches the latter number in [Section 4](#4-fifty-eight-columns-at-gap-one). The full ordinary conjecture remains open.

## 2. A finite inequality at any odd width

Take any odd integer $p\ge b$, $1\le t\le a$, with $\lambda_{a-t+1}<p$. Write $M=p-b$ and
$$
 A=\dim\operatorname{Sym}^M\mathbb C^t,\qquad
 D_\pm=\dim\operatorname{Sym}^{M\pm1}\mathbb C^t ,
$$
where a negative degree gives zero. Let $\alpha,\beta$ list the positive excesses and deficits from $p$ on the first $a-t$ rows, each sorted decreasingly. Put $J_p=|\alpha|$, $E_p=|\beta|$. Then $S>0$ implies
$$
     \sum_i(\alpha_i-D_+)_+ + \sum_i(\beta_i-D_-)_+
                \le 2(J_p+E_p-a+A).                               \tag{3}
$$
This implication does not need $d\ge5$, $b>a$ or the particular parity of $c$.

**Proof.** By the [mixed Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity) and [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization), a positive source gives a nonzero highest space of types $\alpha,\beta$ on alphabets $X,W$ inside the free exterior algebra on sites
$$
  \operatorname{Sym}^{M+i-j}F\otimes\operatorname{Sym}^i X
                       \otimes\operatorname{Sym}^j W,\qquad F=\mathbb C^t,
$$
using $a$ sites and nonnegative degrees. Indeed the shift and duality at $p$ give the positive label $(p-\lambda_a,\ldots,p-\lambda_{a-t+1},\beta)$ and negative label $\alpha$. The first $t$ entries dominate $\beta$ by the partition order, $t+\ell(\alpha)+\ell(\beta)\le a$, and odd $p$ gives exterior site symmetry. These are the [two-alphabet steps](../linear-sites/Proof.md#2-the-transposed-model) before transposing any letters. Here we forget the core and kernel conditions after taking highest types in the two alphabets.

Split by counts $n_{ij}$ at the site degrees $i,j$. This preserves both alphabet actions, so some nonzero component has the required highest types. There are at most $A$ empty sites because they are exterior. The number of letters on sites of total degree at least two satisfies
$$
 R=\sum_{i+j\ge2}(i+j)n_{ij}
       \le 2\sum_{i+j\ge2}(i+j-1)n_{ij}
       =2(J_p+E_p-a+n_{00}) .
$$
The two degree-one factors are exterior powers of $\mathbb C^{D_+}\otimes X$ and $\mathbb C^{D_-}\otimes W$. By exterior Cauchy their corresponding alphabet labels have largest parts at most $D_+,D_-$ respectively. The other sites can add at most $R$ boxes in total to these two labels, by Littlewood–Richardson containment. This proves (3). $\square$

For (1) choose $p=c+2=b+r$ and $t=r$. Now $A=B_r$, $D_+=C_r$, $D_-=D_r$ and
$$
             J_p=H_2,\qquad E_p=H_2+\Delta-rd
$$
by the area equation. This gives (1) exactly. The use of the shifted width retains the contribution of the bottom $r$ rows in the constant.

## 3. Proof of the comparison

Suppose (2) fails with $a\to\infty$, $E=o(a)$ and $(2H_2+\Delta-a)_+=o(a)$. Such a sequence exists if the uniform constants do not. If $r=2$ and only $(2H_2+\Delta-a)_+=o(a)$ is assumed, then $E=o(a)$ follows as well. Indeed if $\delta_1\ge c+2$ then $E=0$ by order. Otherwise $D_2=2$ and (1) bounds $E$ directly since failures have positive source.

Apply the [odd-width reductions](../odd-triples/Proof.md#2-the-two-possible-ranks) using $E=o(a)$, before any condition on $H_3$. Write $\tau$ for the transpose of the excess partition at $c$. We can take $d=O(\log a)$, $b\sim a$, $\delta_r<13g$ and
$$
                     \Delta,\tau_1\le (1-\kappa)a
$$
for some $\kappa>0$. Set $\Psi=a-J+2H_2$ and note $J+\Delta=2a+r(d-2)+E$. Thus $\delta_1<c$ eventually. By (1), since failures have $S>0$,
$$
           H_{C_r+2}=o(a),\qquad
                2H_2+\Delta-a=o(a),\qquad \Psi=o(a).
$$
In the middle equality the lower bound is from (1), and the last equality uses the area equation. In particular
$$
              \tau_1+\tau_2=a+(J-a)/2+o(a),\qquad
                     \kappa a-o(a)\le J-a\le a+o(a).               \tag{4}
$$

Pass to limits of the first $C_r+2$ parts of $\tau$ divided by $a$ and count the positive limits, say $k$. If $k\le3$ then $H_3=o(a)$ and [the three-column theorem](../odd-triples/Proof.md#1-statement) applies. Otherwise
$$
                4\le k\le C_r+2,\quad \ell=k-2\le C_r,\quad
                \tau_k\asymp a,\quad H_k=o(a).
$$
These are the hypotheses of the [two-matrix boundary argument](../odd-interval/Boundary.md), with (4), except that the previously imposed upper bound on $k$ can be smaller. We check the larger range of the boundary argument explicitly.

* In [the source estimate](../odd-interval/Boundary.md#1-source-counts) the first two row letters are the single matrix and the next $\ell$ give the triple matrix. The proof uses fixed $k$ only. By (4) the sum of the first two weights is within $o(a)$ of the upper bound (3) of the interval proof. Each pure initial odd site other than a single on the first two letters or a triple containing both then costs at least one unit of slack. Since $k$ is fixed, the remaining $Z$ degree after setting aside those triples is $o(a)$. The row partition available on the single matrix after subtracting the triple count with the recorded pair correction has second part $a-\tau_1+o(a)$ and size exceeding $\Delta$ by $(J-a)/2+o(a)$. The bottom distribution uses heights one and two alone.
* In [fixed dimension](../odd-interval/Boundary.md#2-fixed-dimension) the normalization on singles has just two initial letters, with the remaining letters in its later block. It requires no independence of $k$ forms on the singles. We need $\ell$ spare columns of triple coordinates, $\ell$-row rectangles on the degree $d+1$ forms and a positive exponent gain on those rows. All follow from
$$
    C_r\le C_{d-1}=\frac{d-1}{d}D_d,\qquad
    C_d=\frac{2(2d-1)}{d+1}D_d\ge3D_d,\qquad
                            D_d=\binom{2d-2}{d-1} .
$$
Indeed $C_d-C_r\ge\ell$, the [balanced symmetric plane criterion](../odd-bottom/Planes.md#2-balanced-planes-in-symmetric-powers) applies through height $\ell$, and $C_d-\ell-C_r+1>0$. The $kd$ odd parameters in the clearing argument remain bounded. The exponent beyond the source cost is
$$
          2(D_d-D_r-1)-d^2-1-\binom r2+\ell(C_d-\ell-C_r+1)>0
$$
as in that proof.
* For $d\to\infty$, $C_r+2$ is fixed and eventually satisfies $C_r+2\le D_{d-1}$. Thus [the interval theorem](../odd-interval/Proof.md#1-statement) applies directly with $K=C_r+2$ because $E+H_{C_r+2}=o(a)$.

These exhaust the subsequences and prove (2). $\square$

## 4. Fifty-eight columns at gap one

Take an integer $y\ge5$ and put
$$
 \begin{gathered}
 r=4,\quad d=5,\quad a=57604+112y,\quad b=a+1,\quad c=a+3,\\
 x=28y-132,\qquad m=56y,\qquad h=1991+y,\qquad l=1992+x+m,\\
 \lambda=((c+58)^h,\ c+3,\ (c+2)^{l-h-1},\
                     c^{a-4-l},\ 3,0,0,0).
 \end{gathered}
$$
Here $4\mid x$, $|\lambda|=ab$, $E=H_{58}=0$, $\Delta=3$, $\tau=(l,l,h+1,h^{55})$ and $H_2=56h+1$. In particular
$$
                   2H_2+\Delta-a=165393,\qquad H_{57}=h .
$$
The first value is constant and the second is linear in $a$. Thus the example falls under (2) for all sufficiently large $y$.

To show $S>0$ take the full empty and pure pair volumes in dimension four on $58$ row letters. These have $10$ and $35\binom{58}2=57855$ sites. Use the following additional factors in the commuting variables.

1. On the first two rows of singles take the [cubic pencil invariant of width four](../odd-bottom/Proof.md#7-a-positive-adjacent-family) to power $x/4$. It supplies row weight $(x,x)$ and constant core weight $3x/2$.
2. On the first three rows of singles take the [cube of the ternary determinant](../odd-triples/Proof.md#7-an-adjacent-family-with-nine-bottom-boxes) on the first three core letters. It has row weight $(1,1,1)$ and core weight $(3,3,3,0)$.
3. The $12Z$ triples for the $56$ remaining rows form a square matrix on the $56$ quintic monomials. Take its determinant to power $y$. The first two letters each occur $m$ times and the other $56$ each occur $y$ times. This polynomial is highest since replacing a later letter by the first or second repeats a letter. Its core weight is constant $70y$.

Apply the $4\cdot58=232$ core contractions in a fixed order. All equations hold by anticommutation and there are no deficit letters. In the component with exactly $57855-232$ pure pairs every contraction must act on the pair volume. The corresponding matrix has rank $232$. A tuple of linear forms $l_i$ in the kernel would satisfy $u_i l_j-u_j l_i=0$ on the cubic singles, and two coprime cubics force every $l_i=0$. This argument requires no linear independence of all $58$ cubics. The coefficient of the contracted volume is therefore a nonzero polynomial. Its product with the three indicated factors is still nonzero in the commuting variables.

Together the volumes and contractions contribute constant row weight $57\cdot35-4=1991$ and constant core weight $5+57855-58=57802$. This gives the required $\tau$ and core label
$$
                (57802+3x/2+70y)^4+(3,3,3,0)=(c,c,c,c-3)
$$
with the exponent four denoting repeated parts. The core label pairs with $\delta=(3,0,0,0)$. The site count is $57865+2x+3+m=a$. Hence $S>0$ for every indicated $y$. In particular in (1) one cannot replace $H_{58}$ by $H_{57}$ at $r=4$ even if one allows an additional constant independent of $a$.
