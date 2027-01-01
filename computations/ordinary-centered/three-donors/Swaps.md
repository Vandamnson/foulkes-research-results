# Two changes of order in an interlacing pattern

Work over $\mathbb C$ with rational representations of the general linear group. We need exact support information for two adjacent transpositions. We use the Gelfand–Tsetlin basis and the rational formulas of [A. I. Molev, Theorem 2.3, equations (2.5)–(2.7)](https://arxiv.org/pdf/math/0211289#page=11). Translating a whole pattern by a determinant twist preserves the off-diagonal coefficients.

## 1. Divided powers

Fix rows of lengths $k-1,k+1$ and change only the intervening row of length $k$. Use shifted coordinates, subtracting $i-1$ from entry $i$ of each row. Let $L(t),U(t)$ be the monic polynomials whose roots are the shifted entries of the shorter and longer fixed rows, respectively. Write $C,D$ for shifted middle rows. Put
$$
              F=E_{k+1,k},\quad E=E_{k,k+1},
              \qquad T^{(j)}=T^j/j!.
$$

For $C\ge D$ entrywise, $m=\sum_i(C_i-D_i)$, the coefficient from $C$ to $D$ under $F^{(m)}$ is
$$
       \prod_i \prod_{t=D_i+1}^{C_i}
                  \frac{L(t)}{\prod_j(t-D_j)}.                            \tag{1}
$$
For $C\le D$, $m=\sum_i(D_i-C_i)$, that under $E^{(m)}$ is
$$
       \prod_i \prod_{t=C_i}^{D_i-1}
                  \frac{U(t)}{\prod_j(t-D_j)}.                            \tag{2}
$$

Indeed the possible values of the different shifted entries lie in disjoint integer intervals by interlacing. Thus every monotone path between the rows stays admissible and every displayed factor is nonzero. For (1), take one lowering step first and apply induction. Dividing by the proposed product leaves the sum
$$
           \sum_i\frac{\prod_j(C_i-D_j)}
                          {\prod_{j\ne i}(C_i-C_j)}=m,
$$
by the coefficient of $t^{-1}$ at infinity of $\prod_j(t-D_j)/\prod_j(t-C_j)$. The zero terms account for unchanged entries. For (2) the sign of the simple raising formula reverses the sum, again giving $m$.

On a weight whose $k$th and $(k+1)$st coordinates are $l\ge m$, the transposition of these slots acts by
$$
          (-1)^m\sum_{j\ge0}(-1)^j F^{(l-m+j)}E^{(j)}.                   \tag{3}
$$
For $l\le m$ interchange $E,F$ and $l,m$. To see this, use a two-slot symmetric power with monomial $X^rY^s$, $r\ge s$, and a determinant twist. The sum without the initial sign multiplies the exchanged monomial by
$\sum_j(-1)^j\binom{s}{j}\binom{r+j}{s}=(-1)^s$, as follows by taking the coefficient of $t^s$ in $(1+t)^r(-t)^s$. The initial sign implements the determinant twist too.

## 2. The first exchange

For the rest of the argument rows in pattern displays are **unshifted**. Let $P\ge2$ be even. Start with the last three rows
$$
 \begin{aligned}
  \rho&=(0,0,-P-2),\\
  \theta&=(P,0,0,-P-2),\\
  \gamma&=(p,q,0,-h,-s),
 \end{aligned}
\qquad
 p\ge P\ge q\ge0,\quad 0\le h\le P+2\le s,\quad h+s=p+q+4.
$$
The last two weights are $P,-2$.

**Lemma 1.** After swapping the last two slots the coefficient at every admissible middle row
$$
             \tau=(a,0,-b,-c),\qquad b+c=P+a+4,
       \quad q\le a\le p,\quad 0\le b\le h,\quad P+2\le c\le s
$$
is nonzero.

**Proof.** Write $(t)_n=t(t+1)\cdots(t+n-1)$. In (3) only the first entry can be raised from $\theta$. Put $N=p-P$. The summand indexed by $j$ uses the intermediate first entry $P+j$, so $0\le j\le N$ and $P+j\ge a$. Up to a common nonzero factor the sum is
$$
 \sum_{j=0}^N(-1)^j\binom Nj
       (P-a+1+j)_{a-q}
       (P+b+3+j)_{h-b}(P+c+4+j)_{s-c},                                  \tag{4}
$$
where the first factor after the binomial vanishes for $P+j<a$.

For clarity, at successive admissible indices the ratio of terms in (3) is
$$
      -\frac{N-j}{j+1}
        \frac{(P+j-q+1)(P+j+h+3)(P+j+s+4)}
             {(P+j-a+1)(P+j+b+3)(P+j+c+4)} .
$$
Indeed the added raising coefficient at $t=P+j$, before division by $j+1$, is
$$
      -\frac{(t-p)(t-q+1)(t+2)(t+h+3)(t+s+4)}
                {(t+1)(t+2)(t+P+5)},
$$
and the lowering product (1) acquires the factor
$(t+1)(t+2)(t+P+5)/((t+1-a)(t+2)(t+b+3)(t+c+4))$. This proves (4) since the first admissible term is nonzero. The polynomial after the binomial is monic of degree $a-q+h-b+s-c=N$. Its $N$th difference is $N!$, proving the lemma.

## 3. The second exchange

Keep $P\ge2$ even. Consider three consecutive rows
$$
 (0,-2),\qquad \rho=(0,0,-P-2),\qquad
 \tau=(a,0,-b,-c),\qquad c=P+4+a-b
$$
with $1\le b\le\min(P+2,a+2)$ and $a\ge0$. The final two weights are $-P,-2$.

**Lemma 2.** After swapping the last two slots the coefficient at the middle row
$$
       \phi=(d,-1,-d-3),\qquad
          \max(0,b-3)\le d\le\min(a,c-3)
$$
vanishes if and only if
$$
                 (P+1)(d+2)(d+3)=(a+3)(b-1)c.                            \tag{5}
$$

**Proof.** Use (3) with the generators reversed. In shifted coordinates the incoming and outgoing middle rows are
$$
           C=(0,-1,-P-4),\qquad D=(d,-2,-d-5).
$$
Put $J=c-P-2=a+2-b$. After lowering from $C$, to reach $D$ by raising the intervening row must be
$$
             (0,-1-t,-P-4-j),\qquad
       1\le t\le\min(2,b),\quad 0\le j\le J,\quad j\ge d+1-P.
$$
The top and bottom polynomials are
$$
          U(v)=(v-a)(v+1)(v+b+2)(v+c+3),\qquad L(v)=v(v+3).
$$
For the divided lowering power (1) the coefficient is
$$
 \begin{aligned}
  &\frac{\binom2t}{(P+4+j-t)_t}
                   \frac{(P+1)_j}{(P+3-t)_j\,j!}\\
  &\quad=\binom2t(P+3-t+j)
           \frac{(P+2-t)!}{(P+3+j)!}\frac{(P+1)_j}{j!}.
 \end{aligned}
$$
In the divided raising power (2) the first coordinate contributes a nonzero factor independent of $t,j$. The second contributes one for $t=1$ and
$$
                 2H,\qquad H=\frac{(a+3)(b-1)c}{(d+3)(d+2)}
$$
for $t=2$. If $b=1$, the second choice is absent and $H=0$. The third contributes
$$
                A_j=\prod_{v=-P-4-j}^{-d-6}
                         \frac{U(v)}{(v-d)(v+2)(v+d+5)} .
$$
Combining $t=1,2$ with signs $(-1)^{j+t}$ leaves, up to a nonzero factor independent of $j$,
$$
 \sum_{j=\max(0,d+1-P)}^J
 \frac{(-1)^j (P+1)_j A_j}{j!\,(P+3+j)!}
       \big((P+1)(P+2+j)-H(P+1+j)\big).                                   \tag{6}
$$

Set
$$
                  R(j)=(P+5+d+j)_{a-d}(P-d+j)_{d-b+3}.
$$
Then (6), again up to a nonzero constant, is
$$
     \sum_{j=0}^J(-1)^j\binom Jj R(j)
                  \left(\frac{P+1}{P+1+j}-\frac{H}{P+2+j}\right).           \tag{7}
$$
Indeed
$$
   \frac{A_{j+1}}{A_j}
       =\frac{(P+5+a+j)(P+4+j)(P+3-b+j)(J-j)}
                   {(P+5+d+j)(P+3+j)(P-d+j)} .
$$
This verifies equality of successive ratios for the factors outside the brackets after placing the two fractions in (7) over a common denominator. On the admissible range $R(j)\ne0$. At the omitted indices $j<d+1-P$ its second rising factorial contains zero, since its final argument is $P+2-b+j\ge0$. This also deals with the endpoint $d\ge P$.

Now $R$ is monic of degree $J+1$. Dividing by the two linear denominators in (7) leaves a polynomial of degree at most $J$ with coefficient $P+1-H$ at $j^J$, and two simple fractions. The latter cancel under the sum. Indeed
$$
       R(-P-1)=\frac{(a+3)(b-1)}{(d+3)(d+2)}R(-P-2),
       \qquad
       \sum_{j=0}^J\frac{(-1)^j\binom Jj}{t+j}
                       =\frac{J!}{(t)_{J+1}}\quad(t>0).
$$
The first equality follows from the endpoints of the rising factorials and the second by integrating $x^{t-1}(1-x)^J$ on the unit interval. The needed factor is $P+2+J=c$. Thus (7) equals $(-1)^JJ!(P+1-H)$, proving (5).
