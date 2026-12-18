# Odd common length at the minimum area

This deals with the case outside the interior hypothesis of [Target](Target.md) when exactly two leading rows have positive limiting area, $b/a$ is bounded, and a nonempty fixed list of other rows has changes of order $a$. We adapt the [binary boundary comparison](../two-fractions/Boundary.md). Here the gap and the lengths of the small alphabets may grow. The final estimate at $c=1$ has to retain a possibly very small positive difference.

## 1. Support

Assume $c$ odd, $qc=o(a)$, so $b\sim a$. Let the two leading differences from $c$ be $\alpha_1,\alpha_2$, with $\alpha_2/a^2\to x\in(0,1/2]$. Below them let $\rho$ collect positive differences and $\beta$ collect deficits in decreasing order. A fixed nonempty initial list of $\rho$ divided by $a$ tends to $t_i>0$. The remaining sum of $\rho$ and $|\beta|$ are $o(a)$. In particular $\ell(\rho)=o(a)$ and $u=|\eta|=o(a)$ for the deficit labels $\eta=\beta$ or $(c^q,\beta)$ on the source or target.

Use [the quadratic minimum](../two-fractions/Theorem.md), Sections 3–4. For $I$ in the nonnegative lattice of the fixed initial list it gives
\[
 z_I=(A-w\cdot I)_+,\quad \sum z_I=1,\quad \sum I z_I=t,\quad
 E=\tfrac12\sum z_I^2,\qquad 0<w_i<A<1 .
\]
When $x>E$ the proof by densities there gives the interior solution of [Target, (1)](Target.md) after scaling each secondary coordinate by its mesh. The objective there uses the limiting first two fractions $1-x,x$, the same $t$ and unit count. We assume $x\le E$ in what follows.

Use the binary expression in [Support](../two-fractions/Support.md), with positive alphabet $P$ of label $\rho$, deficit alphabet $Y$ of label $\eta$, and binary letters $(z,z^{-1})$. On a given side write $(n,f)=(a,b-c)$ or $(b,a-c)$. At a site of type $(i,j)$ the binary factor is $U_{f-i+j}=\operatorname{Sym}^{f-i+j}\mathbb C^2$ and the other factor is $\operatorname{Sym}^i P\otimes\operatorname{Sym}^j Y$. At each type, exterior Cauchy gives a binary Schur label $\kappa_{ij}$ and the transpose label on the other factor. The zero type has label $(1^R)$. For the three prefactors of variables $P/X,XY,PY$ with $X$ binary, take degrees $i_P,i_Y,i_0$ respectively. Remove the sign. Then
\[
 l_P=i_P+i_0,\qquad l_Y=i_Y+i_0,\qquad l=l_P+l_Y=o(a)
\]
uniformly, since $i_P\le2\ell(\rho)$ and $l_Y\le u$.

Keep terms with nonzero smaller Schur coefficient and possible binary highest weight at least $\alpha_1-\alpha_2=2K$. Write $n(\tau)=\sum(i-1)\tau_i$ for a diagram. As in Support, such a term needs $\sum n(\kappa_{ij})\le\alpha_2+i_P$. Choose its torus weight $(\rho,\eta)$ and the counts on individual monomial letters at each type. Their decreasing rearrangement $v_{ij}$ is dominated by $\kappa_{ij}'$. Define $y_I$ to be the counts divided by $a$ on letters using **only the fixed initial list**. All omitted letters have combined count $o(a)$ by the total degree in the remaining alphabets. Hence $\sum y_I=1+o(1)$ and $d_{\rm miss}=\rho_{\rm initial}/a-\sum I y_I\ge0$ coordinatewise. Applying [Support, Section 2](../two-fractions/Support.md) and discarding the nonnegative squares of omitted counts gives
\[
 E+w\cdot d_{\rm miss}+\tfrac12\sum_I(y_I-z_I)^2+
       \sum_I(w\cdot I-A)_+ y_I+
        \frac1{2a^2}\sum_{ij}\|\kappa_{ij}'-v_{ij}\|^2
                                                       \le x+o(1).   \tag{1}
\]
The argument uses only the sums of the counts and the dominance inequality on each partition, independently of the number of letters.

Consequently for $x<E$ both multiplicities vanish eventually. At $x=E$ every error in (1) tends to zero. We obtain uniformly on relevant terms
\[
 R/a\to A,\qquad \ell(\kappa_{ij})\le(A-\zeta)a\quad(i+j>0),
 \qquad i+j=o(a)\ \text{on occupied types}                         \tag{2}
\]
for some $\zeta>0$. Indeed the largest nonzero-index $z_I$ is separated from $A$ and all omitted counts are $o(a)$. A site using a positive fraction of $a$ letters from the initial list would violate the excess-cost sum or the missing-degree term. The other letters already have total degree $o(a)$.

The binary principal specializations have numerator lengths $f-i+j+1+\mathrm{column}-\mathrm{row}$ between $\zeta_1 a$ and $C a$, with $\zeta_1>0$. The number of sites and the total nonzero-letter degree are $O(a)$, so the type count is $O(a^{2/3})$ and every hook size occurs $O(a^{5/6})$ times in all diagrams together. This uses the split at $i+j=a^{1/3}$ and Cauchy–Schwarz on the $O(\sqrt{|\kappa|})$ repetitions per diagram, as in Support. For an unmarked relevant product the index $H$ from its highest binary weight to the requested weight in steps of two is $o(a^2)$, since (1) and the retained squares give $\sum n(\kappa_{ij})/a^2\to E$.

## 2. Assignment including signs

Fix the Cauchy factors of the types $i+j\ge2$ and let their combined small character be $F$. Call a term unmarked if $l=0$. In a marked term let $\delta_-,\gamma_-$ be the smaller-alphabet singleton labels of types $(1,0),(0,1)$, so the binary labels are their transposes. Group the unsigned prefactors with these singleton labels on the smaller alphabets before multiplication with $F$. For grouped labels $\delta,\gamma$ the prefactor multiplicity space as a binary representation has dimension at most
\[
               2^{i_P+i_Y} f^{\delta/\delta_-} f^{\gamma/\gamma_-}
                                                                    \tag{3}
\]
and weights at most $i_P+i_Y$ in absolute value. Indeed exterior powers embed into ordinary tensor powers. Decomposing the resulting $P^{\otimes l_P},Y^{\otimes l_Y}$ by successive Pieri gives the skew tableau counts. Keep the whole binary space so that binary symmetry is preserved.

For each copy in $[s_\rho s_\eta]s_\delta s_\gamma F$ assign this contribution to the corresponding unmarked copy with singleton labels $\delta,\gamma$. Its ground count is smaller by $l$. For the source, match the resulting unmarked copy to a target copy with singleton labels $\delta,(c^q,\gamma)$ using
\[
                       s_{(c^q,\beta)/(c^q,\gamma)}=s_{\beta/\gamma}.
\]
This matches injectively, since deleting the first $q$ rows recovers $\gamma$ and the last skew multiplicities agree. If $g=q(c-1)$, the ground count of the matched target is smaller by $g$. All assignments from relevant terms exist by (2), since $l+qc=o(a)$, all nonzero binary degrees are $a+o(a)$ and $R/a\to A\in(0,1)$.

Write $H$ for the assigned unmarked target index. For an unmarked copy on either side the index is
\[
  \alpha_2-\binom R2-n(\delta')-n(\gamma')-
                                 \sum_{i+j\ge2} n(\kappa_{ij}) .
\]
On its own side the marked index is lower by at least
\[
 \binom{R+l}2-\binom R2-
  \big(n(\delta')-n(\delta_-')\big)-
  \big(n(\gamma')-n(\gamma_-')\big)-i_P\ \ge\ c_0 l a               \tag{4}
\]
for some $c_0>0$. Each added positive box costs at most $\delta_1-1\le(A-\zeta/2)a$ by (2), and each deficit box at most $c-1=o(a)$. The unmarked target index exceeds the matched unmarked source index by
\[
                      g R+\binom g2-q\binom c2\ge c_0 g a          \tag{5}
\]
with $R$ now the target ground count, reducing $c_0$ if necessary. In particular the unmarked assignments remain relevant and have $0\le H=o(a^2)$.

## 3. Small index

Choose $0<\delta_0<\min(c_0,\zeta_1)/2$, decreasing $\zeta_1$ if necessary for assignments. If $H<\delta_0 a$, all marked terms vanish by (4), as do source terms for $c\ge3$ by (5). At $c=1$ the grouped deficit $\gamma$ is a column of height $j$ for the source and $j+q$ for the matched target. Their binary singleton labels are rows. The unmarked tops agree, all numerator lengths exceed $H$ and the common ground cancels the Weyl factor $1-t$ against a hook of size one. With $Q_i=\prod_{h=1}^i(1-t^h)$ the difference $1/Q_{j+q}-1/Q_j$ is coefficientwise nonnegative. This proves the comparison on every matched copy. Unmatched unmarked target terms are genuine and give nonnegative contributions.

For $\delta_0 a\le H=o(a^2)$ use [the large-index calculation](Hooks.md).

