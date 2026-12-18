# Logarithmic translation through the rank

Use [Weights](Weights.md). Suppose $F=M+r$, $M\asymp n$ and $r$ fixed. A signed list $Y$ has $F$ positive letters $y_i$ in the formal sense and $r$ subtracted constants $b_j$. Expressions in $e^{xY}$ use the power sums $\sum_i e^{k x y_i}-\sum_j e^{k x b_j}$. Let $\mathcal E$ apply a common complex linear functional $L$ independently on all $y_i$, with
\[
    L(1)=1,\quad L(y)=0,\quad |L(y^j)|\le(C/n)^j\ (j\ge1),
                 \qquad |b_i|\le C/n .
\]
Put $V=L(y^2)$, which need not be positive. For a partition $\rho$ with $\rho_1\le C_0 n$ and a number $\mu=O(n)$ real, set
\[
      P_\rho(x)=e^{-\mu x p_1(Y)}s_\rho(e^{xY}),\qquad
                p_1(Y)=\sum y_i-\sum b_j .
\]
Let $[{\le M}]$ mean summing the first $M+1$ Taylor coefficients, including the constant term, with the variable set to one.

**Lemma.** If $\ell(\rho)>M$ then $[{\le M}]P_\rho=0$. Otherwise let $K$ be the content in rank $M$, suppose $||\rho|/M-\mu|\le C(1+p)$ with $0\le p\le n$, and write $Q(K)=\sum_i (K_i-\mu)^2$. Then
\[
 \begin{split}
   \left|\mathcal E[{\le M}]P_\rho/J_M(\rho)\right|
                                  &\le C'e^{C'p},\\
   \mathcal E[{\le M}]P_\rho/J_M(\rho)
         &= \mathbb E_K e^{V Q(K)/2}+o(1)
                         \qquad\text{if }p=O(1).                  \tag{1}
 \end{split}
\]
If only $|L(1)|\le1$ and the moment bounds are assumed, allowing $L(y)\ne0$, the first bound holds with an additional factor $e^{C'\sqrt n}$.

## 1. Transferring low degrees

The coefficient of $x^k$ in $P_\rho$ is a homogeneous symmetric function of degree $k$ in the signed list, with rank parameter $p_0=M$. This follows by expanding the exponentials in the power sums. Specialization to $M$ ordinary variables determines this symmetric function uniquely for $k\le M$. In particular all these coefficients vanish for $\ell(\rho)>M$. When $\rho$ fits, the corresponding normalized polynomial on $M$ ordinary variables is the degree-$k$ part of
\[
          \mathbb E_K\prod_{i=1}^M e^{x(K_i-\mu)y_i}.
\]
Since the law of $K$ is exchangeable, one can symmetrize the expansion for each fixed $K$ before averaging.

For a vector of nonnegative multiplicities $(j_1,\dots,j_M)$ of sum $k$, let $I$ be the indices with $j_i>0$, $l=|I|$. The symmetrization of the monomial in $y$ averages over ordered distinct choices of $l$ letters, dividing by $M^{\underline l}$. For a signed list the numerator is the coefficient of $\prod_{i\in I}t_i$ in
\[
   \prod_{h=1}^F\left(1+\sum_{i\in I}t_i y_h^{j_i}\right)
        \prod_{h=1}^r\left(1+\sum_{i\in I}t_i b_h^{j_i}\right)^{-1}.
                                                                    \tag{2}
\]
Indeed taking the logarithm expands in power sums with the subtracted signs. Thus (2) implements the unique transfer through degree $M$.

## 2. Absolute bounds

For a specified subset $B\subseteq I$ sent to subtracted letters, $h=|B|$, the unsigned count is $F^{\underline{l-h}} r^{\overline h}$, with rising factorial in the second term. This follows by setting all letters to one in the two separate products of (2), with signs removed. In particular its ratio to the denominator is at most
\[
                     C_1^l h! / M^h                               \tag{3}
\]
by $M^{\underline l}\ge(M/e)^l$ and fixed $r$. An index sent to a positive letter must have $j_i\ge2$ in the centered case. Set $u_i=|K_i-\mu|/n$, $S=\sum u_i^2$. Each $u_i$ is bounded by a constant since a letter appears at most once per column. The factors from the exponential expansion and the moments are at most $(C u_i)^{j_i}/j_i!$ after absorbing $C_1^l$. For a positive choice sum these factors over $j_i\ge2$ to obtain at most $C_2 u_i^2$. For a subtracted choice summing over $j_i\ge1$ gives at most $C_2 u_i$.

Consequently the total absolute bound at this $K$ is at most
\[
            e^{C_2 S}\sum_{h=0}^{M}
                  \left(\frac{C_2\sum_i u_i}{M}\right)^h
           \le e^{C_2 S}\sum_{h=0}^{M}\left(C_2\sqrt{S/M}\right)^h. \tag{4}
\]
Indeed the $h!$ in (3) is canceled by summing products of $u_i$ over subsets. The last sum is at most $C_3 e^{C_3 S}$. For base at most $1/2$ this follows by the geometric series. Otherwise $S\ge cM$, and the estimate follows by bounding $\log^+ t\le C t^2$ at the base $t$. Its part with $h\ge1$ tends to zero uniformly on bounded $S$. If $p$ is bounded, (3) of Weights at arbitrarily large fixed constants gives uniform integrability, so all terms with a subtracted assignment contribute $o(1)$.

In the uncentered variant replace the first factor in (4) by $\exp(C_2\sum_i u_i)$. For the desired bound here one must retain the centering of the distribution of $K$. More explicitly, with $\bar k=|\rho|/M$,
\[
 \sum u_i\le \sqrt M\left(\sum (K_i-\bar k)^2/n^2\right)^{1/2}+C(1+p).
\]
The first term alone does not give a uniform $O(\sqrt n)$ exponential moment by a fixed square bound. Instead for $S_0=\sum (K_i-\bar k)^2/n^2$, the Gaussian argument of Weights (1) gives $\mathbb E e^{c n S_0}\le e^{C n}$ with a sufficiently small fixed $c>0$. By Hölder, $\mathbb E e^{c\sqrt n S_0}\le e^{C\sqrt n}$. Use $\sqrt{M S_0}\le C'\sqrt n+c'\sqrt n S_0$ with $c'$ arbitrarily small, and Cauchy–Schwarz for the remaining $e^{C_3 S}$. This proves all absolute estimates using (3) of Weights.

## 3. Leading term

Assume $p$ bounded. With no subtracted assignments the exact multiplier relative to ordinary independent evaluation is $F^{\underline l}/M^{\underline l}$, tending to one for each fixed $l$. It can be replaced by one with $o(1)$ error. Indeed the absolute majorant on $S$ bounded, for each $l$, is $(C S)^l/l!$ by the same subset estimate. More directly one can insert a factor $2^k$ throughout (4), changing only constants. This controls the tail in total degree uniformly after expectation and permits the removal of the cutoff at $M$ for the ordinary product. Hence the normalized result equals
\[
                     \mathbb E_K\prod_{i=1}^M
                         L(e^{(K_i-\mu)y})+o(1).
\]
The functionals here are evaluated by their convergent power series. At $\max u_i=o(1)$ the product is
\[
       \exp\left(VQ(K)/2+O\left(\sum u_i^3\right)\right)
\]
by the first two moments. Now $\sum u_i^3\le S\max u_i\to0$ in probability by Weights, while the product and proposed approximation are absolutely bounded by $e^{C S}$. Uniform integrability again gives the second assertion in (1).

