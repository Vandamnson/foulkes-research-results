# Comparing the retained groups before summing them

Use [Theorem](Theorem.md), assuming $J/D^2\to\infty$ and retaining only
\[
                               v<J/(100a).                        \tag{1}
\]
[Truncation](Truncation.md) bounds the omitted terms. All estimates below are uniform over the retained choices. We prove that their combined gap is at least $(1-o(1))$ times the sum of the unmarked gaps, which are nonnegative and include the leading gap.

## 1. Binary products and multiplicity copies

Fix all $b_{ij}$ for $i+j\ge2$ and one Cauchy label $\kappa_{ij}\vdash b_{ij}$ for each. This leaves the common small character
\[
            R(P,Y)=\prod_{i+j\ge2}
                 \mathbf S_{\kappa_{ij}'}
                     (\operatorname{Sym}^i P\otimes\operatorname{Sym}^j Y)
\]
and the binary factors $\prod\mathbf S_{\kappa_{ij}}U_{f-i+j}$. The particular list of $\kappa_{ij}$ is held fixed throughout the assignment below. The singleton labels on the small alphabets are $\delta,\epsilon$ of sizes $p-x,u-y$. The unmarked binary product for one multiplicity copy on either side is
\[
 X_*=\bigwedge^{h-v_0}U_f
       \otimes\mathbf S_{\delta'}U_{f-1}
       \otimes\mathbf S_{\epsilon'}U_{f+1}
       \otimes\bigotimes_{i+j\ge2}\mathbf S_{\kappa_{ij}}U_{f-i+j}.   \tag{2}
\]
Its multiplicity is $[s_\rho s_\eta]\,s_\delta s_\epsilon R$ with alphabets understood. The marked versions replace $v_0$ by $v=v_0+m$, reduce the singleton counts by $x_0,y_0$ and include the prefactors. Use exterior Cauchy on the prefactors when specifying individual copies. In absolute value their remaining binary factors are genuine, with total weight at most $m$, and their small characters are stable Schur products. The common sign depends only on the three degrees.

We pair the two sides as follows.

**At $c\ge3$.** Every source copy embeds at the level of multiplicity counts into the target choices by replacing $\epsilon$ with $(c^q,\epsilon)$ and using the target hole count, larger by $q(c-2)$. The source deficit label being extracted is $\beta$ and the target label is $(c^q,\beta)$. The skew Schur functions $s_{\beta/\epsilon}$ and $s_{(c^q,\beta)/(c^q,\epsilon)}$ agree since their diagrams differ only by translation. This proves equality of the relevant small coefficient for every fixed remaining factor, including the marked cases. Extraction can be computed in stable alphabets since the final shapes fit. Distinct input labels have distinct images. In particular any target copy is used at most once as an image, though many target copies may have no source. This pairing only matches the coefficient data, the binary degrees still differ.

**At $c=1$.** Write $l=e$. Every contributing $Y$ label is a column, so $j\le1$ on every site. After fixing all prefactor degrees and Cauchy labels, put
\[
 r=\#\{\text{sites using at least one positive letter}\},\quad
 w=y_0+\sum_{i\ge1}b_{i1},\quad j=l-w .
\]
The pure deficit counts on source and target are $j$ and $j+q$, respectively. The hole counts are $r+j+q$ and $r+j$. Indeed $r=p-\sum i b_{ij}-x_0+B$ here since no site of size at least two is pure deficit. Thus $r+j=p+l-v$. Every source contribution has a target partner. When $j<0$ only the target can occur, subject to the nonnegative counts. Both small multiplicities agree whenever both counts exist, since the deficit column product has coefficient one, or equivalently the same skew-column argument applies. The prefactor binary factors also agree. These statements are independent of the signs.

For a product on the target define a real number $\Delta_*$ as follows. The subscript now indicates the particular group.
\[
 \Delta_*=\begin{cases}
    1,&c\ge3\text{ or the source is absent},\\
    1-\displaystyle\prod_{i=1}^q\frac{j+i}{r+j+i},
                               &c=1,\ j\ge0 .
 \end{cases}                                                       \tag{3}
\]
When $c=1,r=0$, the target requires $j\ge0$ and the entire difference is zero. In fact the hole and pure deficit product has identical centered character on the two sides, and there are no other site factors. We henceforth omit these zero differences. For $c=1,r\ge1$, $\Delta_*\gg\min(1,rq/D)\ge 1/D$ up to an absolute constant, since $r+j+q\le D$.

## 2. A real evaluation bound for all the marked terms

For fixed merged counts and labels consider first the target. A marked term has lower singleton labels $\delta_-,\epsilon_-$ and prefactor degrees $i_P,i_Y,i_0$. For the moment fix just these degrees. At real tilt $s\ge0$ with $D(1/a+s)=o(1)$, remove the common sign. The extra binary factors and the small-alphabet parts of the prefactors embed into
\[
                   U_1^{\otimes(i_P+i_Y)}P^{\otimes x_0}Y^{\otimes y_0}.
\]
The binary dimension here costs at most $C^m$ under real evaluation. By Pieri, we can allocate the resulting bound among unmarked target copies at the same merged counts and labels. Each label pair $\delta,\epsilon$ of unmarked size occurs with multiplier
\[
                    f^{\delta/\delta_-}f^{\epsilon/\epsilon_-}     \tag{4}
\]
times its unmarked multiplicity. More precisely one may assign actual copies as follows. Decompose the tensor inclusion in the two small alphabets first, keeping the binary multiplicities. Compare dimensions of each binary weight space, or embed the specific binary multiplicity spaces in the tensor product on the right. Then multiply with $s_{\delta_-}s_{\epsilon_-}$ and group at $\delta,\epsilon$ before multiplying with $R$. This gives the stated bound per unmarked copy. Binary estimates below are linear in the real size of the prefactor space and hold also after grouping it. In the paired cases the same multiplicity indexing is available on the source and target by Section 1.

Relative to one assigned unmarked character $X_T(s)$, apply the corner estimate (5) of [Large index](../growing-odd/LargeIndex.md) to the $m$ lost hole boxes and the $x_0+y_0=m$ lost singleton boxes. The marked real size relative to $X_T(s)$, summed over the lower labels with (4), is at most
\[
                           (C D^2/Z_a(s)^2)^m .                   \tag{5}
\]
Indeed the only tableau ratios to sum are
\[
   \sum_{\delta_-} f^{\delta/\delta_-}\frac{f^{\delta_-}}{f^\delta}=1,
            \qquad
   \sum_{\epsilon_-} f^{\epsilon/\epsilon_-}
                    \frac{f^{\epsilon_-}}{f^\epsilon}=1,
\]
where the deleted sizes are fixed. This accounts for all paths and does not count the same available multiplicity as a separate allowance for every path. There are at most $C^m$ degree triples at fixed $m$, absorbed into the constant. Thus the sum of the bounds in (5) for $m\ge1$ is $O(D^2/a^2)=o(1)$. We will always use the same tilt for all terms assigned to one unmarked copy.

For $c=1$ the small gap in (3) requires a further observation. Let $r_0,j_0$ be the unmarked parameters. After marking, $r=r_0-x_0$, $j=j_0-y_0$. If $r_0=0$ there is no cost since then $r=0$. Otherwise
\[
                             \Delta_{\rm marked}\le
                                         C\Delta_{\rm unmarked}.  \tag{6}
\]
To check this, if $j_0<0$ the right-hand gap is one. If $0\le j_0<D/10$, then $2r_0+2j_0+q=D-2v_0$ and $v_0\le v<D/100$ eventually, by $J/a\le D/2+O(D^2/a)$. Thus $r_0q\gg D$ and the right-hand gap is bounded below. If $j_0\ge D/10$, then $j\gg D$ since $m\le v$. The marked gap is at most $\min(1,rq/j)$, giving (6).

For precision about this allocation, one can keep the **whole** marked binary multiplicity space obtained by grouping at $\delta,\epsilon$, without splitting it into paths or individual weights. Its real value is bounded by (4) times $C^m$. This preserves binary symmetry. At $c\ge3$ a marked source is grouped first at $\delta,\epsilon$ and then copied at $\delta,(c^q,\epsilon)$ on the target, with $\epsilon_-$ also extended by the same prefix. Both skew Schur identities, for this first grouping and for the subsequent multiplication with $R$, hold by vertical translation. The column case works in the same manner whenever the source exists. If the marked source is absent only the target allocation is needed. Every marked term is therefore assigned before choosing the tilt.

## 3. Fourier bounds for the individual differences

For either a marked or an unmarked target product let $Y_T$ denote its binary character, with prefactor signs removed and with its assigned binary multiplicity space included. Use $Y_S$ for the paired character or zero for an absent source. Let $s\ge0$ with $D/L=o(1)$, $L=a/(1+as)$ and $H=\sqrt D L$, still arbitrary. For $\nu=0,1,2$ we have
\[
 \int_{-\pi}^{\pi}|t|^\nu
    \left|(Y_T-Y_S)(s+it)-\Delta_*Y_T(s+it)\right|\,dt
                       =o(\Delta_*Y_T(s) H^{-1-\nu}).             \tag{7}
\]
Also the same integral for $Y_T$ alone is $O(Y_T(s)H^{-1-\nu})$.

Here are the details. The binary Schur factors from holes and the two singleton types together have total size $D-2v-B\ge D-3v$ on the target. Hence at least one has size at least $D/4$. The remaining factors have modulus bounded by their real evaluations. The central bound (2) and outer bound (4) of [Fourier](../growing-odd/Fourier.md) apply, giving the asserted integral bound for $Y_T$.

For $c\ge3$ a source partner has real size relative to the target at most $(C D/a)^d$. Indeed the hole and deficit labels have $d$ fewer boxes in total. The corner bound applies before raising all the underlying large lengths by $q$, costing $\exp(O(qD/L))$ by (3) of Fourier. The prefactor space is the same. This gives the claim since $d\ge4q$. If $D_S\ge D/2$ use the same Fourier integral estimate on a large source factor. If $D_S<D/2$ the real ratio alone beats $H^3$, since $d>D/2$ and $a\le D^2$. This proves (7) in that case.

For $c=1,j\ge0$ the quotient for the hole and pure deficit factors is
\[
                         \prod_{i=1}^q\frac{Z_{j+i}(w)}{Z_{j+r+i}(w)}
                      \qquad(w=s+it)
\]
on dividing the source by the target. This follows as in (3) of [Large index](../growing-odd/LargeIndex.md), since the joined numerator interval goes from $a-r-j+1$ through $b+j$. The remaining large factors have identical labels of total size $r$ and their lengths increase by $q$ on the source. Remove the identical prefactor space from both before taking quotients. By (3) of Fourier the ratio on $|t|\le\delta/L$ is
\[
             (1-\Delta_*)\exp\left(O(rqD/L^2+rq/L)\right)
                            =(1-\Delta_*)+o(\Delta_*) .
\]
The exponent is $o(rq/D)$ and $1-\Delta_*\le e^{-rq/D}$. This also controls the ratio on the real line. Outside the central interval each side separately has the outer bound, since the source has the same total binary label size. This proves (7) by $\Delta_*\gg1/D$. For an absent source (7) is automatic.

## 4. Lower bound at the unmarked tilt

Fix one unmarked target copy (2) with nonzero $\Delta_0=\Delta_{\rm unmarked}$. Its highest weight $M_X$ satisfies
\[
                 J_X=M_X/2-K=J-v_0(a+O(D))\asymp J .
\]
To see both inequalities implicit here, the removed boxes in the singleton and hole labels each have contribution $a+O(D)$ to the highest weight. Each added box in the merged labels contributes $a+O(D)$ as well, by the same highest-weight formula. The difference of the counts is $2v_0$ and their sum is $O(v_0)$. Apply (1). Let $(\log X_T)'(s_X)=K$. The proof for the leading tilt applies to any list of Schur factors with total size $D-2v_0$, giving $s_X\le D/J_X$ and $D(1/a+s_X)=o(1)$.

The central Taylor and Gaussian estimates of Fourier apply to this product with any number of factors. The derivative errors add over boxes and the total size is comparable with $D$. The outer estimate uses one of the three large groups as in Section 3. We can therefore repeat the inversions of [Large index, Sections 4–5](../growing-odd/LargeIndex.md) using (7). More explicitly pass to a subsequence with $K/(a\sqrt D)$ bounded or tending to infinity.

* If $K/(a\sqrt D)$ is bounded, choose $s=0$ for this assignment and $H=a\sqrt D$. The gap of the unmarked copy is asymptotic to
\[
          \Delta_0 X_T(0)\frac{2K+1}{2\sqrt{2\pi}\,V^{3/2}}
                                      e^{-K^2/(2V)},\qquad
                   V=(\log X_T)''(0)\asymp H^2 .
\]
In particular it is bounded below by a positive constant times $\Delta_0 X_T(0)(2K+1)/H^3$. Every assigned marked difference is bounded in absolute value by $C\Delta_*Y_T(0)(2K+1)/H^3$. For this last bound apply (7) with $\nu=2$ to the symmetric average of the $2K+1$ second differences and use $2-2\cos t\le t^2$.
* Otherwise choose $s=s_X$ for this assignment and $H=\sqrt D a/(1+as)$. Then $sH\to\infty$ uniformly. Indeed a bounded subsequence would force $as=O(1/\sqrt D)$ and integration of the variance would give $K=O(a\sqrt D)$. The unmarked gap is asymptotic to
\[
               \Delta_0\,\frac{e^{-sK}X_T(s)(1-e^{-s})}{\sqrt{2\pi V}},
                         \qquad V=(\log X_T)''(s)\asymp H^2 .
\]
Thus it is bounded below by a positive constant times $\Delta_0 e^{-sK}X_T(s)s/H$. Every assigned marked difference costs at most $C\Delta_*e^{-sK}Y_T(s)s/H$, by (7) with $\nu=0,1$ and $|1-e^{-s-it}|\le s+|t|$.

These lower bounds and relative errors are uniform within the chosen subsequence. Otherwise one could choose a violating sequence of unmarked products and apply the very same variance, Taylor and outer-integral bounds to that sequence. All weight lattices in the argument have the parity of $2K$ by homogeneity in (1) of Theorem, also after the small-alphabet decompositions.

## 5. Summation

For $c\ge3$ the two $\Delta$ factors are one. For $c=1$ use (6). In either inversion range the combined absolute cost of the assigned marked differences relative to the unmarked gap is bounded by
\[
                    C\sum_{m\ge1}(C D^2/a^2)^m=o(1)
\]
by (5). The cutoff (1) is preserved on removing marks, since $v_0\le v$. The assignment preserves the merged counts and Cauchy labels and accounts for all small multiplicities. Unmarked products with zero gap have no nonzero assigned difference. Consequently the retained contribution is at least $(1-o(1))$ times the sum of the unmarked gaps, which includes the strictly positive leading gap. The discarded contribution is negligible by [Truncation](Truncation.md). This proves strict comparison in the remaining range.
