# Pairing the higher corrections with a missing row

Local research draft, 15 December 2026. Use [the finite edge notation](../finite-edge/Comparison.md) for $2\le a<b$ with $p>0$. In particular $q=b-a$, $l$ is the number of zero rows after padding, $\rho$ consists of the positive parts of $(\lambda_i-1)_{i\ge3}$, and
\[
  p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\quad W=\max(w,2w-3),
     \qquad J=\lambda_2-1-\binom R2-n(\rho').
\]
Here $n(\rho')=\sum_i\binom{\rho_i}{2}$. Put $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. There is no asymptotic assumption.

**Proposition.** Suppose $R\ge W$, $J\le a-p-1$ and at least one of
\[
                     l\ge1,\qquad R\ge w+W-2
\]
holds. Then $T\ge S$, with strict inequality exactly when $J\ge l+1$. More precisely, the leading gap in [the paired calculation](../finite-edge/Gap.md) is a lower bound through this interval. If $l=0$ and $R<w+W-2$ the [first correction bound](../edge-correction/Correction.md) still applies in its own range.

## 1. Which terms can occur?

Use $t=z^{-2}$ and the paired expansion of [Gap](../finite-edge/Gap.md). The raw contributions are indexed by small positive sites, the pure deficit sites and the three prefactor degrees. Keep the notation $v$ for the loss of colored sites and $u$ for the number of deficit units outside the pure deficit sites. The common exterior numerator can be dropped in the difference through $J=R+l-1$ by [Correction, Section 2](../edge-correction/Correction.md). No other numerator intervenes. Put
\[
       G_{r,d}=\frac1{Q_{r+d}Q_{d+q}}-
                    \frac1{Q_{r+d+q}Q_d},\qquad
          Q_j=\prod_{i=1}^j(1-t^i),
\]
using $1/Q_j=0$ for $j<0$. Here $r$ is the number of sites using positive colors and $d=l-u$. For $d\ge0$ the difference starts at degree at least $d+1$. For $d<0$ the trivial bound zero on the starting degree is enough.

We sharpen the loss bound by including each individual type. With $i_P,i_Y,d_0$ the two crossing degrees and the common small contraction degree as in Gap, the first possible degree of the difference at that choice of data is at least
\[
                 l+1+\binom v2+\sum \text{costs}.                 \tag{1}
\]
The costs per occurrence are
\[
\begin{array}{c|c}
 \text{unit or site}&\text{cost}\\ \hline
 i_P & R-w\\
 i_Y & R-1\\
 d_0 & 2R-w\\
 (i,0),\quad i\ge2 & (i-1)R-iw+i(i+1)/2\\
 (i,1),\quad i\ge1 & iR-iw+i(i+1)/2-1 .
\end{array}                                                       \tag{2}
\]
To check this, reserve $l+1-u$ for the starting degree of $G$, valid even when negative. The displacement before this reserve is $vR+\binom v2-i_P-n(\rho')+\sum_\kappa n(\kappa)$ as in Gap. Keep the $\kappa=\delta'$ term from the positive singleton group. Its loss is at most $w-1$ per positive prefactor box and $iw-i(i+1)/2$ per horizontal strip of length $i$, since the columns are distinct. The costs follow by subtracting these bounds, $i_P$ and $u$ from $vR$. The contributions to $v$ are respectively $1,1,2,i-1,i$. All costs are nonnegative under $R\ge W$.

For (1) to be at most $R+l-1$, the total cost including $\binom v2$ must be at most $R-2$. If $R=1$ there are no such contributions and the claim follows. In general this excludes the $i_Y,d_0$ terms, and all $(i,1)$ sites with $i\ge2$, since their cost is at least $R-1$ by the same horizontal strip bound. The only signed factors left come from the positive crossing. Call each such unit and each site of type $(1,1)$ a marked unit in this proof. Both cost $R-w$ and use one loss. Every additional site of type $(i,0)$ with $i\ge2$ costs at least $(i-1)(R-W)$.

## 2. Two marked units

When at least two marked units occur we have $v\ge2$ and the cost test requires
\[
                  2(R-w)+\binom v2\le R-2 .
\]
Since $R\ge2w-3$, this forces $v=2$, $R=2w-3$ and $w\ge3$. The only possible degree is $J=R+l-1$. The remaining positive sites are all singletons. The two deleted boxes of $\rho$ must each lie in column $w$ for the loss to be maximal, so either no contribution is possible or there are at least two rows of length $w$. In that case their deletion gives a unique partition $\delta$ and a vertical pair in $\rho/\delta$. In particular $p\ge2w$.

At two crossing units, the top component in the binary weight of the degree-two exterior prefactor gives $\bigwedge^2 P$ on the small positive alphabet $P$. The vertical pair occurs once, with positive sign. With one crossing and one $(1,1)$ site the top component is $P\otimes P$ with negative sign, again giving the vertical pair once. Two $(1,1)$ sites give a symmetric square at the maximum binary weight and cannot supply this vertical pair. Indeed the column extraction on the deficit letters gives $\operatorname{Sym}^2(U_f\otimes P)$ and its top weight space is $\operatorname{Sym}^2 P$. A lower binary weight costs at least one more degree and is excluded.

The first two contributions have starting coefficients one before the signs. Their denominator differences are $G_{p-2,l}$ and $G_{p-1,l-1}$. At $l\ge1$ these start at $l+1,l$ respectively with coefficient one. At $l=0$ the latter starts at zero with coefficient one. Their displacements differ by one in the opposite direction since the first uses one more crossing unit. The singleton hook factors and Weyl factor have constant term one. Hence these opposite contributions cancel at the only possible degree.

## 3. One marked unit

Fix every unmarked positive site group and leave exactly one marked unit. The choices are a single crossing or a single $(1,1)$ site. If the other groups use $r$ sites, the two choices have respectively $r$ and $r+1$ positive sites, with $u=0,1$. Both consume one positive letter, so the extra small factor is the same $P$. Both have the same $v$ and the formal displacements differ by one, greater at the $(1,1)$ site. After all positive Schur decompositions, the unmarked factors contribute common nonnegative series up to the degree under consideration. After taking the binary Weyl difference the remaining bracket is
\[
                         tG_{r+1,l-1}-(1-t^2)G_{r,l}.             \tag{3}
\]
The crossing contributes $-(1+t)$ before the Weyl factor and the site contributes $1/(1-t)$. The common displacement is nonnegative by [Gap, (4)](../finite-edge/Gap.md).

At $l\ge1$ expression (3) is coefficientwise nonnegative. Pair the telescoping steps as in [Correction, Section 4](../edge-correction/Correction.md), now with $p$ in that calculation equal to $r+1$. For each joint step indexed by $j\ge0$ put $i=l+1+j$, $s=l+r+q-j$, $L=r+q-1-2j$. We have $i\ge2$, $L\ge1$, $s\ge L+1$. After taking out $t^{l+1+j}$ and using denominator $Q_i Q_s$, the numerator is
\[
       (1-t^i)(1-t^{L+1})-(1-t^2)(1-t^L)
         =(t^2-t^i)(1-t^{L+1})+(1-t^2)t^L(1-t).
\]
The first summand vanishes if $i=2$. Otherwise cancel the factors of degrees $i-2,L+1$ against the respective denominator products. In the second summand cancel degrees two and one against those products. Any extra step of the first series is nonnegative. This proves (3) in the stated range.

At $l=0$ we instead assume $R\ge w+W-2$. For $v\ge2$ with exactly one marked unit, (1) requires
\[
                  (R-w)+(R-W)+1\le R-2,
\]
which contradicts this hypothesis. Thus only $v=1$ needs pairing. Use [the entire first correction](../edge-correction/Correction.md) at that level, including the unmarked horizontal pairs. Its contribution is nonnegative through $J=R-1$. Indeed the argument there for the sign of that coefficient requires only $J\le R-1$ and $R\ge W$. The other restriction in that result was used to exclude all higher levels.

## 4. Unmarked terms and strictness

Every unmarked term remaining after this procedure has $u=0$ and no prefactor, with genuine positive groups. Its signed difference supplies $(1-t)G_{r,l}$, a nonnegative series. Principal specialization of the other factors, with numerator effects absent through the required range, has nonnegative coefficients as well. This gives the stated lower bound. The leading term is positive in all degrees at least $l+1$ by the hook of length one in $\rho'$. Equation (1) rules out every term below this degree. The result follows.

