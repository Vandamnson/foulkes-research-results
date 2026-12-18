# A power bound for the ordinary comparison near odd common rows

Research draft for independent review, 15 December 2026. Characteristic zero.

## 1. Statement

Let $2\le a<b$, $q=b-a$ and let $\lambda$ be a partition of $ab$ with at most $a$ parts, padded by zeros. Write
\[
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Take a positive odd integer $c$. Set
\[
 p=\sum_{i=3}^a(\lambda_i-c)_+,\qquad
 e=\sum_{i=3}^a(c-\lambda_i)_+,\qquad
 D=2(p+e)+qc+(q-1)(c-1).
\]
Thus $p+e+qc\le D\le2(p+e+qc)$.

**Theorem for review.** There is an absolute constant $C$ such that
\[
                         a\ge C D^{3/2}\quad\Longrightarrow\quad S\le T .
\]
Equivalently, the comparison holds eventually along every sequence with $a\to\infty$ and
\[
                  qc+\sum_{i=3}^a|\lambda_i-c|=o(a^{2/3}).
\]
Both the odd length and the gap can vary. There is no additional restriction on the two largest parts. The proof does not evaluate $C$.

For $D\to\infty$ along these sequences the proof gives more.

* If $c\ge3$ and $S>0$, then $T>S$ eventually.
* At $c=1$, $p=0$ gives exact equality. For $p>0$, let $l=e$, $R=a-p-l$ and put
\[
          J=\lambda_2-1-\binom R2-\sum_{i=3}^a\binom{(\lambda_i-1)_+}2.
\]
Then eventually $T=S$ exactly for $J\le l$.

We argue by sequences. If the absolute constant did not exist, there would be failures with $a/D^{3/2}\to\infty$. Bounded $D$ is covered by [the fixed-parameter proof](../binary-holes/Comparison.md) after passing to a subsequence. For $c=1,p=0$ use [the exact identity](../binary-holes/Edge.md). Hence assume $D\to\infty$, $D^{3/2}/a\to0$, passing throughout to subsequences. Eventually $c\le a$, $\lambda_2\ge c$ and $a-2$ exceeds the number of nonzero changes. The positive changes give a partition $\rho$ of $p$ and the deficits in reverse order give a partition $\beta$ of $e$. At $c=1$ we have $\beta=(1^l)$.

## 2. The leading binary characters

Set $k=\lambda_1-\lambda_2$. Write $U_j$ for the binary $SL_2$ character of degree $j$. For each side take the data
\[
 \begin{array}{c|ccc}
      & n& f&\eta\\\hline
   S  &a& b-c&\beta\\
   T  &b& a-c&(c^q,\beta)
 \end{array}
 \quad
 u=|\eta|,\quad E=p+u,\quad h=f+1-n+E,\quad D_*=E+h.
\]
In particular
\[
 h_S=p+e+q-c+1,\qquad h_T=p+e+(q-1)(c-1),\qquad
 D_T=D,\quad D_S=D-d,\quad d=2q(c-1).
\]
The star refers to the side in use. We may assume $h_S\ge0$, since otherwise $S=0$ by the complement argument below. For $c\ge3$ we need only consider $S>0$.

Let $X=(z,z^{-1})$ and let $P,Y$ be alphabets for $\rho,\eta$. By the [mixed character identity](../mixed-center/Mixed.md) in the form of [the binary separation](../binary-holes/Comparison.md), the required multiplicity is that of $U_k$ in
\[
 \begin{split}
 \mathcal B_*=[s_\rho(P)s_\eta(Y)]\,
 &\prod_{x\in X,i}(1-P_i/x)\prod_{x\in X,j}(1-xY_j)\prod_{i,j}(1-P_iY_j)\\
 &\cdot\bigwedge^n\left(\bigoplus_{i,j\ge0}
    U_{f-i+j}\otimes\operatorname{Sym}^i P\otimes\operatorname{Sym}^jY\right).
 \end{split}                                                       \tag{1}
\]
Omit negative binary degrees. The positive and deficit alphabet lengths together with the two binary letters fit in $n$ by construction. The odd determinant twist gives the exterior power. Every term is symmetric in the binary weights and has parity $k$, since before binary specialization the degree is $nf+u-p=\lambda_1+\lambda_2-2c$.

Call the type $(0,0)$ uncolored. If there are $E-v$ colored sites, the uncolored exterior power has exponent $n-E+v$. Its binary character equals that of $\bigwedge^{h-v} U_f$ by exterior duality and is zero for $h<v$. Thus $v\ge0$, and at $v=0$ all sites with a color have one letter each and all prefactors are constant. The exterior Cauchy identity yields the leading character
\[
 L_*=\bigwedge^h U_f\otimes\mathbf S_{\rho'} U_{f-1}
                                  \otimes\mathbf S_{\eta'}U_{f+1}. \tag{2}
\]
The sizes of the three labels sum to $D_*$. Denote by $M_*$ the highest weight in $L_*$. We measure all indices from $M_T$, putting $J=(M_T-k)/2$. For $c=1$ one has
\[
                M_T=M_S=Da-(p+l)^2-2p-2\sum_i\binom{\rho_i}2,
\]
which gives the $J$ in Section 1. For $c\ge3$ one has
\[
                         M_T-M_S=d(a+O(D)).                        \tag{3}
\]
Indeed the target adds $q(c-2)$ hole boxes and $qc$ deficit boxes and lowers the underlying binary degrees by $q$. The highest weight in $\mathbf S_\tau U_{m-1}$ is $|\tau|(m-1)-2\sum_i(i-1)\tau_i$. Each added box changes this by $a+O(D)$ and the degree change costs $O(qD)=O(dD)$. All labels here have size at most $D$.

## 3. Accounting for fewer colored sites

Fix the degrees $i_P,i_Y,i_0$ chosen in the three prefactors of (1), in order. Keep the counts $b_{ij}$ of all site types of size $i+j\ge2$. Write $B=\sum b_{ij}$ and let $p-x,u-y$ be the two singleton counts. Then
\[
 \begin{gathered}
 x=i_P+i_0+\sum i b_{ij},\qquad y=i_Y+i_0+\sum j b_{ij},\\
 v=x+y-B=i_P+i_Y+2i_0+\sum(i+j-1)b_{ij},\qquad x+y\le2v .
 \end{gathered}                                                     \tag{4}
\]
There are at most $C_0^v$ such choices for $v\ge1$, for an absolute constant $C_0$. Order the items of total cost $v$ and use compositions of $v$, since an item of cost $r$ has only $O(r+1)$ types. The singleton groups give Schur factors with labels $\delta',\epsilon'$, where $\delta\subseteq\rho$, $\epsilon\subseteq\eta$ have sizes $p-x,u-y$. The other factors, after fixing their common sign, are genuine characters.

For bounds on these other factors embed them into the ordinary tensor product of the $B$ binary factors $U_{f-i+j}$, the $i_P+i_Y$ defining binary factors and $x,y$ individual positive and deficit letters. This uses the tensor inclusions of symmetric and exterior powers in characteristic zero, also for the prefactors. For the specified $\delta,\epsilon$, the remaining multiplicity in the two small alphabets is bounded by
\[
                         f^{\rho/\delta} f^{\eta/\epsilon}           \tag{5}
\]
by iterated one-box Pieri. Here $f^\mu$ counts standard tableaux, including for skew shapes. We may bound the binary character of this remaining part on a vertical line by its real evaluation, using (5) and the tensor inclusion there. We retain the singleton and hole Schur characters exactly when taking such a bound.

Relative to $L_*$, the holes and singleton groups have lost $v+x+y$ boxes, each of highest-weight cost $a+O(D)$, and the other large factors restore $B$ such boxes. The defining factors have total weight at most $v$. By (4) the entire group has highest weight at most
\[
                         M_*-2v(a-O(D)).                          \tag{6}
\]
In particular $c\ge3,S>0$ implies $J\ge d(a-O(D))/2$ by (3). If $c=1$ and $J<a/2$, neither the groups with $v\ge1$ nor any of the finite numerator factors in (2) can contribute, as shown below. This is why the following two arguments need only meet for $J\ge a/2$.

## 4. Completing the comparison

For a partition $\tau$ and a box $b$ write $H_b$ for hook length and $r_b$ for content (column minus row). Put $P_\tau(t)=\prod_{b\in\tau}(1-t^{H_b})^{-1}$. The normalized character in descending steps of two from its highest weight is
\[
        z^{-(|\tau|(m-1)-2n(\tau))}\mathbf S_\tau U_{m-1}=
                      P_\tau(t)\prod_{b\in\tau}(1-t^{m+r_b}).      \tag{7}
\]
Here $n(\tau)=\sum_i(i-1)\tau_i$ and $t=z^{-2}$. This is the principal specialization of the Weyl formula. Each numerator exponent is $a+O(D)$ here. Set
\[
         \mathcal P_* = P_{(1^h)}P_{\rho'}P_{\eta'} .
\]
For $c=1,p>0$ the leading infinite series for the gap after the binary Weyl difference is
\[
                (1-t)(\mathcal P_T-\mathcal P_S)
           =(1-t)P_{\rho'}\left(
           \frac1{Q_{p+l}Q_{l+q}}-\frac1{Q_{p+l+q}Q_l}\right),
           \quad Q_j=\prod_{i=1}^j(1-t^i).                         \tag{8}
\]
It is zero below degree $l+1$ and positive in every degree from $l+1$ onwards by [the telescoping argument](../paired-colors/Theorem.md) or [the steps below](SmallIndex.md). Consequently for $J<a/2$ the result, including equality, follows directly from (6)–(8).

For $J\ge a/2$ pass to a subsequence with $J/D^2$ bounded or tending to infinity.

* [Small index](SmallIndex.md) proves strict comparison in the bounded case by counting partitions with the hook denominators. In this range the finite numerators and every extra group of colored sites are exponentially suppressed.
* [Large index](LargeIndex.md) proves strict comparison in the other case, using the [binary Fourier estimates](Fourier.md). Here one must retain the finite characters. For $c=1$ comparison of a quotient on the integration interval keeps the small gap in the main terms.

This covers every sequence and proves the stated result subject to the estimates in the linked proofs. No assertion about the canonical map is used.
