# A linear bound for the ordinary comparison near odd common lengths

Research draft for independent review, 15 December 2026. Work in characteristic zero. The two largest rows are arbitrary.

## 1. Statement and notation

Let $2\le a<b$, $q=b-a$ and let $\lambda$ be a partition of $ab$ padded to $a$ rows. Fix any positive odd integer $c$, which can vary with $a$. Write
\[
 \begin{gathered}
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
      p=\sum_{i=3}^a(\lambda_i-c)_+,\qquad
      e=\sum_{i=3}^a(c-\lambda_i)_+,\qquad
      D=2(p+e)+qc+(q-1)(c-1).
 \end{gathered}
\]

**Theorem for review.** For some absolute $C$,
\[
                  a\ge C D\quad\Longrightarrow\quad S\le T .
\]
In sequence form, this gives the ordinary comparison eventually for
\[
             qc+\sum_{i=3}^a|\lambda_i-c|=o(a).
\]
No explicit $C$ is claimed. The two formulations are equivalent as universal assertions by taking sequences of failures with $a/D\to\infty$ and using $p+e+qc\le D\le2(p+e+qc)$.

Along such sequences with $D\to\infty$ and $c\ge3$, $S>0$ implies $T>S$ eventually. At $c=1,p>0$ with $D\to\infty$, eventual equality occurs exactly for
\[
       \lambda_2-1-\binom{a-p-e}2-\sum_{i=3}^a\binom{(\lambda_i-1)_+}2
                               \le e .
\]
At $c=1,p=0$ equality holds by [the exact column calculation](../binary-holes/Edge.md).

## 2. Setup for the proof

Consider a sequence with $a/D\to\infty$. We may assume $D\to\infty$ and $a\le D^2$ by subsequences, since [the preceding power bound](../growing-odd/Comparison.md) settles bounded $D$ and $a>D^2$. For $c=1$ assume $p>0$. For $c\ge3$ assume $S>0$. All bounds from here on use only these hypotheses unless otherwise specified.

Here is the binary expansion, with details in [the setup of the preceding proof](../growing-odd/Comparison.md). Put $K=(\lambda_1-\lambda_2)/2$. The lower positive changes give a partition $\rho$ of $p$, the reversed lower deficits a partition $\beta$ of $e$. For each side use
\[
 \begin{array}{c|ccc}
             &n&f&\eta\\\hline
          S  &a&b-c&\beta\\
          T  &b&a-c&(c^q,\beta)
 \end{array}
 \quad u=|\eta|,\quad E=p+u,\quad h=f+1-n+E,\quad D_*=h+E .
\]
Thus $D_T=D$ and $D_S=D-d$ with $d=2q(c-1)$. The hole index $h_S$ is nonnegative, since otherwise the source vanishes, and $h_T\ge0$. Take letters $X=(z,z^{-1})$ for binary $SL_2$, with $U_i=\operatorname{Sym}^i\mathbb C^2$, and positive and deficit alphabets $P,Y$. The required multiplicity on either side is the $U_{2K}$ coefficient of
\[
 \begin{split}
  [s_\rho(P)s_\eta(Y)]\,
  &\prod_{x\in X,i}(1-P_i/x)\prod_{x\in X,j}(1-xY_j)\prod_{i,j}(1-P_iY_j)\\
  &\cdot\bigwedge^n\left(\bigoplus_{i,j\ge0}
     U_{f-i+j}\otimes\operatorname{Sym}^i P\otimes\operatorname{Sym}^jY\right).
 \end{split}                                                       \tag{1}
\]
We omit negative binary degrees. The count of nonzero site types $(i,j)\ne(0,0)$ is $E-v$, counting individual occupied sites. Exterior duality at type $(0,0)$ gives $\bigwedge^{h-v}U_f$ and requires $v\le h$. We call $v$ the loss. Let the degrees from the three prefactors be $i_P,i_Y,i_0$, and put
\[
 x_0=i_P+i_0,\quad y_0=i_Y+i_0,\quad m=x_0+y_0 .
\]
Call the terms with $m=0$ unmarked. For the sites of size at least two let $b_{ij}$ count their occurrences. Write
\[
 \begin{gathered}
 B=\sum b_{ij},\quad v_0=\sum(i+j-1)b_{ij},\qquad v=v_0+m,\\
 x=x_0+\sum i b_{ij},\qquad y=y_0+\sum j b_{ij}.
 \end{gathered}                                                     \tag{2}
\]
The singleton counts are $p-x,u-y$, where $x+y=v+B\le2v$. The sign is determined by the prefactors. Once this sign is removed the contribution is genuine.

Write $L_*$ for the leading character at $v=0$ and $M_*$ for its highest weight. Thus
\[
      L_*=\bigwedge^h U_f\otimes\mathbf S_{\rho'}U_{f-1}
                                   \otimes\mathbf S_{\eta'}U_{f+1}.
\]
We use $J=M_T/2-K$. Equations (3) and (6) of [the earlier setup](../growing-odd/Comparison.md) need only $D=o(a)$ and give
\[
   M_T-M_S=d(a+O(D)),\qquad
   M_*-\text{highest weight of each group}\ \ge 2v(a-O(D)).
\]
At $c=1$ the first difference is exactly zero, and $J$ is the left side in the equality condition. For $c\ge3$ the support of the source forces $J\ge a/2$. At $c=1$ the previous exact reciprocal comparison through $J<a/2$ applies unchanged, since both the discarded numerators and all nonleading terms start beyond this interval.

## 3. How the ranges fit together

We now have $J\ge a/2$. Divide the remaining argument into three ranges, using subsequences for boundedness and divergence.

* For $J\le D^2/(\log D)^2$ use [the reciprocal products](Partition.md). The relevant parameter $s$ satisfies $sa/\log D\to\infty$, making every finite numerator error negligible.
* For $J/D^2\to\infty$ use [the truncation argument](Truncation.md) and [the comparison of retained groups](Groups.md). Losses $v\ge J/(100a)$ are negligible compared with the leading gap. Each remaining list of sites of size at least two is compared separately. The signs of the prefactors are handled by grouping their letters with the two singleton labels. This argument uses the [Fourier estimates](../growing-odd/Fourier.md).
* For $D^2/(\log D)^2\le J\le C_1D^2$ with any fixed $C_1$, use [the intermediate range](Band.md). Here the finite numerator factors must be kept. The estimate uses the same allocation of multiplicity copies as in Sections 1–2 of [Groups](Groups.md), with new bounds for the tilted characters and the relative gap.

Thus the cases together give the stated result. The comparison is directly between multiplicities and requires no property of the canonical map.
