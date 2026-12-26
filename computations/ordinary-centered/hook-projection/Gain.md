# An intermediate square and strict inequalities

Take $b=a+1$ even with $b\ge18$. Choose $1\le t\le3$ and $\delta=0,1$. Put $j=t-\delta$, $\beta=(b-\delta,1^t)$ and take any $\alpha\vdash b+j$ of length $r\le b-2-t$. Use the partition
$$
        \lambda=(b+\alpha_1,\ldots,b+\alpha_r,
                          b^{b-2-t-r},(b-1)^t,\delta)
$$
with terminal zero dropped. Write $\lambda^+$ for insertion of a part $b$. The [main proof](Proof.md#3-adding-a-site-before-projection) gives
$$
       T-S\ \ge\ C-S\ \ge\ 0,\qquad C=[s_{\lambda^+}]h_b[h_b].
$$
We compute the entire intermediate increment $C-S$ in these parameters.

**Proposition.** Write $\alpha=(b+j-|\kappa|,\kappa)$. The increment is zero for $|\kappa|>t+2j$. Otherwise it depends only on $(t,\delta,\kappa)$. The [table](gain.txt) lists its 109 positive values, one per family as $b$ runs through all even widths at least 18. For example,
$$
   \lambda=(2b-3,b+4,b+1,b+1,b^{b-9},(b-1)^3)
                      \quad\Longrightarrow\quad T\ge S+9 .
$$
This uses $t=3,\delta=0$ and $\kappa=(4,1,1)$. The increment provides a lower bound on the total gap. Where it vanishes the ordinary comparison might still be strict.

**Proof.** Use the [mixed formula](../mixed-center/Mixed.md) with symmetric sites of degree zero. Put $W_l=h_l(X)h_l(Y)$ and $P=\prod(1-X_iY_k)$. The only change from $S$ to $C$ is the number of sites. Removing the constant mode $W_0=1$ gives
$$
                 C-S=[s_\alpha(X)s_\beta(Y)]\,
                         P h_b\left[\sum_{l\ge1} W_l\right].           \tag{1}
$$
Each of the $b$ occupied sites costs at least one unit on either side. If $p$ sites have degree at least two, they use at least $p$ units beyond this minimum, so $0\le p\le j$. Their contribution, including $P$, in bidegree $(p+j,p+j)$ is
$$
       R_{p,j}=\left[P h_p\left[\sum_{l\ge2}W_l\right]\right]_{(p+j,p+j)}.
$$
The other sites contribute $h_{b-p}[XY]=\sum_{\mu\vdash b-p}s_\mu(X)s_\mu(Y)$. Taking Hall inner products in (1) leaves the sum of
$$
                   \big\langle R_{p,j},
                             s_{\alpha/\mu}(X)s_{\beta/\mu}(Y)\big\rangle
$$
over $p$ and $\mu$. A surviving $\mu$ must fit inside $\beta$, hence is $(b-p-h,1^h)$ with $0\le h\le t$. It must also fit inside $\alpha$, requiring $|\kappa|\le j+p+h\le2j+t$.

In this range $b-p-h\ge12$, while $\kappa_1\le9$ if $\kappa$ is nonempty. Thus in each skew diagram the top strip is in columns strictly to the right of all lower boxes. The top strip lengths are $j+p+h-|\kappa|$ and $p+h-\delta$, respectively, and the lower diagrams are $\kappa/(1^h)$ and $(1^t)/(1^h)$. Containment and the two skew Schur functions are independent of $b$. This proves the asserted stability.

The [calculation](gain.py) enumerates the remaining tails, using the mixed formula at 18 to evaluate the stable numbers and checking them again at 20. The required length bounds hold even for $|\kappa|=9$. In each entry of [the output](gain.txt) the first field is the list of parts of $\kappa$ and the last field is $C-S$.

| $t$ | $\delta$ | Tails checked | Positive | Largest increment |
|---:|---:|---:|---:|---:|
|1|0|7|3|1|
|1|1|2|1|1|
|2|0|30|19|3|
|2|1|12|4|1|
|3|0|97|60|9|
|3|1|45|22|3|

This proves the proposition. $\square$
