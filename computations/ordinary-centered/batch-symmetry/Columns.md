# Only rows of length one require separate linear levels

Local mathematical research draft, 16 December 2026. Independent review pending. Work in characteristic zero. For $\lambda=(ab-m-p,m,\nu)\vdash ab$ put
\[
 s=\ell(\nu),\quad w=\nu_1,\quad p=|\nu|,\qquad
 u=\#\{i:\nu_i=1\},\qquad
 S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Use zero for missing parts. The number $u$ counts the rows of length one **below the first two rows**.

**Theorem for review.** For every fixed $0<\epsilon<1/8$ there are $c_\epsilon>0$ and $a_\epsilon$ such that for $b\ge a\ge a_\epsilon$ the hypotheses
\[
 \boxed{\quad a+\frac{u(u+1)}2\le m\le a^{2-2\epsilon},
       \qquad s,w\le a^{1-\epsilon},\qquad
       p\le c_\epsilon\,\frac{a\log a}{\log\log a}\quad}              \tag{1}
\]
imply the ordinary Foulkes comparison $S\le T$. If also $b>a$ and $p\ge a/200$, the comparison is strict. With $L$ as in [Theorem, (2)](Theorem.md), uniformly for $b>a$ and $w\ge2$ one has $|T-S-L|\le o(1)L_{a+1}$.

This replaces the cost of all $s$ rows in [Range](Range.md) by that of the $u$ unit rows. No condition relating the height to the second row remains for shapes with no unit rows, apart from the stated power bounds. The proof below also gives a criterion in terms of a certain skew Schur coefficient, for which no multiplicity loss occurs in restoring the first two columns.

## 1. Constructing shapes without unit rows

We need the following elementary observation. Let $\tau$ have no rows of length one. Then $s_\tau$ occurs in
\[
             h_{d_1}[h_2]\, h_{d_2}[h_2]\, h_{d_3}[h_2]\, h_1^v,
             \qquad 2(d_1+d_2+d_3)+v=|\tau|,\qquad v\in\{0,1\}       \tag{2}
\]
for some nonnegative $d_i$. The statement includes the empty partition.

Every partition $\beta$ with even row lengths occurs in $h_{|\beta|/2}[h_2]$. To see this take the polynomial algebra on the entries of a generic symmetric matrix, identifying the generators with $\operatorname{Sym}^2 V$. The leading principal minors of orders $j$ are highest vectors of weights $(2^j)$ for the congruence action. Their product with exponents $(\beta_j-\beta_{j+1})/2$ is nonzero and has weight $\beta$.

Now treat each even row as a single even shape in the first factor. Pair the odd rows. For a pair $x\ge y\ge3$ of odd lengths, the two-row shape $(x,y)$ occurs in
\[
                        h_{x-1}\,h_{y-1}\,h_2.
\]
By Pieri the first two factors contain $(x,y-2)$ and the last adds two boxes to its second row. For an unpaired odd row $x$ use $h_{x-1}h_1$. Combine these occurrences by taking the sorted union of rows in each input and in the output. The first three inputs then have even rows and the last is empty or a single box. This proves (2).

For clarity, the union rule just used follows by transposing the Littlewood–Richardson coefficients and applying the componentwise addition rule for nonzero coefficients. For the latter rule one can use Littlewood–Richardson tableaux. Record for each row the counts of each symbol. Add corresponding counts from the two tableaux and fill each new row in weakly increasing order. If $\beta$ is the inner partition, $a_{ij}$ the counts in row $i$, column strictness is exactly
\[
       \beta_i+\sum_{l\le j}a_{il}
            \le\beta_{i-1}+\sum_{l<j}a_{i-1,l}\qquad(i\ge2).
\]
The lattice-word conditions are $\sum_{i<r} a_{ij}\ge\sum_{i\le r}a_{i,j+1}$ for every $r,j$, since the reading order in a row is right to left. Both systems are additive. The rule for more than two inputs follows by combining intermediate shapes. Transposition interchanges componentwise sum with sorted union and preserves the coefficients.

## 2. Reserving the first two columns

The upper bounds in [Theorem, Sections 2–4](Theorem.md) work with $s,w\le a^{1-\epsilon}$ and $a\le m\le a^{2-2\epsilon}$, using $m+p\le2a^{2-2\epsilon}$ for the partition estimate as in [Range](Range.md). They use the height bound only to ensure that the exterior degrees are $o(a)$ and to apply the character estimate. No lower bound on $L_{a+1}$ is needed for $p<a/200$, when the large-count terms are absent. It remains to supply the quantitative lower bound for $p\ge a/200$.

Let $h=s-u$ and remove the first two columns, writing
\[
       \eta=(2^h,1^u),\qquad
       \nu^-=(\nu_1-2,\ldots,\nu_h-2),\qquad p^-=p-|\eta|.
\]
Here zeros are suppressed. Since $|\eta|\le2s=o(a)$, we have $p^-\ge a/400$ eventually. The Specht dimensions satisfy
\[
                         f^{\nu^-}\ge f^\nu p^{-|\eta|}.             \tag{3}
\]
Indeed a standard tableau on $\nu$ is determined by the entries in the deleted boxes and the standardized tableau on the remaining translated diagram. The cost in log dimension is $O(s\log a)=o(a\log a)$.

Use [Batches, Sections 3–4](Batches.md) with the varying block sizes and level assignment of [Levels](Levels.md), on $\nu^-$ in place of $\nu$. The lower cutoff $a/200$ in Levels may here be $a/400$ since only a fixed positive fraction of $a$ was used. Stop before placing the final remaining shape. This supplies
\[
 \begin{gathered}
     W=\prod_i h_{d_i}[h_{k_i}],\qquad
     \rho\subseteq\nu^-,\qquad |\rho|<2a^{1-\epsilon/2},\\
     [s_{\nu^-}]\,s_\rho W
           \ \ge\ f^\nu\exp\{-C_\epsilon p\log\log a-o(a\log a)\}.
                                                                    \tag{4}
 \end{gathered}
\]
All batches have distinct pairs of level and size with $k_i\ge\lceil\log a\rceil$. At least one uses level $-1$, and the sum of their grades is at most $-c p^-/(4\lceil\log a\rceil)$ with a fixed $c>0$, by Section 2 of Levels.

Restore the same columns to $\rho$, writing $\widehat\rho=\rho+\eta$ with zero padding. There is an exact identity
\[
                 [s_\nu]s_{\widehat\rho}W=[s_{\nu^-}]s_\rho W.    \tag{5}
\]
Indeed $\nu/\widehat\rho$ is precisely $\nu^-/\rho$ translated two columns to the right, with the final $u$ rows empty. These two skew Schur functions are equal. Pair either with $W$ in the Schur inner product.

## 3. Grade and completion

The first $h$ rows of $\widehat\rho$ form a partition $\tau$ with all row lengths at least two. Use (2) at three distinct levels $0,1,2$ of the type $h_2$ in $\mathcal A$. For the last $u$ rows use $u$ linear generators at levels $1,\ldots,u$. Include one more at level $u+1$ if (2) requires it. Pieri gives $s_{\widehat\rho}$ by adding the $u$ boxes as new rows after obtaining $s_\tau$. These types do not collide with any batch because all $k_i>2$ eventually. Their total grade is at most
\[
           \frac{u(u+1)}2+|\tau|+u+1
                   =\frac{u(u+1)}2+o(a/\log a).
\]
Here $|\tau|\le|\rho|+2s$. The negative batch contribution has magnitude at least a positive constant times $a/\log a$. The total grade is therefore at most $m-a-3$ eventually by (1). Thus in [Theorem, (2)](Theorem.md) the factor $Q$ supplies the remaining grade at $L_{a+1}$. The factor $\mathcal E-1$ is nonempty by the negative-level batches. Equations (4) and (5) yield the same lower bound on $L_{a+1}$ as in Range.

The upper bound on the many-site error is $f^\nu\exp(-\gamma_\epsilon a\log a/2)$ as in Section 4 of Theorem. Reduce $c_\epsilon$ so that $C_\epsilon c_\epsilon\le\gamma_\epsilon/4$. The error is then $o(1)L_{a+1}$ and the few-site bound is unchanged. This proves (1), including strictness in the indicated range. The empty, column and diagonal cases follow by the equalities in Theorem.

## 4. A family at the degree boundary

Let $t$ run over large positive integers and set
\[
 a=4t^4,\quad b=a+1,\quad m=a,\quad
 s=2t^3,\quad w=2t\lceil\sqrt{\log a}\rceil,\quad
              \nu=(w^s),\quad p=sw .
\]
Complete the first row to area $ab$. Then $s\asymp a^{3/4}$ and $p=a\lceil\sqrt{\log a}\rceil$. Since $u=0$, (1) gives strict comparison. Here the ordinary non-strict inequality at $m=a$ is also known in these drafts by elementary degree stability. To see a positive source, take a determinant of order $s+2$ on that many columns with power $w$, and on $(a-w)/2$ disjoint pairs of columns use the two-row determinant to power two. The second weight is $w+(a-w)=a$ and all columns have degree at most $w+2\le b$. Complete each column to degree $b$ with the first coordinate and symmetrize over columns as in [Range](Range.md). Thus $T>S>0$.

Taking instead $m=2a+w$ and two-row determinants of power four on all $a/2$ pairs gives the same strict positive-source comparison above the stability boundary. Both examples have height larger than $\sqrt m$ by a diverging factor.

