# Low growth forces a restricted list of rows

Assume the [main notation](Proof.md). We work throughout along a sequence with $K\to\infty$. Write
$$
    \sigma=\pi/\sqrt6,\qquad h=\sqrt K/\sigma,\quad L=\log h,\quad
    N=a-1,\quad E=N-q,\quad p=|\nu|.
$$
Fix $0<\epsilon<1/4$. Consider the regime
$$
 E\ge(1+\epsilon)hL,\qquad p\ge (1-o(1))hL,\qquad
           p\le 10^5 hL^3 .                                          \tag{1}
$$
A profile $\rho=(\rho_j)_{j\ge1}$ consists of partitions, with sizes $n_j$ such that $\sum jn_j=p$. Write $e=\sum n_j$. Assume
$$
       e/h\to\infty,\qquad e/(hL)\to u,\qquad
          0\le u\le0.71,\qquad e\le0.71hL .                         \tag{2}
$$
We use the [decomposition by transverse degree](../sharp-increment/Singleton.md#4-labels-of-each-transverse-degree). In particular, assume
$$
        a(\rho)=[s_\nu]\prod_{j\ge1}s_{\rho_j}[h_j]>0 .
$$
Thus $\rho_1\subseteq\nu$. For $m=N,N+1$ put
$$
 D_{\rho,m}=S_{(m-e,\rho_1)}\prod_{j\ge2}S_{\rho_j},
        \qquad S_\lambda(z)=s_\lambda(1,z,z^2,\ldots).
$$
Write $D[t]=[z^t]D$ with zero at negative indices. Assume $D_{\rho,N}[K-1]>0$.

We use a fixed real rate
$$
                        \beta=\frac{2}{1+u+\epsilon/2}.              \tag{3}
$$
Here $1<\beta<2$. By passing to a subsequence, either we have the growth estimate
$$
 D_{\rho,m}[s]\le O(1)\exp(-\beta(t-s)/h)D_{\rho,m}[t],
           \qquad 0\le s\le t\le K,\qquad m=N,N+1,                    \tag{4}
$$
or we obtain the conditions of Section 2 below. The latter conditions will allow a change of profile at the same $\nu$.

## 1. Testing the logarithmic derivative

Use the [hook product and positive recurrence](../sharp-increment/Growth.md#1-the-recurrence). The product $D_{\rho,m}$ is $z^n$ times a product of geometric factors indexed by hook lengths $d$, with repetitions, in the displayed shapes. Here $n$ is the sum of $n(\lambda)=\sum_i(i-1)\lambda_i$ for those shapes and is the same at the two ranks. A sufficient condition for (4) is that for some fixed $A$ and all sufficiently large $K$ we have at both ranks
$$
             n+\sum_{d}\sum_{l\ge1,\ ld\le Ah}d\exp(-\beta ld/h)>K .
                                                                         \tag{5}
$$
Indeed the recurrence only needs to work up to degree $K-n$ in the unshifted product. There is a part of size one.

Since $n\le K-1$, every shape has height less than $2h$ for large $K$. Call a row long along a sequence if its length divided by $h$ tends to infinity. The ambient row of length $m-e$ is long. For any long row the double sum from its hooks alone, divided by $h^2$, can be made at least
$$
                            \sigma^2/\beta^2-o_A(1)-o(1)             \tag{6}
$$
with $o_A(1)\to0$ as $A\to\infty$. Indeed among the last $\lfloor Ah\rfloor$ boxes of the row the hook lengths are distinct and at most $Ah+O(\sqrt h)$. The column indices there exceed $h$, so $n\le K$ gives the column-height bound by counting each earlier column. At most $O(\sqrt h)$ lengths are missing through the cutoff. Each costs at most $h/\beta$, giving (6) by the Riemann sum in the cited recurrence. Without the cutoff, this row contributes at most $\sum_{d\ge1}d/(\exp(\beta d/h)-1)\sim\sigma^2 h^2/\beta^2$.

Sort the row lengths of all the $\rho_j$ together, padding with zeros. Pass to a subsequence so that the largest three divided by $h$ have limits in $[0,\infty]$. If three are long, the four rows including the ambient one give (5) since $\beta<2$. Otherwise all except at most two profile rows have lengths $O(h)$. If these remaining rows together have $\omega(h)$ boxes, each of their hooks is $O(h)$, so each contributes at least a fixed positive multiple of $h$ at a sufficiently large fixed cutoff. Indeed for $d\le Ah$ the contribution is at least $d\lfloor Ah/d\rfloor\exp(-\beta A)$. This again gives (5). We may pass to a further subsequence to separate the bounded and divergent cases.

## 2. The remaining case

By (2) there are now $k=1$ or $2$ long profile rows and only $O(h)$ boxes in all remaining profile rows together. Set
$$
        \mu_m(\gamma)=n+\sum_d\frac{d}{\exp(\gamma d/h)-1} .
$$
This is the mean degree in $D_{\rho,m}$ at $z=\exp(-\gamma/h)$. At $\gamma=\beta$, the means at the two ranks differ by $o(h^2)$ because the ambient row contributes $(\sigma^2/\beta^2+o(1))h^2$ at either rank and all lower hooks agree.

The truncation in (5) costs at most $(o_A(1)+o(1))h^2$. For the long rows use (6) and the upper estimate following it. For the other $O(h)$ boxes with $d\le Bh$, the discarded geometric tail is at most $\exp(-\beta(A-B))$ times the full contribution for $A>B$. Thus if $\mu_N(\beta)$ exceeds $K$ by a fixed positive multiple of $h^2$ on a subsequence, (4) holds there. In the remaining case we have
$$
          \mu_N(\beta)\le K+o(h^2),\qquad
          \beta^2\ge1+k .                                            \tag{7}
$$
The second inequality follows from the long rows alone. In particular
$$
        u\le \frac2{\sqrt{1+k}}-1-\epsilon/2 < 0.415 .
$$
These are the low-growth conditions used in [the splitting argument](Splitting.md).

## 3. Finding two small groups

Assume (7), and let $i$ be the largest degree index containing a long profile row. Passing to subsequences, each of the $k$ indices may be taken either fixed or tending to infinity. We now treat the case
$$
          i\to\infty\qquad\text{or}\qquad i\text{ fixed and }iu\ge1.
                                                                         \tag{8}
$$
In the fixed case we have $i\ge3$ for $k=1$ and $i\ge7$ for $k=2$, by (7). We claim there is a pair $j,i-j$ with $1\le j<i$, possibly $2j=i$, neither group containing a long row, such that
$$
                    \beta(n_j+n_{i-j})/h\le 0.9 .                   \tag{9}
$$
A repeated group is counted twice.

For any group with no long row put $x_j=\beta n_j/h$ and
$$
                      F(x)=\int_0^x \frac{v}{\exp(v)-1}\,dv .
$$
The hook contribution of this group to $\beta^2\mu_N(\beta)/h^2$ is at least $F(x_j)-O(1/h)$. In any linear ordering of its boxes respecting rows and columns, the hook at a box cannot be larger than the number of boxes from that position to the end. Use the decreasing integrand and right Riemann sums. For $\rho_1$ the ambient row above it does not change its own hooks. The Riemann errors sum to $o(1)$ since at most $\sqrt{2p}=o(h)$ indices are occupied.

Exclude from $1,\ldots,i-1$ each index containing a long row and also its complement to $i$. At least $i-1-2(k-1)$ choices remain. Among them, by (6)–(7),
$$
   \sum_j F(x_j)\le\sigma^2(\beta^2-1-k)+o(1).
$$
Their average is at most $1/3+o(1)$. This is immediate if $i$ grows. Otherwise $\beta\le2i/(i+1)$ and $\sigma^2<5/3$. For $k=1$ the sufficient inequality is
$$
             5(4i^2/(i+1)^2-2)\le i-1 .
$$
After clearing denominators it says $i^3-9i^2+19i+9\ge0$, true at $3,4,5$ and increasing from $5$ onward. The case $k=2$ subtracts five on the left and at most two on the right.

Since the remaining choices are closed under complementation, some pair has $F(x_j)+F(x_{i-j})\le2/3+o(1)$. Concavity gives $F(x_j+x_{i-j})\le F(x_j)+F(x_{i-j})$. Also $F(0.9)\ge0.9-0.9^2/4>2/3$ by $v/(\exp v-1)\ge1-v/2$, which follows from $\tanh(v/2)\le v/2$. This proves (9). $\square$
