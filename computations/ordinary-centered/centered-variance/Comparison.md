# Ordinary comparison when no row occupies a fixed fraction of the area

Local research draft, 15 December 2026. The argument awaits independent review. Work in characteristic zero with $1\le a<b$, $\lambda\vdash ab$ and
\[
        S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Fix an integer $R\ge3$ and $C>0$. At $b>R$ pad to $b$ terms and let $\tau$ be the part of the label after row $R$, including its zeros. Put
\[
  A=\lambda_1/b,\qquad
  \kappa_N(\gamma)=\sum_{i=1}^N(\gamma_i-|\gamma|/N)^2+
                              \sum_{1\le i<j\le N}(\gamma_i-\gamma_j).
\]
Both terms are nonnegative. Define the statistic
\[
    U=\max_{3\le k\le R}
        \min\left\{\frac{\sqrt a\,\lambda_k}{\lambda_1},\
                      \frac1a\prod_{i=2}^{k}\frac{\lambda_i}{b}\right\}.
\]

**Theorem.** There are $M,b_0$ depending only on $R,C$ such that for $b\ge b_0$ the ordinary inequality $T\ge S$ holds if
\[
                  \kappa_{b-R}(\tau)\le C a A^2,\qquad U\ge M.     \tag{1}
\]
In the sequence regime $b\to\infty$, $\ell(\lambda)\le a$, $\lambda_1=o(ab)$, with the same centered bound and $U\to\infty$, both multiplicities are eventually positive and
\[
                      \boxed{\log(T/S)=(\log 4+o(1))a(b-a).}        \tag{2}
\]
All logarithms are natural. This is a logarithmic rate. It does not assert that the ratio divided by $4^{a(b-a)}$ tends to one.

In particular the first condition of (1) and $\lambda_3\ge M' b\sqrt a$ suffice for some $M'$. Indeed $\lambda_1\le ab$ and sortedness give $U\ge\min(M',(M')^2)$ at $k=3$.

## 1. Reducing to smaller leading rows

The source is zero above height $a$. Otherwise use the sequence formulation $b\to\infty$, the centered bound of (1) and $U\to\infty$. This suffices for the uniform existence by choosing $M,b_0$ tending to infinity on any alleged failures. Since $U\le\sqrt a$ we have $a\to\infty$. Pass to a subsequence with converging $\lambda_1/(ab)$ and one fixed maximizing $k$.

If the limit is positive, the first term in the minimum gives $\lambda_3/(b\sqrt a)\to\infty$. Also
\[
      \sum_{i>R}\lambda_i^2
         \le C a A^2+|\tau|^2/(b-R).
\]
At bounded $b/a$ this is $O(a^3)$. If $b/a\to\infty$, Cauchy–Schwarz gives $|\tau|^2/(b-R)\le a\sum_{i>R}\lambda_i^2/(b-R)$, absorbed on the left, so the same estimate holds. These two possibilities after taking subsequences suffice. Apply [the third-row criterion](../separate-saddles/Third-row.md).

Suppose henceforth that $\lambda_1=o(ab)$, so $A=o(a)$. We have $|\tau|\sim ab$, and its mean padded to $b-R$ is $(1+o(1))a$. At least $q=b-a$ of the tail entries are zero. Thus
\[
           c q a^2\le\kappa_{b-R}(\tau)\le C a A^2,\qquad
              A\ge c'\sqrt a,\qquad q=O(A^2/a)=o(a).              \tag{3}
\]
In particular $a\sim b$ follows from the hypotheses.

## 2. Finding the upper list

Pass to further subsequences with all upper ratios converging in the extended sense, including the ratios $\sqrt a\,\lambda_i/\lambda_1$ up to $R$. Take the first $r$ rows for which these ratios tend to infinity. Then $r\ge k\ge3$. Put $\alpha=(\lambda_1,\ldots,\lambda_r)$, $L=|\alpha|$, $\beta$ the remainder. The at most $R-r$ entries added to $\tau$ are $O(\sqrt a A)$ by $a\sim b$. We claim
\[
          \kappa_{b-r}(\beta)\le C' a A^2,\qquad
          \kappa_{a-r}(\beta)\le C' a A^2 .                       \tag{4}
\]
For the first inequality, test the centered squares at the old mean. Each added entry costs $O(a A^2)$ since the mean is $O(a)$ and $A\gg\sqrt a$ in the sense of (3). Its pair differences cost $O(a^{3/2}A)=O(a A^2)$ by the same inequality. For the second, remove $q$ trailing zeros, which cannot increase either sum since the new mean minimizes the square sum of the retained entries.

At the two endpoint pairs $(n,d)=(a,b),(b,a)$ use the notation of [Integral](Integral.md). In particular
\[
       \mu_n=|\beta|/(n-r),\qquad
       D_n=d-\mu_n=\frac{L-rd}{n-r}\sim L/n\asymp A .
\]
Indeed $L\ge b A$ and $r$ is fixed. Thus (4) gives (1) of Integral. With the scale partition defined there, the upper groups have the same limiting proportions at the two endpoints. For each intermediate scale $A_i$,
$A_i\sqrt n/D_n\to\infty$ by the definition of $r$. Consequently $P=o(\sqrt n)$. Finally
\[
            B_n\asymp\prod_{i=2}^{r}(\lambda_i/n),\qquad
                               B_n/n\longrightarrow\infty ,
\]
by the second entry in the minimum defining $U$, and because the extra factors after $k$ tend to infinity by (3). This includes the case when all $r$ scales are comparable. Therefore [Extraction, (1)](Extraction.md) holds at both ranks.

## 3. The cost of all factors except the lower dimension

Let $w_{*,n}$ be the real critical point there. We show
\[
       f_b(w_{*,b})-f_a(w_{*,a})=q\log B_b+O(q)+o(a).              \tag{5}
\]
Indeed $f_n(w_{*,n})/n-\log B_n$ has a common finite limit at the two endpoints. The limit is the minimum of the function in [Extraction, Section 1](Extraction.md) because the limiting upper ratios agree and $\mu_n/(n d_i)\to0$. Also $\log(B_b/B_a)=O(q/a)$ since the intermediate scales have ratio $a/b$ and
\[
            D_b/D_a=\frac{L-ra}{L-rb}\frac{a-r}{b-r}
                                  =1+O(q/a).
\]
Subtracting the values gives (5). The factorial log difference costs at most $q\log b$, $B_b\le O(a^{r-1})$ and the two extraction errors are $o(a)$. Since $q\ge1$ we obtain
\[
           \log(T/S)=\log\frac{s_\beta(1^{b-r})}{s_\beta(1^{a-r})}
                                             +o(aq).               \tag{6}
\]

## 4. The dimension gain

At each $a-r\le l<b-r$, pad $\beta$ by zeros to $l$ terms. The Weyl dimension formula gives
\[
       \frac1a\log\frac{s_\beta(1^{l+1})}{s_\beta(1^l)}
            =\frac1a\sum_{i=1}^l\log\left(1+
                                            \frac{\beta_i}{l+1-i}\right).
\]
Uniformly in $l$, $\sum_{i\le l}|\beta_i-a|=o(a^2)$. In fact at the longest rank the mean is $a+o(a)$ and the centered square sum is $O(aA^2)=o(a^3)$, so Cauchy–Schwarz gives the assertion, which persists on deleting entries. For any fixed $0<\eta<1/4$, in terms with $l+1-i\ge\eta a$ the replacement $\beta_i\mapsto a$ therefore has normalized total error $o(1)$ by the Lipschitz bound $1/(\eta a)$. In the remaining terms $\beta_i\le|\beta|/i=O(a)$ by sortedness. Both versions of this end sum divided by $a$ are $O(\eta(1+|\log\eta|))$ by comparison with the integral of $\log(1+C'/x)$ near zero. Letting $\eta$ tend to zero and using $l/a\to1$, the uniform limit is
\[
                  \int_0^1 \log(1+1/x)\,dx=2\log2=\log4 .
\]
Sum over the $q$ steps in (6). The limit is independent of the subsequential ratios. This proves (2) on the original sequence, and the two branches in Section 1 prove (1).

## 5. A family at residual degree of order $\sqrt a$

Take $b=a+1$, $R=4$, and $c_a=a-\lfloor\sqrt a\rfloor$. Use $a-4$ lower rows of length $c_a$ and split the remaining area as equally as possible among the first four parts. Each upper part is asymptotic to $a^{3/2}/4$, the first fraction tends to zero and the third row divided by $b\sqrt a$ tends to $1/4$. At rank $b-4$ the lower shape is $(c_a^{a-4},0)$ and its centered quantity is
\[
         \kappa_{b-4}(\tau)
           =\frac{a-4}{a-3}c_a^2+(a-4)c_a\ \sim\ 2a^2.
\]
Thus the centered ratio in (1) tends to $32$ and $U$ diverges at $k=4$. The prediction is $\log(T/S)\sim a\log4$. In this particular family the dimension ratio in (6) equals $\binom{a-4+c_a}{a-4}$. The result still has a threshold on $U$. At three upper parts on this same scale, the product divided by $a$ can stay bounded.
