# A longer range for the difference

Use the notation of [Comparison](Comparison.md) with $p>0$. For every $b>a$ the following finite result holds:
\[
 \boxed{\ R\ge W,\quad J\le a-p-W=R-W+l\quad\Longrightarrow\quad
 T-S=[t^J]\,(1-t)P_{\rho'}(t)
      \left(\frac{1}{Q_{p+l}Q_{l+q}}-\frac{1}{Q_{p+l+q}Q_l}\right).\ } \tag{1}
\]
Consequently $T\ge S$ there, and $T>S$ precisely when $J\ge l+1$. The gap at $J=l+1$, when in range, is one. These assertions follow from the telescoping in [Comparison, Section 3](Comparison.md) once (1) is proved.

This extends the separate coefficient formulas by $l+1$ degrees for $R>W$. In this extra interval the two expressions for the individual multiplicities can each be incorrect. For instance take $a=8,b=9,\rho=(1),l=0,J=6$, giving $\lambda=(37,28,2,1^5)$. The separate predictions are $4,7$, while the actual multiplicities are $3,6$. The difference is three in either calculation.

## 1. Pairing nonmaximal terms

We refine the decomposition in [Comparison, Section 2](Comparison.md). Use $v$ for the loss in the number of colored sites, previously denoted by $t$, reserving $t$ now for the weight variable. Thus the number of colored sites is $E-v$ with $E=p+y$, where $y=l$ or $l+q$.

All deficits form a single column. A site with two deficit letters already contains a symmetric factor of degree at least two in the deficit alphabet and cannot contribute. For each $i\ge1$ specify the number of sites of each type $(i,0),(i,1)$, where the entries are small positive and deficit degrees. Let $r$ be the total number of these sites. In the three factors of the prefactor of [the mixed binary formula](../binary-holes/Comparison.md) specify the small positive crossing degree $i_P$, deficit crossing degree $i_Y$, and the common degree $d_0$ in the product using both alphabets. Define
\[
         u=i_Y+d_0+\#\{\text{sites of type }(i,1),\ i\ge1\}.
\]
This leaves $y-u$ pure deficit sites. Thus
\[
       v=p-r+u,\qquad H-v=
              \begin{cases}r+l+q-u & (S),\\ r+l-u & (T).\end{cases} \tag{2}
\]
The number of uncolored sites is always $R+v$. A term is absent if $y-u$ or $H-v$ is negative. If $u\le l$ both are nonnegative on both sides. If $u>l$ the source is absent.

We explain why these data allow pairing across the two lengths $y$. For a product of polynomial representations to have a column constituent, each factor has to contribute a column, by containment. The product of columns contributes to their summed column with coefficient one. This follows by the vertical Pieri rule, and is valid in the required alphabet of size $y$. Thus all the deficit extractions can be performed separately. In particular the $y-u$ pure deficit sites give $\operatorname{Sym}^{y-u}U_{f+1}$. For a group of $m$ sites of type $(i,0)$ or $(i,1)$, $i\ge1$, put $B_{i,j}=U_{f-i+j}\otimes\operatorname{Sym}^i P$. Its contribution is $\bigwedge^m B_{i,0}$ or $\operatorname{Sym}^m B_{i,1}$ respectively, by exterior Cauchy for the column. Here $P$ denotes the small positive alphabet. Decompose these factors by the ordinary or exterior Cauchy identity. The resulting binary factors are of the form
\[
                             \mathbf S_\kappa U_{f-i+j},
                         \qquad |\kappa|=m.                         \tag{3}
\]
The required $s_\rho(P)$ extraction is now independent of $y$ and $f$, with fixed integer coefficients on this list of choices. The binary prefactor left over from the two crossing groups is also independent of $f$ and $y$ with weights at most $i_P+i_Y$. Signs agree between corresponding terms. All factors in (3) are defined, since $i\le p$ and $m\le p-i+1$ by the total degree in $P$, and $a-p\ge R\ge W\ge1$.

## 2. A lower bound on the displacement

Relative to the largest weight $M$ of [Comparison, (3)](Comparison.md), the above product starts at a displacement in powers of $t=z^{-2}$ of at least
\[
                   v(R-W)+\binom v2 +u .                           \tag{4}
\]
The starting exponents are identical for paired terms. To see this first take the formal highest possible binary weight $i_P+i_Y$ for the prefactor, leaving its actual normalized character as a polynomial of nonnegative powers. The starting exponent including all other factors is then
\[
            vR+\binom v2-i_P-n(\rho')+\sum_{\kappa} n(\kappa).
\]
Indeed this is half the loss from the maximum in [Comparison](Comparison.md), now retaining every binary Schur correction in (3). Neither this exponent nor the normalized prefactor depends on the side.

The type $(1,0)$ term of (3) already supplies $n(\delta')$ in the notation of Comparison. To bound $i_P+n(\rho')-n(\delta')$ use the same horizontal strips for the other groups. A site $(i,0)$ with $i\ge2$ costs at most $W(i-1)$. A site $(i,1)$ with $i\ge1$ costs at most $i(w-1)\le Wi-1$. The prefactor costs at most $w i_P+(w-1)d_0$. Its contribution to $v$ is $i_P+i_Y+2d_0$, and
\[
                w i_P+(w-1)d_0
                     \le W(i_P+i_Y+2d_0)-(i_Y+d_0).
\]
The total bound is therefore $Wv-u$, proving (4). In particular all displacements are nonnegative under $R\ge W$.

## 3. Cancellation before the first different numerator

Work through degree $J\le a-p-W<a-p$. The normalized numerator factors of (3) start no earlier than
\[
                     f-i+j+2-\ell(\kappa)\ \ge\ a-p
\]
by the bound on $m$. Their remaining hook denominators are common to corresponding terms. The symmetric pure deficit numerator starts at $f+2\ge a+1$. The uncolored exterior numerator is
\[
                        \prod_{j=1}^{H-v}(1-t^{R+v+j}).
\]
On paired terms the target is shorter by $q$ factors. The first additional source factor starts at $R+v+(H_T-v)+1=a+1$. Thus the two numerators agree through the full range under consideration.

Put $d=l-u$. When $d\ge0$ the only unequal factors left in the paired contributions are the denominator products
\[
      \frac{1}{Q_{r+d}Q_{d+q}}\quad(T),\qquad
      \frac{1}{Q_{r+d+q}Q_d}\quad(S).
\]
Their difference starts at degree at least $d+1$ by the same telescoping as in Comparison. This includes $r=0$, where it vanishes. When $d<0$ we use only the trivial bound of degree zero on the normalized remaining polynomial or series, since only the target can contribute. In either case the difference for that choice of data starts at least at
\[
              v(R-W)+\binom v2+u+\max(0,l-u+1).
\]
For $v\ge1$ this is at least $R-W+l+1$, above the claimed range. Only $v=0$ remains. Its common uncolored numerator differs from one first at degree at least $R+1$, and the denominator difference starts in degree $l+1$. Their product correction cannot contribute through $R-W+l$. The binary Weyl difference multiplies by $1-t$ and cannot decrease any starting degree. This proves (1).

