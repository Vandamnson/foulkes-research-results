# A negative source shift and a fixed gap

Use [the notation of the comparison](Proof.md#2-choosing-the-reference). In this note $g\ge l+1\ge2$ is fixed, $f=t+g\ge3$, $s=g-l\ge1$ and both $p/a$ and $b/a$ tend to one. The old core can have just one letter. We work directly with core complements to avoid any auxiliary dimension factor.

## 1. The source moment

Assume first that every distance inequality is strict. Write $\mathcal I$ for the sizes of parity $p$ from zero through $k$. The commuting representations on the initial rows are
$$
       R_{\rm old}=\bigoplus_{i\in\mathcal I}
            \operatorname{Sym}^{i-l}\mathbb C^t\otimes\bigwedge^i U,\qquad
       R_{\rm new}=\bigoplus_{i\in\mathcal I}
            \operatorname{Sym}^{i+s}\mathbb C^f\otimes\bigwedge^i U ,
$$
omitting negative degrees. Write $P_{0i},P_i$ for the respective core dimensions, zero if absent. Positive source and [containment and the moment correspondence](../moment-padding/Padding.md#5-passage-to-highest-weights) give a unit vector in $R_{\rm old}$ with limiting moments $\lim\mu_t/a,\tau$, choosing eigenbases. Indeed an actual constituent before dropping the equations must use $a+o(a)$ of these commuting sites. The other factors have total old core and initial row degrees $o(a)$, so by Littlewood–Richardson containment the labels on those commuting sites differ in just $o(a)$ boxes. This argument involves only polynomial representations, including core degree zero.

Here is the padding step. In each occupied summand, multiply by a new core variable and normalize to be isometric. This preserves every row density, preserves the old core moment and adds a core entry equal to the mass of that summand. Off-diagonal entries against the new variable vanish since every monomial has exactly one new letter. Do this $l$ times with successive new variables. It realizes a unit vector at shift **zero** in dimension $t+l\ge2$, with $l$ extra unit entries in the total core moment. It keeps the same row support ranks. Continue to dimension $f-1$, using $g-1$ such steps in all. This constructs a vector for the moment argument only. There is no asserted map into an intermediate space of harmonic solutions.

For each occupied size keep its full row density on its support. At the last step old core degrees are $i+s-1$. For even parity the empty summand has zero mass because $l>0$, and every occupied degree at this step is at least two. For odd parity a linear block is possible, but a higher block occurs since the mean row size $\sum\tau_i>l\ge1$. The current core moment is positive definite by $\bar\delta_1<1$ and the new unit entries. Thus [padding from degree two](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) or [padding with a linear block](../adjacent-window/Linear.md#1-statement) gives the full padded moments with only the common scalar infinitesimal stabilizer on the separate row supports. In particular on returning to the exterior action of $U$ the connected stabilizer has scalar core. The desired core spectrum is exactly the limit of $\mu_f/a$ by (1).

## 2. Regularity and symmetries

All multiplicity differences needed here dominate those at the shift-one target with a shift-zero source in dimension $f-1$. Indeed
$$
                P_i-P_{0i}\ge
          D_i:=\binom{f+i}{i+1}-\binom{f+i-2}{i},\qquad i\ge0.              \tag{F1}
$$
The target degree is at least $i+1$ and the old degree at most $i$ in at most $f-1$ letters. This bounds the dimension transverse to the occupied core support. Isometric padding preserved the support ranks even at the last step, since it preserved the row density.

Apply [the negative subset argument](../odd-support/Geometry.md#2-retaining-the-row-supports) from the scalar-core conclusion. It uses $s>0$ and the strict inequalities for all opposite-parity sets, so the missing sectors of the original source cause no change. At even parity the [refined root estimate](../adjacent-window/Geometry.md#2-the-interior-with-few-extra-copies) charges at most five roots per negative nonempty set. There are at least $D_2\ge7$ transverse copies per such set, and $D_0=f-1>0$ if just the empty set is negative. At odd parity the [singleton refinement](../adjacent-window/Odd.md#2-regular-moments-for-the-strict-interior) charges at most three roots per negative singleton and five per larger negative set. There are at least $D_1\ge4,D_3\ge11$ respective transverse copies. Thus we have regularity for the full pair of moments.

The finite-order avoidance tests for [even](../adjacent-window/Geometry.md#3-finite-symmetries-in-small-dimension) and [odd sectors](../adjacent-window/Odd.md#3-exact-weights-and-estimates) apply as well. For a nonscalar core, the lower bounds on dimensions missed by any one eigenspace cannot decrease with the symmetric degree. Multiply all monomials by a fixed eigenletter to see this. For a scalar core and nonscalar row action the paired exterior eigenvectors give the same tests scaled by the larger core dimensions. The possible equality at $f=k=3$ in the odd test is covered there, and $f=3$ here forces $s=1$. For pairs of scalars the kernel is that of [the actual degree $s$](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials).

## 3. Free coordinates and the exact target

Let $N$ be the maximum free residual dimension at fixed residual site count and total initial row degree with the later types imposed. Remove all pure initial sites in taking this bound. Write $R,R_0$ for the dimensions of $R_{\rm new},R_{\rm old}$. Since the choices of exterior initial factors are bounded and a monomial on the commuting initial factors fixes the remaining degrees,
$$
                            S\le C N a^{R_0}.                           \tag{F2}
$$

At even parity and $s=1$ use [the simultaneous system with a cubic pair](../adjacent-window/Slice.md). Its target ranks are unchanged and all indicated old dimensions are upper bounds for the present ones. At $s\ge2$ use the [even normalization](../fixed-window/Even.md#1-the-interior) with the [quadratic endpoint](../fixed-window/Quadratic.md#5-equations-and-gains). In particular all old one-deficit entries with no row are absent. The target has at least $f$ such positions, and the other rank differences follow by (F1). The extra initial single if required is chosen directly on the target. At odd parity use [the triple construction](../odd-support/Lift.md) with the [shift-one checks](../adjacent-window/Odd.md#3-exact-weights-and-estimates). The first two single forms can be coprime with the first nonsingular for the directional test, in all degrees $s+1\ge2$. All other rank and copy inequalities hold by (F1) and the same target lower bounds. At untouched residual types use multiplication by a fixed monomial of degree $g$ inside each site. This always adds exactly the required degree.

We obtain $N$ vectors independent over the full initial polynomial field in a homogeneous representation of degree $o(a)$ in the appropriate leading module. For current site count $n$ and initial degree $x$, the current core degree $e$ satisfies
$$
             |\mu_f|-e=s(b-n)+|\gamma|-x .
$$
At even parity choose $x\equiv|\gamma|\pmod2$. At odd parity choose $|\gamma|-x\equiv b-n\pmod2$ by the two choices of exterior list. These give precisely the kernel congruences for $s$ since at odd parity $|\mu_f|-e-(s+1)(|\gamma|-x)$ is divisible by $2s$. Thus we use the actual site count $b$, even though the reference equals $b-l$.

Take the full polynomial piece of degree $\lfloor\epsilon a\rfloor$ in each retained sector for small fixed $\epsilon>0$. The [regular moment interpolation](../odd-support/Interpolation.md#1-a-statement-for-modules) gives
$$
                         T\ge c N a^{R-|\mathcal I|-f^2-k^2}.
$$
Its dimension and degree restrictions in the original statement enter via the regularity and finite symmetry tests, verified above as in the shift-one proof. At $f,k\ge3$ the gain follows already from (F1). For even and odd parity respectively,
$$
 \begin{aligned}
    D_0+\binom k2 D_2&>f^2+k^2+1+\lfloor k/2\rfloor,\\
    kD_1+\binom k3 D_3&>f^2+k^2+\lceil k/2\rceil.
 \end{aligned}
$$
Both start at $23>20$. For either expression the forward differences in $f$ exceed $2f+1$ by the binomial formulas, and in $k$ exceed $2k+2$ using $D_2\ge7,D_1\ge4,D_3\ge11$. Thus (F2) excludes a failure.

## 4. A tight set

Here $j\ge l+2\ge3$ and $t\ge2$ by [the shift bound](Proof.md#3-the-model-and-the-tight-inequalities). We give the matrix estimates directly to cover shifts on either side of the core dimension. Use $h=k-j$, $p'=p+j$ and $q=s+j-1\ge3$, with $f=t+g\ge4$. On the initial deficit rows $Z$ and initial excess rows $U$ the commuting singles in the target have core degrees $q,q+2$ respectively, with the second absent if $h=0$. Write $G,P,A,Q$ for the four target core dimensions in degrees $q-1,q,q+1,q+2$. Write $G_0,P_0,A_0,Q_0$ for the source dimensions with $g$ subtracted from both core dimension and degree, and $\nabla$ for target minus source. By (3), $q-g=j-l-1\ge1$.

Every old dimension is at most one third of its new counterpart. In the last step from $f-1$ to $f$ at new degree $u\ge2$ the ratio is $(f-1)u/((f+u-1)(f+u-2))\le1/3$, and all earlier steps are increasing. We have $j\le P_0,h\le Q_0$ by the same matrix containment as for (3). Let $\zeta,\nu$ be the two initial column lists at $p'$ and let $I,D$ be the full excess and deficit sizes there. Then $I+D=a+o(a)$. Positive definiteness of both occupied row labels and the core complement holds at the limit, with the row entries divided by $a$. By [the two-matrix containment argument](../fixed-window/Two.md#1-moving-to-the-two-matrices) we have their simultaneous moments on the source. Use the first $g-1$ isometric padding steps and [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) at the last step of old degrees $q-1,q+1$. This gives regularity at the target in the trace hyperplane.

For finite-order avoidance use the $j$-plane on the first matrix. At $q\ge4$ the [two-letter bound](../fixed-window/Quadratic.md#4-finite-symmetries) gives codimension at least $B_4>f^2-f$ since $0<j<P$. At $q=3$ we must have $g=2$ as $q-g\ge1$. Thus $3\le j\le f-2$ and $f\ge5$. At a nonscalar transformation the plane locus has codimension at least
$$
      j\left(\binom{f-1}2+f-j+1\right)>f^2-f .
$$
This is the same eigenspace estimate as in the cited cubic calculation. The left side increases from $j=3$ on this interval, and the bound at three follows immediately. A scalar core leaves just the kernel by full row ranks.

Use the maximum $N$ on the free residual after recording the exterior empty count $p_0$ and removing the two single matrices. Keep the pure pairs in the residual. As for (F2), $S\le C N a^{jP_0+hQ_0}$. Apply [the two-matrix chart](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) modulo the full empty list. The derivative pivot on the first pair of rows works also at $q=3$ by [the cyclic cubic choice](../fixed-window/Two.md#2-keeping-the-pure-deficit-pairs-separate). The copy conditions are
$$
     \nabla P\ge j,\quad \nabla Q\ge h,\quad
       \binom j2\nabla G\ge jf+1,\quad j\nabla G,\ j\nabla A\ge f,\quad
                  \binom j2\nabla P\ge j,\quad j\nabla P\ge1 .
$$
Indeed $\nabla G\ge f(f+1)/3\ge f+1$, and the other inequalities follow from the dimension ratio. There is one unused exterior pair and a free commuting triple on $Z$ of core degree $q-2$. Use its powers and the pair for the odd remainder to insert defect $A-g-p_0\ge0$ as in [fixed normalization](../moment-padding/Matrices.md#2-fixed-normalization). Nonnegativity follows from $p_0\le A_0$ and $\nabla A\ge g$. Multiplication is injective on the free chart. After clearing the minors and restoring the full empty product, the residual defect $I+D-a+p_0$ becomes $I+D-b$.

We now have $N$ independent vectors over the single matrix field or the joint field in a homogeneous representation of degree $o(a)$. At current core and initial degrees $e,x,y$ the exact scalar equation is
$$
                |\mu'_f|-e=q(|\zeta|-x)+(q+2)(|\nu|-y)
$$
by the defect and the area equation at $p'$, with $\mu'_f$ the core complement there. Omit the second term when $h=0$. This gives both the kernel condition and exactly $b$ sites. The [two-matrix interpolation](../fixed-window/Two.md#3-completing-the-exact-labels) works on this trace hyperplane with degrees $q,q+2$. In the extension step the bounded scalar weights are now $\pm1,\pm q,\pm(q+2)$, so minimal zero-sum words have bounded length by the same partial-sum argument. At $h=0$ use just [one matrix](../fixed-window/Edges.md#1-interpolating-on-one-or-two-matrices). Taking free products before interpolation gives
$$
                  T\ge cN a^{jP+hQ-2-f^2-j^2-h^2}.
$$
Here $h(\nabla Q-h)\ge0$ and $j(\nabla P-j)\ge jP/3\ge P\ge\binom{f+2}3>f^2+2$. This proves the strict gain also at a tight set. $\square$
