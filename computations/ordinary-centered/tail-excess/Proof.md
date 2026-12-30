# Extending the comparison to a tail excess of $a-1$

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$ in stable dimension.

## 1. Results

**Theorem (proposed).** Let $b=a+g$, $g\ge1$, and let $\lambda\vdash ab$ have exactly $a$ parts. Write
$$
       q=\lambda_2=a+s,\qquad s\ge2,\qquad
       e=\lambda_1-q,\qquad P=\sum_{i=2}^a(\lambda_i-a)_+,\qquad
       U=(P+s-a)_+ .
$$
Suppose $P\le a-1$. Then the ordinary comparison
$$
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
holds under either of the following conditions.

1. $e\ge ag+U$.
2. $a\ge C_g+2U$, where $C_1=22$, $C_2=222$, $C_3=206$ and $C_g=63g+48$ for $g\ge4$. If $a$ is even one can take $C_1=17$.

At $P+s\le a$ none of these extra conditions is needed by [Comparing ordinary multiplicities with at most two added sites](../two-added-sites/Proof.md), abbreviated TS. In all cases $h_i$ denotes the complete homogeneous symmetric function. The value $P$ counts boxes below the first row and strictly to the right of column $a$.

We extend [A coefficient comparison for every positive gap](../centered-coefficients/Proof.md), abbreviated CC. Its final content estimate can become an equality. Keeping all positions of a symmetric power in the calculation rules out this equality. A different problem appears when one extra site gives only a linear power in the coefficient test. In fact this test has a kernel on genuine source contributions, including an infinite family with both bottom parts one. See [the examples](Obstruction.md). To supply that level we use two extra sites.

## 2. Reduction to the equality case

Assume $e\ge ag+U$. We spell out the relevant pieces of CC and TS. Let
$$
   H=s-1,\quad S=\sum_{i=2}^a(\lambda_i-a-1)_+,\quad
   T=\#\{2\le i\le a:\lambda_i<a+1\},\quad h=\max(0,s-g).
$$
Then $P=a-1-T+S$, so $T\ge S$ and $U=(H+S-T)_+$. Write $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ of size $as+e-ag$. By TS, Section 2, use the joint kernel at threshold $h$ and ordinary highest type $\rho$ on $a$ sites with site character $\epsilon=\operatorname{sgn}^q$. The target is $J_g$, where $J_w$ has $a+w$ sites at threshold $s$ and type $(q^w,\rho)$. Equivalently we use odd letters $E$ of dimension $q$, with label $\rho'+w(1^q)$ on $J_w$, where a prime denotes transposition. In the free site algebra the symbol $u_I$ has parity $q+|I|$ and $Z=u_{[q]}$ is polynomial. The derivative $\partial_Z:J_{w+1}\to J_w$ is onto for $w\ge0$, with determinant twists understood. Here $J_0$ also uses threshold $s$. All the required surpluses $aw+e-ag$ are nonnegative and the label lengths before transposition are strictly below the site counts.

Filter by the least number $j$ of low sites of sizes $h\le d_i<s$, and at that count by their greatest total size. At $j=0$ the upper bound $J_0$ is supplied in $J_1$ by the top-symbol derivative. At $j>0$ the leading input belongs to the low-site space tensored with the active joint kernel on $k=a-j$ sites. Put
$$
      r_i=s-d_i,\quad R=\sum_i r_i,\quad D=R-j,\quad l=q-R.
$$
The active surplus is $e-ag+R>U$. Hence $k\ge2$ and the active label has ordinary length at most $k-1$.

For each ordinary marker label $\gamma$, the column argument in CC, Section 2, gives
$$
                    l-s=k-D\ge T-S+1,\qquad
                    l-1-\gamma_1\ge T-S .                            \tag{1}
$$
The first inequality uses $\gamma'_s\le S-D$ and $\rho'_s=T$. For the second, if $\gamma_1\ge s$ use $\gamma_1-H+\gamma'_s-1\le S-D$ together with $\gamma'_s\ge T-k+1$. For an empty label take $\gamma_1=0$.

For $T>S$ this proves the result by CC, Sections 3–7, including at $h=0$ as explained in TS, Section 3. In detail, the lifted insertion at $R$ uses a site of size $l$ and $r_i$ additional letters at each of the other insertion sites of size $s$. Zero-degree low sites use $s$ additional letters and still separate from the small active sites. The active surplus exceeds $U$, the bound required in the missing-letter argument.

Thus take $T=S$, so $U=H$. Equation (1) gives $R\le a-1$, $l\ge s+1$ and $\gamma_1<l$. For $R\le a-2$, the constructions of CC, Sections 3–6, still work since $l-s\ge2$. They give independent vectors of $J_1$ once the final weight argument is supplied in Section 3 below. In fact independence together with the $j=0$ contribution holds modulo the subspace in which the last letter $u$ appears at a site of size at most $s+1$. Indeed $\rho'_q=0$, so $u$ occurs exactly once in $J_1$, and all leading tests for these levels use a strictly larger size or the derivative $\partial_Z$.

For $R=a-1$, we will use two insertions of the determinant together, going directly to $J_2$. This level is possible only at $g\ge2$.

## 3. The limiting content in the missing-letter argument

In a putative relation among the earlier levels, use $\partial_Z$ to eliminate $j=0$. Take the smallest $R$ still occurring and the largest $j$ there. Read the site containing $u$ at size $l$. As in CC, Section 6, fix any monomial of the large active symbols, those with size $>s$. The simultaneous quotient tests imply that the coefficient on the marker and the remaining small active symbols of size $s$ has only Schur labels of length at least $l$ on the first $q-1$ letters.

Split these letters into $A$, the first $s$, and $B$, the rest. A large symbol is deficient if it omits some letter of $A$. Let $d$ count all such omissions with multiplicity among the large symbols of a monomial. The count of letters in $A$ is $Ha-H$ at $T=S$. Consequently, if there are $w$ large symbols and $p=k-w$ small ones, the coefficient just described has $B$-degree $k-D+H-d$. Its $B$-labels $\beta$ have length at least $l-s=k-D$ by Littlewood–Richardson, hence
$$
                      d\le H,\qquad \beta_1\le s-d.                  \tag{2}
$$

At maximal $d$ all large symbols have size $s+1$, by the active contraction argument in CC, Section 7. Indeed all large sites in any given monomial have at least $s-d>0$ common $A$ indices. Contracting at such an index in a donor of size $>s+1$ leaves a large symbol missing the index, determining the original monomial uniquely. A donor disappearing into the small sites would require still greater deficiency. Thus the number of large sites is
$$
                       w=e-ag+R\ge H+j+D>d .
$$
In particular a full large symbol $X_v=u_{A\cup\{v\}}$, $v\in B$, must occur. For even $a$ the tail contraction on the maximal terms gives $u_A\partial_{X_v}$ up to sign as in CC. Since $u_A$ is polynomial, this is impossible for all $v$ simultaneously.

### Odd $a$

Fix the monomial of deficient large factors and the $A$-subsets of all small and marker symbols, choosing a nonzero coefficient at maximal $d$. Let $I$ be the common $A$ indices of the deficient factors, with $I=A$ if there are none, and put $m=|I|\ge s-d$. Keep all $t\ge1$ remaining full large symbols together. They commute, so they give a symmetric tensor of degree $t$ on $B$, with positions $X$. Lift all remaining factors to ordered tensor positions with their normalized symmetrizers, and write $P_0$ for their $B$ positions. This gives a nonzero tensor $v$ on $X$ and $P_0$. The fixed deficient factors lie outside it.

For $i\in I$ take the set $Q_i\subset P_0$ of positions in the small symbols
$$
                    Y_{i,b}=u_{(A\setminus\{i\})\cup\{b\}},\qquad b\in B .
$$
They alternate within each $Q_i$ since the small symbols are odd. Write $Q$ for their disjoint union. As in CC, Section 7, the active contraction at $i$ gives
$$
                  \sum_{r\in Q_i}(x\,r)v=v\qquad (x\in X).         \tag{3}
$$
Indeed a donor that stayed large would leave a large symbol missing $i$, and a disappearing deficient one would require a larger $d$. Thus only the replacement of a full symbol by $Y_{i,b}$ contributes. This adds a prescribed small $A$-profile, so other profiles cannot interfere. After polarizing one symmetric position the replacement antisymmetrizes it with $Q_i$, giving (3) by the coset expansion. Symmetry of $X$ gives the equation for every choice of $x$.

Keeping the other $t-1$ full positions and summing gives
$$
     \sum_{r\in Q\cup(X\setminus\{x\})}(x\,r)v=(m+t-1)v .
$$

By the one-box content formula in CC, Section 7, every Schur type on $Q\cup X$ occurring in $v$ has first part at least $m+t$. A box of content $m+t-1$ lies in column at least $m+t$. Adding the other positions cannot decrease the first part. But (2) bounds the first part on $P_0$ by $s-d\le m$, so adding $X$ gives first part at most $m+t$ as well. The bounds on $P_0$ apply after fixing the deficient monomial and the $A$-profiles, since the projections on the small and marker factors commute with the action on $B$.

Take a nonzero highest vector $v'$ in the diagonal $GL(B)$-module generated by $v$ on these positions alone. Permutations and the type projections on every specified position set commute with this action. Write $b_0$ for the first basis letter of $B$. It occurs $m+t$ times. At most $m$ copies are in $P_0$, so all $t$ positions of $X$ contain $b_0$. Project (3) for $v'$ back to tensors having $b_0$ throughout $X$. A swap survives exactly when the position $r$ also contains $b_0$, in which case it fixes that monomial. Thus each $Q_i$ contains exactly one $b_0$. No copy remains in $P_0\setminus Q$.

For any other basis letter $c$ apply the raising operator from $c$ to $b_0$, obtaining zero. Project to tensors with $b_0$ in a chosen position of $P_0\setminus Q$. Only replacement of $c$ there can contribute. This operation is injective on the tensors with $c$ there. Hence no letter can occur in that position, forcing $P_0=Q$. Each position now comes from a different small symbol, and (2) gives the contradiction
$$
           k-D\le \ell(\beta)\le |P_0|=|Q|\le p=k-w<k-D .
$$
This proves the required independence for odd $a$ also.

## 4. The two-site coefficient when $R=a-1$

At this last level $H\le S=T\le a-2$, so $s\le a-1$. We have $k=D+1$, $l=s+1$ and $\gamma_1\le s$. The active shape has ordinary width at most $\rho_1\le q-1$ by Littlewood–Richardson. Thus $k\ge3$ since at $k=2$ its length would be at most one and its size at least $2s+H+a-1>q-1$. Now $a\ge4$, and $g\ge2$ since $g=1$ gives $D=0$. Each $r_i$ lies in $[1,\min(g,s)]$. For $j=1$ this forces $s=R$ and $d_1=0$. Otherwise $R\ge4$.

Use ordinary insertions on $j+2$ sites of type $(q,q,\gamma)$ and character $\epsilon$. As in CC we allow dependence on the mean, retaining those summands whose centered Schur labels begin with $q,q$. For positive integers $A+B=R$ use a splitting
$$
      E=L\oplus W_1\oplus W_2,\qquad
      (\dim L,\dim W_1,\dim W_2)=(l,A,B)
$$
with $u\in L$ and $W_1,W_2$ in the first $q-1$ letters. Here $A,B$ denote numbers independently of Section 3. Restrict the input marker to $L$. On the odd insertion read the two distinguished sites as volumes on $L\oplus W_2$ and $L\oplus W_1$, respectively. Their sizes are $l+B,l+A$. At the other $j$ sites of size $s$ test the alphabet degrees $(d_i,\alpha_i,\beta_i)$ with
$$
        r_i=\alpha_i+\beta_i,\qquad \sum_i\alpha_i=A,\qquad
                        \sum_i\beta_i=B .
$$

Take the remaining two volume components in $W_1,W_2$ and remove the determinant factors. Use one fixed labelled allocation for each unordered degree profile and project the $L$ blocks to the marker's prescribed character on each equal-degree group. This gives a map as in CC, equation (3), for all profiles together. We claim these coefficient tests are jointly onto the corresponding equivariant Hom space with the choices below.

### The adjoint

Use first two rows $X_i=(x_i,z_i)^t$, brackets $[im]=\det(X_i,X_m)$ and lower columns $Y_i$. Write
$$
      \widehat Y_i=Y_i-\frac{[i*]}{[0*]}Y_0-
                                  \frac{[0i]}{[0*]}Y_*.
$$
For each fixed representative let $f$ be its highest marker polynomial of type $\gamma$, transforming by the character on equal-degree groups. The ordinary adjoint before character projection is the sum over these representatives of
$$
                 [0*]^l\prod_i [i*]^{\alpha_i}[0i]^{\beta_i}
                                      f(\widehat Y)                  \tag{4}
$$
up to independent nonzero scalars. We give details for the two determinant factors.

Split all ordinary tensor positions first into three alphabets and then into sites. The sign twist from odd evaluation is unitary on the permutation modules. Within each old site the adjoint of projection on alphabet degrees is exterior multiplication, transposing to ordinary multiplication up to fixed nonzero factorial and shuffle constants. Those constants can be chosen on the single labelled representative before the site-character projection. This avoids needing relative signs between arbitrary ordered splits of one profile.

* The $L$ branch is the determinant square times the marker. It occurs once on restriction of $\det(E)^2\otimes\mathbf S_{\gamma'}E$ with no residual $W$ letters. The two distinguished volumes commute or anticommute as prescribed by the labelled site permutation action. Their distinguished positions are distinct because their alphabet supports differ even at $A=B$. In ordinary letters the required type $(l,l,\gamma)$ in $\operatorname{Sym}^l V\otimes\operatorname{Sym}^l V\otimes \mathbf S_\gamma V$ has multiplicity one. The first application of horizontal Pieri can only give $(l,\gamma)$ since the first two parts of the target are both $l$ and each removed horizontal strip has size $l$. Equivalently the two removals are forced successively by the first-part cap. On setting $Y_0=Y_*=0$ the highest vector is $[0*]^l f(Y)$. The row additions extend this uniquely to $[0*]^l f(\widehat Y)$. The shifted minors clear denominators because $\gamma_1\le s<l$.
* On $W_1$ the distinguished volume and total old volume force the ordinary two-row type $(A,A)$, with top symmetric type $(A)$ on the old blocks and a single distinguished factor of degree $A$. It occurs once and has highest vector $\prod [i*]^{\alpha_i}$. On $W_2$ the same reasoning gives $\prod [0i]^{\beta_i}$.
* In stable ordinary rank the three highest weights add to $(q,q,\gamma)$. Folding the alphabets together gives ordinary multiplication. By multiplicity one of the highest-weight sum and the nonzero product before projection, this is the required nonzero multiple of the branch map, as in [Many short rows, Section 4](../many-short-rows/Proof.md#4-the-adjoint-of-the-test). The target projection back to the old character on equal-degree groups has inclusion as its adjoint. A marker of the required character on each such group gives the same final projection if one permutes an allocation within that group, since the site character cancels the marker character. In particular it suffices to use one fixed allocation on labelled positions per unordered degree profile.

### The choice of allocation and the diagonal test

For $j\ge2$ choose $B=2$ with $\beta_i=1$ on any two positions and zero elsewhere, then $\alpha_i=r_i-\beta_i$. This rule applies even at $d_i=0$. In the two upper rows take $X_0=(1,0)^t$, $X_*=(0,1)^t$, $X_i=t_i(1,1)^t$ with $\sum t_i=-1$. In the lower rows take $Y_0=Y_*=0$, $Y_i=t_i Z_i$. The $Z_i$ are independent. All centered types discarded by the allowed-insertion projection vanish here since the centered factor must carry all $2q$ letters of the two upper rows. By Pieri each of the first two centered parts is at most $q$, so both must be equal to $q$.

Evaluate the site-character projection of the sum of (4)
and divide by $\prod_i t_i^s$ for generic nonzero $t$. A vanishing projection gives
$$
               F(Z)+\sum_{p=1}^j t_p^{a-2}G_p(Z)=0.                \tag{5}
$$
Here $F$ comes from the two unchanged distinguished sites in either order. Exchanging them changes the value by $(-1)^{l+R}=(-1)^q$, canceled by the site character. Old permutations give the character-symmetrization of each $f$ with nonzero scalar. The result has distinct lower multidegrees for distinct profiles. Thus $F\ne0$ whenever the marker input is nonzero.

If both distinguished sites are old, the order of vanishing along a generic transverse line is at least $q-2s=a-s\ge1$, as in TS, Section 5. Indeed each old-old bracket vanishes to order at least one, and the shifted lower columns stay bounded except at the two positions $i,m$ occupied by new sites. Those have at worst simple poles, giving order at least $l+R-r_i-r_m-d_i-d_m=q-2s$. If exactly one is old, the old site cannot be in the $0$ role since the two positive $\beta$ entries would force an old-old bracket. Suppose $p$ is in the $*$ role and $0$ is unchanged. All $\alpha$ must be concentrated at the remaining new column, now in old position $i$. Since the multidegree of $f$ at position $i$ is $d_i$, the shifted columns are $t_m(Z_m-Z_p)$ at the ordinary old labels $m\ne p$ and $-Z_p$ in position $i$. The distinguished bracket contributes $t_p^l$, and the concentrated brackets give $(-t_p)^{R-2}$. The other brackets and shifted column degrees together contribute exactly $t_m^s$ at each $m\ne p$. The residual exponent at $p$ is therefore $l+R-2-s=a-2$. With $*$ occupying the $0$ role the calculation is the same up to signs. This proves (5).

Now homogenize (5) using $(-\sum_i t_i)^{a-2}$ on $F$. Since $a-2\ge2$ and $j\ge2$, the mixed terms force $F=0$, a contradiction.

For $j=1$ take any positive $A,B$ summing to $R=s$. The marker is constant. On a full-rank centered pair of upper rows on three columns, every bracket in cyclic order equals the same nonzero number. Every column permutation changes every bracket by the permutation sign. There are $l+R=q$ bracket factors including multiplicity, so site-character projection reinforces every term. This proves surjectivity of the joint tests also for $h=0$.

## 5. Correcting derivatives and combining the levels

Choose simultaneous coefficient maps realizing all marker copies as in CC. Each allowed insertion has all its derivative spaces divisible by $(\det E)^2$ after odd evaluation. Indeed successive derivatives preserve the centered first two parts $q,q$ while ordinary box removal cannot increase either part. The correction argument of CC, Section 5, uses positive active surplus and the common determinant twist factors out exactly as before. All corrected marker and active inputs use only the first $q-1$ letters, so the two occurrences of $u$ lie on distinct insertion sites. Their size sum is at most $q+l-v$ at derivative order $v$, so the chosen pair of sizes can only come from the initial insertion. All other sites of that insertion are then at threshold. After fixing the larger active symbols and the two distinguished volumes, the selected tags force all residual letters into the subspace of $L$ spanned by its first $l-1$ letters on the marker and the small active factors. For smaller $j$ there are too few insertion sites to supply all positive tag blocks. At maximal $j$ freeness separates the chosen tags from the active symbols with no tags. The quotient test therefore gives the same residual length lower bound as in CC, Section 6.

The large-site deficiency satisfies $d\le H<s$. At maximal $d$ a larger donor of size at least $s+2$ is impossible by the common-letter argument. This leaves $w=e-ag+R\ge H+a-1>k$ large active sites of size $s+1$ at the last level, impossible.

After applying $\partial_Z$ any surviving last-level contribution has its one remaining marked site of size at most $l=s+1$. Earlier levels have leading marked size strictly larger, so the leading-order separation in CC remains valid modulo this subspace. The zero-marker contribution is separated by applying $\partial_Z$ once more. This proves simultaneous independence. The earlier contributions in $J_1$ lift to $J_2$ because the derivative is onto. Any such lifts therefore work together with the last level. Integrating further to $J_g$ proves the comparison under the first hypothesis.

## 6. Alternative size assumption

We may assume $U>0$, since TS covers $U=0$. Summing the tail at base $a$ gives
$$
        \sum_{i=2}^a(a-\lambda_i)_+=P+s+e-ag=a+U+e-ag .
$$
If the first hypothesis fails, the sum is strictly less than $a+2U$. Since $s\ge2$ and $P\le a-1$, we have $a\ge3$, and the contributions from the last two parts give
$$
                         \lambda_{a-1}+\lambda_a>a-2U.
$$
Let $B_1=22$, $B_2=218$, $B_g=50(g+1)$ for $g\ge3$, the penultimate-row thresholds in [CC, Section 8](../centered-coefficients/Proof.md#8-other-first-row-sizes). When $g=1$ and $a$ is even take $B_1=17$ by the [odd-width comparison](../odd-adjacent/Proof.md). For the last part use $D_1=2$ by the [two-column theorem](../four-slot-transfer/Four.md#1-statements), $D_2=6$ and $D_g=13g$ for $g\ge4$ by [the disjoint transfer, Theorem 2](../disjoint-transfer/Surplus.md), and $D_3=8$ by [the gap-three comparison](../three-receivers/Three.md#1-statement). Each of $\lambda_{a-1}\ge B_g$ and $\lambda_a\ge D_g$ is sufficient.

If both tests fail then $\lambda_{a-1}+\lambda_a\le B_g+D_g-2$. This contradicts the second hypothesis since $C_g=B_g+D_g-2$. This concludes the proof. $\square$
