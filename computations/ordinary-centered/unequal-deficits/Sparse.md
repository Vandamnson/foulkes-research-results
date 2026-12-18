# Sparse comparison for unequal deficits

Local research draft, 15 December 2026. Use the setup of [Harmonic products](../harmonic-products/README.md) with $r\ge2$, retaining the hypothesis $\alpha_r\ge\delta|\alpha|$ and allowing **any** $\beta$ with $\beta_1\le c$. Suppose $H_d=o(a)$, where $d=a-c$ and $H_d=\binom{d+r-1}{r-1}$. Then $T\ge S$ for all sufficiently large indices.

As before the odd source vanishes. At least half of $a$ distinct modes would need total deficit at most $2l$, but there are only $O((1+d)^{r-1})=o(a)$ such modes. Take the symmetric sign and pass to subsequences with
\[
     \alpha/|\alpha|\to x,\qquad
                  \gamma/a\to y,\qquad \gamma=(c^q,\beta).
\]
Here $d=o(a)$, $y_1=\cdots=y_q=1$, and a final segment of $y$ may vanish. Distinguish $d=0$, $d=1$ and $d\ge2$ on further subsequences.

## 1. The size of the smaller problem

For $d=0$ and $d\ge2$, take $g=\gamma$ in [Variable scales](Scales.md). For $d=1$, apply [Degree one, Section 3](../harmonic-products/Degree-one.md) to $x$ and the positive initial segment of $y$. Extend $y^*$ there by zeros. Put
\[
             g_j=\begin{cases}
                  a(y_j-y_j^*)&y_j>0,\\
                  \gamma_j&y_j=0 .
                  \end{cases}
\]
In particular $g_j\asymp a$ at every positive limiting entry, with a lower bound that may depend on the subsequence. The choice precedes any scale or rounding. In all cases put $p=q+l$.

Use $L,D,N,U_j$ as defined in Variable scales for the reference list $g$. Perform the subsequence selection at $C=1$ and then choose a sufficiently large fixed $C$ there. The multiplication step of [Sparse, Section 2](../harmonic-products/Sparse.md) works for this $N\to\infty$ with $N=o(a)$. In detail, when $d\ge2$ round the successive differences of $(b-N)d\,\alpha/|\alpha|$ down to multiples of the common step $O_r(d)$. This leaves $n=N+O(1)$ sites, upper proportions tending to $x$, and unchanged deficits. At $d=0$ the scalar generator leaves $\lfloor N\rfloor$ sites. When $d=1$ use the floors in Degree one with this $N$ on the positive initial segment, giving $n=N+O(1)$ and leaving the remaining deficit coordinates untouched. In that argument the area equation on the initial segment alone may miss $o(a)$ boxes. Only the limiting area $|\alpha|/a\to1+|y|$ is used to check the inequalities for the remainders. The strict difference at the last positive part after subtraction dominates the next part of size $o(a)$. The exact degree equality uses the entire list.

Thus the residual labels satisfy all hypotheses of Variable scales. Multiplication by a nonzero harmonic highest vector gives
\[
                      T\ge M_n^+(\tilde\alpha,\tilde\gamma)
                                                        \ge e^{c_0 N}
\]
for some $c_0>0$ on a further subsequence.

## 2. The original source

We prove $\log(1+S)=o(N)$ with these same scales. At zero deficit there are $H=H_{d+q}$ modes. Allowing use of at most $a$ of them costs $\log\binom{a+H}H=o(N)$ because
\[
       a/H\ \gg\ L^{q+1},\qquad
                  D^{r-1}\prod_{j>q} U_j=O(N/L^q).
\]
Both inequalities follow from $D^{r-1}\prod_j U_j=CN$, $U_j\asymp L$ for $j\le q$, and $H=O(D^{r-1})$.

For positive deficit modes allow all numbers of sites. Set $z=X_i=1$ and the $j$th old variable to $\exp(-1/(K U_{q+j}))$ for any fixed $K\ge1$. The exponent cost for restoring the requested deficits is
\[
            \sum_{j=1}^l \beta_j/(K U_{q+j})=O(N/K),
\]
where the constant is independent of $K$ since $\beta_j=O(g_{q+j})$. For nonzero $t\in\mathbb N^l$ set $v=\sum t_j/(K U_{q+j})$. The factor $-\log(1-e^{-v})$ is $O_K((1+\log L)e^{-v/2})$ since $U_j=O(L)$. The number of positive letters at this deficit is $O((d+1+|t|)^{r-1})=O_K(D^{r-1}(1+v)^{r-1})$. Summing the bound by geometric series shows that the entire logarithm of the product is
\[
           O_K\!\left((1+\log L)D^{r-1}\prod_{j>q} U_j\right)=o(N).
\]
Taking a limit superior after division by $N$ and then $K\to\infty$ proves the source bound. This calculation allows independently varying old deficits, including zero. Since a subsequence of proposed failures contradicts the positive target estimate, the comparison follows.
