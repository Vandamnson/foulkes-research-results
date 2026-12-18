# Terminal traces after one deletion

Let $H=\log b$ be large. Use [Compression](Compression.md) with $t=1$, so $r=n-1$, $\lambda=(L,\rho)$ is a partition of $nd$, and $n,d\le b$. Put $G=d-\xi$, $\sigma=\sqrt x$, $z=G/\sigma$. Let $K$ be the multiplicity of $(d^n)$ in the full label and $\chi(\pi)$ the trace of a permutation of support size $k\ge2$ on that weight. We take $w=x/F^2\gg H$ throughout this note, with $w/H$ sufficiently large, and assume
\[
                              z\le C_0\sqrt{\log H}.               \tag{1}
\]
Then for an absolute $c>0$,
\[
       \log(|\chi(\pi)|/K)
               \le C n(1+\log(1+z))-c k w.                         \tag{2}
\]
If also $n\le C_1 w$ and $x/n\ge H^\epsilon$ for fixed $\epsilon>0$, there is an extra saving:
\[
       \log(|\chi(\pi)|/K)
               \le C n(1+\log(1+z))-c' k w-c' n\log H .            \tag{3}
\]
The coefficient $c'$ can depend on $C_1,\epsilon$. None of these estimates assumes a gap between $L$ and the first part of $\rho$.

## 1. Angular integration

Let $g=Z P_\pi$ for a diagonal unitary $Z$ of independent uniform phases. Fourier projection onto the balanced weight gives
\[
      \chi(\pi)/D_n(\lambda)=\int (\det Z)^{-d}\phi_\lambda(ZP_\pi)\,dZ .
\]
We use $J_n$ from Compression. Since $F\ge1$, the kernel $p(u,v)\ge |u-v|^2/5$, so $J_n(g)\ge c k$ by $|\operatorname{tr}g|\le n-k$. For any fixed $c_2>0$,
\[
           \int e^{-c_2 w J_n(g)}dZ
                  \le (C/\sigma)^{\max(0,n-k-1)}.                 \tag{4}
\]
Indeed Jensen bounds the integrand by the average over eigenvalues $y$ of $\exp(-c_2 w\sum_i p(y,z_i))$, where $z_i$ are the eigenvalues. Conditional on the moved phases and on the chosen eigenvalue, at least $n-k-1$ other fixed phases are independent uniform. One such integral costs at most $C/\sigma+e^{-c_3 w}\le C'/\sigma$, splitting at angular distance $1/F$. Here $\log(2+\sigma)=O(H)$ by size and $w/H$ is sufficiently large. One can label the eigenvalues by the cycles before applying Jensen.

By the entropy estimate in [Lower, (4)](../logarithmic-traces/Lower.md),
\[
                    K/D_n(\lambda)\ge [C\sigma(1+z)]^{-n}.          \tag{5}
\]
Indeed $(n^2-1)v_n(\lambda)=(r^2-1)x+nr(G^2+G)$ and $x\ge1$. Split the saving in Compression (1) between (4) and the support bound. The error $Cw$ is $O(n)$ by $w\le Cn$, and $(k+1)\log\sigma=O(kH)$ is absorbed by part of the support saving. This gives (2).

## 2. A bound when two eigenvalues are separated

Under the extra hypotheses of (3) we show for every unitary of diameter at least one,
\[
                         |\phi_\lambda(g)|\le e^{-c' n\log H}.      \tag{6}
\]
The diameter is the maximum chord distance of a pair of eigenvalues. It is at least one for $ZP_\pi$ since a moved cycle contributes a rotated full set of roots of unity.

The tail spread is at most $2r F\le C_2\sqrt{nx}$. Thus the linear pair sum of the tail is at most $C_2 n^2\sqrt{nx}=o(n^2x)$. The sum of squared deviations is therefore at least $c n^2 x$. It follows that there are at least $\delta n$ parts at each of two extremes whose mutual differences are at least $c_4\sqrt{nx}$, for some $\delta,c_4>0$ depending only on $C_1$. For detail, the average squared pair difference is at least $c n x$ and the maximum is at most $C_2^2 n x$. Hence a fixed positive fraction of the pairs have absolute difference at least $c_4\sqrt{nx}$. Removing the first and last $\lceil2\delta n\rceil$ parts leaves some such pair for sufficiently small $\delta$. The two removed groups work. These groups persist with sizes at least $\delta n$ on every interlacing descendant of the full label after at most $\delta n/2$ deletions. This follows from $\lambda_i\ge\mu_i\ge\lambda_{i+j}$ after $j$ deletions.

If there is no arc of angular radius $1/10$ containing at least $(1-\delta/2)n$ eigenvalues, then $J_n(g)\ge c_\delta n$. Compression (1) implies (6) directly. Otherwise keep that arc and one eigenvalue at distance at least $1/2$ from its center, which exists by diameter. Delete all other eigenvalues by ordinary unitary branching, bounding by the average of the absolute normalized characters on retained eigenvalues over the interlacing descendants. There are at most $\delta n/2$ deletions, so all these descendants have the two separated groups.

Write $m$ for the retained rank, $\mu$ for a descendant, and $a_i=\mu_i+m-i$. The far eigenvalue is at distance at least $2/5$ from every other retained one. Expand the Weyl alternant at this single eigenvalue and bound each smaller character by dimension, as in [Terminal, Section 1](../logarithmic-traces/Terminal.md). This gives
\[
 |\phi_\mu|\le
      \sum_i \frac{(m-1)!(5/2)^{m-1}}
                         {\prod_{j\ne i}|a_i-a_j|}.
\]
All denominators have $|a_i-a_j|\ge |i-j|$. For each $i$ at least $\delta n$ indices in one extreme group have $|a_i-a_j|\ge c_4\sqrt{nx}/2$. On these the improvement over $|i-j|$ is at least $c_5\sqrt{x/n}$. The remaining factorial ratio is $\binom{m-1}{i-1}$. Thus the bound is at most
\[
                    e^{C n}(c_5\sqrt{x/n})^{-\delta n},
\]
which proves (6). This use of the staircase factors is important when $x/n$ grows slowly. It also avoids any loss from the possibly exceptional first part in the original label.

## 3. Combining the estimates

Take the geometric mean of (6) and Compression (1), then integrate the latter part as in Section 1 with half the constant. All costs there are unchanged in order of magnitude, giving (3). In particular (3) applies at a transposition, even though the loss $C w$ in Compression alone could exceed the saving for that support.

