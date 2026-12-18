# Symmetrizing batches of tensor positions

Local research draft, 16 December 2026. Work over $\mathbb C$. Write $[\rho]$ for a Specht module of dimension $f^\rho$, and $|\pi|$ for the minimum number of transpositions expressing a permutation. Fix $0<\epsilon<1/8$. We consider a partition $\nu\vdash p$ with
\[
    \max(\nu_1,\ell(\nu))\le a^{1-\epsilon},\qquad
             p\le a\log a,\qquad a\to\infty.
\]
All uses of $o(1)$ are uniform for the stated bounds.

## 1. An estimate valid after previous averages

The external character estimate we need is due to [Féray and Śniady, Theorem 1](https://annals.math.princeton.edu/2011/173-2/p06). For $\rho\vdash n$ it gives
\[
 \frac{|\chi^\rho(\pi)|}{f^\rho}
       \le \left[C\frac{\max(\rho_1,\ell(\rho),|\pi|)}n\right]^{|\pi|}.    \tag{1}
\]
Here $C$ is absolute. Suppose we have projected $[\nu]$ onto invariants under any subgroups acting on already used positions. The remaining positions, say $n$ of them, carry an $S_n$ representation. Each constituent is indexed by a subdiagram of $\nu$, by the ordinary branching rule. Thus the same bound with $a^{1-\epsilon}$ in place of the first two entries applies to the normalized trace on this entire representation, whenever nonzero. This also works on projecting temporarily on other disjoint positions. We call positions free if they are outside the supports reserved for previous projections. We can set aside additional positions without projecting on them.

For $n\ge a^{1-\epsilon/2}$ and a group $S_k$ on $k\le2\log a$ free positions, projection to its trivial space retains a fraction in
\[
                       [(2\,k!)^{-1},\,2/k!]                        \tag{2}
\]
for all sufficiently large $a$. Indeed the number of permutations of length $j$ is at most $k^{2j}$. With $\beta=C a^{-\epsilon/2}$ the total normalized absolute contribution of nonidentity permutations is at most $\sum_{j\ge1}(k^2\beta)^j=o(1)$. Divide the average including the identity by $k!$.

## 2. Upper bound from many identical factors

A tensor product containing a factor $\operatorname{Sym}^c(\operatorname{Sym}^j V)$ is realized by imposing invariance on $c$ blocks of $j$ tensor positions each, under the wreath product $S_j\wr S_c$. We can discard the inner symmetry and retain just the group permuting the blocks, with fixed identifications within each block. Such a permutation induced by $\pi\in S_c$ has length $j|\pi|$. Additional tensor factors need only admit inclusion in the corresponding tensor powers. By Schur–Weyl duality the multiplicity of shape $\nu$ is at most the invariant dimension on $[\nu]$ for any of these retained groups. Distinct factors are on disjoint tensor positions.

Let $d=\lfloor a^{\epsilon/10}\rfloor$ and $1\le j\le(\log a)^2$. On any $d$ identical blocks, provided the number of free positions is at least $c_0 a$ for a fixed $c_0>0$, projection to invariants under block permutations retains at most $2/d!$ of the dimension. Indeed the induced length is at most $jd\le a^{1-\epsilon}$ eventually. Summing the absolute normalized traces of nonidentity permutations is bounded by
\[
              \sum_{u\ge1} d^{2u}(C a^{-\epsilon}/c_0)^{ju}=o(1).
\]
This estimate applies successively by Section 1.

**Consequence.** Suppose there are at least $c_1 a$ blocks belonging to such symmetric powers, $c_1>0$ fixed, of sizes $j\le(\log a)^2$, in at most $a^{1-\epsilon}$ separate types. A type is a single factor $\operatorname{Sym}^c(\operatorname{Sym}^j V)$, and contributes $c$ blocks. Then for some $\gamma>0$ depending on $\epsilon,c_1$ the multiplicity is at most
\[
                          f^\nu\exp(-\gamma a\log a).               \tag{3}
\]
Indeed split each type into groups of $d$, losing at most $d a^{1-\epsilon}=o(a)$ blocks. Select $\lfloor c_1 a/(3d)\rfloor$ complete groups. The unused blocks alone leave at least $c_1 a/3$ free positions throughout. The product of the bounds $2/d!$ gives (3) since $\log(d!)\ge d\log d/2$ eventually.

## 3. Lower bound for a whole wreath product in one batch

Take $k=\lceil\log a\rceil$ and let $n\ge 2a^{1-\epsilon/2}$ positions be free before a batch. Choose $d\ge1$ with
\[
                     kd\le n/(\log a)^{12}.
\]
Partition $kd$ of the free positions into $d$ ordered blocks of size $k$. Let $W$ be the current nonzero space and $P$ the projection to invariants under the $d$ internal groups $S_k$. Their projections commute. By (2),
\[
                    \dim PW\ge(2\,k!)^{-d}\dim W.
\]
We claim that imposing block permutation invariance as well leaves dimension at least
\[
                        \frac{(2\,k!)^{-d}}{2\,d!}\dim W.                \tag{4}
\]

Here it is important to estimate permutations **after** the internal projections. Let $\pi\ne1$ in $S_d$ move $u$ blocks and write $\widehat\pi$ for the induced permutation on positions. Temporarily impose just the internal projections on the $d-u$ fixed blocks, giving $W_0$. The remaining number of free positions is at least $n-kd$. Write $P_u$ for the internal projection on the moving blocks. Since $\widehat\pi$ normalizes their product group,
\[
        \operatorname{Tr}_{PW}(\widehat\pi)
                =\operatorname{Tr}_{W_0}(\widehat\pi P_u),
          \qquad \dim PW\ge(2\,k!)^{-u}\dim W_0.
\]
Every permutation averaged on the right moves all $ku$ positions of the moving blocks, even after arbitrary internal permutations. Its length is between $ku/2$ and $ku$. By (1) on $W_0$ its normalized absolute trace is at most
\[
               \big(C'(\log a)^{-12}\big)^{ku/2},
\]
using $ku\le kd$ and $a^{1-\epsilon}/(n-kd)\le a^{-\epsilon/2}$ eventually. Consequently the sum over all nonidentity block permutations of the absolute traces divided by $\dim PW$ is bounded by
\[
     \sum_{u\ge2}\left[d(2\,k!)\big(C'(\log a)^{-12}\big)^{k/2}\right]^u
                                 =o(1).                             \tag{5}
\]
Indeed there are at most $d^u$ permutations of support $u$, $d\le a\log a$ and $\log(k!)\le k\log k$. Thus the identity term survives in the block average, proving (4). The use of $W_0$ avoids loss of a factor $(2\,k!)^d$ for a permutation moving only two blocks.

## 4. Iteration and the remaining diagram

Suppose $p\ge c_2 a$, $c_2>0$ fixed. Starting with $n=p$ free positions, while $n\ge2a^{1-\epsilon/2}$ take
\[
              d=\left\lfloor\frac{n}{k(\log a)^{12}}\right\rfloor
\]
and impose the symmetries of Section 3, leaving $n-kd$ free positions. For sufficiently large $a$ each step consumes at least $n/(2(\log a)^{12})$ positions. There are $B=O((\log a)^{13})$ batches. At termination let $n_*$ be the remaining count and $d_i$ the successive batch sizes. The total cost in the logarithm of dimension from (4) is bounded by
\[
 \sum_{i=1}^B\big(d_i\log(2\,k!)+\log(2\,d_i!)\big)
            =O(p\log\log a),
\]
since $\sum_i d_i\le p/k$ and $d_i\le p$. Thus the final invariant space in $[\nu]$ has dimension at least $f^\nu\exp(-C p\log\log a)$.

Decompose this space under $S_{n_*}$. Equivalently, by Schur–Weyl duality and the Littlewood–Richardson rule the last dimension is
\[
   \sum_{\rho\vdash n_*} f^\rho
        [s_\nu]\left(s_\rho\prod_{i=1}^B h_{d_i}[h_k]\right).          \tag{6}
\]
Every contributing $\rho$ fits in $\nu$. The sum of all $f^\rho$ over $\rho\vdash n_*$ is at most $n_*!$, since each dimension is at most its square and the squares sum to the group order. Hence some $\rho$ has
\[
       [s_\nu]\left(s_\rho\prod_{i=1}^B h_{d_i}[h_k]\right)
             \ \ge f^\nu\exp\{-C p\log\log a-C n_*\log a\}.          \tag{7}
\]
Here $n_*<2a^{1-\epsilon/2}$. In particular the loss in the exponent is $o(a\log a)$ if $p\log\log a=o(a\log a)$. The argument determines existence of $\rho$ and imposes no additional restrictions on its shape.

