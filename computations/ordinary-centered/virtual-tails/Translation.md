# A Schur estimate with cancellations in the alphabet

Local research draft, 14 December 2026. These estimates are uniform in the number of rows of the partition. All implied constants may depend on the fixed constants in the hypotheses.

## 1. Translation

Write $J_M(\rho)=s_\rho(1^M)$ and $f^\rho$ for the number of standard tableaux. Use power sums to evaluate virtual alphabets, so $p_j(A-B)=p_j(A)-p_j(B)$. Translation by one means translating every letter on both sides, keeping their signs. The translated power sums use $p_0(A-B)=|A|-|B|$, the signed number of letters.

For $|\rho|=u$ and $\ell(\rho)\le M$ we use the character binomial formula of [Okounkov and Olshanski](https://arxiv.org/abs/q-alg/9605042)
\[
 \frac{s_\rho(1+U)}{J_M(\rho)}
    =\sum_{k=0}^u\binom uk
       \sum_{\nu\vdash k}\frac{f^\nu f^{\rho/\nu}}{f^\rho}
                         \frac{s_\nu(U)}{J_M(\nu)} .               \tag{1}
\]
Terms with $\nu\not\subseteq\rho$ are omitted. Here $U$ has $M$ letters. To see this directly put $b_i=\rho_i+M-i$, $c_i=\nu_i+M-i$. Expand the Weyl numerator in powers of $U$ and use Cauchy–Binet. The coefficient of $s_\nu(U)$ is
\[
      \det\left(\binom{b_i}{c_j}\right)
           =\frac{\prod b_i!}{\prod c_i!}\frac{f^{\rho/\nu}}{(u-k)!}
\]
by skew Jacobi–Trudi at $p_1=1$, $p_j=0$ for $j>1$. Dividing by the constant term and applying the same formula to $\nu$ gives (1). The weights in the inner sum add to one by splitting standard tableaux at $k$.

For a virtual $U$ of signed rank $M$, (1) remains true through total degree $M$. In fact the degree $k$ component after translation is a universal symmetric function of $U$ once $p_0=M$ is fixed. Specialization to $M$ variables is injective in degrees at most $M$. This also means that **all** components through that degree vanish if $\ell(\rho)>M$. No conclusion about the higher degrees follows from this argument.

For later use let $K_i$ denote the content of letter $i$ in a uniformly random semistandard tableau of shape $\beta$ on $N$ letters, $m=|\beta|$. For every subset $I$ of size $s$ and $v\ge0$ with $m(e^v-1)<N$,
\[
   \mathbb E\exp\left(v\sum_{i\in I}K_i\right)
        \le (1-m(e^v-1)/N)^{-s}.                                   \tag{2}
\]
Indeed set the $s$ selected letters of $U$ to $e^v-1$ and the rest to zero. For $\nu\vdash k$ the ratio $J_s(\nu)/J_N(\nu)$ is at most $s^{\overline k}/N^{\overline k}$, using rising factorials. When $\nu$ fits, the hook-content formula gives factors $(s+c)/(N+c)$ increasing in the content $c$. In row order the $j$-th content is at most $j-1$. If $\nu$ does not fit the numerator vanishes. Sum the resulting bound using $\binom mk\le m^k/k!$.

## 2. Centered letters

Fix $r$, $F=M+r$, $M\asymp n$, $d\asymp n$. Let $U$ have $F$ positive formal letters $\delta_i$ and $r$ subtracted constants of modulus at most $C/d$. On each positive letter take the same complex linear functional $L$ with
\[
    L(1)=1,\quad L(\delta)=0,\quad
          |L(\delta^j)|\le(C/d)^j\quad(j\ge1).
\]
Write $\mathcal E=L^{\otimes F}$, $\sigma^2=L(\delta^2)$, and $\kappa_\rho$ for the character ratio at a transposition in the symmetric group representation of shape $\rho$ (zero if $u<2$). No positivity of $L$ is assumed. For $u\le C_0 n^{3/2}$ and $\ell(\rho)\le M$ we claim
\[
 \frac{1}{J_M(\rho)}\sum_{k=0}^{M}
     \mathcal E\,[x^k]s_\rho(1+xU)
       =\exp\left(\frac{u^2\sigma^2}{2M}(1+\kappa_\rho)\right)+o(1). \tag{3}
\]
Here $1+xU$ translates the scaled virtual alphabet. The left side is the sum of the low-degree terms evaluated at $x=1$.

First, Frobenius expansion of $s_\nu$ gives
\[
    |\mathcal E s_\nu(U)|
       \le f^\nu(C/d)^k [z^k]
                  \left(1+\frac{z^2}{1-z}\right)^F(1-z)^{-r}.       \tag{4}
\]
Indeed assign a letter to each permutation cycle, with a minus sign for every cycle using a subtracted letter. A positive letter used on exactly one point has zero first moment. For each named letter the unsigned exponential series over permutations on its points is $(1-z)^{-1}$, with the term $z$ omitted for a positive letter. Character absolute values are at most $f^\nu$. For $1\le k\le M$, evaluation at $z=\tfrac12\sqrt{k/F}$ bounds the last coefficient by $(C'\sqrt{F/k})^k$. Furthermore
\[
    J_M(\nu)=\frac{f^\nu}{k!}\prod_{\square\in\nu}(M+c(\square))
                      \ge\frac{f^\nu}{k!}(M/e)^k .
\]
Here $c(\square)$ is column minus row. The geometric mean down a column is at least $(M!)^{1/M}$ since the factors dominate an initial segment of $M,M-1,\ldots,1$. Thus the absolute value of the normalized term in degree $k$ in (3) is bounded by
\[
                     \left(\frac{C' u}{d\sqrt{k M}}\right)^k.       \tag{5}
\]
The bound is summable uniformly, also when $C_0$ is large.

For fixed odd $k$, there are at most $\lfloor k/2\rfloor$ distinct positive letters used in a surviving assignment. This gives $O_k(d^{-k}M^{\lfloor k/2\rfloor})$ in the numerator before division by $J_M(\nu)$ and hence $o(1)$ after multiplication by $\binom uk/J_M(\nu)$. For $k=2h$ the top power $M^h$ requires $h$ distinct positive letters each used on two points. The points are paired in $(2h)!/(2^h h!)$ ways. The permutation either fixes both members or interchanges them on each pair. Using $F^{\underline h}=M^h+O_h(M^{h-1})$ gives
\[
 \frac{\mathcal E s_\nu(U)}{J_M(\nu)}
   =\frac{(2h)!}{2^h h!}\left(\frac{\sigma^2}{M}\right)^h
       \sum_{j=0}^h\binom hj\frac{\chi^\nu(2^j)}{f^\nu}
                +O_h(d^{-2h}M^{-h-1}),                            \tag{6}
\]
where unmentioned points are fixed. This counts labelled assignments divided by $(2h)!$ in Frobenius expansion and uses $J_M(\nu)=f^\nu M^{2h}(1+O_h(1/M))/(2h)!$.

Averaging the normalized character in (6) by (1) gives $\chi^\rho(2^j)/f^\rho$ by ordinary restriction. For fixed $j$ it equals $\kappa_\rho^j+O_j(1/u)$ when $u\ge 2h\ge2$. Indeed the mean of the representing matrices of all transpositions is scalar $\kappa_\rho I$. Independent transpositions have disjoint supports except with probability $O_j(1/u)$, and normalized traces have modulus at most one. Multiplying (6) by $\binom u{2h}$ now yields the $h$-th term of the exponential in (3), up to $o(1)$ uniformly. For bounded $u$ only the constant term matters. Sum by (5).

One variant of (5) will be useful. If $|L(1)|\le1$ and the moment bound holds without centering, the degree $k\le M$ expression is bounded by $(C'u/d)^k/k!$ after normalization. Indeed in (4) include the singleton option, giving $\binom{F+r+k-1}{k}\le(C'M)^k/k!$. This argument does not divide by $L(1)$.

## 3. The cost of high degrees

Let $N=n-r$, $m=|\beta|\le C_0 n^{3/2}$, $\ell(\beta)\le N$, and $J=J_N(\beta)$. The unsigned monomial cost of $s_\beta(Z-T)$ with $n$ positive letters and $r$ subtracted letters, all of modulus one, is at most
\[
             \sum_{\gamma\subseteq\beta}
                       J_n(\gamma)s_{\beta'/\gamma'}(1^r)
                 \le 2^{nr}J_n(\beta)\le e^{C_1 n}J.               \tag{7}
\]
Here primes denote transpose. The first bound uses skew Cauchy for a difference of alphabets with the signs dropped, keeping every monomial. Each subtracted letter removes a vertical strip. In rank $n$, all partitions obtained by removing a vertical strip of size $i$ occur in the tensor product with the dual of the $i$-th exterior power by Pieri and duality. Thus the sum of their dimensions is at most $\binom ni$ times the original dimension. For the last inequality each rank increase from $j$ to $j+1$ costs
\[
      \log(J_{j+1}(\beta)/J_j(\beta))
          =\sum_{i\le j}\log(1+\beta_i/(j+1-i))
          \le (m/j)\sum_{i=1}^j 1/i
\]
by the reversed ordering of the factors in the linearized sum. There are $r$ such increases.

In the fixed group of $F$ positive and all $r$ subtracted letters, write the letters as $t(1+x\delta)$ where $t=1+O(1/d)$. Bound the moments of each positive $\delta$ as above (centering optional), and $|\delta|\le C/d$ for the subtracted letters. For the other $n-F$ positive letters leave formal variables. In total degree $k$ in $x$ the absolute sum, after the fixed functionals and before evaluating the other letters, is bounded by
\[
                  e^{C_2 n} J \binom mk(C/d)^k.                   \tag{8}
\]
This follows by binomial expansion of each monomial in (7) with $|t|^m\le e^{O(\sqrt n)}$. Thus for $M=F-r\ge c n$ all terms of degrees $k>M$ combined cost $e^{-c' n\log n}J$, even with an additional factor $e^{C_3 n}$. This restores uniformity up to the rank boundary, including intermediate partitions with length larger than $M$ where the low-degree terms vanish.

