# Estimates at the spatial saddle

We use [the product and parameters of the theorem](Theorem.md). All derivatives in this note are with respect to log variables. Write
\[
 \begin{gathered}
 F=\log P,\quad g=\partial_{\log z} F,\quad V^2=\partial_{\log z}g,
 \quad E_i=\partial_{\log x_i} F,\quad H=F'',\\
 y_i=x_i/(1-x_i),\quad Y=\max_i y_i,\quad
 A=\prod_i(1+y_i),\quad M=z A,\quad S_1=\sum_i y_i,\quad
 \sigma_i^2=M y_i(1+y_i).
 \end{gathered}
\]
The first coordinate in $H$ is the count. Assume $t=a^{o(1)}$, $0<x_i<1$, $z=e^{-\xi}$, $\xi\ge a^{-4}$. Constants implicit in absolute bounds are independent of $t$.

## 1. Real bounds

For $l\ge1$ put $y_{i,l}=x_i^l/(1-x_i^l)$ and $A_l=\prod_i(1+y_{i,l})$. Since $y_{i,l}\le y_i/l$,
\[
          A_l-1\le S_1/l+(A-1-S_1)/l^2\le (A-1)/l .
\]
The logarithmic series gives
\[
 \begin{aligned}
 g&=\sum_{l\ge1}z^l(A_l-1-\sum_i x_i^l),\\
 E_i&=\sum_{l\ge1} z^l(A_l y_{i,l}-x_i^l).
 \end{aligned}
\]
In particular
\[
 \begin{aligned}
 M-z(1+t)&\le g\lesssim M\log a,\\
 (M-z)y_i&\le E_i\le (C M+Cz\log a)y_i,\\
 g&\le V^2\lesssim M\log a + z S_1/\xi .                             \tag{1}
 \end{aligned}
\]
For the variance use $V^2=\sum_l l z^l(A_l-1-\sum_i x_i^l)$. When $\xi\le1$ the first power of $1/l$ costs $O(1/\xi)$ after summation. When $\xi>1$ absorb the $l=1$ term in $M$.

At $M\ge a^{1/6}$ these estimates give $E_i\asymp M y_i$. Uniformly at such points,
\[
 H_{ii}\le \sum_{l\ge1} l z^l A_l(y_{i,l}+2y_{i,l}^2)
                                 \lesssim \sigma_i^2 .              \tag{2}
\]
Indeed split $A_l\le1+A/l$. For the first term use
$\sum_l l y_{i,l}=\sum_j x_i^j/(1-x_i^j)^2\le C y_i(1+y_i)$
by $\sinh(j u)\ge j\sinh u$ for $u>0$, and use $y_{i,l}\le y_i/l$ with the cutoff $z^l$ for the squares. For $A/l$ use the same square bound and $\sum_l z^l y_{i,l}\le C z y_i\log a$. To remove this last logarithm for large $y_i$ use $\sum_l y_{i,l}\le\sum_l l y_{i,l}\le C y_i(1+y_i)$. For the diagonal bound on a sparse letter we will also need the sharper first derivative. If $y_i\le1$ then
\[
 E_i=B x_i+O(M x_i^2),\qquad B=z(A-1).                              \tag{3}
\]
Here $A$ includes that letter. This follows by summing the $l\ge2$ terms geometrically and expanding $y_i$ in the first.

For a real vector $(\phi,\psi)$ put $Q=(\phi,\psi)^T H(\phi,\psi)$. The $l=1$ contribution before deleting zero and singleton modes is
\[
 M\left((\phi+\sum y_i\psi_i)^2+\sum y_i(1+y_i)\psi_i^2\right).
\]
By Cauchy–Schwarz this controls $M\phi^2+\sum\sigma_i^2\psi_i^2$ with loss $O(1+t)$. Removing the modes costs at most $C z((1+t)\phi^2+\sum x_i\psi_i^2)$, absorbed since $M\ge a^{1/6}$. The spatial quadratic form at $\phi=0$ is at most $Ct\sum\sigma_i^2\psi_i^2$ by (2). Using $V^2\phi^2\le2Q+2Q(0,\psi)$ gives
\[
       a^{-o(1)}\mathcal N^2\le Q\le a^{o(1)}\mathcal N^2,\qquad
                 \mathcal N^2=V^2\phi^2+\sum\sigma_i^2\psi_i^2.     \tag{4}
\]
At $\phi=0$ the lower bound holds with an absolute constant by the displayed independent geometric formula. All these estimates persist on restricting the Hessian to any subset of variables.

At fixed $z$ and positive prescribed slopes the spatial saddle exists uniquely. Minimize $F-\sum E_i^{\rm prescribed}\log x_i$. This is proper as $x_i\to0$ by the linear penalty, and as $x_i\to1$ by the pure axis modes. The Hessian is positive definite by the spanning exponent vectors. This also gives smooth dependence, and symmetry and strict convexity order the log radii in the order of the prescribed spatial slopes.

## 2. A local complex estimate

Assume in addition $M\ge a^{1/6}$, $M\le a^3$, $Y\le a^3$ and
\[
         V\min(1,\xi)\ge a^{\tau/2-o(1)}.
\]
Vary the count and only letters with $E_i\ge a^\tau$. For a displacement of log coordinates whose scaled components have moduli at most $a^{\tau/8}$, using scales $V,\sigma_i$ by multiplication, the scaled entries of $F'''$ are
\[
                           O(a^{-\tau/2+o(1)}).                    \tag{5}
\]
Here tensor entries are divided by their respective scales. In particular the Hessian in these units changes by $O(a^{-3\tau/8+o(1)})$. This is a statement about complex derivatives throughout the indicated chart.

Indeed $(1+y_i)/\sigma_i\le a^{-\tau/2+o(1)}$ on the indicated coordinates. Hence every tilted radius remains below one in modulus and the product $M$ computed at those moduli is $(1+o(1))M$. This follows by summing changes of log factors over $t$ indices. The positive log series has atom weights $z^l x^{l\alpha}/l$ with frequency $l(1,\alpha)$. Outside
\[
         l\le1+\log^2(a)/\xi,\qquad
              l\alpha_i\le(1+y_i)\log^2(a)\quad\text{for all }i
\]
all fixed moments through order three have sum smaller than any inverse power of $a$, also at the displaced moduli. To see this for a spatial cutoff, increase the corresponding log modulus by $1/(4(1+y_i))$. Its geometric factor grows by a bounded ratio and the reserved weight gives $e^{-c\log^2 a}$. For the count cutoff use $z^l=z\,e^{-(l-1)\xi}$, retaining the leading $z$ even at very small $z$. Polynomial frequency factors are harmless since $(1+y_i)$ and $1/\xi$ are polynomially bounded. More explicitly one can reserve half the indicated exponent first and bound remaining moments using the full geometric sums, with at most three further single-coordinate increases by $1/(16(1+y_i))$ and half the remaining count decay. The cost is a fixed polynomial times $M$. Inside the cutoff, each scaled frequency in the chosen variables is at most $a^{-\tau/2+o(1)}$, and the change in every weight is a relative $o(1)$. Apply (4) to two frequency factors, estimating the third by this maximum. This proves (5).

The argument also applies to a product with some letters omitted when its $M$ is comparable, using the original scales for the other letters. The second moments for this smaller product are bounded by those for the full product. In particular its third derivatives satisfy the same upper bound.

