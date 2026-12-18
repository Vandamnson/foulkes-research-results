# The analytic factor after extracting the short rows

Research draft. Fix $r\ge3$, $s\ge0$ and a constant $C>1$. Use the notation of [Mixed](../mixed-center/Mixed.md), with
\[
           C^{-1}n\le d\le Cn,\qquad 0\le\beta_1\le c\le n .
\]
When $s=0$ the lower label is empty. Set $D=\binom{d+r-1}{r-1}$, $N=n-r$, $J=s_\beta(1^N)$ and
\[
 \begin{split}
   R(X)&=[s_\beta(Y)]P(X,Y)F_n^\epsilon[W_d(X,Y)],\\
   g(w)&=\mathbb E e^{\langle w,U\rangle},\qquad
   g_d(w)=D^{-1} h_d(e^{w_1/d},\ldots,e^{w_r/d}).
 \end{split}
\]
Here $U$ is uniform on the simplex $\sum u_i=1$, $u_i\ge0$, and the bracket is bilinear. Thus $R$ is a symmetric polynomial homogeneous of degree $nd+|\beta|$. Write $e^{w/d}$ for the indicated alphabet.

**Proposition.** On any fixed closed real ball in $\mathbb R^r$, there are uniform constants $c_0,C_0>0$ and a fixed complex neighborhood of that ball such that
\[
       R(e^{w/d})=\frac{D^n}{n!} J\, g(w)^n\, H_n(w),\qquad
             |H_n(w)|\le C_0,\qquad H_n(h)\ge c_0\quad(h\text{ real}).       \tag{1}
\]
Here $H_n$ is holomorphic and symmetric, the final lower bound is for the real ball, and $n$ is sufficiently large. For every $h$ in the same ball and all real angles $t$,
\[
       \frac{|R(e^{h/d+it})|}{D^n J g(h)^n/n!}
             \le C_1 n^{C_1} e^{-c_1 n\min(1,d^2\delta(t)^2)},      \tag{2}
\]
where $\delta(t)$ is the maximum pairwise circular distance of the angles.

## 1. Approximating the single-site character

Uniformly on compact complex sets, $g_d(w)=g(w)+O(1/d)$. Indeed use the first $r-1$ simplex coordinates. On the mesh of size $1/d$ the exponential is uniformly bounded and Lipschitz. The cubes intersecting the boundary have total volume $O_r(1/d)$ by the finitely many faces, and the same Riemann sum applied to the constant function supplies the normalization. Choose a bounded complex neighborhood of the ball on which $g$ stays bounded away from zero by compactness and positivity on the ball.

Put $G(Y)=\prod_j(1-Y_j)^{-1}$. The cycle terms now are
\[
    U_l(w,Y)=\sum_{j\ge0} h_{d+j}(e^{l w/d}) h_j(Y^l).
\]
On $|Y_i|\le0.70$, uniformly on this neighborhood,
\[
 \frac{U_1(w,Y)}{D g(w)G(Y)}=1+O(1/d),\qquad
                           |U_l(w,Y)|\le D C_2^l\quad(l\ge1).      \tag{3}
\]
For the first claim, the term at $j$ after division by $D$ uses the dimension ratio $\prod_{i=1}^{r-1}(1+j/(d+i))$ and $g_{d+j}((1+j/d)w)$. For $j\le d$ their product differs from $g(w)$ by $O((1+j)/d)$ by the compact estimate and the derivative bound for $g$. For $j>d$ the absolute value is at most $(1+j/d)^{r-1}e^{C_3(1+j/d)}$. The geometric decay of $h_j(|Y|)$ pays the sum. For $l\ge1$ the same upper bound with $l C_3$ in the exponent works with $h_j(|Y|^l)$, since $0.70 e^{C_3/d}<0.75$ eventually. These bounds hold on a neighborhood of the polydisk. The absolute bounds also hold when $w=h+i d t$ for arbitrary $t$ with $h$ in the real ball.

## 2. The analytic factor

On the complex neighborhood $|U_1|\ge c_2 D$. The unsigned estimates in the cycle expansion of [the mixed local calculation, Section 2](../mixed-center/Local.md) apply using (3). In detail, with $w_l=\epsilon^{l-1} n^l U_l/(lU_1^l)$ one has $|w_2|\le C_4$ and $\sum_{l\ge3}l^2|w_l|\le C_4/n$ since $D\ge c n^2$. For a tuple of nonsingleton counts the normalized falling factorial $n^{\underline K}/n^K$ differs from one by at most $K^2/n$, where $K$ is their total number of sites and the numerator is zero above $n$. Summing the absolute exponential series with this bound gives
\[
                  n! F_n^\epsilon[W_d]/U_1^n
                     =\exp(\epsilon n^2 U_2/(2U_1^2))+O(1/n).
\]
Consequently the two-alphabet expression before extracting $s_\beta$ equals
\[
             \frac{D^n}{n!}g(w)^n G(Y)^N\,\left(A_n(w,Y)+O(1/n)\right),
\]
where
\[
  A_n=P(e^{w/d},Y)G(Y)^r
              \left(\frac{U_1}{D g(w)G(Y)}\right)^n
                             \exp(\epsilon n^2 U_2/(2U_1^2)).
\]
The analytic remainder is uniformly bounded by $C_5/n$ on the polydisk. Indeed $n/d$ is bounded and the power in parentheses in $A_n$ has base $1+O(1/d)$ by (3). The same argument bounds $A_n$ uniformly. For real $w=h$ and $0\le Y_i\le0.56$, this function is positive and uniformly bounded below, since each contraction factor $1-e^{h_j/d}Y_i$ is bounded below and the real exponential is bounded away from zero. Apply [Extraction](../mixed-center/Extraction.md) with $B_j=\beta_j+s-j$, $z_j=B_j/(N+B_j)$. We have $z_j\le0.56$ eventually and
\[
                        H_n(w)= A_n(w,z)+O(1/n).
\]
This gives (1), including holomorphy from the exact definition. The bound also controls derivatives on smaller neighborhoods by Cauchy estimates.

## 3. Angles away from the saddle

For the $j=0$ summand at $w=h+i d t$, the distribution on degree-$d$ compositions tilted by $e^{h\cdot X/d}$ dominates a fixed positive fraction of the uniform distribution because $h$ is bounded. It is thus a mixture with that fraction of the uniform law. The geometric sum estimate [Local, (4)](../rectangular-labels/Local.md) implies
\[
    |h_d(e^{h/d+it})|
       \le Dg_d(h)(1-c_3 E),\qquad E=\min(1,d^2\delta(t)^2)
\]
since $r$ is fixed. Take the radii $T_j=\max(1,B_j)/(N+\max(1,B_j))$ in the lower letters. For all other summands use the absolute values at real $h$ and $T$. Subtracting the saving from $j=0$ in (3) gives
\[
              |U_1|\le Dg(h)G(T)\exp(C_6/d-c_4 E).
\]
Use this upper bound as the singleton factor and the absolute bounds of (3) for the remaining cycles. The singleton majorant is at least a fixed multiple of $D$, so the unsigned exponential series on the other cycles again costs a bounded constant. Also $P$ is bounded on these radii. Extract the coefficient $[Y^B]$ after multiplying by the lower Vandermonde. The cost $\prod T_j^{-B_j}G(T)^n/J$ is bounded by $C n^C$ by [Extraction, (2)](../mixed-center/Extraction.md) and $n-N=r$. Since $n/d$ stays bounded, this proves (2).

