# A height bound from two vertical strips

Local research draft, 16 December 2026. This note strengthens the [main comparison](Theorem.md) by removing the factor $s\sqrt m$ from its shape condition. It does not require the minor estimate in Section 5 there. Write $s=\ell(\nu)$, $w=\nu_1$, $p=|\nu|$ and keep all other notation of that comparison.

**Refinement for review.** Both the comparison and its relative estimate hold with
\[
              w(a+s^2)=o(a^2)                                      \tag{1}
\]
in place of $w(a+s^2+s\sqrt m)=o(a^2)$. All other hypotheses are unchanged. In particular we allow $s=o(a/\sqrt w)$ when $w=o(a)$.

The extra range occurs for tails with a wide upper portion and a long narrow lower portion. For example take $b=a+1$, $m=\lfloor a^{19/10}\rfloor$, $w=\lfloor a^{1/3}\rfloor$, a rectangle of width $w$ and height $\lfloor 3a/(2w)\rfloor$, and append $\lfloor a^{4/5}\rfloor$ rows of length one. The first row fills out the area. Here $p\sim3a/2$ and $ws^2=o(a^2)$ but $ws\sqrt m/a^2$ tends to infinity.

## 1. Removing vertical strips at a real radius

Set $q=e^{-t}$ with $t>0$, $R=(q,q^2,\ldots)$, and let $\rho$ be a partition of $N\le p$ with at most $s$ rows. Write $b_i=\rho_i+s-i$ with zero padding, $d(\rho)=\sum i\rho_i$ and $\Delta(b)=\prod_{i<j}(b_i-b_j)$. For the specialization of one Schur function use
\[
  s_\rho[R]=\frac{q^{d(\rho)}}{\prod_{\square\in\rho}(1-q^{h(\square)})}
  =q^{d(\rho)}\frac{\prod_{i<j}(1-q^{b_i-b_j})}{\prod_i(q)_{b_i}}.     \tag{2}
\]
Here $h(\square)$ is the hook length. The first expression is the [stable principal specialization](https://sagemath.gitlab.io/documentation/html/en/reference/combinat/sage/combinat/sf/schur.html#sage.combinat.sf.schur.SymmetricFunctionAlgebra_schur.Element.principal_specialization) shifted by one level. The second follows by taking the infinite limit of the finite Weyl formula or by the description of row $i$ hooks as $1,\ldots,b_i$ with $b_i-b_j$, $j>i$, omitted.

We claim that for every $v\ge0$,
\[
 \sum_{\substack{\rho/\sigma\text{ vertical}\\|\rho/\sigma|=v}}
          s_\sigma[R]
       \ \le\ e^{2s^2t}\frac{((N+s^2)t)^v}{v!}\,s_\rho[R].            \tag{3}
\]
Indeed put $J=\{i:\rho_i>\sigma_i\}$. The first power in (2) costs at most $e^{s^2t}$ in the ratio. Removed denominator factors give $\prod_{i\in J}(1-q^{b_i})\le t^v\prod_{i\in J}b_i$. Since the logarithmic derivative of $(1-e^{-tx})/x$ lies between $-t$ and zero for $x>0$, the ratio of the two numerators after removing the leading powers is at most
\[
          e^{s^2t}\frac{\Delta(b-1_J)}{\Delta(b)}.
\]
It remains to sum the weighted Vandermonde ratios.

For $0\le v\le s$ the exact identity is
\[
 \sum_{|J|=v}\left(\prod_{i\in J} b_i\right)
        \frac{\Delta(b-1_J)}{\Delta(b)}
      =\sum_{j_1<\cdots<j_v}\prod_{k=1}^v(\rho_{j_k}+v-k).           \tag{4}
\]
Invalid deletions have zero weight, by collision or a factor $b_s=0$. To prove (4) put $f_r(x)=x(x-1)\cdots(x-r+1)$ with $f_0=1$. Divide the determinant with columns $f_r(b_i)+z f_{r+1}(b_i)$, $r=0,\ldots,s-1$, by that with columns $f_r(b_i)$. Expand by rows using $f_{r+1}(x)=x f_r(x-1)$ to obtain the left side as coefficient of $z^v$. In the column expansion the only surviving selection of $v$ shifted columns is the last $v$. If $\prod_i(x-b_i)=\sum_{r=0}^s c_r f_r(x)$, replacing its last column using this relation shows the ratio is $(-1)^v c_{s-v}$ at this degree, also valid for $v=0$. Expand the product starting with $b_s$ and ending with $b_1$. The recurrence
\[
                 (x-b_j)f_r(x)=f_{r+1}(x)-(b_j-r)f_r(x)
\]
has a second term of magnitude $\rho_j+u$ after $u$ previous choices of that term, since $r=s-j-u$. This proves (4). Its right side is at most $e_v(\rho_1+s,\ldots,\rho_s+s)\le(N+s^2)^v/v!$, proving (3).

By the Cauchy identity the linear part $\mathcal A_1$ of $\mathcal A$ has Schur coefficients $s_\rho[R]$. Pieri and two applications of (3) imply
\[
      [s_\rho] e_v e_l\mathcal A_1
            \ \le\ \exp(6t(p+s^2))\,s_\rho[R]                      \tag{5}
\]
at every positive real radius. For example one can sum the two exponential series over $v,l$ to give the same bound. This estimate does not by itself compare individual grades.


## 2. Extracting an individual grade

The following estimate is uniform in all the displayed parameters along sequences with $a\to\infty$, $a<m\le a^2$, $p\le2a$. Suppose $0\le M\le m$, $n,U\ge0$ and put
\[
               B=M-n-U,\quad a+s^2=o(B),\quad
                     B/\sqrt m\gg\log a
\]
where the final ratio to $\log a$ is required to tend to infinity. Then
\[
 \mathsf p(n)[q^U s_\nu]e_v e_l\mathcal A
       \ \le\ C a^{C}\,e^{-B/(8\sqrt m)}
                              [q^M s_\nu]Q\mathcal A .             \tag{6}
\]
Here $Q$ counts partitions without ones and $\mathsf p(n)$ counts all partitions.

Separate the nonlinear part of $\mathcal A$ into grades $k$ and Schur shapes. For each fixed such term it suffices by Littlewood–Richardson to prove the same inequality with $\nu$ replaced by a linear-part shape $\rho\subseteq\nu$, $\mathcal A$ replaced by $\mathcal A_1$, and both $U,M$ reduced by $k$. Only nonzero left sides matter. By Pieri at most two boxes per row were deleted to reach a shape present in the linear product. Thus
\[
 H=M-k-d(\rho)\ \ge B-2s^2,\qquad H\le m.
\]
Choose $t>0$ as follows. In
\[
   G(q)=q^{-d(\rho)}Q s_\rho[R]
       =\prod_{j\ge2}(1-q^j)^{-1}
          \prod_{\square\in\rho}(1-q^{h(\square)})^{-1}
\]
set aside one factor each at 2 and 3 from the first product. Use independent geometric variables for the remaining factors, with a variable of weight $j$ taking value $jr$ with probability $(1-e^{-tj})e^{-tjr}$ for $r\ge0$. Let $Z$ be their sum and choose $t$ so that
\[
                          \mathbb E Z=H-B/8 .
\]
The mean decreases continuously from infinity to zero, and the target is positive eventually. For fixed $t>0$ the mean is $O_t(1+p)$, whereas $H-B/8\gg a$ with diverging ratio, so $t=o(1)$. The weights $4\le j\le1/t$ give at least $1/(4t^2)$ for small $t$, hence $t\ge1/(2\sqrt m)$.

We give details of the probability estimate to accommodate large hook lengths. Write $\sigma^2=\operatorname{Var}Z$. Direct summation gives $\sigma^2\le C(t^{-3}+p t^{-2})\le C a^3$, by splitting the pure sum at $1/t$ and using exponential decay above it. For a variable of weight $j$ its variance is $j^2 e^{-tj}/(1-e^{-tj})^2$, and its third absolute centered moment is at most $C(j+1/t)$ times this variance. The latter follows by bounding the absolute centered moment by eight times the raw third moment and summing the geometric series. Consequently the sum of third moments is $O(\sigma^2\log(a)/t)$. Indeed for $j>30\log(a)/t$ the total contribution is $o(1)$, by the exponential tail and $1/t\le2a$, with at most $2a$ hook factors. The variance is bounded below by the weight-four contribution.

If $\sigma\le B/32$, Chebyshev gives probability at least $3/4$ to $|Z-\mathbb EZ|\le B/16$. Otherwise the [Berry–Esseen theorem for independent summands, Theorem 0.1](https://www.math.uci.edu/~rvershyn/papers/berry-esseen.pdf#page=1) gives that interval probability at least
\[
       c\min(1,B/\sigma)-O\big(\log(a)/(t\sigma)\big)
                         \ \ge\ c'\min(1,B/\sigma).
\]
Here $tB/\log a\to\infty$ and $B/\sigma<32$. The independent-sum bound applies by finite truncation and passage to the limit, since the variances and third moments are summable and the comparison distribution is continuous. In either case the probability is at least an inverse polynomial in $a$.

For each integer in the interval, the missing weight lies between $B/16$ and $3B/16$. Use a fixed representation of it by twos and threes in the two reserved geometric variables. Their joint probability is at least $(1-q^2)(1-q^3)e^{-3tB/16}$. Thus at $q=e^{-t}$,
\[
      [q^{M-k}]Q s_\rho[R]\ \ge\
           a^{-C} q^{-(M-k)}Q(q)s_\rho[R] e^{-3tB/16}.              \tag{7}
\]
In (7) the left hand side uses formal series and the right hand side the indicated specialization. Conversely $\mathsf p(n)\le q^{-n}Q(q)/(1-q)$ and (5) bounds the other input after multiplying by $q^{-(U-k)}$. Comparing with (7) costs at most
\[
          a^C\exp\{-tB+6t(p+s^2)+3tB/16\}
                        \ \le\ a^C e^{-B/(8\sqrt m)}.
\]
The exponent allows slack because $a+s^2=o(B)$ and $t\ge1/(2\sqrt m)$. Sum the inequalities with their nonnegative Littlewood–Richardson multiplicities to get (6). No count of the nonlinear shapes is needed.

## 3. Applying the estimate

Use Sections 1 through 4 of [Theorem](Theorem.md) unchanged. Their uses of the height require only $s=o(a)$, implied by (1). In Section 5 use the original argument for quantity 3 since it contains no exterior factors and hence incurs no $4^s$ loss. For quantity 2, apply [Compression](Compression.md) and stop **before** absorbing the exterior factors. Separate the output into grades $U$ in $\mathcal A$, keeping $e_v e_l$ external. With $h$ scalar exclusions, the scalar weight $n$ of Section 5, and $D=\xi_\eta a^2/w$ we have
\[
           0\le U\le m-n-ha+s+p-D .
\]
Put $M=m-a-3$. If a contribution exists then $M\ge0$ and $B=M-n-U\ge ha+D/2$. Conditions (1) and $a/\sqrt m\ge(2000/\delta)\log a$ give $a+s^2=o(B)$ and $B/(\sqrt m\log a)\to\infty$. Hence (6) applies.

Finally,
\[
           [q^M s_\nu]Q\mathcal A\ \le\ C a^6 L_{a+1}.              \tag{8}
\]
Indeed for each grade $j$ from $\mathcal A$ expose the nonempty factor in $\mathcal E-1$ by Section 3 of Theorem with no increase in grade, at a cost of $O(a^4)$ copies. If the new grade is $r\le j$, the partition index changes from $M-j$ to $M+2-r$. Counts without ones are nondecreasing from two onward by increasing the largest part. The shift by at least two handles index zero as well. Summing over $O(a^2)$ grades proves (8).

The choice of $U$ costs at most $2a^2$ and all other polynomial losses are as in Theorem, Section 5. The total bound relative to $L_{a+1}$ is at most
\[
        C a^{C} e^{-D/(16\sqrt m)}
                 \sum_{h\ge0}(2a^2)^h e^{-ha/(8\sqrt m)}
                            =o(1).
\]
This proves the refinement.

