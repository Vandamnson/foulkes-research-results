# Moving the lower endpoint below the rectangle

Research draft of 25 December 2026, developed with OpenAI Codex. The argument and its project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. A comparison for all gaps

Fix integers $r,L,K\ge0$. Let $a<b$, $\lambda\vdash ab$, and write
$$
    g=b-a,\qquad p_0=\max\{a+1,b-L\},\qquad
    S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
$$
For $\ell(\lambda)\le a$ pad by zeros. Longer partitions have $S=0$.

**Theorem 1.** There exist $\eta>0$ and $a_0$, depending only on $r,L,K$, such that
$$
  \boxed{\qquad a\ge a_0,\quad
     \sum_{i\le a-r}\big((p_0-\lambda_i)_++(\lambda_i-b-K)_+\big)
                              \le\eta a\quad\Longrightarrow\quad S\le T .\qquad}
$$
The constants are nonexplicit. Equality is automatic at $a=b$. For any fixed gap $g$ one may take the full interval $[a+1,b+K]$ by choosing $L=g-1$. For arbitrary growing gap the lower endpoint can go any **fixed** distance below $b$. No assertion is made for unrestricted $L$ varying with the gap. The ordinary conjecture remains open here.

The [uniform comparison at the rectangle](../uniform-window/Uniform.md#1-result) is $L=0$. The new feature is a negative source degree shift. At fixed gap we construct a [padded source vector](Fixed.md#1-the-source-moment) for the moment argument without changing the actual multiplicities. At a tight inequality the negative shift rules out the two smallest types of equality and forces a lower bound on the number of deficit columns.

## 2. Choosing the reference

Take failures with $a\to\infty$ and displayed cost $o(a)$, as in [the preceding reduction](../uniform-window/Uniform.md#2-the-reduction-with-linear-margins). The total deficit from $b$ is at most $rb+La+o(a)$. The [large-gap argument](../odd-dual/Proof.md#2-choosing-the-bottom-rows) still gives $g=O(\log a)$ and $b\sim a$. Indeed the overlap with the rectangle is at least $ab/2$ eventually, and if $g<b/4$, a row below $b/2$ at position $\lfloor b/2\rfloor+1$ would force a quadratic deficit. By [disjoint transfer](../disjoint-transfer/Surplus.md) we may assume $\lambda_a<13g$.

Take limiting proportions for the last $r$ rows. None exceeds one in the limit by the cost bound and order. Move all those with limit one into the counted rows at cost $o(a)$. At least one bottom row remains, since the last part is $o(a)$ while $p_0\sim a$. In particular $r=0$ yields no failure. Write $t$ for the number left, $\delta$ for their lengths and $\Delta=|\delta|$. Raise $p_0$ through every leading column above it missing $o(a)$ counted positions, up to $b$. Pass to subsequences so all offsets are fixed and all of the finitely many normalized column lengths through $b+K$ converge. If the new reference reaches $b$ the preceding uniform comparison applies. Otherwise it is
$$
       p=b-l=a+s,\qquad 1\le l\le L,\qquad s=g-l\ge1,\qquad f=t+g .
$$
Fix its parity. In the counted rows take sorted excess and deficit lists $\alpha,\beta$ at $p$. Write
$$
    J=|\alpha|,\quad E=|\beta|,\qquad \alpha'=(\gamma,\sigma),
       \quad H=|\sigma|,\qquad \gamma/a\to\tau,\quad \ell(\gamma)=k .
$$
Retain the $k$ columns of positive limiting proportion. We have $E+H=o(a)$ and
$$
   1>\tau_1\ge\cdots\ge\tau_k>0,\quad
   \bar\delta=\lim\delta/a,\quad\bar\delta_1<1,\qquad
             -la+J-E+\Delta=tp,\qquad sb+J-E+\Delta=fp.                  \tag{1}
$$
In particular $\sum\tau_i=l+t-|\bar\delta|>l$.

## 3. The model and the tight inequalities

Use the [transposed model](../fixed-window/Proof.md#3-the-parity-inequalities) with
$$
 (v,n)=(t,-l)\text{ on }a\text{ sites},\qquad
 (v,n)=(f,s)\text{ on }b\text{ sites}.
$$
At a site of row degree $i$ and later deficit degree $u$ use
$$
    \operatorname{Sym}^{n+i-u}\mathbb C^v\otimes
              \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^u W,
           \qquad\text{parity }p+i\bmod2,                                \tag{2}
$$
where a negative power means zero. The row labels are $\gamma,\sigma$ on $U,V$, the deficit label is $\beta$ on $W$, and the core label is $\mu_v=(p-\delta_v,\ldots,p-\delta_1)$, padding by zeros.

For clarity on the sign of the shift, the [rational Cauchy proof](../mixed-center/Mixed.md#2-balanced-weight-and-permutations) takes equal weights on the sites. Dualize the site representation after twisting by the rectangle. A weight of $-l$ then has positive degree $i-l$ and negative degree $i$, hence exists only for $i\ge l$. Equivalently interchange the two sets of variables in the nonnegative formula. The determinant character on site permutations still has parity $p$. The [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization) is unchanged by this interchange. The positive letters are core and deficit, the negative letters excess before transposing. The length test $v+\ell(\alpha)+\ell(\beta)\le a$ or $b$, respectively, holds, and the core label is forced by (1). Thus the same replacement, contraction and block addition equations compute the ordinary multiplicities. This also applies for $t=1$.

Except for $o(a)$ sites of total letter cost $o(a)$, source monomials use only commuting initial subsets $B$ of parity $p$ with $|B|\ge l$. Indeed the pure exterior dimensions are fixed and each other exceptional site uses a later letter. As in [the distance calculation](../uniform-window/Proof.md#3-classification-of-the-retained-columns) we obtain, for every opposite-parity $A$,
$$
                d(A)=\sum_{i\in A}(1-\tau_i)+\sum_{i\notin A}\tau_i\ge1 .
$$
Here $k\ge3$. At $k\le1$ the sum cannot exceed $l$ and at $k=2$ either all commuting sites must be the full pair or they have size at most one, contradicting (1) or $\tau_1<1$.

At equality choose an initial segment $A$ of size $j$ by monotonicity. All but $o(a)$ of the commuting sites must have distance one from $A$. We cannot have $j=0$ since $\sum\tau_i>l\ge1$. Moreover, for each $i\in A$ there is a positive proportion of sites missing $i$, necessarily of size $j-1$. This gives $j\ge l+1$. In fact
$$
                                  j\ge l+2 .                              \tag{3}
$$
To see this, shift to the odd width $p'=p+j=b+m'$, $m'=j-l$. Its total absolute cost in the counted rows is
$$
           J+E+j(a-t)-2\sum_{i=1}^j\gamma_i=a+o(a).
$$
Use the [two transpositions](../odd-dual/Proof.md#3-two-transpositions). The $j$ initial deficit columns have lengths $a-t-\gamma_j,\ldots,a-t-\gamma_1$, all linear. Excess columns have leading lengths $\gamma_{j+1},\ldots,\gamma_k$. Remaining sizes are $o(a)$. Outside commuting initial singles the source has total cost $o(a)$ by the letter count with bounded exterior empty count. Matrix Cauchy and Littlewood–Richardson containment on the deficit block therefore give
$$
                    j\le\dim\operatorname{Sym}^{m'-1}\mathbb C^t ,
$$
since all $j$ positive limiting parts must occur on the single matrix up to $o(a)$ boxes. At $m'=1$ this is impossible because $j\ge2$. This proves (3) and also excludes $t=1$ in this case.

## 4. The comparisons

Pass to $g$ fixed or $g\to\infty$. At fixed gap use [the padded argument](Fixed.md) below, including its tight cases.

For growing gap apply [Sections 2–4 of the uniform argument](../uniform-window/Uniform.md#2-the-reduction-with-linear-margins) from the choice of retained sectors onward. We check the changes.

* In the strict case $k\ge3$ and $s=f-(t+l)$ tends to infinity. For target counts the full parity polytope is available, since every target initial degree is nonnegative. Only the **source** omits subsets with $|B|<l$. Its commuting variables are still fixed in number, giving $S\le N a^{O_{r,L,K}(1)}$. At a tight set (3) gives precisely the two-matrix case of that proof, with degrees $s+j-1,s+j+1$ and at least three initial deficit letters.
* For [the spread bound](../uniform-window/Balanced.md#1-the-lifting-statement), old core monomials on existing sites are multiplied by a form of degree $g=f-t$ as before. The support test only requires $g>f/4$ eventually, and every target degree used in the direction and projection estimates is $f$ plus a fixed offset. No determinant is required on a negative-degree source space.
* There is one modification to [the even interior construction](../uniform-window/Balanced.md#contractions-and-harmonic-coefficients). When an exterior single is added to adjust parity, the old single of degree $1-l$ might not exist. Instead insert one target single before the corrections, with a squarefree monomial of degree $s+1=f-(t+l-1)$ on distinct core letters. In the output test allow that specific initial single separately, keeping the $P_*$ restriction on the residual coordinates. It has support greater than $f/4$ and is disjoint from all original residual types, which have a later letter. Thus no small-support correction can supply it. It is independent of the variable degree-$g$ input. In polarization it costs $O(f)$ ordinary core tensor letters, and the scalar has the original residual site count as the power of $[P_*]P'$. All bounds survive.
* The degree identities for the target in (1), or after the shift at a tight set, are unchanged. The strict margins, positive last parts and positive bottom complement have the same linear bounds. Thus the rounding and interpolation in the cited argument give $T\ge N a^{f^3}$ eventually, exceeding the source bound.

These cases prove Theorem 1. $\square$

## 5. Positive source at the lower endpoint

Put $v\ge2$, $b=24v$, $a=b-3$, and take
$$
       \lambda=\big((b+4)^{14v-3},\ (b-2)^{10v-4},\
                                20v+4,\ 20v,\ 20v,\ 0\big).
$$
The counts sum to $a$ and all parts are even. The excess from $(b^a)$ is $4(14v-3)$, equal to the total deficit. Thus $S\ge1$ by [squaring flag minors](../fixed-window/Proof.md#5-positive-source-and-a-growing-outlier). In detail, pair columns of equal height and use the square of a minor on the corresponding number of first letters, assigning slot indices cyclically across the pairs. Each slot index occurs in $b/2$ pairs and no pair uses an index twice. Averaging over permutations of the slots stays highest and is nonzero by evaluation at a real matrix with every such minor nonzero.

At $r=4,L=2,K=4$ the interval is $[a+1,b+4]$ and the new cost is zero. With lower endpoint $b$, the deficit through row $a-4$ is $20v-8$. We have $t=4,l=2,s=1,f=7$ and $k=6$ with all limiting column proportions $7/12$. The smallest opposite-parity distance is $8/3$ at a set of five positions. The strict comparison in [the fixed-gap proof](Fixed.md#3-free-coordinates-and-the-exact-target) uses dimensions $R_0=200$ and $R=9913$. Consequently for some $c>0$,
$$
                    T/S\ge c\,a^{9624}
$$
for sufficiently large $v$. Here the estimates apply directly because the positive source and all strict margins are given.

For a growing gap take $v=2^{n^2}$, $b=24v$, $a=b-3n$, $n\ge1$. Change the two exponents to $14v-n-2$ and $10v-2n-2$ respectively. The area, evenness and limiting proportions remain as above and the theorem applies at the same $r,L,K$.
