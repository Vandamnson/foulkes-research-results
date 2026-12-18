# Ordinary Foulkes from a weaker condition on one row

Research draft, 14 December 2026. All statements concern characteristic-zero multiplicities. Independent mathematical review is outstanding.

Let $1\le a<b$, $\lambda\vdash N=ab$, $\ell(\lambda)\le a$, $H=\log b$, and write
\[
                      S=[s_\lambda]h_a[h_b],\qquad
                      T=[s_\lambda]h_b[h_a].
\]

**Theorem.** There are absolute $A,\kappa>0$ such that for sufficiently large $b$, if some positive integer $m$ satisfies
\[
               m\le a^\kappa,\qquad m^2\lambda_m\ge A H N ,      \tag{1}
\]
then
\[
                        T\ge b^{b-a} S,\qquad S,T>0.              \tag{2}
\]
There is no restriction on the larger parts. The exponent $\kappa$ may be small and the constants and onset have not been made explicit. This is a sufficient condition and the unrestricted conjecture remains open in this work.

## 1. Comparison

Set $M=N/\lambda_m$. Since $m\lambda_m\le N$, (1) gives $A H\le m\le M\le m^2/(A H)$. Take $A$ at least as large as in [Traces](Traces.md) and $\kappa$ at most the corresponding exponent and at most $1/4$. At both $(n,d)=(a,b)$ and $(b,a)$ we have $m\le d^\kappa$ and $n\ge B M$ eventually. With $D_j$ the rank $j$ Schur dimension and $K_j^*$ the maximum weight multiplicity, Traces gives
\[
                S=(1+o(1))K_a^*/a!,\qquad
                T=(1+o(1))K_b^*/b!.
\]
In particular both are positive.

Put $q=b-a$. For $q\ge b/3$ adding each new coordinate in Weyl's formula increases the log dimension by at least
\[
               \sum_{i=1}^m\log(1+\lambda_i/b)
                            \ge m\log(1+a/M)\ge m
\]
eventually. We have $\log T\ge\log D_b-C b H$ by counting weights and maximality at balanced content, while $S\le D_a$. Taking $A$ also large enough that $q m-C b H\ge q H$ by $q\ge b/3$, this proves (2) in this range.

For $a>2b/3$ use the ordered estimate [Minors, (2)](../logarithmic-traces/Minors.md). For every $a\le j<b$ put $d_j=N/j$. We have $\lambda_m\ge2d_j$ eventually since $M\le a^{1/2}$. Consequently
\[
 \sum_{i>\lceil H\rceil}\lambda_i\ge (m-\lceil H\rceil)N/M\ge b H^5,
 \qquad
 v_j=\frac{\sum_i(\lambda_i-d_j)^2+\sum_{i<l}(\lambda_i-\lambda_l)}
                  {j^2-1}
                   \ge c m b^2/M^2\ge H^{11/2}.
\]
These follow already from $M\le a^{1/2}$, $a\asymp b$, $m\ge A H$. Thus $K_{j+1}^*/K_j^*\ge b^{10}$ for large $b$. Multiplication and $a!/b!\ge b^{-q}$ give $T/S\ge(1-o(1))b^{9q}$, proving (2).

## 2. Consequence for the mass on an interval

For integers $2\le L\le U=\lfloor a^\kappa\rfloor$, (2) follows if
\[
                      \sum_{i=L}^U\lambda_i
                                \ge A N H/(L-1).                 \tag{3}
\]
Indeed simultaneous failure of (1) on this interval gives a strict upper bound $A N H\sum_{i\ge L}i^{-2}\le A N H/(L-1)$. Thus a sequence still outside (1) can have only a vanishing fraction of the boxes between $L$ and $U$ when $L/H\to\infty$.

## 3. A family spread over many row scales

Let $a=b-1$, $B_a=\sum_{i=1}^a 1/i$. Take
\[
                \lambda_i=\left\lfloor N/(i B_a)\right\rfloor
\]
and add the rounding remainder to the first part. This is a partition of $N$. Uniformly for $1\le m\le a$,
\[
                 m\lambda_m/N\le 1/B_a+a/N\longrightarrow0 .
\]
So [the previous fixed-fraction criterion](../balanced-compression/Comparison.md) fails for every fixed fraction. With $m=\lceil H^3\rceil$ instead,
\[
                \frac{m^2\lambda_m}{N H}
                 \ge \frac{m}{B_a H}-\frac{m^2}{N H}
                            \sim H .
\]
In particular (1) holds eventually, for any fixed constants in the theorem.

For clarity, the [earlier variation statistics](../tail-compression/README.md) after deleting the first $t$ rows also satisfy $w_t=O(t+1)$ uniformly for $0\le t\le H$ here. Indeed the largest remaining part is comparable with $N/((t+1)H)$, much larger than the remaining mean. The centered square sum is at most $C N^2/((t+1)H^2)$ by summing reciprocal squares, and the linear sum is at most $bN$, negligible at these $t$. Dividing by the squared largest deviation gives the assertion up to an absolute constant. Thus the full-label and first-tail variation bounds alone do not explain this example.

