# Two long rows with an odd common lower row

Local research draft, 15 December 2026. Continue with $r=2$, $l=0$, $b=a+q$ at fixed $q\ge1$, and the binary notation of [Binary](Binary.md). For odd $1\le c\le a$ we prove $T\ge S$ eventually without any condition on the proportions of the first two rows.

The source counts $U_Z$ in $\bigwedge^a U_{a+q-c}$. This vanishes if $c>q+1$. At $c=1$, division by the Vandermonde identifies it with $\operatorname{Sym}^a U_q$. In the target the total deficit is $q$ and there are only $a$ basis monomials in the degree $a-1$ binary space at zero deficit. Thus exactly $q$ sites have one deficit unit each. No multiples of the contraction equations can occur since at deficit degree $q-1$ the exterior space is zero. By exterior Cauchy the desired deficit type $(1^q)$ gives $\operatorname{Sym}^q U_a$ on the occupied sites, with a full exterior power on the others, trivial on $SL_2$. This gives equality by the binary rectangle symmetry.

It remains to fix odd $3\le c\le q+1$. Set
\[
        d=a-c,\quad H=q-c+1,\quad P=qc,\quad
            u=(q-1)(c-1),\qquad D=u+P .
\]
Here $D\ge8$. The source dimension is $\binom{a+H}H=O(a^H)$ and $S=0$ for $Z>Ha$ by taking the top $a$ weights in the exterior power. We will show that for all $0\le Z\le Ha$ of the required parity,
\[
                                T\ \gg\ (Z+1)a^{D-3}.              \tag{1}
\]
Constants may depend on $q,c$. Since $D-3>H$ this suffices.

## 1. The leading contribution and losses

Before imposing the contraction equations, use the summand of the exterior power with $P$ sites at deficit one and all others at zero. The deficit highest weight $(c^q)$ gives the binary representation
\[
                   \bigwedge^u U_d\otimes \mathbf S_{(q^c)}U_{d+1}
\]
by exterior Cauchy and complementing $\bigwedge^{b-P}U_d$ inside dimension $d+1$, using self-duality on $SL_2$. Its parity is $Z\bmod 2$ since the total binary degree is fixed and the determinant twists are even in degree.

The contraction ideal at this deficit is an image of the space at total deficit $P-1$ times the relation space, as in [Binary, Section 2](Binary.md), now for the sign action. For any profile with $m\le P-1$ positive-deficit sites, the unoccupied exterior power has complement $u-(P-m)$, or vanishes if this is negative. Even ignoring all deficit conditions beyond the profile, one can embed the resulting binary representation, up to bounded multiplicities, in a tensor product of
\[
                         m+u-(P-m)\le D-2
\]
binary factors of degrees $a+O(1)$ times $U_1$. Here the deficit degrees and the number of profiles are bounded. For $k\ge2$ binary factors the multiplicity of any one type is $O(a^{k-2})$ by successive Clebsch–Gordan, counting the $k-2$ free intermediate weights. At $k=0,1$ it is bounded, and tensoring by $U_1$ costs at most a factor of two on the maximum. Hence all losses are $O(a^{D-4})$.

## 2. Permutations of the factors

Expand the leading character by Schur–Weyl duality on $u$ and $P$ factors. The identity term has a fixed strictly positive coefficient $f^{(q^c)}/(u!P!)$, with $f$ the symmetric group dimension, and character
\[
                              U_d^{\otimes u}\otimes U_{d+1}^{\otimes P}.
\]
A term with $k$ cycles is a product of $k$ strings of weights from $-lf$ to $lf$ at step $2l$ for cycles of length $l$ acting on $U_f$. In a symmetric weight list $A$ the extracted multiplicity is $A(Z)-A(Z+2)$. We bound these differences for the other terms, allowing virtual characters.

If $k\le D-3$, each weight coefficient is $O(a^{k-1})$ by fixing all exponents but one. If $k=D-2$, there is at least one singleton cycle. Taking a difference of step two leaves just the two endpoints of that string with signs, so the bound is $O(a^{k-2})$. If $k=D-1$ there are at least two singletons. Taking two successive differences gives $O(a^{k-3})$ by the same argument. Since $A(Z)-A(Z+2)$ changes sign on replacing $Z$ by $-Z-2$, telescoping second differences gives $O((Z+1)a^{D-4})$ for the first difference. In every case the error is negligible compared with (1).

## 3. A uniform lower bound for the identity

Write $f_i$ for the $D$ degrees in that tensor product. For the weight $w_{D-1}$ after multiplying the first $D-1$ factors, use every integer of the required parity in
\[
      [\max(f_D,Z),\ \max(f_D,Z)+\tfrac12\min(f_D,Z)] .
\]
Also allow the full interval up to $f_D+Z$ if $Z\le 3$. All such weights yield $U_Z$ upon tensoring by $U_{f_D}$. There are at least a fixed multiple of $Z+1$ choices for large $a$, since $Z\le Ha$ with fixed $H$. The small cases use the parity condition, including $w_{D-1}=f_D$ at $Z=0$.

For each choice interpolate linearly between $w_1=f_1$ and $w_{D-1}$ at the integer indices. Successive differences of the interpolants are bounded in absolute value by $(1-\delta)a$ for some $\delta>0$, since $\max(1,H)+1/2<D-1$. Each interpolant is at least $a-O(1)$. Thus the triangle inequalities between two successive values and $f_i$ have slack at least a fixed positive multiple of $a$. At each of the $D-3$ intermediate positions independently choose an integer of the required parity in a sufficiently small fixed multiple of $a$ on both sides of the interpolant. The triangle inequalities persist, so every choice gives a distinct Clebsch–Gordan path. This proves a lower bound by a positive multiple of $(Z+1)a^{D-3}$. Combining with the preceding errors proves (1).
