# Ordinary Foulkes at logarithmic variation

Local research draft, 14 December 2026. This argument concerns ordinary multiplicities in characteristic zero and awaits independent review.

Let $1\le a<b$, $\lambda\vdash ab$ and $\ell(\lambda)\le a$. Pad the partition to $b$ entries and put
\[
    u_b=\frac{\sum_i(\lambda_i-a)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
                  {(b^2-1)\max(1,(\lambda_1-a)/b)^2}.
\]
**Theorem.** There is an absolute $A$ such that for all sufficiently large $b$,
\[
   u_b\ge A\log b
      \quad\Longrightarrow\quad
       [s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b],
                  \qquad [s_\lambda]h_b[h_a]>0.                   \tag{1}
\]
The onset and constant are not explicit. The hypothesis can fail on infinite sequences, including single rows, where the two multiplicities are both one.

## 1. An ordered enlargement estimate

Write $N=ab$, $H=\log(4b+4)$, $s=\lceil\log b\rceil$, $q=b-a$ and $P=1+\lambda_1/b$. At rank $j$ set $d_j=N/j$,
\[
 v_j=\frac{\sum_i(\lambda_i-d_j)^2+\sum_{i<l}(\lambda_i-\lambda_l)}{j^2-1},
 \quad F_j=\max(1,\max_i|\lambda_i-d_j|/j),\quad u_j=v_j/F_j^2 .
\]
Let $K_j^*$ be the maximum weight multiplicity, $D_j$ the full Schur dimension, and at the endpoints put $M_j=[s_\lambda]h_j[h_{d_j}]$. The maximum is attained at balanced content, rounding at intermediate ranks if necessary.

There exist absolute $C_1,\delta>0$ such that whenever $2b/3<a\le j<b$,
\[
                C_1 s^5\le v_j\le\delta d_j^2
                   \quad\Longrightarrow\quad
                   K_{j+1}^*/K_j^*\ge b^{10}.                     \tag{2}
\]
Above $d_j^2/s^2$ this is [Changing-rank, Section 1](../logarithmic-traces/Changing-rank.md). Below that cutoff use [Enlargement](../logarithmic-traces/Enlargement.md). Its selection needs $v_j\gg s$ and $s v_j/d_j^2=o(1)$, and gives local spread $P_{\rm loc}\ge c\sqrt{s v_j}\ge c\sqrt{C_1}s^3$. The small-spread estimate in Section 3 there, including the selection loss, is thus at least
\[
                \exp(-C_2 s)(c_2\sqrt{C_1})^{s-1}.
\]
The constants $C_2,c_2$ are absolute, coming from the rounding bound, the entropy bound, the Weyl product on parts at least $d_j/3$ and the selection cost $c b^{-4}$. Choose $C_1$ large enough that this exceeds $b^{10}$. The large-spread calculation is unchanged and gives every fixed power of $b$. This proves (2).

## 2. Reduction to nearby ranks

We may require $u_b\ge A' H$ with $A'$ as large as needed by increasing $A$. We have $P/3\le F_b\le P$ because $a\le b$. Bounding the quadratic sum by $\lambda_1N$ and the linear sum by $bN$ gives
\[
        v_b\le C aP,\qquad u_b\le C a/P,\qquad
                   v_j/d_j^2\le C/u_b\qquad(a\le j\le b).
\]
The last inequality follows from the same numerator bound at $j$ divided by a constant times $N^2$. All ranks here tend to infinity by the bound on $u_b$.

[Traces](Traces.md) gives $M_b=(1+o(1))K_b^*/b!>0$. By counting at most $(1+b^2)^b$ weights this implies $\log M_b\ge\log D_b-C b H$. On adding a zero in the Weyl formula each new log factor is at least $\lambda_i/(b+\lambda_1)$. Therefore
\[
                       \log(D_b/D_a)\ge q a/P.                    \tag{3}
\]
For $q\ge a/2$ this is at least $c b u_b$. For $q<a/2$ and $q\ge C_3 P H$ it is at least $C_3 a H$. First fix $C_3$ sufficiently large, then $A'$ sufficiently large. In both cases $M_a\le D_a$ proves (1).

Otherwise $a>2b/3$ and $q<C_3 P H$. The numerator of $v_j$ is
$\sum_i\lambda_i^2-N^2/j+\sum_i(j+1-2i)\lambda_i$.
It increases by $2qN$ over the entire range. This gives $v_j\ge v_b-C q\ge v_b/2$, using $v_b\ge P^2 u_b/9$ and large $A'$. It also gives $v_j\le C v_b$. Since $j\asymp b$ and $d_j\le b$, $F_j\asymp P$ throughout (use $\lambda_1$ for the lower bound when $P>3$). Hence $u_j\asymp u_b$. Apply Traces also at $a$, using a fixed multiple of $H$ as size parameter if necessary. In this range $M_a>0$ and
\[
                   M_b/M_a=(1+o(1))(K_b^*/K_a^*)\,a!/b!.           \tag{4}
\]

## 3. Two ranges of variance

If $v_b\ge2 C_1 s^5$, apply (2) at every step, since $v_j/d_j^2\le C/u_b=o(1)$. By (4) the gain is at least $(1-o(1)) b^{9q}$.

Otherwise $u_b\le v_b\le C H^5$ and $P\le C_4 H^2/\sqrt{A'}$ with $C_4$ independent of $A'$. Use [Accuracy, (1)](Accuracy.md) for the endpoint probabilities and the correction change proved in [the preceding comparison, Section 1](../conditional-moments/Comparison.md),
\[
                |R_{j+1}-R_j|\le C P^3/v_b^2,\qquad |R_j|\le C P^2/v_b .
\]
That proof only needs $v_b\gg1$, $v_j\asymp v_b$ and $F_j\asymp P$ in the present rank range. The Gaussian contribution to $\log(K_b^*/D_b)-\log(K_a^*/D_a)$ is at least $-C q H-C b q/v_b$ by $v_a\ge v_b-C q$. The correction contributes at least $-C(qP^2/v_b+b qP^3/v_b^2)$. Equations (3) and (4) now give
\[
 \log(M_b/M_a)\ge q a/P-
       C\big(qH+bq/v_b+bqP^3/v_b^2+b/H^2+H^{10/3}b^{1/3}\big).
\]
Relative to $q a/P$ the first, second, third and fifth error terms tend uniformly to zero, using $P=O(H^2)$ and $v_b\ge P^2 u_b/9$. The fourth has relative cost at most $C' C_4/\sqrt{A'}$. Taking $A'$ large enough leaves at least half the gain, which exceeds $q\log b$. This proves (1).

## 4. Examples

If $\lambda_1\le C b$, a sufficient condition is $\sum_i|\lambda_i-a|\ge C' b\log b$ with $C'$ large in terms of $C$, since the linear pair sum is at least $(b/2)\sum_i|\lambda_i-a|$. For a rectangle of height $l\le b/2$ dividing $ab$, $l\le a$, the quadratic sum gives $u_b\ge l/2$. Thus the theorem covers heights from a sufficiently large multiple of $\log b$ up to $b/2$. A long first row may keep $u_b$ bounded even if a large and varied tail remains. See the [earlier tail results](../logarithmic-traces/README.md) for complementary sufficient conditions.

