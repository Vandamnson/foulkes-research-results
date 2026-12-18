# Small index from the largest weight

Use [Comparison](Comparison.md) with $D\to\infty$, $D^{3/2}=o(a)$ and
\[
                            a/2\le J\le C_1D^2
\]
for some fixed $C_1$. For $c=1$ assume $p>0$. For $c\ge3$ take $S>0$. Define the series
\[
 A=\begin{cases}
   (1-t)(\mathcal P_T-\mathcal P_S),&c=1,\\
   (1-t)\mathcal P_T,&c\ge3 .
 \end{cases}
\]
We prove
\[
                         T-S=(1+o(1))[t^J]\,A>0.                   \tag{1}
\]

## 1. A positive coefficient

For $c=1$ we can retain just the last summand of the telescoping expansion of $A$ in (8) of Comparison. To see the expansion, start from the denominator indices $(l,l+p+q)$ and increase the smaller index by one while decreasing the larger, until the sorted pair $(p+l,l+q)$ is reached. For a step from $(i,j)$ with $j\ge i+2$, the change of the reciprocal product times $1-t$ is
\[
                     \frac{t^{i+1}(1-t)(1-t^{j-i-1})}
                          {Q_{i+1}Q_j}.
\]
Both numerator factors cancel in separate denominator products. Thus $A$ dominates coefficientwise $t^m F(t)$ with
\[
 m=l+\min(p,q),\qquad F=\frac{P_{\rho'}(1-t)(1-t^{|p-q|+1})}
                            {Q_m Q_{l+\max(p,q)+1}} .                   \tag{2}
\]
For $c\ge3$ take $m=0$ and $F=A$. Now $h_T\ge q(c-2)\ge1$ and $\eta_T$ is nonempty. In either case $F$ is a product of $D-1$ reciprocal factors with sizes in $[1,D]$, with at least one size one. For $0<x<1$,
\[
                              F(x)\ge (1-x)^2\mathcal P_T(x).       \tag{3}
\]
Indeed in (2) the denominator differs from the target denominator by one extra factor of degree $l+\max(p,q)+1$. Using the last step is important when both $p$ and $q$ grow. The first step, starting in degree $l+1$, also proves the support assertion for (8) of Comparison, since $P_{\rho'}$ has a size-one factor.

Remove one size-one factor from $F$, giving $F_0=(1-t)F$, and set $N=J-m$. Choose $s>0$ and $x=e^{-s}$ by
\[
        sN=s\mu(s)+3\sqrt D,\qquad
          \mu(s)=\sum_{r}\frac{r}{e^{sr}-1},
\]
where the sum runs over the $D-2$ remaining sizes with repetitions. This has a unique solution since $s\mu(s)$ decreases from $D-2$ to zero. We have
\[
           c_1/D\le s\le (D+3\sqrt D)/N=o(1),\qquad sa\gg\sqrt D
                 \quad\text{with }sa/\sqrt D\longrightarrow\infty . \tag{4}
\]
For the lower bound, at $s=c_1/D$ every summand of $s\mu$ is at least $1/2$ for small $c_1$, whereas $sN\le c_1 C_1D$. For the upper bound use $N\ge a/2-D$.

Give each nonnegative multiplicity $j$ of part $r$ probability $(1-x^r)x^{jr}$ independently. The size sum has mean $\mu(s)$ and variance at most $D/s^2$ by the bound $2\sinh(sr/2)\ge sr$. With probability at least $3/4$ it lies between $N-5\sqrt D/s$ and $N$. The removed factor can fill the difference. Consequently
\[
 \begin{split}
 [t^J]\,A&\ge [t^N]\,F
        \ge \tfrac34 x^{-N} F_0(x)e^{-5\sqrt D}\\
 &\ge \tfrac34 x^{-J}\mathcal P_T(x)
                         (1-x)^3 e^{-sm-5\sqrt D}.                \tag{5}
 \end{split}
\]

## 2. Controlling the omitted characters

For each side work in degrees from its own top $M_*$. Passing to the target index introduces a shift $g_*=(M_T-M_*)/2$. This is zero on both sides for $c=1$ and on the target for all $c$. For $c\ge3$, $g_S\ge da/3$ eventually by (3) of Comparison.

We use the following bounds for positive real $x$.

* In a single hook product, removal of a corner from $\tau$ to $\delta$ gives $P_\delta(x)/P_\tau(x)\le D^2$ when $|\tau|\le D$. Each hook affected in the row or column changes from $h$ to $h-1$. The ratio of the corresponding factors is at most $h/(h-1)$ and the old sizes are distinct in each line. The removed size-one factor contributes $1-x$. In particular $\mathcal P_S(x)\le D^{2d}\mathcal P_T(x)$ at $c\ge3$, by containment of the source labels in the target labels. At $c=1$ we have $\mathcal P_S(x)\le\mathcal P_T(x)$ by telescoping.
* The normalized finite Schur polynomial in (7) of Comparison is at most its hook product at $x$. Its coefficients are nonnegative by the character interpretation. For the complete leading character $L_*$ the sum of absolute errors after replacing the finite numerators by one, weighted by $x$ to their degrees, is at most
\[
            \mathcal P_*(x)\left((1+e^{-s(a-O(D))})^D-1\right).
\]
For $c\ge3$ the source leading term can instead be bounded in full by $x^{g_S}\mathcal P_S(x)$ after shifting.
* At loss $v\ge1$, use Section 3 of Comparison. The choices of $\delta,\epsilon$ with the weights (5) there are bounded in total by $D^{x_0+y_0}$, where $x_0,y_0$ denote the two singleton losses called $x,y$ in that section. This counts paths of box removals. Their hook products and the hole product change by at most $D^{2(v+x_0+y_0)}$. The remaining tensor factors contribute at most $2^v(1-x)^{-B}$ after normalization by their own tops. By the support calculation (6) of Comparison, valid also for this containing tensor product, and $(1-x)^{-1}=O(D)$, the sum for the group is at most
\[
                  \mathcal P_*(x)\, D^{C_2v}
                              e^{-s v(a-O(D))}
\]
for an exponent $C_2$ depending at most on $C_1$. This includes all choices of counts and signs. Multiply by $x^{g_*}$ for the change of origin.

Each weighted absolute bound becomes a coefficient bound on multiplication by $x^{-J}$ and the binary Weyl factor costs at most two. Since $sa/\sqrt D\to\infty$ and $D/a\to0$, all errors combined are at most
\[
                 O\left(x^{-J}\mathcal P_T(x)e^{-sa/4}\right).
\]
They are little-oh of (5), using $m\le D$, $1-x\gg 1/D$ and (4). This proves (1).
