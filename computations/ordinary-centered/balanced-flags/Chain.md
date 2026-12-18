# Concentration along the branching graph

Local research draft, 14 December 2026. We use the notation from [Flow.md](Flow.md) with one change. It is convenient to measure width by
\[
        B=\max(1,\max_i|\lambda_i-d|/n),\qquad W=1+(\lambda_1-\lambda_n)/n.
\]
All centered statements are unchanged under a determinant twist. In particular $B\le W\le 3B$. We have
\[
   \frac n2\sum_i|\lambda_i-d|\le R,\qquad
        L=n^{-1}\sum_{i<j}(\lambda_i-\lambda_j)^2\le (W-1)R,
 \qquad R/n^2\le v\le C W R/n^2.                                  \tag{1}
\]

The restriction probability on $\lambda\to\mu$ interlacing in dimensions $n,n-1$ is $D_{n-1}(\mu)/D_n(\lambda)$. Follow it for any number of steps. Each row has its own mean and variance parameter. This note concerns the unconditioned chain.

## 1. Exponential moments for one coordinate

Let $s$ denote the last coordinate of a weight drawn with probability proportional to its multiplicity, i.e. $|\lambda|-|\mu|$. For $t\ge0$ with $(e^t-1)B\le1-\epsilon$ and $0<\epsilon\le1$ we have
\[
       \log\mathbb E e^{\pm t(s-d)}\le C t^2 v/\epsilon.             \tag{2}
\]
In particular the right hand side is $C' t^2 v$ for $0\le t\le c/B$.

Use the real flag formula (4) of Flow with one eigenvalue $e^t$ and the rest one. Write $m_h=\lambda_h-\lambda_{h+1}$, $p_h=\sum_{i\le h}|u_i|^2$ for a uniform unit vector $u$. The integrand is a product of factors $(1+(e^t-1)p_h)^{m_h}$. Subtract $\lambda_n$ from every part if needed. View the columns as layers at heights $h$ indexed by the level $x$ of the horizontal coordinate in the diagram, with $h=\#\{i:\lambda_i\ge x\}$ at almost every real $x\in[0,\lambda_1]$. Write $r=e^t-1$ and $r'=1-e^{-t}$. On the layers with $x>d$ use $\log(1+r p_h)\le r p_h$, and below that level use $\log(1+r p_h)-t\le-r'(1-p_h)$. After subtracting $td$ the full logarithm is bounded by
\[
        \sum_i c_i |u_i|^2,\qquad
        c_i=r(\lambda_i-d)_+ - r'(d-\lambda_i)_+ .
\]
Writing $|u_i|^2=Y_i/\sum Y_j$ with independent mean-one exponentials $Y_i$, the sum of $Y_i$ is independent of the proportions and has mean $n$. Jensen gives
$\mathbb E\exp(\sum c_i|u_i|^2)\le\prod_i(1-c_i/n)^{-1}$.
Use $-\log(1-x)\le x+C x^2/\epsilon$ for $x\le 1-\epsilon$ and
\[
   n^{-1}\sum c_i=(r-r')\sum|\lambda_i-d|/(2n)=O(t^2 v),\quad
                      n^{-2}\sum c_i^2=O(t^2 v).
\]
Here $t\le\log 2$. The negative sign in (2) follows by duality, reversing and negating the label and adding a determinant twist.

## 2. A bound on the extreme parts after restriction

Consider a row $\mu$ in dimension $m$, with $n/3\le m\le 2n/3$. For $0<\eta\le 1/4$,
\[
 \mathbb P\left\{|\mu|=md,\ 
       \max_i|\mu_i-d|\ge(1+\eta)Bm\right\}
                 \le C\exp\left(-c\eta^2 n+C v/\eta\right).        \tag{3}
\]
The probability is zero if the required size is not integral.

Take $r=(1-\eta/4)/B$ and $t=\log(1+r)$. The expectation of the normalized one-coordinate character in dimension $m$, centered at the *original* $d$, equals that in dimension $n$ by branching. All terms are positive at $e^t$. If $|\mu|=md$ and $\mu_1-d\ge(1+\eta)Bm$, condition the flag formula on $z=|u_1|^2$ in dimension $m$. Given $z$, the other coordinates have normalized uniform proportions. For a column of height $h$, the partial sum is $p_h=z+(1-z)q_h$, with $\mathbb E(q_h\mid z)=(h-1)/(m-1)$. By concavity,
\[
           \log(1+r p_h)\ge(1-q_h)\log(1+r z)+q_h t .
\]
Summing the conditional means of these lower bounds and using Jensen in the exponential, the centered integrand has conditional expectation at least
\[
              \exp\left(\frac{\mu_1-d}{m-1}
                         (m\log(1+r z)-t)\right).                  \tag{4}
\]
On $z\ge z_0=c_0\eta$ the bracket is nonnegative whenever $m z_0\ge1$, by $\log(1+r z)\ge zt$. That event has probability $(1-z_0)^{m-1}$. Taking $c_0$ sufficiently small, use
\[
  (1+\eta)B\log(1+r z_0)+\log(1-z_0)
       \ge ((1+\eta)(1-\eta/4)-1)z_0-Cz_0^2\ge c_1\eta^2 .
\]
This gives a lower bound $\exp(c_1 m\eta^2-C)$ on the normalized centered character of each indicated $\mu$, since $Bt\le1$. Inequality (2) bounds the full expectation. The case $m z_0<1$ is trivial with a larger prefactor. Duality controls the other extreme and proves (3).

## 3. Positive association

For an interlacing step, use removal coordinates $u_i=\lambda_i-\mu_i$ on the box $0\le u_i\le\lambda_i-\lambda_{i+1}$ for $1\le i<n$. The probability mass is proportional to
\[
               \prod_{i<j<n}(\lambda_i-\lambda_j+j-i-u_i+u_j).
\]
It is positive and its logarithm has nonnegative mixed differences in any pair of coordinates. Hence increasing functions of these coordinates are positively correlated, by the finite FKG inequality.

For completeness, induction on the number of coordinates proves this instance. Condition on the last coordinate. Each slice has the same mixed-difference property. As the last coordinate increases, the ratio of the new conditional density to the old is increasing by the mixed differences. Positive correlation in the old slice therefore shows that the conditional mean of any increasing function is increasing. The conditional covariance decomposition finishes by the one-dimensional inequality, which follows by taking two independent copies and multiplying the corresponding differences.

Write $S=\sum u_i=s-\lambda_n$. If $f$ is real with each unit-step difference of modulus at most $A$, then
\[
   \log\mathbb E e^{t(f-\mathbb E f)}\le C A^2 t^2 v,
                     \qquad |t|\le c/(AB).                        \tag{5}
\]
Indeed for $f$ increasing with increments at most one, $S-f$ is also increasing. For either sign of $t$, positive correlation of the two similarly monotone exponentials and Jensen give
\[
  \mathbb E e^{t(S-\mathbb E S)}
    \ge \mathbb E e^{t(f-\mathbb E f)}
             \mathbb E e^{t(S-f-\mathbb E(S-f))}
    \ge \mathbb E e^{t(f-\mathbb E f)} .
\]
For arbitrary $f$, apply this to $(S\pm f/A)/2$, use Cauchy–Schwarz and (2). The constant case is immediate.

## 4. Following the variance

Let $v_j$ be the variance parameter of the current row in dimension $j$. It is a martingale as $j$ decreases down to two. Indeed the normalized trace of a product of two traceless infinitesimal actions is $v_j$ times their matrix trace pairing, by the calculation in [Branching.md, Section 2](Branching.md). Restricting to the next traceless subalgebra gives $\mathbb E(v_{j-1}\mid\lambda^{(j)})=v_j$.

Assume now that $H$ is large, $B\le 4H$, $v=v_n\ge H^{200}$ and
\[
                       n_0=\lceil n/H^8\rceil .
\]
Then $n\ge c H^{198}$ since $v\le C n B^2$. We have the uniform concentration
\[
 \mathbb P\{\exists j\in[n_0,n]: |v_j-v|>v H^{-8}\}
                       \le 2n\,\exp(-c n v/H^{52}).                 \tag{6}
\]
Indeed the spread of every row is at most $8nH$, so $B_j\le C H^9$. A unit change in one smaller part from a given predecessor changes $v_{j-1}$ by at most $C nH/j^2$, by differencing $L$ and $R$ with the new mean. Apply (5) to each step before the first exit from the window. The coefficient of $t^2$ in the conditional bound is at most $C v n^2 H^2/j^4$. The sum is at most $C v H^{26}/n$. All bounds are valid for $|t|\le c n/H^{26}$ since $(nH/j^2) B_j\le C H^{26}/n$. Exponentiating the stopped increments and iterating conditional expectation gives the summed bound for the stopped martingale at each $j$. Taking $|t|=c_2 n/H^{34}$ with small $c_2$ yields exponent at most $-c n v/H^{42}$ for a deviation of $v H^{-8}$, which implies (6) after the union bound. The weaker power 52 is convenient below.

