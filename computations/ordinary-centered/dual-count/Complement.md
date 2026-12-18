# A comparison near full height using the actual source cap

Local ordinary Foulkes research draft. Characteristic zero. Independent review pending. The results concern the usual Schur coefficients.

Let $a<b=a+d$ and consider $\lambda=(L,W,\ldots)\vdash ab$ of length at most $a$. Pad it to $a$ parts. Put
\[
 W=a+k,\quad 1\le d\le k,\quad q=k-d,\quad N=L-W,
 \quad \sigma=(W-\lambda_a,\ldots,W-\lambda_2),
 \quad r=\ell(\sigma),\quad p=r+d .
\]
Drop zeros from partitions. Here $r$ counts the rows strictly shorter than $W$ among rows $2,\ldots,a$, including any omitted rows. We have
\[
               |\sigma|=qa+N,\qquad
        \mu=(W^d,\sigma),\qquad |\mu|=kb+N .
\]
Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.

**Theorem 6.** For $N$ sufficiently large, suppose
\[
       2\le k\le p\le(\log N)^{1/3},
        \qquad q\le2\ \ \text{or}\ \ \log a\le\sqrt N.           \tag{19}
\]
If $W$ is odd then $S=0$. If $W$ is even then
\[
                         T-S\ge\exp(N^{3/5}).
\]
Thus, for instance, at $b=a+1$ and $W=a+2$, the comparison follows uniformly for boundedly many shorter rows as $L-W$ tends to infinity. There is no restriction on the distribution of the deficits among those rows. The argument also allows an increasing number of shorter rows and growing gaps. It does not cover all shapes in [Reduction.md](Reduction.md).

## 1. Complementation with lower bounds on degrees

For $j$ sites put $V_j=\{x\in\mathbb C^j:\sum x_i=0\}$ and $v_i=e_i-\mathbf1/j$. For a shape $\xi$ of width at most $W$ in $j-1$ rows, its complement $\xi^\vee$ in that rectangle gives
\[
       \mathbf S_{\xi^\vee} V_j
          \simeq(\det V_j)^W\otimes(\mathbf S_\xi V_j)^* .
\]
Use the real orthogonal form to identify the dual with the original space as an orthogonal group representation. Under this identification the weights for a single line $\mathbb C v_i$ in the orthogonal splitting become $W-e$ for original weights $e$. Indeed the real inner product on the tensor representation makes the action of the one-line positive dilations self-adjoint, and the dual action uses inverse transpose. This works for all lines simultaneously. The permutation character is twisted by $\chi=\operatorname{sgn}^W$.

Apply this to $\xi=(\lambda_2,\lambda_3,\ldots)$ in the centered realization of [Height.md](Height.md), Section 1, and [Bounded.md](Bounded.md), Section 1. Testing the site degree before centering means testing the maximum weight along the line just described. Thus the source is the $\chi$ space in $\mathbf S_\sigma V_a$ with line weights at least $q$ at every site. The target is the $\chi$ space in $\mathbf S_\mu V_b$ with line weights at least $k$ at every site.

The subspace with weight at least $t$ along a line does not depend on its chosen complement. In a tensor power it is spanned by tensors with at least $t$ places on the line. A Schur projection preserves this description on its image by equivariance. Equivalently, in the polynomial realization on centered inputs every monomial must contain at least $t$ factors from the linear coordinates belonging to that line, in any basis starting with that line.

Two consequences suffice.

* For an **upper bound** on $S$, use $v_1,\ldots,v_{a-1}$ as a basis and ignore the last line. Take the $\chi$ space for the first $a-1$ permutations only. Matrix Cauchy bounds $S$ by the $\sigma$ multiplicity on $a-1$ independent sites, all of degree at least $q$, with this permutation character. These sites have aggregate excess $N+q$ over the lower bound.
* For a **lower bound** on $T$ when $W$ is even, use any collection of degree profiles on $b$ independent sites, of sum $kb+N$ and minimum at least $k$, whose largest degree occurs at least $p+1$ times. The sum of the $\mu$ multiplicities in the profile products $\prod_l h_{m_l}[h_l]$ is a lower bound. Indeed centering is injective on this direct sum in $p$ letters by the repeated-maximum argument of Section 1 of Bounded. In restriction, the independent-site generators become the $v_i$, so the minimum weight conditions hold. Every profile is symmetrized.

The two bounds use different coordinate systems. In particular the upper bound retains $a-1$ of the minimum degree constraints.

## 2. Upper bound

Below all estimates are uniform in (19). Set $l=\log N$. Since $N\le rW$, we have $W\ge N/p$, $a\ge N/(2p)$ eventually, and $r\ge1$. For odd $W$ a nonzero alternating monomial orbit needs $a-1$ distinct monomials in $r$ variables. Their average degree is $q+(N+q)/(a-1)\le 5p$ eventually. At least half must have degree at most $10p$, but there are at most $\binom{10p+r}{r}=\exp(O(p))=N^{o(1)}$ such monomials. This proves the assertion for odd $W$.

Assume $W$ even. Define
\[
            B_i=\min(N,\sigma_i),\quad
            M=\prod_{i=1}^r(1+B_i/M)
\]
using the unique positive solution for $M$. We have
\[
          \sqrt{N/p}\le M\le 2N^{r/(r+1)}.                       \tag{20}
\]
Indeed $\sigma_1\ge N/r$, and the upper bound follows by testing the right side at the displayed upper bound, which is below $N$ for large $N$.

Split the source profiles into sites of degree $q$ and those above $q$. The latter have total degree at most $U=(q+1)(N+q)\le 4pN$. Their weight $\beta$ in a monomial contributing to $\sigma$ must satisfy $\beta_i\le \sigma_i$ and $\beta_i\le U$. Hence $\beta_i\le4p B_i$. The number of such multisets is at most $\exp(C p^2 M)$. To verify this, evaluate the product $\mathcal P(x)$ from Section 2 of Bounded at $x_i=B_i/(M+B_i)$. The logarithm of the reciprocal weight is at most $4p\sum_i B_i\log(1+M/B_i)\le 4pr M$. Also, with $v=\max_i x_i$,
\[
 \log\mathcal P(x)
  =\sum_{j\ge1}\frac{\prod_i(1-x_i^j)^{-1}-1}{j}
  \le r M \sum_{j\ge1}\frac{v^j(1-v+1/j)}{j}\le C r M .
\]
Here one uses $1-\prod_i(1-x_i^j)\le r v^j$ and the one-coordinate bound from Bounded.

For $q\ge3$ the sites of degree $q$ cost at most $(a+1)^{\binom{q+r-1}q}$ choices of a multiset. The logarithm is at most $2^{2p}\log(a+1)$. For $q=0,1$ these sites contribute at most once for fixed weight and count. For $q=2$ and unbounded $a$, use instead the multiplicity-free decomposition $h_j[h_2]=\sum_{\eta\vdash j}s_{2\eta}$. One verification uses the symmetric matrix realization. On the open set with all leading principal minors nonzero, triangular elimination gives a unique unit lower triangular congruence to a diagonal matrix. A unipotent-invariant weight polynomial is determined there by its restriction to diagonal matrices, hence has even weight and multiplicity at most one. Products of the leading minors realize every dominant even weight.

In that case the possible baseline labels $2\eta\subseteq\sigma$ differ from $\sigma$ by at most $U$ boxes, so there are at most $(U+1)^r$. For any such label and any fixed count of higher sites, a copy of $\sigma$ in $\mathbf S_{2\eta}\otimes H$ for the higher-site representation $H$ contributes independently to $H_{\sigma-2\eta}$. Indeed projection of a highest vector onto the highest line of the first factor is injective on the space of highest vectors. Otherwise take a maximal first-factor weight in its support. Each simple raising operator on that component in the first factor must give zero, since cancellation would require a strictly higher first-factor weight. Only the highest weight is possible. This proves the injection. The preceding multiset bound includes these weights and counts since $\sigma-2\eta\le\sigma$.

Consequently in all the even cases
\[
              \log(1+S)\le C p^2 M+C p\log N+
                      {\bf1}_{q\ge3} 2^{2p}\log(a+1).           \tag{21}
\]


## 3. A larger count using the new rows

Put $B_i^+=\min(N,\mu_i)$ for $1\le i\le p$. Let $M_+$ solve the equation for $M$ with this list instead. The additional $d$ entries are all at least $N/p$. Since $M_+\ge M$ and replacing $M$ by $M_+$ decreases each factor by at most the ratio $M_+/M$, we have
\[
    \frac{M_+}M\ge(1+N/(pM))^{d/(p+1)}
                    \ge \exp(c l^{1/3}).                        \tag{22}
\]
The last inequality uses (20) and $p\le l^{1/3}$. Further, $M_+\ge(N/p)^{2/3}$ from at least two entries that large.

Use the active indices $i$ with $B_i^+\ge l^6$, forming a prefix. Set $f_i=B_i^+/l^4$ on this prefix, and choose
\[
            B=\prod_{i\ \rm active}(1+f_i/B),\qquad
            x_i=f_i/(B+f_i).
\]
In particular
\[
                  M_+/(2l^4)\le B\le M_+.                       \tag{23}
\]
To see the lower bound evaluate the product at $M_+/(2l^4)$. In the unscaled equation at $M_+$ the omitted factors have product at most $\exp(p l^6/M_+)=1+o(1)$ and the kept factors only increase at the indicated test point. The upper bound follows by monotonicity. In particular (21) is $o(B)$ and $B/N^{3/5}\to\infty$. We used $\log(a+1)\le 2\sqrt N$ only for $q\ge3$.

Consider all multisets of monomials in the active letters of degrees at least $k+1$, evaluated at $x$. Their product generating function has logarithm at least
\[
                        B-1-N^{o(1)} .
\]
The full product has first logarithmic term $B-1$ and at most $\binom{p+k}{k}=N^{o(1)}$ removed monomial types, each costing at most $O(\log N)$ in the logarithm.

Put $J=8p(p+1)$ and $D=\lfloor N/(100J)\rfloor$. The expected total degree for these multisets is at most $C\sum_i f_i\le CpN/l^4$ by the mean estimate of Section 2 of Bounded. Markov's inequality therefore shows that restricting to total degree at most $D$ retains $1-o(1)$ of their evaluation, since $Jp/l^4=o(1)$. These multisets give the weight character of the direct sum of the corresponding profile representations, with no centering yet.

We can retain only highest labels $\alpha$ contained in $\mu$ and still keep $1-o(1)$ of this evaluation. Here are details of the estimate. For one active letter write $P_i=x_i/(1-x_i)=f_i/B$. Increase its log argument by $h=1/(8(1+P_i))$. Along this segment $P_i$ and the product of the geometric factors $(1-x_i)^{-1}$ change by bounded ratios, by $e^h-1\le2h$. The expected exponent stays at most $C f_i$ by comparison with the full product at the tilted parameters. Integrating the log derivative and applying exponential Markov shows that the probability of exponent exceeding $\mu_i$ is at most
\[
     \exp\big(-h(\mu_i-C f_i)\big)
               \le\exp(-c\min(B_i^+,l^4 B))\le\exp(-c' l^6).
\]
Every rejected summand contributes at least its highest monomial to the sum of these error evaluations, because the labels on inactive indices of this representation are zero. The dimension at degree at most $D$ is at most $\exp(O(p^2\log N))$ by the Weyl formula. Each weight evaluates to at most the highest monomial at the sorted arguments. Thus even the whole evaluation of the rejected summands is negligible. This argument uses the distribution already restricted to generator degrees at least $k+1$ before the total-degree truncation.

Every individual monomial evaluates to at most one. There are at most $(D+1)^{p+1}$ choices of the pair consisting of the number $m$ of sites and the highest label $\alpha$. Dividing also by the dimension bound and using Schur specialization to $p$ letters, some such pair with $\alpha\subseteq\mu$ has at least
\[
                                 \exp(B/2)                      \tag{24}
\]
copies over all profiles, with $|\alpha|\le D$ and $m\le D$. The profiles contain no degrees below $k+1$.

## 4. Filling an arbitrary residual diagram with degree-$k$ sites

We need to use precisely $b-m-J$ sites of degree $k$. The following elementary consequence of the discriminant construction allows bounded changes to any desired label. We include the degree estimate to control growing $p,k$.

For every $1\le t\le p$ there is a $D_t$ with
\[
              1\le D_t\le (2pk)^p,\qquad
                s_{((kD_t/t)^t)}\ \text{occurs in }h_{D_t}[h_k].
                                                                    \tag{25}
\]
For $t=1$ take $D_1=1$. For $t\ge2$ the singular degree-$k$ forms in $t$ variables form an irreducible hypersurface. Indeed, in the affine space of forms times the projective space of points, the incidence of vanishing of all first derivatives is a vector bundle over the points, of codimension $t$ in the product. At a coordinate point the derivatives pick out $t$ independent coefficients, and all points are equivalent. The projection has closed image by projectivity, and the form $\sum_{i=2}^t x_i^k$ has exactly one singular point for $k\ge2$, so the generic fiber is zero-dimensional. The incidence is irreducible of dimension one less than the space of forms, proving the assertion.

For a degree bound put $u=t(k-2)+1$. The matrix for the map
\[
      \bigoplus_{i=1}^t\operatorname{Sym}^{u-k+1}
        \longrightarrow\operatorname{Sym}^u,\qquad
                   (g_i)\longmapsto\sum_i g_i \partial_i F
\]
has entries linear in the coefficients of $F$. Its image at a singular form vanishes at the singular point. For $F=\sum_{i=1}^t x_i^k$ it is onto since every degree-$u$ monomial is divisible by some $x_i^{k-1}$. Thus the irreducible equation divides a nonzero maximal minor of degree $\binom{u+t-1}{t-1}\le(2pk)^p$. Its line in the coordinate ring of degree-$k$ forms is invariant under $\mathrm{GL}_t$. Taking forms on the dual side, this line in $\operatorname{Sym}^{D_t}(\operatorname{Sym}^k\mathbb C^t)$ has character $\det^{kD_t/t}$ by scalar degree. This proves (25).

Let $\gamma$ be a partition of length at most $p$ and size $kh+F$ where $h\ge0$ and $F\ge 3p C_0$, for $C_0=k(2pk)^p$. Then there exists a label $\beta\subseteq\gamma$ of size $kh$ occurring in $h_h[h_k]$. First truncate each row of $\gamma$ to length at most $\gamma_1-C_0$, losing at most $p C_0$ boxes. This makes sense because $\gamma_1\ge F/p$. For each height $t$ independently, round the number of columns of this height down to a multiple of $kD_t/t$. This discards at most $p C_0$ further boxes. The result is a rowwise sum of the rectangular labels in (25), with aggregate size at least $kh$. Add those rectangles one by one up to the last partial sum of size at most $kh$. The remaining shortfall is divisible by $k$ and below $C_0$ unless it is zero. Supply it as one-row summands $(k)$, using the reserved room in row one. Rowwise addition of occurring labels gives an occurring label in the sum of the outer degrees by multiplication of nonzero highest vectors in a polynomial ring. This proves the claim.

## 5. Completing the profiles and centering

Put $h=b-m-J$, which is positive since $a\ge N/(2p)$, $m\le D$ and $J=8p(p+1)$. We have
\[
       |\mu|-|\alpha|=kh+F,\qquad
              F=N-|\alpha|+k(m+J)\ge N-D .
\]
In particular $F\ge3p C_0$ eventually since $C_0=N^{o(1)}$ under (19). Choose a Schur label $\gamma$ occurring in $s_{\mu/\alpha}$ of length at most $p$, possible by filling each row with its row index. By Section 4 there is a $\beta\subseteq\gamma$ occurring in $h_h[h_k]$, $|\beta|=kh$.

Use the $J$ further sites of Section 5 of Bounded with $R=p$ and sum $F$. Their individual degrees are $F/J+O(J^2)>D$, with the largest repeated $p+1$ times. After combining that block, every part is at most $F/p$. As in that section the associated single-row product therefore adds $\gamma/\beta$, using any Schur constituent of that skew shape on $p$ letters and Kostka dominance. It follows that the degree-$k$ sites and these $J$ sites together contain $\gamma$. With the chosen $\alpha$ this gives $\mu$ by Littlewood–Richardson.

All profiles in (24) use degrees between $k+1$ and $D$ and have the same count $m$. Adding the common sites just constructed keeps distinct profiles distinct. The repeated maximum ensures simultaneous injectivity by Section 1 above, so $T\ge\exp(B/2)$. By (21)–(23) the bound on $S$ is $\exp(o(B))$, proving Theorem 6.

