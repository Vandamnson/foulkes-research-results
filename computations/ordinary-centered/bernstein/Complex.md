# A Koszul complex for the one-column transfer

Research draft, 14 December 2026. Work over $\mathbb C$. The calculation gives an exact complex and restrictions on its low-degree maps. It does not establish positivity of the ordinary Foulkes difference.

Fix $b\ge 2$, write $a=b-1$, and take a space $X$ of dimension $n=b-1$. Every source type has length at most $n$ by Pieri. We study
\[
 S=\operatorname{Sym}^{b-1}(\operatorname{Sym}^b X),\qquad
 T=\operatorname{Sym}^{b}(\operatorname{Sym}^{b-1}X).
\]
The one-column transfer $M:S\to T$ sends a product of $b-1$ pure powers $x_j^b$ to the product in the symmetric algebra of $\operatorname{Sym}^{b-1}X$ of the $b-1$ powers $x_j^{b-1}$ and the *single* further factor $\prod_{j=1}^{b-1}x_j$. This defines a linear map by polarization. The canonical map uses $b$ transversals.

## 1. One extra letter

Use $Y=\mathbb C z\oplus X$, with the first coordinate numbered zero. Write
\[
 H=\operatorname{Sym}^b Y=\bigoplus_{t=0}^b H_t,\qquad
 H_t=z^t\operatorname{Sym}^{b-t} X,\qquad
 A=H_0,\quad B=H_1,\quad Q=H/H_{\ge2}=A\oplus B.
\]
The abelian Lie algebra $\mathfrak n=\operatorname{Hom}(X,\mathbb Cz)$ acts by the commuting operators $N_j=E_{0j}=z\partial_{x_j}$. In $Q$ they send $A$ to $B$ and kill $B$. For any module $L$ here the cochain differential on $L\otimes z^{-i}\bigwedge^i X$ is $N=\sum_j N_j\otimes z^{-1}\epsilon_j$, where $\epsilon_j$ wedges on the left by $x_j$. Subscripts on a cochain module will indicate total $z$-weight, **including** the $-i$ from this exterior factor.

Form the double complex
\[
 C^{v,i}=\left(\operatorname{Sym}^{b-v}Q\otimes\bigwedge^v H
              \otimes z^{-i}\bigwedge^i X\right)_b,\qquad
 0\le v\le b,\quad 0\le i\le n.
\]
The Koszul differential $K$ projects one exterior factor $H$ to $Q$ and multiplies it into the symmetric power, with the usual alternating signs. The projection is $\mathfrak n$-linear, so $KN=NK$. With degree $d=v-i$ use the total differential $D=K+(-1)^v N$ of degree $-1$.

**Exactness.** Taking $K$ first leaves only $\bigwedge^b H_{\ge2}$ in exterior degree $b$, tensored with the cochain factor. Indeed split $H$ into the kernel of projection and a copy of $Q$ as vector spaces respecting $z$-weight. The Koszul complex for $Q$ has just the constants in homology. The remaining part has weight at least $2b-i>b$, hence does not occur. This proves exactness of the bounded total complex.

## 2. The vertical calculation

Here is a direct proof of the required special case of the parabolic cohomology formula. On $\mathbf S_\gamma Y$ at total weight $p$, the cohomology in degree $i$ vanishes unless
\[
                         \gamma_{i+1}=p+i.                         \tag{1}
\]
Pad $\gamma$ to $n+1$ parts. In case (1) the cohomology, with the $z^p$ factor suppressed, is a single copy of $\mathbf S_\delta X$ for
\[
               \delta=(\gamma_1+1,\ldots,\gamma_i+1,
                         \gamma_{i+2},\ldots,\gamma_{n+1}).
\]

Use the unitary inner product so that $E_{jk}^*=E_{kj}$, and let $\iota_k=\epsilon_k^*$. The Laplacian is
\[
 NN^*+N^*N=\sum_{j=1}^n E_{j0}E_{0j}
          +iE_{00}-\sum_{j,k=1}^n E_{kj}\otimes\epsilon_j\iota_k.
\]
The operator $\sum_{j,k} E_{jk}E_{kj}$ in dimension $m$ acts on highest weight $\alpha$ by
$c_m(\alpha)=\sum_j\alpha_j(\alpha_j+m+1-2j)$, by commuting the raising operators to the right on the highest vector. Expanding this operator for $Y$ and for the diagonal $X$ action, and using $E_{00}=p+i$ and $c_n(1^i)=i(n+1-i)$, twice the Laplacian on an $X$ type $\delta$ is
\[
 c_{n+1}(\gamma)-c_n(\delta)+|\gamma|-p^2-(n+1)p
             = c_{n+1}(\gamma)-c_{n+1}((p,\delta)).
\]
The last expression uses the same polynomial evaluated on a tuple.

By branching and exterior Pieri, $\delta_j=\mu_j+e_j$ where $\gamma_{j+1}\le\mu_j\le\gamma_j$, $e_j\in\{0,1\}$ and $\sum e_j=i$. Thus $\delta_j+n-j$ lies between the $j$th and $(j+1)$st entries of the strictly decreasing tuple $G=\gamma+(n,\ldots,0)$. The decreasing rearrangement of
\[
                     (p+n,\delta_1+n-1,\ldots,\delta_n)
\]
is majorized by $G$. The upper bounds give each partial sum that omits $p+n$, and the lower bounds on its complement give each that includes it. Total sums agree. Equality of the Casimirs is equality of sums of squares of these shifted entries, hence requires equality of the rearranged tuples by strict convexity. If $p+n$ removes entry $j+1$ of $G$, the first $j$ vertical additions are forced and the rest forbidden, so $j=i$. Conversely in (1) the indicated $\delta$ does occur with a unique branching choice. The Laplacian vanishes there. Its kernel computes cohomology by elementary orthogonal decomposition. This proves the formula.

## 3. The two edge terms

In column $v=0$ only $i=0$ can occur, with all $b$ symmetric factors in $B$. Suppress the common $z^b$ to get $T$.

Filter each other column by *at least* $u$ symmetric factors in $B$. On the associated graded the only vertical action is on $\bigwedge^v H$. Its summands $\mathbf S_\gamma Y$ have length at most $v$ by Pieri. In (1) take $p=b-u\ge v$. Therefore $i\le v-1$. All vertical cohomology in columns $v>0$ has $d\ge1$. At $v=1$ only $u=i=0$ survives and the resulting module is $S$.

For an explicit invariant representative of $F\in S$ take
\[
             z^b\exp\left(-\sum_j (x_j/z)\,N_j^{\rm sym}\right)F.       \tag{2}
\]
Here $x_j,z$ in the exponential and prefactor belong to the one $H$ factor. The superscript denotes action on the symmetric factors of $Q$. At most $b-1$ derivatives act, so the expression is polynomial, and differentiating gives $N=0$. Its $u=0$ component is $z^b F$. Under $K$ only the term of order $b-1$ survives. On pure powers this gives precisely $(-b)^{b-1}M$ under the indicated identifications.

Taking vertical cohomology first, the maps on page $r$ go from $(v,i)$ to $(v-r,i-r+1)$, by $r$ horizontal steps and $r-1$ inverse vertical steps. The page-one map $S\to T$ is (2) followed by $K$. Since the total complex is exact, $\ker M$ has a filtration by the images reaching $(1,0)$ from $(v,v-2)$ for $v\ge2$. More precisely these are successive boundary subspaces modulo previously received boundaries. Similarly $\operatorname{coker}M$ is exhausted by the maps reaching $(0,0)$ from $(v,v-1)$ for $v\ge2$. These two filtrations need a comparison to establish the ordinary conjecture.

## 4. Cancellation of the first possible incoming map

For $b\ge4$, column two has zero degree-zero vertical cohomology, even after discarding terms with $u\ge2$. The only possible leading term has $u=0$ and $\gamma=(b,b)$ by (1). This summand of $H\otimes H$ occurs only in $\bigwedge^2H$ for $b$ odd, as is seen from the power of the two-slot minor. Its harmonic vectors at $p=b$ are
\[
 F\big(z_1x^{(2)}-z_2x^{(1)}\big),\qquad F\in\operatorname{Sym}^b X
\]
in slot notation. This copy of $A$ is tensored with $\operatorname{Sym}^{b-2} A$.

The first obstruction is the differential from the $u=0$ part to vertical cohomology at $u=1$. The $\mathbf S_{(b,b)}Y$ summand is preserved by the differential. By (1) its receiving cohomology is $\operatorname{Sym}^{b+1}X$. The induced map from $\operatorname{Sym}^b X\otimes X$ onto it is ordinary multiplication up to a nonzero scalar. Indeed the cochain represented by the minor to the power $b$ in direction $x_1$, tensored with $x_1$, is closed and has nonzero cohomology class. There are no boundaries to it inside this summand since $z$-degree $b-1$ has $x_1$-degree at most $b$ by branching.

Consequently the obstruction, up to scalar, separates one of the $b-2$ symmetric donors and transfers one of its letters into the extra $A$ factor just displayed. The target keeps the separated donor distinguished in $B$. If this transfer vanishes it vanishes for every donor by symmetry. On two slots of degrees $(b,b)$ the kernel of a one-letter transfer is precisely type $(b,b)$, by the two-slot $\mathfrak{sl}_2$ strings or the two-variable Cauchy formula. In this type the transposition acts by $(-1)^b=-1$. A vector in the kernel would thus be skew under every swap of the extra factor with a donor. Conjugating such swaps makes it skew under a donor-donor transposition as well. There are at least two donors, so symmetry forces zero. The $u=1$ part has no independent invariants by (1). This proves the cancellation.

In particular the first possible source of an incoming boundary for $\ker M$ is $v=3$.

## 5. What a bounded filtration actually detects

Write $C_{\le q}$ for the quotient by all summands with $u>q$, a subcomplex because both differentials can only increase $u$. For $0\le q<b$ there is a well-defined map $S\to H_1(C_{\le q})$ from (2), since the target term is discarded. Every vector in $\ker M$ maps to zero by exactness of the full complex. Its $u=0$ leading term in vertical cohomology still identifies the column-one entry with $S$.

Thus $\ker M$ is a submodule of the kernel of this edge map. That larger kernel has a filtration whose factors are subquotients of
\[
 \bigoplus_{0\le u\le\min(q,b-v)}
 \operatorname{Sym}^{b-v-u}A\otimes\operatorname{Sym}^{u}(\operatorname{Sym}^{b-1}X)
 \otimes
 \bigoplus_{\substack{\gamma\vdash vb\\\gamma_{v-1}=b-u+v-2}}
  \left(\mathbf S_{\delta}X\right)^{\oplus [s_\gamma]e_v[h_b]},       \tag{3}
\]
one such bound for each $v\ge2$, where $\delta$ is given by (1) for $i=v-2$. Indeed these are the possible terms on taking the $u$ filtration in each vertical column, before allowing any subsequent cancellations. The size inequality
\[
                        (v-1)(v-2-q)\le b
\]
follows by summing the first $v-1$ parts. At $q=1$ the bound uses only $v\ge3$ by Section 4.

This calculation by itself does **not** say that the incoming maps in the full complex have bounded $v$. It bounds a space containing the kernel. In fact at $q=0$ and $b$ odd the single $v=2$ map already covers $S$. The minor formula of Section 4 projected by $K$ at $u=0$ multiplies its $A$ factor into $\operatorname{Sym}^{b-2}A$ up to a nonzero scalar. The truncation can forget decisive obstructions to lifting.

## 6. Character identity

Use the row-removal operator $B_p^\perp$ on a Schur function $s_\gamma$ in the range $p>0$. If (1) holds, set $B_p^\perp s_\gamma=(-1)^i s_\delta$, otherwise set it to zero. Equivalently this is $[z^p]\prod_{x\in X}(1-x/z)s_\gamma(X+z)$ by first-row alternation or Section 2. Set
\[
 K_{b,j}=\sum_{\substack{u+v=j\\v\ge1}}(-1)^{v-1}
 h_u[h_{b-1}]\,B_{b-u}^\perp e_v[h_b].
\]
Then $K_{b,1}=1$ and in $b-1$ variables
\[
 \boxed{\displaystyle
 h_b[h_{b-1}]-h_{b-1}[h_b]=\sum_{j=2}^b h_{b-j}[h_b] K_{b,j}.}        \tag{4}
\]
For length at most $b-1$ this follows from the Euler characteristic of the exact complex. In stable symmetric functions one projects the left side to lengths at most $b-1$. Indeed all terms on the right have length at most $b-1$ by Pieri. The discarded length-$b$ part of $h_b[h_{b-1}]$ is positive and equals
\[
               \sum_{\ell(\rho)\le b}[s_\rho]e_b[h_{b-2}]\,s_{\rho+(1^b)}.
\]
To see this in $b$ slot variables, every highest weight polynomial of length $b$ on the square matrix of slots vanishes on matrices of rank less than $b$ and is divisible by the determinant. Equivalently use Cauchy and the determinant twist on both factors. After division the remaining slot degrees are $b-2$ and permutation symmetry changes to alternation. Multiplication back by the determinant is inverse.

The script [adjacent.py](adjacent.py) verifies (4) by exact cycle calculations on the indicated lengths through $b=6$. The [record](adjacent.txt) also gives sign failures for the proposed sign $(-1)^{b-j}$ of $K_{b,j}$, for instance coefficient $+1$ at $(18,14)$ for $b=8,j=5$. A termwise proof using that sign rule would fail.
