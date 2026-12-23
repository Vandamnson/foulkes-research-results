# The binary diagonal and a bound on the third row in ordinary Foulkes multiplicities

Research draft of 23 December 2026. We work over the complex numbers. Independent mathematical review of the draft and its earlier inputs is pending.

## 1. The comparison

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $p=|\nu|$, $q=\nu_1$ (zero for an empty tail), $L=\ell(\lambda)$ and $m=b-L$. Use
$$
      S=[s_\lambda] h_a[h_b],\qquad T=[s_\lambda] h_b[h_a].
$$
Longer diagrams than $a$ rows have $S=0$ by Pieri.

**Theorem 1.** Suppose $4\le L\le a$, $q\ge2$ and
$$
       \boxed{\quad 2(B+p)+(q+m)^2\le (L-3)^2 .\quad}                        \tag{1}
$$
If either
$$
            B>q+am \qquad\text{or}\qquad
            \#\{i:\nu_i=q\}\ge m,                                           \tag{2}
$$
then $S\le T$.

There is no restriction on the sum of distances of the rows of $\nu$ from a common width. In the [previous binary criterion](../binary-window/Window.md#1-a-finite-criterion) this sum, including padded zeros, had to be less than $a$ about some even width. That criterion remains useful when (1) fails.

**Corollary 2.** Fix $0<\delta<1$ and $\epsilon>0$. For all sufficiently large $a$ and every $b>a$, if
$$
       \lambda_3\le (1-\delta)a ,
$$
then the ordinary comparison holds under either of the two bounds
$$
 \begin{aligned}
      b-L&\le \frac{\delta^2 a}{10^9(\log a)^2},\\
      \sum_{i\ge3}\lambda_i&\ge a(\log a)^{6+\epsilon}.
 \end{aligned}                                                               \tag{3}
$$
All logarithms are natural. The onset in (3) is unspecified. The proof of (3) uses earlier asymptotic drafts in this project. The proof of Theorem 1 is finite and independent of those estimates. The full ordinary conjecture remains open in this work.

**Method.** We separate two leading letters. In the resulting binary character the multiplicity to be compared sits at highest weight $t_0=A-B$. A common-root construction on binary forms writes the difference in terms of virtual coefficients. The main issue is to control possible negative multiplicities at the required weight. We use two different resolutions of the same incidence problem.

* A divisor of degree $i$ of a form of degree $s$ gives a complex with coefficients drawn from the original plethysms. This locates all errors in negative cohomological degrees.
* Equality of two binary products defines the inverse image of the diagonal in $\mathbf P^s\times\mathbf P^s$. On ordered roots its Koszul resolution estimates the binary weights of positive cohomology. The bound uses the largest transverse part and the total area below the second row. This permits changes on every row.

We include the algebra of both estimates. The [last section](Diagonal.md#8-a-family-with-positive-source) gives a family with positive source at the adjacent gap.

## 2. The outer complex

Write $U_c=\operatorname{Sym}^c\mathbb C^2$ and $G(c,n)=\operatorname{Sym}^n U_c$. We identify binary representations with their duals under $\mathrm{SL}_2$, work with characters when taking sums and differences, and indicate tensor products by multiplication. A weight bound on a module means an upper bound on its largest $\mathrm{SL}_2$ highest weight, unless the direction is specified.

Let $K_{s,c}$ be the space for $s$ symmetric sites of degree $c$ on $L$ letters after taking invariants for the shears adding the two binary rows to the transverse rows, and extracting transverse highest weight $\nu$. Its multiplicity at $U_t$ counts type $(A',B',\nu)$ with $A'+B'=sc-p$, $A'-B'=t$ if this is a partition, and is zero otherwise. This is the highest-weight description for the parabolic with blocks $2,L-2$. In particular $K_{s,c}=0$ for $s<L$. Let
$$
    E_{s,j}(c)=\bigwedge^j U_c\otimes K_{s-j,c},\qquad
    Q_s(c)=\sum_{j=0}^{s-L}(-1)^j E_{s,j}(c).
$$
The exterior and symmetric generating series are reciprocal, so
$$
                        K_{n,c}=\sum_{s=L}^n Q_s(c)G(c,n-s).                 \tag{4}
$$
Here $K_{a,b}$ and $K_{b,a}$ give $S,T$ at $U_{t_0}$. We take $L\le s\le b$ throughout.

At fixed $c$ the terms $E_{s,j}(c)$ form a complex in degrees $-j$. Multiply a binary generator into the remaining symmetric sites with the alternating Koszul signs. We use the following refinement of the [outer complex argument](../binary-window/Window.md#2-outer-koszul-terms).

**Lemma 3.** Each constituent of cohomology in a strictly negative degree comes from one of two possibilities. In the first case it has highest weight at least
$$
                       sc-p-2(q+(s-L)c),                                    \tag{5}
$$
and this case is absent if $\#\{i:\nu_i=q\}\ge m$. In the second case its highest weight is at most
$$
                       sc-p-(L-2)(L-3).                                     \tag{6}
$$

**Proof.** Before imposing shear invariance and transverse type, the outer complex is the degree-$s$ strand of the Koszul complex on the binary generators of a polynomial ring. It is exact at all negative degrees. Apply Lie algebra cochains for the shears and extract transverse type $\nu$, an exact operation on the transverse group. Taking outer cohomology first gives no negative total cohomology. In the other spectral sequence the invariant row has no outgoing higher differentials. Thus a negative-degree constituent on that row must be accounted for by some positive shear cohomology of degree $v$ at position $-j$ with $1\le v\le j-1$. This argument includes terms with $j>s-L$ whose invariant spaces vanish.

The exterior factor is shear trivial. An irreducible $\gamma$ on the remaining $s-j$ sites has length at most $s-j$. By [Kostant's theorem in Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13), the relevant Levi weights are
$$
  \eta_l=\gamma_{\pi(l)}+l-\pi(l),\qquad
  \pi(1)<\pi(2),\quad \pi(3)<\cdots<\pi(L),\quad
  \operatorname{inv}(\pi)=v,\qquad (\eta_3,\ldots,\eta_L)=\nu.
$$
The binary size is $(s-j)c-p$. The binary weight before the exterior factor is $(s-j)c-p-2\eta_2$.

If $\pi(L)=L$, then $\gamma_L>0$ and $j\le s-L\le m$. A nontrivial shuffle has $\pi(2)>\pi(3)$, so $\eta_2\le q$ by strict decrease of $\gamma_l-l$. The initial block of equal transverse entries $q$ requires consecutive indices in $\pi$. The second binary index must cross that whole block. Thus $v$ is at least its size, which excludes this case at size at least $m$. Otherwise tensoring with the exterior factor lowers the weight by at most $jc$, proving (5).

If $\pi(L)\ne L$, a binary index is $L$ and $v\ge L-2$. Thus $j\ge L-1$. We allow a negative second binary entry by using $\eta_2\ge2-L$. The largest exterior weight is $j(c-j+1)$ when this factor is nonzero. Consequently the final weight is at most
$$
             sc-p+2(L-2)-j(j-1)\le sc-p-(L-2)(L-3).
$$
This gives (6). $\square$

## 3. A common coefficient in two expansions

Now $L\le s\le a$. Set
$$
   u=a-s,\quad k=b-s,\quad D=a+k=s+u+k,\quad
       0\le i\le k,\quad \Delta=u+k+i,\quad T_i=(u+i)(k-i).
$$
We have $0\le u<k\le m<L$ by (1). Use $\mathbf P^s$ for the projective space of binary forms of degree $s$. Multiplication defines a finite flat map
$$
   \pi_i:X=\mathbf P^{s-i}\times\mathbf P^i\longrightarrow\mathbf P^s.
$$
The product map $f:Y=(\mathbf P^1)^s\to\mathbf P^s$ is finite flat as well. In monic charts this is freeness of the ordered-root polynomial ring over the elementary symmetric functions, and partial symmetrization takes a direct summand. Such charts cover by choosing a point that is not a root.

Let $\mathcal E_j$ be the sheaf on $\mathbf P^s$ associated to the graded module $E_{s,j}(c)$ in the variable $c\ge0$. Binary coefficient variables act by symmetric multilinear binary polynomials on all $s$ sites, raising $c$ by one. The outer maps commute with this action since they use slot symmetrization. Section 4 proves
$$
  H^0(\mathbf P^s,\mathcal E_j(c))=E_{s,j}(c),\qquad
  H^{>0}(\mathbf P^s,\mathcal E_j(c))=0\qquad(c\ge a).                        \tag{7}
$$
Using equivariant Euler characteristics, put
$$
       Z_i=\sum_j(-1)^j\chi\left(X,\pi_i^*\mathcal E_j
                                               \otimes\mathcal O_X(D,s-i)\right).
$$
In particular $Z_0=Q_s(D)$. The [common-root identity](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) gives
$$
 \begin{aligned}
        Q_s(b)G(b,u)&=\sum_{i=0}^u Z_i G(k+i,u-i),\\
        Q_s(a)G(a,k)&=\sum_{i=0}^k Z_i G(u+i,k-i).
 \end{aligned}                                                               \tag{8}
$$
For clarity, take a finite equivariant resolution by graded free modules and pass to the associated sheaves. This is available by finite generation from Section 4 and the polynomial ring syzygy theorem. For a shift $t$, the term $\mathcal O(-t)$ contributes $G(s-i,D-t)G(i,s-i-t)$ to the common coefficient, with $G(j,c)=\chi(\mathbf P^j,\mathcal O(c))$ at all integers. The identity used on the two sides is
$$
       G(s,P)G(s+v,w)=\sum_{i=0}^{w}
           G(s-i,P+w)G(i,P-v-i)G(v+i,w-i) ,
$$
with $(P,v,w)=(b-t,k,u),(a-t,u,k)$ respectively. Here $w\le s$. The cited proof extends the character identity to negative twists by the product formula in the binary torus parameter. Flat pullback preserves the resolution, and (7) identifies the two Euler characteristics on the left with the ordinary sections. This proves (8) without a bound on the free shifts.

For $i>0$ one can calculate $Z_i$ as the Euler character of a finite double complex with terms
$$
                  E_{s,j}(D-l)\otimes F_l
            \qquad\text{in bidegree }(-j,i-l),\quad 0\le l\le i,              \tag{9}
$$
where the highest weights of $F_l$ are at most
$$
                   W_l=l(s-l+1)+i(u+k-1).                                     \tag{10}
$$
At $i=0$ use $l=0$, $F_0=\mathbb C$. We recall the construction from [the divisor calculation](../binary-window/Window.md#5-locating-the-virtual-terms). On $\mathbf P^i$ let $C$ be the cokernel of the universal multiplication
$$
        U_{s-i}\mathcal O(-1)\longrightarrow U_s\mathcal O .
$$
The incidence of a form divisible by the chosen degree-$i$ form in $\mathbf P^s\times\mathbf P^i$ is $X$, cut out regularly by $\mathcal O(1)\boxtimes C$. Its projection to $\mathbf P^s$ is $\pi_i$. Twist the Koszul resolution by $\mathcal E_j(D)\boxtimes\mathcal O(-\Delta)$. Exactness survives since both the terms and the incidence are flat over $\mathbf P^s$ before tensoring by $\mathcal E_j$. On $X$ the two twists become $(D,D-\Delta)=(D,s-i)$.

For fixed $l$, (7) applies to $D-l\ge a$. The second factor $(\bigwedge^l C^\vee)(-\Delta)$ has cohomology only in degree $i$. Indeed its resolution to the right by the dual exterior sequence has twists $-\Delta$ through $-\Delta+l$, all at most $-i$. Thus its $H^i$, denoted by $F_l$, embeds into $\bigwedge^l U_s^\vee\otimes H^i(\mathcal O(-\Delta))$. Serre duality gives (10). The single cohomology row calculates the incidence cohomology for each $j$, functorially for the outer maps. In particular taking the differential in $l$ first in (9) gives the actual cohomology groups on $X$. Taking the differential in $j$ first exposes the outer cohomology of Lemma 3.

## 4. An ordered description of the sheaves

Fix $0\le j\le s-L$. We show that $\mathcal E_j$ admits a resolution in which a term in position $-r$ is a direct summand of a finite sum of
$$
 \begin{gathered}
       M\otimes f_*\mathcal O_Y(-\gamma_1,\ldots,-\gamma_s),\\
       \operatorname{wt}_{\max} M\le r,\qquad
       0\le\gamma_l\le q,\qquad \sum_l\gamma_l=p+2q+r .                       \tag{11}
 \end{gathered}
$$
Here and below a direct summand is equivariant for the binary special linear group. These bounds retain the largest slot degree even when no slot is unused.

We spell out the zero reference width version of the [Grassmannian resolution](../common-roots/Mixed.md#3-a-module-on-the-grassmannian). Put $n=s-j$, $W=\mathbb C^n$, $V=\mathbb C^2$. On the Grassmannian of rank two quotients of $W$ use the tautological sequence
$$
          0\longrightarrow A_0\longrightarrow W\mathcal O
                             \longrightarrow B_0\longrightarrow0.
$$
Before fixing the slot degrees or averaging, the module of transverse highest vectors with the shear invariance is the space of sections of
$$
     (\det V)^q(\det B_0)^q\mathbf S_\nu A_0
                             \otimes\operatorname{Sym}(V\otimes B_0).
$$
Indeed a full rank binary matrix determines the kernel $A_0$ and transverse rows modulo the binary span restrict to that kernel. Local splittings extend polynomial functions to all binary maps out of $B_0$. Conversely the complement of the full rank locus in the binary matrices has codimension $n-1\ge2$, so regular functions there extend. The displayed determinant factors record division by the binary determinant to power $q$ on the quotient. In the Cauchy decomposition before this division only binary partitions with second part at least $q$ give sections by Borel–Weil–Bott. Multiplication by this determinant power identifies precisely those summands with the displayed module and respects multiplication by binary variables.

Resolve the symmetric algebra of the quotient by the Koszul complex on $V\otimes A_0$ over $\operatorname{Sym}(V\otimes W)$. In position $-r$ the additional constant-bundle factor is $\bigwedge^r(V\otimes A_0)$, of binary weights at most $r$. On the kernel bundle side its tensor product with $\mathbf S_\nu A_0$ adds $r$ boxes in two vertical strips. For each resulting partition $\eta$, the concatenation $(q,q,\eta)$ is dominant if $\eta_1\le q$. If $\eta_1>q$ it is $q+1$ or $q+2$, giving a repeated shifted coordinate and zero cohomology. This uses [Borel–Weil–Bott, Theorem 3.1](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10) on the dual Grassmannian. The final bundle also has no higher cohomology by Cauchy and dominance. Thus taking sections gives an exact resolution with coefficient representations of slot type $(q,q,\eta)$ in each nonzero term.

Each weight $\gamma$ of such a slot representation has sum $p+2q+r$ and entries between zero and $q$, by the column rule. Append the $j$ purely binary sites with zero coefficient weight. At uniform site degree $c$ the remaining binary factors are the sections of $\mathcal O_Y(c-\gamma_1,\ldots,c-\gamma_s)$. Taking slot weight, symmetrizing on the first $s-j$ sites and alternating on the other $j$ are exact operations. They commute with the symmetric multilinear action. Thus the resolution after uniform degree extraction uses direct summands as in (11), initially at the level of graded sections. The corresponding sheaf is the finite direct image because the common twist pulls back to degree one on each root. These section modules are finitely generated by coherence on projective space.

Finally (1) gives $q\le L-m\le s-i$. For $c\ge a$, all the twists $c-\gamma_l$ are nonnegative. The terms of the resolution have no higher cohomology by the product formula, and their sections give the original graded resolution. This proves (7).

## 5. The diagonal calculation

**Lemma 4.** For $1\le i\le k$ and any $j$, each highest weight $w$ in a strictly positive cohomology group
$$
          H^{>0}(X,\pi_i^*\mathcal E_j\otimes\mathcal O_X(D,s-i))
$$
satisfies
$$
                 w+T_i\le ab-s^2+p+(q+i)^2.                                    \tag{12}
$$

**Proof.** Pull the resolution (11) back by the finite flat map $\pi_i$. In resolution position $-r$ only cohomology in degree greater than $r$ can contribute. For the ordered term, finite base change identifies the cohomology with that on
$$
            Z=X\times_{\mathbf P^s}Y
$$
of the restriction of $\mathcal O_X(D,s-i)\boxtimes\mathcal O_Y(-\gamma)$, tensored with $M$. This uses the entire scheme, including coincident roots. Since both products represent the same point on $Z$, the line bundle there is also the restriction of
$$
           \mathcal O_X(\Delta,0)\boxtimes\mathcal O_Y(s-i-\gamma).
$$
An integer added to a tuple on $Y$ acts on all its entries. For example, equality of the products on $Z$ identifies the restrictions of $\mathcal O_X(1,1)$ and $\mathcal O_Y(1,\ldots,1)$, and the twist moves $s-i$ copies of this bundle from $X$ to $Y$.

Write $\mathcal Q$ for the tautological quotient of rank $s$ on $\mathbf P^s$. The diagonal is the zero locus of the map from the universal line on the first factor into the quotient on the second. Its equations are regular, as is also seen in affine coordinates by equality of $s$ coordinates. Pull its Koszul resolution back by $\pi_i\times f$, which is flat. In position $-h$, $0\le h\le s$, after the twist the term apart from $M$ is
$$
      \mathcal O_X(\Delta-h,-h)
       \boxtimes\left(\mathcal O_Y(s-i-\gamma)
                               \otimes f^*\bigwedge^h\mathcal Q^\vee\right).       \tag{13}
$$
For $h=0$ there is no higher cohomology, since $\max\gamma_l\le q\le s-i$. For $h>0$, the first factor vanishes in cohomology unless $i<h\le\Delta$. Indeed $-h$ must be at most $-i-1$, and $\Delta-h\ge -(s-i)$ rules out top cohomology on the other projective space. In the nonvanishing case the cohomological degree on $X$ is $i$, and its weight bound is
$$
               (s-i)(u+k-1-x)+ix,\qquad x=h-i-1\ge0.                           \tag{14}
$$

Use $\bigwedge^h\mathcal Q^\vee=\bigwedge^{s-h}\mathcal Q(-1)$ as binary bundles, since $\det U_s$ is trivial. The universal quotient by a line gives a resolution of this bundle with term $\bigwedge^{s-h-l} U_s\otimes\mathcal O(-1-l)$ in position $-l$, $0\le l\le s-h$. This is the exterior sequence of the quotient, exact by splitting the line locally. Put
$$
                  d=s-h-l,\qquad z=h+l=s-d .
$$
The line degrees on $Y$ are now $d+x-\gamma_t$. If the cohomology on $Y$ is nonzero in degree $v$ then exactly $v$ of those degrees are at most $-2$, the others nonnegative. Only indices satisfying
$$
                     i+v>h+l+r=z+r                                               \tag{15}
$$
are relevant. These necessary conditions can be applied one resolution at a time. A cohomology group of a resolved sheaf is filtered by subquotients of terms in the same total degree, and the same assertion applies to the resolutions of the terms. In particular (15) does not require choosing lifts between unrelated resolutions.

Let $J=\{t:\gamma_t\ge d+x+2\}$, so $|J|=v$. We have $v\ge r+2$ by $h>i$, and
$$
                       d+x\le q-2 .                                             \tag{16}
$$
A negative degree $-c\le-2$ on a projective line contributes the binary weight $c-2$ in degree one. With $P=\sum\gamma_t=p+2q+r$, the weight bound on $Y$ from the line bundles alone is
$$
 \begin{aligned}
     s(d+x)-P+2\sum_{t\in J}(\gamma_t-d-x-1)
                     &\le s(d+x)+P-2v(d+x+1).
 \end{aligned}                                                                  \tag{17}
$$
Adding (14), the weights of $M$ and $\bigwedge^d U_s$, and $T_i$ gives
$$
 \begin{aligned}
 w+T_i
 &\le r+(s-i)(u+k-1-x)+ix+d(s-d+1)\\
 &\hspace{14mm}{}+s(d+x)+p+2q+r-2v(d+x+1)+(u+i)(k-i)\\
 &=ab-s^2+p+2q+d^2+2(z-v)d+2(i-v)x\\
 &\hspace{14mm}{}+2(r-v)-z+i(1-2u-i).
 \end{aligned}                                                                  \tag{18}
$$
In the last line of the equality all three terms are nonpositive. Both $z-v$ and $i-v$ are at most $i-1$ by (15). Thus the excess over $ab-s^2+p$ is at most
$$
         2q+(q-2)^2+2(i-1)(q-2)\le(q+i)^2
$$
by (16). This proves (12). $\square$

The use of (15) is important. Some individual terms of positive cohomological degree really do occur. Suppressing their Euler signs without controlling their binary weights need not give a valid comparison.

## 6. The required binary weight

**Lemma 5.** For $1\le i\le k$, $Z_i$ has nonnegative multiplicity at every $U_w$ with $|w-t_0|\le T_i$.

**Proof.** Use (9). Take the cohomology in the incidence direction first. A positive total degree requires a strictly positive incidence degree. By (12) all its weights satisfy
$$
       w+T_i\le ab-L^2+p+(q+m)^2<t_0
$$
using (1). Indeed $t_0=ab-p-2B$. So positive total degrees contribute nothing in this interval.

Take the outer cohomology first to bound negative total degrees. These require negative outer degree, so apply Lemma 3 with $c=D-l$. The first possibility, if present, gives
$$
       w-T_i\ge sc-p-2(q+(s-L)c)-W_l-T_i\ge ab-p-2(q+am)>t_0 .
$$
The strict inequality uses (2). For the preceding inequality the exact cost is
$$
  (s-L)c+\frac{ab-sc+W_l+T_i}{2}
   = am-Lk+Ll-\binom l2+ik-\binom{i+1}2\le am .                                \tag{19}
$$
In fact $Ll-\binom l2$ is increasing through $k<L$, and $ik-\binom{i+1}2\le\binom k2$.

For the second possibility in Lemma 3 use $sc=ab-uk-sl$ to obtain
$$
 \begin{aligned}
 w+T_i &\le sc-p-(L-2)(L-3)+W_l+T_i\\
       &=ab-p-(L-2)(L-3)-l(l-1)+i(2k-i-1)\\
       &\le ab-p-(L-2)(L-3)+m(m-1)<t_0 .
 \end{aligned}                                                                 \tag{20}
$$
The last step follows from (1). The weight bounds after tensoring use the binary string rule, so a shift by at most $W_l$ is valid in both directions. Thus in the required interval only total degree zero can contribute to the Euler character. $\square$

**Proof of Theorem 1.** At $s\le a$ subtract the two lines of (8) in target minus source order. At $i=0$ the difference vanishes by binary reciprocity. For $i>0$ write
$$
      D_i=G(u+i,k-i)-\mathbf1_{\{i\le u\}}G(k+i,u-i).
$$
Its weights belong to $[-T_i,T_i]$ and its ordinary weight coefficients are nonnegative by [the Gaussian comparison](../binary-window/Window.md#6-from-binary-weights-to-multiplicities). We recall the reason. When $i\le u$ the two weight lists are exterior powers of degrees $u+i,u-i$ of $U_{u+k-1}$ by the binary Vandermonde. When $u+k$ is even this module is symplectic, and the usual exterior Lefschetz injection suffices. When $u+k=2d-1$, take complements as needed to reduce to exterior orders at most $d-1$. The first order is then at least the second. For consecutive orders $j,j-1$ in this range the centered difference of weight polynomials is
$$
 \genfrac{[}{]}{0pt}{}{2d-1}{j}_x
     -x^{d-j}\genfrac{[}{]}{0pt}{}{2d-1}{j-1}_x
      =\frac{1-x^{d-j}}{1-x^d}\genfrac{[}{]}{0pt}{}{2d}{j}_x.
$$
Here $x$ counts steps down by two and the brackets are Gaussian binomials. The last Gaussian is nondecreasing through the center of the difference by binary strings. Expanding the denominator gives nonnegativity through that center and symmetry gives the rest.

Since $u<k\le m$, $T_i\le (u+k)^2/4\le m^2$ and $t_0\ge m^2$ by (1). For any binary string $U_w$ the required coefficient is
$$
      [U_{t_0}]\, (U_wD_i)
           =[z^{t_0-w}]D_i(z)-[z^{t_0+w+2}]D_i(z)
           =[z^{t_0-w}]D_i(z)\ge0 ,
$$
by subtracting consecutive weights. Thus Lemma 5 suffices, since weights outside its interval give zero. The same formula applies to the single target factor when $i>u$.

Finally $a<s\le b$ in (4) gives only $Q_s(a)G(a,b-s)$. Negative outer cohomology has weights, after tensoring, either at least
$$
        sa-p-2(q+(s-L)a)-a(b-s)=ab-p-2(q+am)>t_0
$$
if the first case is present, or at most $ab-p-(L-2)(L-3)<t_0$ in the second. All contributions at $t_0$ are therefore nonnegative. $\square$

## 7. Consequences for a possible sequence of failures

**Proof of Corollary 2.** Suppose $a\to\infty$ along failures with $q\le(1-\delta)a$. We spell out the project inputs. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) results give $b/a\to1$ and $B=o(a^2)$. By Pieri $L\le a$, so $p\le (a-2)(1-\delta)a$. Thus $A\ge\delta a^2/2$ eventually. The [first row estimate](../binary-minors/Minors.md#1-the-first-row) now implies $p<a^{9/5}(\log a)^5=o(a^2)$.

Write $H=\log a$. The [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) requires
$$
       q+64\lceil80\sqrt B\,H\rceil+1>a
       \quad\Longrightarrow\quad
                 B\ge \frac{\delta^2 a^2}{10^8 H^2}                             \tag{21}
$$
eventually. Indeed $5120\sqrt B\,H>\delta a-65$. This includes the assertion that $B$ is at least $a^{3/2}$ eventually.

On a subsequence with $m\le \delta^2 a/(10^9 H^2)$ we would have $L\sim a$ and $B>q+am$. For $q\ge2$, (1) follows since $2(B+p)=o(a^2)$ and $q+m\le (1-\delta+o(1))a$. For $q\le1$ the multiplicities agree by [the column calculation](../polarized-quotient/Comparison.md#5-endpoints). This proves the first part of (3). In particular on every such sequence of failures
$$
                       m>\delta^2 a/(10^9 H^2)
$$
eventually.

Take the padded list $\beta=(\lambda_3,\ldots,\lambda_b)$ of length $b-2$ and write
$$
 Z^2=1+\frac{\sum_j(\beta_j-\bar\beta)^2+\sum_{j<l}(\beta_j-\beta_l)}
                         {(b-2)^2-1},\qquad \bar\beta=p/(b-2).
$$
Since $b<2a$ eventually, [Equal coordinates, Theorem 2](../thin-classes/Thin.md#1-the-comparison) with two long rows applies to this list by (21). It requires $(B/a^2)Z^\rho=O(1)$ for each fixed $0<\rho<1$. Hence $Z^2=O_\delta(H^{4/\rho})$ with the constant also depending on $\rho$. The $m$ padded zeros alone give pairwise difference sum at least $mp$. Consequently
$$
         p\le \frac{(b-2)^2Z^2}{m}=O_{\delta,\rho}(a H^{2+4/\rho}).
$$
Choose $\rho<1$ close enough to one that $2+4/\rho<6+\epsilon$. This proves the second part of (3). $\square$

A more detailed restriction follows from the same proof. Whenever $m=o(a)$, eventual failure in the range $q\le(1-\delta)a$ requires $am\ge B-q$. Otherwise Theorem 1 applies. When $m$ has a positive lower limiting fraction of $a$, the same inequality follows from $B=o(a^2)$. Thus $m\ge (B-q)/a$ eventually without passing to a special subsequence. In particular, for each fixed $\epsilon>0$,
$$
               p=O_{\delta,\epsilon}\left(
                       a\left(\frac{a^2}{B}\right)^{3+\epsilon}\right)           \tag{22}
$$
along any such failures. Use $B-q\sim B$ by (21) and $Z^2=O((a^2/B)^{2/\rho})$ as above.

For context, the [fixed width draft](../fixed-columns/Fixed.md) rules out bounded $q$ along these failures, and the [area estimate](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree) requires $\liminf p/a\ge1$. Thus, even with the earlier inputs, the argument still leaves growing third rows, many missing rows and a range from roughly linear to $a$ times a power of $\log a$ for the area below row two. When $q/a$ approaches one or exceeds it, Corollary 2 supplies no conclusion.

## 8. A family with positive source

For every integer $n\ge128$ put
$$
 \begin{gathered}
   a=2^n,\qquad b=a+1,\qquad m=2+\lfloor a/n^9\rfloor,\qquad L=b-m,\\
   c=2n^8,\qquad q=c+10,\qquad t=\lfloor a/n\rfloor,\qquad
          r=\lfloor (L-2)/2\rfloor,\\
   \nu=\big(q,(c+8)^{r-1},c^{L-2-r}\big),\qquad
   B=q+at,\quad p=(L-2)c+8r+2,\quad A=ab-B-p .
 \end{gathered}
$$
Then $S>0$ and Theorem 1 gives $T\ge S$. Indeed $q<a/1000$ and $m<a/1000$ by the first value and monotonicity of $n^8/2^n$. Also $m<t\le a/128$, $L>.99a$, $B<a^2/100$ and $p<a^2/1000$. These estimates give dominance and (1)–(2).

For the source, use $a$ column arguments. Denote by $[I]$ the minor of their first $|I|$ rows on the columns in $I$ and write $x_i$ for the first entry of column $i$. The polynomials
$$
      H_j=\sum_{|I|=j}[I]^2\prod_{i\notin I}x_i^2,\qquad
      F=\sum_{\mathcal M}\prod_{\{i,l\}\in\mathcal M}[\{i,l\}]^2
$$
are symmetric highest vectors of degree two at each site. In $F$ sum over all perfect matchings. Both polynomials are nonzero since real generic arguments make the squares positive. The weights are $(2(a-j+1),2^{j-1})$ and $(a,a)$ respectively. Thus
$$
             H_L^{c/2}H_{r+2}^4 H_3 F^t
                         \left(\prod_i x_i\right)^{b-q-2t}
$$
is a nonzero highest vector of the required type. The last exponent is nonnegative by the size estimates.

For any reference width the total absolute deviation of $\nu$ is at least $8r$, since we can pair each of its $r$ longer rows with a distinct row of width $c$. This exceeds $a$, even before padding. Also the earlier [finite binary-minor test](../binary-minors/Minors.md#2-a-finite-test-with-several-marks) needs its mark parameter $L_0$ at least $m-1$ at gap one. Otherwise all of its last $L_0+1$ rows are zero. But then $(L_0+1)^2\ge m^2>a$, contradicting the size condition of that test. The estimate $m^2>a$ follows from $2^n>n^{18}$ at $128$ and thereafter by successive ratios. We have $p\sim 2a n^8$ and $B\sim a^2/n$. This comparison identifies two specific earlier tests and makes no assertion of disjointness from all other results.

A much smaller example from the checks has $a=19$, $b=20$, $L=18$,
$$
         \lambda=(280,78,3,2^4,1^{11}).
$$
Here $p=22$, $q=3$, $m=2$. The cost on the left of (1) is $225=(L-3)^2$ and $B>41$. The [previous binary criterion](../binary-window/Window.md#1-a-finite-criterion) costs $22>19$ at its only available width two. The two multiplicities are $1\,106$ and $1\,692$, obtained by both [direct extraction](endpoints.py) and [the calculation through common coefficients](layers.py).
