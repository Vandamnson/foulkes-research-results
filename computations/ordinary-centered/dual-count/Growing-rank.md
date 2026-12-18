# Growing height and growing excess in the second row

Local proof draft. Characteristic zero. Independent review pending. We use [Bounded.md](Bounded.md), specifically (3), (4), the geometric-product estimates in Section 2, and the padding construction in Section 5. This note gives the changes to the proof for growing rank. All constants in estimates below are absolute.

**Theorem 4.** There is $Z_0$ such that if $\lambda=(L,a+k,\tau)\vdash ab$, $a<b$, and
\[
        Z=\tau_1\ge Z_0,\qquad
        1\le k\le Z^{1/4},\qquad R=1+\ell(\tau)\le Z^{1/32},
\]
then
\[
          [s_\lambda](h_b[h_a]-h_a[h_b])\ge \exp(c\sqrt Z)
\]
for some absolute $c>0$. The powers in these hypotheses are chosen for convenience. No onset is specified. The second row can be tied with any of the other rows of the tail.

The difficulty with increasing the height in Bounded is that a typical multiset under the unweighted symmetric algebra can have more than $n=a+1$ monomials, leaving no space to use (4). We assign a variable to the cardinality in both estimates. The extra letter used to increase multiplicities will be inserted at its place in the ordered alphabet. It can occur before some of the letters for small rows.

## 1. Choosing the parameters

Since $k\le Z^{1/4}$ and $a+k\ge Z$, we have $n\ge Z/2$ eventually. It suffices to take $b\le a+k$. For $b>a+k$ put $b_0=a+k$. At $b_0$ the padding is valid eventually, since $|\rho|+a+k\le(R+1)(a+k)\le a(a+k)$ with $\rho=(a+k,\tau)$. The source is constant in $b\ge b_0$ because any site in a highest polynomial of type $\rho$ has degree at most $a+k$ by horizontal Pieri. The target cannot decrease by multiplying by a power of the first pure generator in the polynomial algebra on $\operatorname{Sym}^a$. Thus the difference is no smaller.

Set $\delta=Z^{-1/16}$. Retain the $p$ rows of $\tau$ of size at least $Z^{1/4}$, so $1\le p\le R-1$. Write
\[
 \mathcal P(z;X)=\prod_{\alpha\in\mathbb N^s,\ |\alpha|\ge1}
                      (1-z X^\alpha)^{-1}.
\]
The arguments will be $X=(x_1,\ldots,x_p,y)$ where $y>0$ is an absolute constant chosen sufficiently small below. For $0<z\le1$, choose $0<x_i=e^{-t_i}<1$ by imposing mean exponents $(1-\delta)\tau_i$ on the first $p$ coordinates, using the probability proportional to the evaluation of the multiset monomials as in Bounded. Choose $z$ so that the mean cardinality $\bar m$ of the full product satisfies
\[
              \bar m\le(1-\delta)n,\qquad
         z=1\quad\text{or}\quad \bar m=(1-\delta)n.              \tag{7}
\]
For existence minimize jointly in $t_i>0$ and $s=-\log z\ge0$ the function
\[
 \log\mathcal P(e^{-s};e^{-t_1},\ldots,e^{-t_p},y)
      +(1-\delta)\left(\sum_i\tau_i t_i+ns\right).
\]
For each set of parameters the linear part bounds any sublevel set in all variables, and with $s$ bounded each boundary $t_i=0$ forces divergence. The equations are the derivative conditions including the boundary at $s=0$. We have $x_1\ge\cdots\ge x_p$ by rearrangement.

Write
\[
   B=\prod_{i=1}^p (1-x_i)^{-1},\qquad
   \Lambda=z B,\qquad P_i=x_i/(1-x_i),\quad
   v=\max(x_1,y),\quad
   B_l=(1-y^l)^{-1}\prod_i(1-x_i^l)^{-1}.
\]
The means of coordinate exponents are comparable to $\Lambda P_i$ and the variances bounded by $C\Lambda P_i(1+P_i)$ for all $i$, also for $P_y=y/(1-y)$. This follows exactly as in Section 2 of Bounded, multiplying each term of the sums by $z^l$, using $z^l\le z$ for the upper bounds and the first term for the lower bounds. Those estimates use only one coordinate ratio, so their constants are independent of $p$ for $y\le1/2$. In particular
\[
                    P_i\asymp\tau_i/\Lambda .
\]
Take $y$ small enough that the $y$ mean is at most $\Lambda/32$. Letter order agrees with mean order, by the mean formula including the common factors $z^l B_l$.

Here are uniform bounds used in both estimates:
\[
 \begin{gathered}
     c\sqrt Z\le\Lambda\le C R Z,\qquad
     |\log z|\le C R\log Z,\qquad t_i\le C\log Z,\\
     \bar m\le C\Lambda\log Z,\qquad
     \operatorname{Var}(m)\le C R(\Lambda+Z),\qquad
     (1-v)^{-1}\le C(1+Z/\Lambda).                                \tag{8}
 \end{gathered}
\]
For the upper bound on $\Lambda$, use
$\Lambda\le B\le\exp(C R Z/\Lambda)$, which precludes $\Lambda>C' R Z$ for large $Z$. For $z=1$ the lower bound follows from $B\ge P_1\gtrsim Z/\Lambda$. For $z<1$, first use $v$ and $B_1$ without any lower bound on $\Lambda$. In fact
\[
   \bar m=\sum_{l\ge1} z^l(B_l-1)
       \le C\Lambda\big(1+\log(R+1)+\log(1/(1-v))\big).
\]
To see this, sum $B_l/B_1\le1-v+1/l$ up to $l_0=\lceil4\log(R+1)/(1-v)\rceil$. Beyond this use $B_l-1\le C R v^l$ by the logarithmic series and $R v^{l_0}\le1$. The tail sum is at most $C z/(1-v)\le C\Lambda$. Since $(1-v)^{-1}\le C(1+Z/\Lambda)$, the right side is $O(\Lambda\log Z+1)$ using $u\log(1/u)\le1$ for $0<u<1$. When $z<1$, (7) gives $\bar m\gtrsim Z$. Thus $\Lambda\gtrsim Z/\log Z$ in that case. The bounds on $|\log z|$ and $t_i$ follow from the bounds on $\Lambda$ and $P_i$. Finally
\[
   \operatorname{Var}(m)=\sum_{l\ge1} l z^l(B_l-1)
       \le C R\Lambda \sum_{l\ge1} l v^l(1-v+1/l)
       \le C R\Lambda/(1-v).
\]
Here $1-B_l^{-1}\le Rv^l$. This proves (8).

## 2. Measuring the upper and lower spaces at the same parameters

Put $X_*=\prod_{i\le p} x_i^{\tau_i}$. For the loss sum in (3) of Bounded, evaluate the multiset series in $R$ variables at $x$ followed by $R-p$ copies of $\theta=Z^{-1}$, with cardinality variable $z$. Every uncentered symmetric polynomial weight on $b-1$ sites uses at most $b-1$ nonconstant monomials, so the coefficient upper bound gains a factor $z^{-(b-1)}$. The increment to the logarithm of the product from the new arguments is at most $C R\theta\Lambda$, by the series and $R\theta=o(1)$. The $\eta$ in that sum have at most $k$ extra boxes over $\tau$, all unretained rows have size below $Z^{1/4}$ before these additions, and there are at most $(k+1)^R$ choices. Thus the entire loss is bounded by
\[
                z^{-(b-1)} X_*^{-1}\mathcal P(z;x)\exp(o(\Lambda)).
                                                                    \tag{9}
\]
Indeed $O((R Z^{1/4}+k)\log Z)=o(\Lambda)$ by (8).

For the lower bound let $\mathcal P_2(z;x,y)$ be the product with total degrees at least two. As in (7) of Bounded,
\[
 \log\mathcal P_2(z;x,y)\ge
         \log\mathcal P(z;x)+y\Lambda-O(R\log Z).                 \tag{10}
\]
The $l=1$ term gives the increment and the singleton loss is at most $\sum_i\log(1+P_i)+\log(1+P_y)$.

Use $q=R+1$, $J=8qR$, $D=\lfloor\delta Z/(100J)\rfloor$. Under the product $\mathcal P_2(z;x,y)$ all the following hold jointly with probability $1-o(1)$:
\[
\begin{split}
 &\text{every degree lies in }[2,D],\\
 &\Lambda/2\le m\le \min\{\Lambda\log^2 Z,(1-\delta/2)n\},\\
 &m\ge(1-2\delta)n \quad\text{when }z<1,\\
 &(1-2\delta)\tau_i\le\beta_i\le(1-\delta/2)\tau_i
                         \qquad (1\le i\le p).                   \tag{11}
\end{split}
\]
For degrees above $D$, sum $(l+1)^R v^l$ over $l>D$. The result tends to zero since $1-v\gtrsim Z^{-1/2}$, $D\gtrsim Z^{7/8}$ and $R\log(D+1)=o(D(1-v))$; for larger $l$ the ratio $\log(l+1)/l$ decreases. For the count of occupied types use mean at least $\Lambda-O(R)$ and variance at most its mean. The bound by $\Lambda\log^2 Z$ follows by Markov's inequality. Removing the singletons lowers $\bar m$ by at most $C R(1+Z/\Lambda)=o(\delta n)$. The upper and conditional lower bounds involving $n$ now follow from (7), (8) and Chebyshev's inequality since $R(\Lambda+Z)=o(\delta^2 n^2)$. The coordinate bounds use a mean change at most $P_i=O(\tau_i/\Lambda)$ and variance $O(\tau_i+\tau_i^2/\Lambda)$. The sum of the failure probabilities is $O(R\delta^{-2}(Z^{-1/4}+\Lambda^{-1}))=o(1)$.

We restrict to the finite direct sum of profiles satisfying the first three conditions of (11). Its weight content satisfying the final condition has combined evaluation $(1-o(1))\mathcal P_2(z;x,y)$. Throughout this proof a summand belonging to a profile of size $m$ is evaluated with the factor $z^m$.

## 3. Retaining the highest weights

Sort the arguments, inserting $y$ just after the first $s$ active letters with $x_i\ge y$. Let $j(i)=i$ for $i\le s$ and $i+1$ for $i>s$. Put $M_y=\mathbb E\beta_y$ in the full product. Retain precisely the irreducible summands with highest weights $\mu$ satisfying
\[
         \mu_{j(i)}\le(1-\delta/2)\tau_i\quad(1\le i\le p),
          \qquad \mu_{s+1}\le(1+\delta/4)M_y.                   \tag{12}
\]
A weight from the full product violates these bounds with probability at most $\exp(-c Z^{1/8})$. In detail, for any letter $u$ with $P=u/(1-u)$ increase its log argument by $h=\epsilon\delta/(1+P)$. This stays in the range $u e^h<1$, and $P$ and the full product of the factors $(1-u)^{-1}$ over letters change by bounded ratios along the segment. Indeed $h=\epsilon\delta(1-u)$ and $e^h-1\le 2h$. Hence the log moment generating function of that exponent after subtracting the linear term is at most
\[
            C h^2\Lambda P(1+P)
            = C\epsilon^2\delta^2\Lambda P/(1+P).
\]
Its threshold in (12) exceeds its mean by at least $c\delta\Lambda P$. Exponential Markov with sufficiently small fixed $\epsilon$ gives a failure probability at most $\exp(-c'\delta^2\Lambda P/(1+P))$. Here $\Lambda P/(1+P)\gtrsim\min(Z^{1/4},\Lambda)$, also for the fixed $y$. Summing over the letters proves the assertion.

The degree in the finite direct sum is at most $D\Lambda\log^2 Z$, polynomial in $Z$. Thus the Weyl dimension bound on any summand is $\exp(O(R^2\log Z))=\exp(o(Z^{1/8}))$. Its evaluation, including $z^m$, is at most its dimension times the weighted highest monomial since the letters are sorted. Each rejected copy contributes its own highest monomial to the preceding failure estimate. The full product exceeds the product with no singletons by a factor at most $\exp(O(R\log Z))$. Thus the rejected summands have negligible combined evaluation compared with $\mathcal P_2(z;x,y)$.

For any retained weight satisfying (11), the evaluation is at most
\[
 z^m X_*\exp\left(2\delta\sum_i t_i\tau_i\right)
        \le z^{b-1} X_*\exp(o(\Lambda)).
\]
Indeed $t_i P_i\le1$ gives $\delta\sum_i t_i\tau_i=O(\delta R\Lambda)=o(\Lambda)$. When $z<1$, use (7), (8), (11) and $b\le a+k$ to obtain
\[
      (b-1-m)|\log z|\le (k+2\delta n) C R\log Z=o(\Lambda)
\]
since $n\le C\Lambda\log Z$ in this case. There are at most $\exp(O(R\log Z))$ pairs $(m,\mu)$. By (10), after dividing by the last bound on individual evaluations, by the maximum dimension and by the number of pairs, some fixed pair satisfying (11) for the cardinality and (12) for its label occurs with at least
\[
            z^{-(b-1)}X_*^{-1}\mathcal P(z;x)
                                      \exp(y\Lambda-o(\Lambda))  \tag{13}
\]
copies over the retained profiles. The multiplicity of this label is unchanged on passing to $R$ letters by Schur specialization.

## 4. Padding with the inserted letter in any position

Set $\tau_0=W$ and pad $\tau,\mu$ by zeros through position $R$. We have $\mu_i\le\tau_{i-1}$ for all $i$. At position $s+1$ this follows from $M_y\le(1-\delta)\tau_s$ if $s>0$ by mean order. If $s=0$, use $\mu_1\le\Lambda/16\le m<n\le W$. In either case $A=\mu_{s+1}\le m$. Before this position $\mu_i\le\tau_i$. Starting at this position each positive excess over $\tau_i$ satisfies
\[
             (\mu_i-\tau_i)_+
                 \le \min(A,\tau_{i-1})-\min(A,\tau_i),
\]
since $\mu_i\le \min(A,\tau_{i-1})$. The total excess is at most $A$. Therefore one can choose
\[
       \max(\tau_i,\mu_i)\le\xi_i\le\tau_{i-1},\qquad
                   |\xi|=|\tau|+k-1+m+J
\]
as in Section 5 of Bounded, since $n-m\ge\delta n/2>J$. By summing (12) we get
\[
                   F=|\xi|-|\mu|\ge \delta Z/2.
\]
The explicit $J$ degrees of Section 5 of Bounded have sizes $F/J+O(J^2)$ uniformly in $R$, by the construction there. Here $J=O(Z^{1/16})$ and $F/J\gg J^2$ with ratio tending to infinity. All degrees exceed $D$, and the largest $q$ combined have size at most $F/R$. Hence the same Pieri and Kostka argument and the addition of $n-m-J$ singleton sites apply to every copy in (13). The profiles remain distinct, and their repeated maxima allow the simultaneous injection (4) of Bounded.

It follows that (13) bounds $D_n$ from below. Subtract (9) using (3) of Bounded. Since $z^{-(b-1)}X_*^{-1}\mathcal P(z;x)\ge1$ and $\Lambda\gtrsim\sqrt Z$, this proves Theorem 4.

