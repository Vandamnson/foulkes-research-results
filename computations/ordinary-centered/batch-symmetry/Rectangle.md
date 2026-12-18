# A comparison with sublinear height and width below the first two rows

Local mathematical research draft, 16 December 2026. Independent review pending. Work in characteristic zero. For a partition
\[
       \lambda=(ab-m-p,m,\nu)\vdash ab,\qquad p=|\nu|,
         \quad s=\ell(\nu),\quad w=\nu_1,
\]
put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Missing parts are zero.

**Theorem for review.** For each fixed $0<\epsilon<1/8$ there exist $c_\epsilon>0$ and $a_\epsilon$ such that
\[
 \boxed{\qquad b\ge a\ge a_\epsilon,\quad a\le m\le a^{2-2\epsilon},
      \quad s,w\le a^{1-\epsilon},\qquad
      p\le c_\epsilon\,a\log a
                  \quad\Longrightarrow\quad S\le T .\qquad}          \tag{1}
\]
If $b>a$ and $p\ge a/200$ then $T>S$. More precisely for $b>a$, $w\ge2$ the difference satisfies $|T-S-L|\le o(1)L_{a+1}$ uniformly, with $L$ defined in [Theorem, (2)](Theorem.md). Thus the proof also handles vanishing of that leading series. No numerical onset is asserted.

This removes the extra conditions on the number of rows of length one in [Factorials](Factorials.md). The point of this note is to realize a tall column at level zero, using some of the boxes of a rectangle already in the diagram. All the dimension and order estimates in Factorials remain in force.

## 1. Finding an alternating constituent in a prescribed rectangle

Write $D=\log a$. Suppose $r,B$ are positive integers at most $a$, each at least $a^{\epsilon/2}$. Suppose $1\le n\le a^{1-\epsilon}$ and
\[
                         rB\ge a/D^7 .
\]
Fix an even integer $k>12/\epsilon$. For sufficiently large $a$ we claim that
\[
        e_n[h_k]\quad\text{has a constituent }s_\theta
                         \text{ with }\ell(\theta)\le r,\quad\theta_1\le B .
                                                                      \tag{2}
\]
We give an elementary size argument.

If $r\le B$, use $e_n[h_k]$ directly. If $B<r$, apply the Schur involution to work with $e_n[e_k]$ and transpose the answer. Indeed the involution multiplies $p_j$ by $(-1)^{j-1}$, so on $p_j[h_k]$ it gives $(-1)^{(j-1)k}p_j[e_k]$, and $k$ is even. In either orientation set
\[
       d=\lfloor\min(r,B)/D^2\rfloor,\qquad M=\max(r,B).
\]
Work on $d$ letters. The character in question in this orientation is that of $\bigwedge^n U$ where $U$ is either $\operatorname{Sym}^k\mathbb C^d$ or $\bigwedge^k\mathbb C^d$. Its dimension $J=\dim U$ is at least a positive constant depending on $k$ times $d^k$ for large $a$. Since $d\ge a^{\epsilon/3}$ eventually, $J\gg a^4$ with diverging ratio. In particular $n^2/J=o(1)$.

Let $F$ be the character of $\bigwedge^n U$. At $(2,1,\ldots,1)$ the average of the $J$ monomial weights of $U$ is at most $1+C_k/d$. Indeed the expected exponent of the first letter at the uniform choice of a monomial is $k/d$ by symmetry, and all exponents are between zero and $k$. Sampling $n$ distinct monomials instead of all ordered samples yields
\[
 \frac{F(2,1,\ldots,1)}{F(1,\ldots,1)}
       \le \frac{J^n}{J(J-1)\cdots(J-n+1)}
                (1+C_k/d)^n
       \le \exp(o(1)+C_k n/d).                                    \tag{3}
\]
For a Schur constituent $s_\mu$ on $d$ letters, branching on the first letter gives
\[
   s_\mu(2,1,\ldots,1)
          \ge 2^{\mu_1}s_{(\mu_2,\ldots,\mu_d)}(1^{d-1}).
\]
By the Weyl dimension formula,
\[
  \frac{s_\mu(1^d)}{s_{(\mu_2,\ldots,\mu_d)}(1^{d-1})}
       =\prod_{j=2}^d\frac{\mu_1-\mu_j+j-1}{j-1}
       \le (kn+d)^d .
\]
If all constituents have $\mu_1>M$, the ratio on the left of (3) is at least $2^M/(kn+d)^d$. This contradicts (3), because $d\log(kn+d)=o(M)$ and $n/d=o(M)$ by $dM\ge a/(2D^9)$. Thus one constituent fits. In the transposed calculation its transpose fits the original rectangle. Specialization on $d$ letters retains exactly the coefficients of shapes of length at most $d$, so (2) follows in the full symmetric function ring.

## 2. Turning the alternating constituent into a column

Suppose $n=r+u$ in (2). A nonzero highest vector of weight $\theta$ in $\bigwedge^n(\operatorname{Sym}^k V)$ can be realized as an alternating polynomial on $n$ columns, of degree $k$ in each, in dimension at least $n$. Multiply by the determinant in the first $n$ rows of these columns. The product is nonzero, invariant under column permutations, and highest of weight $\theta+(1^n)$. Consequently
\[
                  [s_{\theta+(1^n)}] h_n[h_{k+1}]\ge1 .            \tag{4}
\]
Here and below partitions are padded with zeros. Take $R=B+3$ and
\[
                 \beta=(R-1-\theta_r,\ldots,R-1-\theta_1).
\]
Every row of $\beta$ has at least two boxes. With $\psi=(R^r,1^u)$ one has
\[
                 [s_\psi]s_{\theta+(1^n)}s_\beta=1 .               \tag{5}
\]
Indeed the skew diagram $\psi/(\theta+(1^n))$ is the translate of $(R-1)^r/\theta$. The coefficient for the rectangle and complementary partition is one, for instance by duality for $GL_r$, where the rectangle is the determinant to power $R-1$.

## 3. Application to the remaining diagram

The few-site bound in [Factorials](Factorials.md) needs no further hypothesis in (1). Its many-site bound is relevant only for $p\ge a/200$. Work in that range. Write $u$ for the number of rows of length one in $\nu$ and $h=s-u$. When $u=0$ use Factorials directly. Suppose $u>0$.

Use exactly the reservation of [Hooks, Section 1](Hooks.md),
\[
       \eta_i=\min\{\nu_i,2+\lfloor\nu_i/D^4\rfloor\},\quad
                       \nu^-=\nu-\eta.
\]
The same expression gives one on unit rows. We have $|\eta|=o(a/D)$, $p^-=|\nu^-|\ge a/400$ and the lower bound (3) of Hooks for restoring the removed boxes. Apply [Levels](Levels.md) on $\nu^-$, deferring the remaining shape. As in [Factorials, Section 2](Factorials.md), we get a product of batches $W$ and $\rho\subseteq\nu^-$ of size at most $2a^{1-\epsilon/2}$ such that
\[
    [s_\nu]s_{\rho+\eta}W\ \ge\ [s_{\nu^-}]s_\rho W
               \ \ge\ f^\nu\exp\{-p\log D-C_\epsilon p\}.          \tag{6}
\]
The occupied levels of $W$ have total grade at most $-c a/D$ for a constant $c>0$, and include level $-1$. Their sizes are at least $\lceil D\rceil$.

We locate a rectangle in the top $h$ rows. Since $u=o(a)$ and $p\ge a/200$, one has
\[
      \max_{i\le h} i\nu_i
            \ge\frac{p-u}{\sum_{i\le h}1/i}
            \ge \frac{a}{1000D}
\]
eventually. Choose a maximizing index $r$. Both $r,\nu_r\ge a^\epsilon/(1000D)$ since $s,w\le a^{1-\epsilon}$. Put
\[
      R=\left\lfloor\frac{\nu_r}{2D^4}\right\rfloor,
                    \qquad B=R-3,\qquad n=r+u\le s .
\]
Then $r,B\ge a^{\epsilon/2}$, $rB\ge a/D^7$ eventually and $rR\le p/(2D^4)=o(a/D)$. Thus Sections 1 and 2 apply. The first $r$ rows $x_i=\rho_i+\eta_i$ have lengths at least $R+2$. All subsequent rows through $h$ have lengths at least two, followed by $u$ rows of length one.

To obtain $s_{\rho+\eta}$ in $\mathcal A$ use the following factors.

* At level zero of size $k+1$ use $h_n[h_{k+1}]$, which supplies (4). Include $s_\beta$ to obtain $s_\psi$ by (5).
* Include $s_\alpha$ for $\alpha=(x_1-R,\ldots,x_r-R)$. The highest weight sum $\psi+\alpha=(x_1,\ldots,x_r,1^u)$ occurs by the Cartan product.
* Include $s_\zeta$ for $\zeta=(x_{r+1},\ldots,x_h)$, possibly empty. The sorted union of its rows with $(x_1,\ldots,x_r,1^u)$ is $\rho+\eta$ and occurs by the transposed Cartan product.

Each of $\beta,\alpha,\zeta$ has no unit rows. Realize them by [Columns, Section 1](Columns.md) using disjoint triples of levels from $0,\ldots,8$ of type $h_2$, with linear levels $1,2,3$ available for the three possible linear inputs. The sum of these sizes is bounded by $rR+|\rho|+|\eta|=o(a/D)$. Hence the grade cost is $o(a/D)$. The factor of size $k+1$ contributes zero grade. There are no collisions with batches because $2<k+1<\lceil D\rceil$ eventually. All shapes used in this construction have at most $s$ rows.

The full grade is now at most $-c a/(2D)$. Since $m\ge a$, the pure partition series $Q$ supplies the remaining grade in $L_{a+1}$. Thus (6) gives exactly the first bound in (3) of Factorials. The upper bound in that equation and the argument there finish the proof of (1). The only use of a hypothesis on $u$ in Factorials was to construct this lower bound.

## 4. Example and outstanding limitations

Let $b=a+1$, $m=2a$, and take $\lfloor a^{1/5}\rfloor$ rows of length $\lfloor a^{4/5}\sqrt{\log a}\rfloor$, followed by $\lfloor a^{9/10}\rfloor$ rows of length one. Fill the first row to area $ab$. Here $p\sim a\sqrt{\log a}$, $w=a^{4/5+o(1)}$ and $s\sim u\sim a^{9/10}$. The hypotheses of (1) hold eventually, for instance with $\epsilon=1/20$, and the result is strict. Both height alternatives in Factorials fail on this family. A separate explicit family with positive source appears in [Columns, Section 4](Columns.md).

The assertion is asymptotic. It does not prove ordinary Foulkes in general, nor does it assert that the canonical map is injective. The proof still uses a power saving in the width and height to control averages on the remaining tensor positions, one in the second row to control repeated types and the scalar partition ratios, and a small constant before $a\log a$ to separate the two multiplicity bounds.

