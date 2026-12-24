# Averaging a long distinguished cycle

Supporting argument for [the third-row comparison](Third.md), 23 December 2026. Research draft pending independent review.

Let $N\to\infty$ be a real parameter. Let $1\le u\le(\log N)^C$ for a fixed $C$. We use diagrams $\gamma$ of size $D\le uN$, subject to the single side condition
$$
                   h=\max(\gamma_1,\ell(\gamma))=o(N).                       \tag{1}
$$
The earlier [moving-position argument](../fixed-sites/Marks.md#2-an-analytic-estimate-with-two-sets-of-labels) assumed $hu^2=o(N)$. Here we prove a bound in terms of transposition length even when $D/N$ is unbounded. A long cycle through the distinguished point is handled before using the recurrence. The shortening of a short cycle can then split it in only a small number of ways.

## 1. Two estimates for symmetric group characters

Write $f^\lambda$ for the dimension of the symmetric group representation $[\lambda]$, and $f^{\lambda/\mu}$ for the number of standard tableaux of the skew shape, zero if $\mu$ is not contained in $\lambda$. Write $F_\lambda=f^\lambda/|\lambda|!$ and $(t)_{\downarrow r}=t(t-1)\cdots(t-r+1)$.

**Lemma 1.** If $\lambda\vdash t$ has both sides at most $h$, and $\pi$ has $k$ cycles on $t$ letters including fixed points, then
$$
             |\chi^\lambda(\pi)|/f^\lambda
                          \le C_1^t (h/t)^{t-k}.                             \tag{2}
$$

**Proof.** Use the diagonal-hook argument of [Marks, Lemma 1](../fixed-sites/Marks.md#1-a-bound-from-diagonal-hooks). Write $n_i=a_i+c_i+1$ for the diagonal hook lengths in Frobenius coordinates, $m_i=a_i+1+c_{\omega(i)}$ for the hook sizes in a term in the Giambelli determinant. Put $E(n)=t\log t-\sum n_i\log n_i$. The hook formula gives $f^\lambda\ge\exp(E(n)-t)$ because every box of a given diagonal hook has hook length at most the length of that hook. Splitting each $n_i$ into its two summands and recombining gives $E(m)\le E(n)+t\log2$.

The character in the determinant term is induced from hooks. Assign each of the $k$ distinguishable cycles independently to a bin with probabilities $m_i/t$. For an assignment giving the required totals $m_i$, the probability is
$$
       \prod_{\text{cycles }c}(m_{i(c)}/t)
           = e^{-E(m)}\prod_c(t/m_{i(c)})^{|c|-1}
           \ \ge\ e^{-E(m)}(t/(2h))^{t-k}.
$$
The reciprocal bounds the number of admissible assignments. Each character product has magnitude at most $2^t$ by the hook dimensions. There are at most $\lfloor\sqrt t\rfloor!$ determinant terms. Combining the estimates proves (2). $\square$

**Lemma 2.** Under the same shape bounds, for a hook $\nu$ of size $1\le r\le t$,
$$
          (t)_{\downarrow r}\,\frac{f^{\lambda/\nu}}{f^\lambda}
                           \le \big(C_2(h+t/r)\big)^r .                     \tag{3}
$$

**Proof.** We may take $\nu\subseteq\lambda$, so $r\le 2h$. By Okounkov and Olshanski, [Theorem 8.1](https://arxiv.org/pdf/q-alg/9605042#page=30) and [Theorem 11.1](https://arxiv.org/pdf/q-alg/9605042#page=39), the left side is $s_\nu^*(\lambda)$, the sum over reverse tableaux of shape $\nu$ with entries through $\ell(\lambda)$ of
$$
                         \prod_{\alpha\in\nu}
                         (\lambda_{T(\alpha)}-\operatorname{cont}(\alpha)).
$$
Here content is column minus row. Set $x_i=\lambda_i+r$, so $\max x_i\le3h$, $\sum x_i\le t+rh$. Use absolute values. The row and the remaining column have lengths $p,q$ with $p+q=r$. Dropping the comparison with the corner and allowing weak order in the column gives the upper bound $h_p(x)h_q(x)$ in complete homogeneous functions. With $z=1/(6(h+t/r))$,
$$
         h_p(x)h_q(x)\le z^{-r}\prod_i(1-z x_i)^{-2}
                      \le z^{-r}\exp(4z\sum_i x_i).
$$
This proves the claim. $\square$

## 2. The estimate with an analytic array

Let $p_j$ be power sums. For a partition $\rho$ write $b=|\rho|$, $k=\ell(\rho)$, $e=b-k$ and $p_\rho=\prod_i p_{\rho_i}$. For $U=8u$ and a fixed $0<\theta<1$ put
$$
 \begin{gathered}
      W(c)=\sum_{\rho\ne\varnothing} b |c_\rho| U^{k-1}\theta^e,\qquad
      B=\sum_{\rho\ne\varnothing} N^{1-b}c_\rho p_\rho,\\
      \mathcal P_\gamma(G)=
          \frac{[s_\gamma]e^{p_1}G}{F_\gamma},\qquad
      Z_\gamma(c)=\mathcal P_\gamma(e^B).
 \end{gathered}
$$
One may truncate at degree $D$. Parts equal to one are permitted.

**Lemma 3.** Suppose $W(c)\le1/8$. Then for all sufficiently large $N$, uniformly for the arrays and all subshapes,
$$
 \begin{gathered}
     Z_\gamma(c)\ne0,\qquad
        \left|Z_\gamma(c)/Z_{\gamma-\square}(c)-1\right|\le W(c),\\
     \left|\frac{\mathcal P_\gamma(e^B p_\rho)}{Z_\gamma(c)}\right|
                         \le N^b U^k\theta^{b-k} .                          \tag{4}
 \end{gathered}
$$
Here $\gamma-\square$ denotes any one-box deletion. With the logarithm continued from the zero array,
$$
         |\log Z_\gamma(c)-\log Z_\gamma(c')|
                          \le N U\, W(c-c')                                \tag{5}
$$
if both arrays satisfy the hypothesis. In particular $|\log Z_\gamma(c)|\le 2D W(c)$ by multiplying edge ratios.

### 2.1. Operators and the normalized maximum

Use the unitary realization of $[\gamma]$. On any subset of labels $A$ take the central element $Z_A$ formed by summing over disjoint unordered blocks, leaving unused labels fixed. On a block of $b$ given labels put the sum over classes $\rho$ of
$$
                     N^{1-b}c_\rho\, b!\,\operatorname{Av}(\rho).
$$
The average of the class is normalized to mass one. This is the disjoint-block expansion of the exponential, with unused labels representing $e^{p_1}$. By Frobenius' formula its scalar on each constituent of the restriction to $S_A$ is $Z_\lambda(c)$ for the corresponding shape. Only subshapes occur.

For a permutation $\pi$ on $j$ ordinary positions with possibly one additional distinguished label $i\notin A$, sum over all injections $\phi$ from the ordinary positions into $A$ and set
$$
         M_\pi(A)=\sum_\phi \pi_\phi
                   Z_{A\setminus\operatorname{im}\phi} Z_A^{-1}.
$$
For a closed pattern, with no distinguished position, the scalar on the full shape gives the insertion in (4). This follows by naming the labels of $p_\rho$ in the exponential expansion. Write $e(\pi)$ for its transposition length, including the distinguished point in computing length. We claim
$$
                \|M_\pi(A)\|\le (UN)^j(\theta/U)^{e(\pi)} .                  \tag{6}
$$
Assume inductively that through a given subset size all the inverses exist and every inverse edge ratio has norm at most two. Take $K$ to be the maximum of one and the normalized left side of (6) over these sets and all patterns. Patterns with $j>|A|$ are zero. A fixed distinguished label may be dropped. For an ordinary singleton fix its image first and restore the deleted inverse ratio on the right. The cost relative to the proposed bound is at most $2uK/U=K/4$. The same estimate applies to any nonempty closed pattern by fixing the image of one position and treating that position as distinguished. Neither operation changes transposition length. Thus a maximum above one must have a moving distinguished label and no fixed positions.

### 2.2. Many positions

Fix $\alpha=1/16$. If $j\ge\alpha uN$, condition on the full image set and the set used by the distinguished cycle. The two permutation averages on disjoint sets are independent and uniform in their classes. For the distinguished cycle this uses the fact that a uniformly labeled cycle with one point prescribed is a uniform full cycle on its set. The remaining operator has norm at most $2^j$ by the inverse ratios. Let $t_1,t_2$ be the sizes of the two sets including $i$, and $e_1,e_2$ their transposition lengths. Apply (2) on the restriction to each group. Since $\sum t_i=j+1$, $e_i\le t_i$ and $\sum e_i=e(\pi)$, the product bound is
$$
       C_3^{j+1}(h/(j+1))^{e(\pi)} .
$$
Indeed $\prod_i ((j+1)/t_i)^{e_i}\le 2^{j+1}$ by entropy, omitting empty groups. There are at most $(uN)^j$ injections. After normalizing by (6), the bound is at most
$$
                   C_4^{j+1}\left(\frac{hU}{\theta(j+1)}\right)^{e(\pi)} .
$$
Since $e(\pi)\ge(j+1)/2$ and $h=o(N)$, this is less than one eventually.

### 2.3. A long distinguished cycle

Suppose the cycle through $i$ has length $r\ge\sqrt N$. Let $\sigma$ be the remaining closed pattern. For each set $B_0\subseteq A$ of size $r-1$ assigned to the cycle, write $A'=A\setminus B_0$. After averaging the order of these labels, summing the other injections gives the operator
$$
              C_r\, M_\sigma(A')\, Z_{A'} Z_A^{-1},                           \tag{7}
$$
where $C_r$ is the full cycle average on $B_0\cup\{i\}$. Average (7) over the sets $B_0$ and multiply by $(|A|)_{\downarrow r-1}$ to obtain $M_\pi(A)$.

We need the trace after restriction to a branching edge. Write $t=|A|+1$ and work in any constituent $[\lambda]$ of $S_{A\cup\{i\}}$. The averaged operator commutes with $S_A$, so it is scalar on each $[\lambda^-]$ by multiplicity-free branching. Let $P$ be the projector for this edge. Its scalar is the trace against $P$ divided by $f^{\lambda^-}$. For each choice of $B_0$, the factors following $C_r$ in (7) have norm at most
$$
                       K(UN)^{j-r+1}(\theta/U)^{e(\sigma)} 2^{r-1}.
$$
The trace norm of $C_r$ on $[\lambda]$ is exactly $\sum_{\nu\text{ hook of size }r} f^{\lambda/\nu}$. Indeed restriction to $S_r$ has these multiplicities, and a full cycle has character of absolute value one on a hook and zero otherwise. We use $|\operatorname{tr}(P C_r H)|\le\|C_r\|_1\|H\|$ for the remaining operator $H$. There is no assumption that the edge projection commutes with $C_r$.

By induction of $[\lambda^-]$ to $S_t$ we have $f^\lambda\le t f^{\lambda^-}$. Combining this with $(t-1)_{\downarrow r-1}=(t)_{\downarrow r}/t$ and (3), the normalized value in (6) is at most
$$
           K\frac{2^{r-1}r\big(C_2(h+t/r)\big)^r}{(\theta N)^{r-1}} .         \tag{8}
$$
This is $o(K)$ because $h/N\to0$, $t/(rN)\le (u+1)/\sqrt N$ and $r\ge\sqrt N$. The longer cycles among the other positions were left in $M_\sigma$, which is essential for this bound.

### 2.4. Remaining patterns and induction

We now have $j<\alpha uN$ and $2\le r<\sqrt N$. Write $\pi=(i\,x)\pi^-$ with the predecessor $x$ of $i$ deleted in $\pi^-$. For $J_i=\sum_{b\in A}(i\,b)$ the [distinguished-letter recurrence](../cycle-sums/Cycles.md#4-the-recurrence-at-a-distinguished-letter) is
$$
 J_i M_{\pi^-}(A)= M_\pi(A)+
             \sum_b M_{(i\,b)\pi^-}(A)
          +\sum_\rho N^{1-|\rho|}c_\rho\sum_{l\in\rho} l\,M_{\pi(l,\rho)}(A). \tag{9}
$$
In the first sum $b$ ranges over ordinary positions of $\pi^-$. In the last, splice the selected cycle into the cycle through $i$, keeping all other cycles of the block, and sum with multiplicity. The three terms correspond to striking an unused label, a named label or a label belonging to a block. In a block of size $s$ the coefficient after naming the other labels is $s!/(s-1)!$ times the fraction $l/s$ of choices in that cycle. This also works for singleton cycles.

The content bound $\|J_i\|\le h$ makes the left side cost at most $K h/(\theta N)$. In the collision sum, striking another cycle joins it to the cycle through $i$. The transposition length is then $e(\pi)$, so all such terms cost at most $Kj/(UN)$. Hitting the same cycle splits it and leaves transposition length $e(\pi)-2$. There are fewer than $\sqrt N$ such positions, costing at most $K\sqrt N\,U/(\theta^2 N)=o(K)$. For a block of size $b$ with $k$ cycles the number of ordinary positions increases by $b-1$ relative to $\pi$ and the transposition length by $b-k$. These terms cost at most $K W(c)$. The sum of the bounds is strictly below $K$. Together with the other two cases this rules out $K>1$ and proves (6).

Finally insert a new label $i$. In $Z_{A\cup\{i\}} Z_A^{-1}$ leaving it unused gives the identity. For a block containing it the same count $l$ applies, now with the distinguished point on the selected cycle. The other $b-1$ labels are ordinary and the transposition length is $b-k$. Bound the norm of the difference from one by $W(c)$ using (6). This closes the induction starting at the empty set, since the next inverse ratio has norm at most $8/7$. This argument takes place inside $[\gamma]$ and needs no inverses on shapes outside its restrictions. The scalar edge and insertion assertions follow. To prove (5), differentiate along the segment between the arrays and use the insertion bound on each term. Multiplication of the near-one ratios defines the analytic log through their sum, agreeing with continuation from zero. $\square$

## 3. Consequences for complete series

We spell out the choices of constants for [the application](Third.md). In (4) an insertion on an alphabet scaled by $1/L$ with $|L|\ge cN$ is bounded by its absolute power-sum norm with weights
$$
                           w_j=c^{-j} U\theta^{j-1}\quad(j\ge1).              \tag{10}
$$
The absolute coefficient norm with these multiplicative weights is submultiplicative. Constants in it may depend on $c$. For each fixed $C_5$ take $\theta$ small enough. Then
$$
                \sum_{i\ge0}C_5^i\|h_i[P]\|
                      +\left\|\left(\sum_i h_i[P]\right)^{-1}\right\|
                          \le \exp(O(u)).
$$
This follows by the exponential generating series in power sums.

For single-cycle array coefficients $|c_{(j)}|\le C_6^j$ for $j\ge2$, the total $W$ cost is $O_{C_6}(\theta)$. When comparing two arrays of this kind differing by at most $\delta C_6^j$, their log difference from (5) is $o(uN)\delta$, uniformly for such changes while there is room in $W$. Indeed $\theta$ may be any sufficiently small fixed number and the functions being estimated are independent of that choice. This use concerns single cycles. In the main application the other terms are estimated separately with one fixed small $\theta$.

A length-$t$ substitution $h_i[P^{(t)}]$ in a log with $t\ge2$ expands as $\sum_{\nu\vdash i}p_{t\nu}/z_\nu$, where $z_\nu$ is the centralizer size. If after scaling and passing to array coefficients the magnitude of the multiplier of this symmetric function is bounded by $B_t C_7^{ti}$, its contribution to $W$ summed over $i\ge1$ is at most
$$
 \begin{aligned}
  &B_t\frac tU\sum_{i\ge1}i(C_7\theta)^{ti}
         \sum_{\nu\vdash i}\frac{(U/\theta)^{\ell(\nu)}}{z_\nu}\\
  &\hspace{12mm}=B_t\frac t\theta y_t(1-y_t)^{-1-U/\theta},
                     \qquad y_t=(C_7\theta)^t .                              \tag{11}
 \end{aligned}
$$
This uses the derivative of $(1-y)^{-U/\theta}$. In particular if $B_t=B_0 z^t$, $0<z\le1$, the total over $t\ge2$ is at most $C_8 B_0 z^2\exp(\epsilon u)$ for **any fixed** $\epsilon>0$ by choosing $\theta$ sufficiently small in terms of $C_7,\epsilon$. The factor $(C_7\theta)^t$ is retained in summing the prefactors. This allows a label density tending to infinity without paying a large factor at each moving position.
