# Comparison at the minimum

Assume the setting of [Support](Support.md) with $x=E(t)$. We compare the full multiplicities. The point of the proof is to keep the actual uncolored exterior power and group together terms which differ only by a bounded number of letters from the three signed prefactors.

## 1. Assignment to unmarked target copies

Call a term unmarked when all prefactors are constant. Fix the counts and binary Cauchy labels of all types with $i+j\ge2$. Denote their common small factor by $F(P,Y)$. All three prefactor degrees are bounded independently of $a$ by the fixed alphabet lengths. Let
\[
                  x_0=i_P+i_0,\qquad y_0=i_Y+i_0,\qquad m=x_0+y_0 .
\]
For a term with singleton labels $\delta_-,\epsilon_-$, group the prefactors with $s_{\delta_-}(P)s_{\epsilon_-}(Y)$ first, removing their common sign. Use $\delta,\epsilon$ for the resulting small labels before multiplication with $F$. These contain $\delta_-,\epsilon_-$ with $x_0,y_0$ added boxes. The contribution carries a binary multiplicity space of bounded dimension and weight, by tensor inclusion of the prefactors and the bounded number of paths of box removals for shapes of bounded length. Fix the entire such binary space, so symmetry of binary weights is preserved.

For the same side this associates the term to an unmarked copy with labels $\delta,\epsilon$ and the same $F$. The number of copies at that pair of labels is the coefficient of the requested small labels in $s_\delta s_\epsilon F$. The unmarked count of uncolored sites is the original count minus $m$. The number of assignments per unmarked copy is bounded by a constant. Indeed every lower label is within a bounded number of boxes, the alphabet lengths are fixed and only boundedly many prefactor choices occur. This is the coefficient grouping of [Groups, Section 2](../retained-sites/Groups.md), with a bounded multiplicity cost here.

Assign source copies to the target by changing the grouped deficit label $\epsilon$ to $(c^q,\epsilon)$. For this last multiplication with $F$ the two relevant skew Schur functions agree,
\[
                  s_{(c^q,\beta)/(c^q,\epsilon)}=s_{\beta/\epsilon}.
\]
Thus one can match the small multiplicity copies injectively, and this is preserved if the lower label $\epsilon_-$ is similarly extended before the prefactor grouping. The binary degrees decrease by $q$ on the target and must still be compared. With
\[
                         g=q(c-1)=o(a)
\]
the unmarked ground count $R$ on the target is smaller by $g$ than on the source. Indeed $qc$ singleton boxes are added while the number of sites increases by $q$. The same rule holds for $c=1$.

Every relevant term admits all unmarked assignments just used. By [Support, Section 3](Support.md), its ground count is $(A+o(1))a$, and the bounded changes and the change $g$ keep it strictly between zero and the binary dimension. The changed positive singleton label still has first part at most $(A-\zeta/2)a$, the deficit labels have size $o(a)$ and the other binary factors still fit after decreasing the underlying degrees by $q$. In particular the assignments exist even if a binary dimension was a potential constraint before taking limits.

## 2. Changes of highest weight

Use the index at the top, namely half the highest weight minus $K$. For the unmarked target write $H$ for this index. All the indices are integers by homogeneity of the mixed formula. The unmarked indices are given by
\[
               L-\binom R2-n(\delta')-n(\epsilon')
                                -\sum_{i+j\ge2}n(\kappa_{ij})       \tag{1}
\]
with each side's own labels. For any assigned marked term on a given side, its index falls relative to the unmarked term by at least
\[
 \binom{R+m}2-\binom R2
   -\big(n(\delta')-n(\delta_-')\big)
   -\big(n(\epsilon')-n(\epsilon_-')\big)-i_P
                            \ \ge\ c_0 m a                         \tag{2}
\]
for a fixed $c_0>0$ when $m\ge1$. In fact an added positive box costs at most $\delta_1-1$ and an added deficit box costs at most $c-1=o(a)$. Use $R/a\to A$ and the strict separation of $\delta_1/a$ from $A$.

For a matched pair the target unmarked index minus the source unmarked index equals
\[
                  gR+\binom g2-q\binom c2 .                      \tag{3}
\]
Here $R$ is the target count. The value is zero at $c=1$, and at least $c_0 ga$ for $c\ge3$, decreasing $c_0$ if necessary. This follows by (1) and $n(\epsilon')=\sum\binom{\epsilon_i}2$. Thus a relevant assigned term always gives a relevant unmarked target. For a marked contribution on the source the two lower bounds add. All these assertions also follow starting from a relevant unmarked target and its existing preimages, since only $o(a)$ changes are made to the indicated ground and singleton labels.

## 3. Bounded index relative to the site degree

Choose $\delta_0>0$ smaller than $c_0$ and smaller than half the positive lower bound for numerator lengths divided by $a$ from Support. Suppose $0\le H<\delta_0 a$. By (2) no marked term can reach the required weight, and by (3) no source term at $c\ge3$ can do so. Unmatched target terms are genuine.

For $c=1$ and matched copies, the unmarked tops agree, and all finite numerator factors are invisible at the requested index. The deficit singleton labels are columns of lengths $j$ and $j+q$ with $0\le j\le l$. After normalization, their reciprocal products differ by $1/Q_{j+q}-1/Q_j$, where $Q_n(t)=\prod_{i=1}^n(1-t^i)$. This difference has nonnegative coefficients. All other hook products agree and the binary Weyl factor $1-t$ cancels a size-one factor of the ground column. This gives the comparison for every such copy.

## 4. Larger indices

Suppose $H\ge\delta_0 a$. Still $H=o(a^2)$ by Support. Normalize binary polynomials by their own top monomials in descending steps of two, with variable $t=z^{-2}$. Write $X(t)$ for the unmarked target polynomial. The multiplicity is $[t^H]\,(1-t)X(t)$. Let $Y$ denote an assigned polynomial before restoring the common sign, normalized by its own highest weight, and write $H-h$ for its index. If negative there is nothing to bound.

We record the real polynomial comparisons used in [Estimate](Estimate.md). At $t=e^{-s}$ with $s\to0$ and $as\to\infty$, one has
\[
 \begin{array}{ll}
         Y(t)/X(t)\le C^{m+1},&\text{target assignment},\\
         Y(t)/X(t)\le C^{m+1+qc},&\text{source assignment at }c\ge3,\\
         Y(t)/X(t)\le C^{m+1}s^q,&\text{source assignment at }c=1.
 \end{array}                                                       \tag{4}
\]
To verify them recall that a normalized Schur polynomial is a product of numerator factors $1-t^N$ divided by hook factors $1-t^h$. For a singleton label $\tau$ on the binary side the width is bounded by the corresponding small alphabet length, including the new deficit prefix. Removing a corner changes the reciprocal hook product by a factor at most a constant. The affected hooks within the column are distinct, so the ratios telescope to at most $1/(1-t)$, canceled by the lost size-one factor. Within the row they telescope with cost at most the bounded width, since each ratio is at most $h/(h-1)$ and there are at most width minus one distinct hooks involved. The removed numerator costs at most two, since all numerator lengths are bounded below by a constant times $a$. Adding ground boxes to the column costs at most two per box since their new hook sizes are of order $a$. Prefactor dimensions are bounded.

For the source also raise the underlying large lengths by $q$. Across $O(a)$ old factors the increase in the logarithm of the numerator product is at most $Cqas e^{-c_1 as}=o(1)$ by the mean value theorem. At $c=1$ the $q$ removed deficit boxes come from a binary row of bounded length, so give the additional factor $\prod_{i=1}^q(1-t^{j+i})=O(s^q)$ instead of the general bound. These estimates compare the source and target unmarked terms first, and then the marked to the unmarked term on the same side, proving (4).

[Estimate](Estimate.md) proves that at the tilt of $X$ the multiplicity ratio in absolute value is at most
\[
                        C e^{-sh}\,Y(e^{-s})/X(e^{-s}).            \tag{5}
\]
Here any bounded prefactor is included. For every marked term $h\ge c_0 ma$ and for any source at $c\ge3$ there is the additional $c_0ga$, with $qc\le 2g$. The remaining matched unmarked source at $c=1$ has $h=0$ but gains $s^q$. Thus all contributions other than the unmarked target cost $o(1)$ in total relative to it, since their number per copy is bounded. The estimates are uniform over the relevant assignments for the fixed limiting data, as otherwise a violating sequence of copies would satisfy the same hypotheses. The unmarked target has positive multiplicity in this range by Estimate. Summing this comparison and the preceding small-index comparison proves $T\ge S$ at the boundary.
