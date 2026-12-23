# A repeated binary root in the ordinary Foulkes comparison

Research draft of 23 December 2026. We work over the complex numbers. The finite proof and the earlier results used for its asymptotic applications await independent mathematical review. The unrestricted conjecture remains open in this work.

## 1. Statement

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, and put
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 L=\ell(\lambda),\qquad p=|\nu|,\qquad q=\nu_1,\\
 z=\#\{l:\nu_l=q\},\qquad f=\#\{l:\nu_l=1\}.
 \end{gathered}
$$
Take $4\le L\le a$ and $q\ge2$. Longer partitions than $a$ rows have zero source by Pieri.

**Theorem 1.** Assume
$$
                  \boxed{\qquad 2B\le L(L-2q).\qquad}                         \tag{1}
$$
Either of the following conditions suffices for $S\le T$.
$$
 \begin{array}{ll}
 \mathrm{(a)}& 2B\le z(z+1),\\[2mm]
 \mathrm{(b)}& p+q-1-z<2(L-1)+f .
 \end{array}                                                                   \tag{2}
$$
There is no upper bound on $b-L$. In particular $L$ can be less than half of $a$. Condition (b) can hold with a unique third part of its size and more than $2(L-2)$ boxes below the second row. We give examples of both alternatives in Section 8.

**Corollary 2.** Fix $0<\delta<1$ and $\epsilon>0$. For sufficiently large $a$ and every $b>a$, the comparison holds if
$$
                   q\le(1-\delta)a,\qquad z\ge (1+\epsilon)\sqrt{2B}.          \tag{3}
$$
It also holds for sufficiently large $a$ if $A\ge\delta a^2$ and $z\ge\epsilon a$, with no other third-row hypothesis. The onset is unspecified.

The [binary diagonal argument](../binary-diagonal/Diagonal.md#1-the-comparison) compared two sums of binary characters. It located errors in one direction by the sum of the largest transverse part and the number of missing rows. For the other direction it used a large second row or a block of $b-L$ equal parts. Both restrictions on $b-L$ will disappear here. The two criteria are complementary.

The main change is to retain higher shear cohomology as a module over the coefficients of a binary form. Its associated graded pieces are supported on forms $x^n W$ with a repeated root and a free factor. The incidence of a divisor of such a form is usually nonreduced. A filtration records how many copies of $x$ the divisor takes. The twists make every term taking at least two roots of $W$ acyclic. This controls the error regardless of the degree of the divisor. We will also show why a positivity argument that omits (2) can fail.

## 2. The two complexes

Write $U_d=\operatorname{Sym}^d\mathbb C^2$, $G(d,e)=\operatorname{Sym}^e U_d$. Work with $\mathrm{SL}_2$ characters and equivariant Euler characteristics. Use $\mathbf P^d$ for the space of binary forms of degree $d$ up to scale. A weight bound for a representation is an upper bound for all its binary highest weights.

At $n$ symmetric sites of degree $c$ in $L$ letters, use two binary letters and $L-2$ transverse letters. Take Lie algebra cohomology for the shears adding binary letters to transverse letters, then extract the transverse $\mathrm{GL}_{L-2}$ type $\nu$ as a multiplicity space. Write $H^v_\nu(n,c)$ for the result in cohomological degree $v$, $K_{n,c}=H^0_\nu(n,c)$. Invariants on a Schur module give the leading two parts and the transverse tail. Thus $K_{n,c}=0$ for $n<L$, and $S,T$ are the multiplicities of $U_{t_0}$ in $K_{a,b},K_{b,a}$, where $t_0=A-B=ab-p-2B$.

Recall the [outer Koszul complex](../binary-diagonal/Diagonal.md#2-the-outer-complex) on the pure binary sites. Its invariant terms in degree $-j$ and its Euler character at fixed $s$ are
$$
 E_{s,j}(c)=\bigwedge^j U_c\otimes K_{s-j,c},\qquad
 Q_s(c)=\sum_{j=0}^s(-1)^j E_{s,j}(c).
$$
It multiplies one exterior site into the symmetric sites with alternating signs. The reciprocal exterior and symmetric series give
$$
                      K_{n,c}=\sum_{s=L}^n Q_s(c)G(c,n-s).                   \tag{4}
$$
Consider first $L\le s\le a$. Set
$$
 \begin{gathered}
    u=a-s,\quad k=b-s,\quad D=s+u+k,\qquad
    0\le i\le\min(k,s),\\
    \Delta=u+k+i,\qquad T_i=(u+i)(k-i).
 \end{gathered}
$$
Multiplication of forms defines a finite flat map $\pi:X=\mathbf P^{s-i}\times\mathbf P^i\to\mathbf P^s$. This follows on monic charts from freeness of ordered roots over elementary symmetric functions by taking the invariants of two blocks.

For a graded module $N(c)$ over the binary coefficient ring $\operatorname{Sym}(U_s)$ let $\mathcal I_i(N)$ denote the following complex in degrees $i-l$,
$$
       N(D-l)\otimes F_l,\qquad 0\le l\le i .                                  \tag{5}
$$
For $i=0$ this means $N(D)$ alone. For $i>0$ take $C$ on $\mathbf P^i$ to be the cokernel of universal multiplication $U_{s-i}\mathcal O(-1)\to U_s\mathcal O$. Set
$$
               F_l=H^i(\mathbf P^i,(\bigwedge^l C^\vee)(-\Delta)).
$$
The differential uses the coefficient variables in the Koszul differential for divisibility by the degree-$i$ form. Here is the geometric interpretation we need.

Suppose $Y$ maps to $\mathbf P^s$ by $g$, and for all relevant twists $c=D-l$ the spaces $N(c)$ and the maps between them are sections and coefficient multiplication for $\mathcal F\otimes g^*\mathcal O(c)$ with higher cohomology zero. Then (5) computes the cohomology on
$$
               X\times_{\mathbf P^s}Y
$$
of the restriction of $\mathcal O_X(D,s-i)\boxtimes\mathcal F$. Indeed the divisor incidence in $\mathbf P^s\times\mathbf P^i$ is the regular zero locus of $\mathcal O(1)\boxtimes C$. Its Koszul resolution survives pullback to $Y$ and tensoring with $\mathcal F$ because the terms and incidence are flat over $\mathbf P^s$. Twist by $(D,-\Delta)$. On the incidence this gives $(D,D-\Delta)=(D,s-i)$ on $X$. On $\mathbf P^i$ the exterior sequence resolving $(\bigwedge^l C^\vee)(-\Delta)$ to the right uses twists $-\Delta$ through $-\Delta+l$, all at most $-i$ since $k\ge i$. Hence only degree $i$ cohomology can occur. This gives the single row (5), also for maps between the coefficient modules.

The action on sites raises $c$ by one by multiplying by a symmetric multilinear polynomial in the binary letters. It commutes with the shears and the permutations used in the outer differential. Define $\mathcal A_i$ by applying (5) to the complex $E_{s,\bullet}$ and taking the total complex. Let $Z_i$ be its Euler character. We use
$$
 \begin{aligned}
     Q_s(b)G(b,u)&=\sum_{i=0}^{\min(s,u)}Z_i G(k+i,u-i),\\
     Q_s(a)G(a,k)&=\sum_{i=0}^{\min(s,k)}Z_i G(u+i,k-i).                       \tag{6}
 \end{aligned}
$$
Indeed [the ordered resolution](../binary-diagonal/Diagonal.md#4-an-ordered-description-of-the-sheaves) recalled in Section 3 gives the sections and higher vanishing for $E_{s,j}(c)$ at $c\ge a$, using only $q\le a$ for this vanishing. In (5), $D-l\ge a$. Thus $Z_i$ can be evaluated sheaf by sheaf on $X$. Apply the [common-root identity (3)](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) on a finite graded free resolution of each section module. A shift $e$ gives on $X$ the Euler character of $\mathcal O_X(D-e,s-i-e)$, using flatness of $\pi$. In that identity take $(n,p,v,w)=(s,b-e,k,u)$ or $(s,a-e,u,k)$ respectively. Its Laurent polynomial continuation uses Euler characteristics for all integer twists, and its upper limit is $\min(s,w)$ even when $w>s$. This proves (6).

By (1), $p\le (L-2)q$ and $q<L/2$. Since $T_i\le uk+sk$, we have
$$
               ab-T_i\ge s^2\ge L^2>p+2B,\qquad t_0>T_i .                    \tag{7}
$$
Only the interval $|w-t_0|\le T_i$ of binary highest weights of $Z_i$ will matter.

## 3. Positive degrees

**Lemma 3.** Every highest weight $w$ of positive cohomology of $\mathcal A_i$, $i>0$, satisfies
$$
                    w+T_i<ab-p-s^2+2sq\le t_0 .                               \tag{8}
$$

**Proof.** Take incidence cohomology first. A positive total degree requires positive incidence cohomology at fixed $j$. The ordered description cited above gives a resolution of the sheaf for $E_{s,j}$ with terms in position $-r$ that are equivariant summands of sums of
$$
 M\otimes g_*\mathcal O_{(\mathbf P^1)^s}(-\gamma),\qquad
 \operatorname{wt}_{\max}M\le r,\quad 0\le\gamma_l\le q,\quad
                  \sum_l\gamma_l=p+2q+r,                                     \tag{9}
$$
where $g$ multiplies the $s$ ordered roots. To recall the bounds, resolve the symmetric algebra on the rank two quotient of the space of $s-j$ sites on its Grassmannian. In position $-r$ an exterior power of the kernel tensored with the binary plane adds $r$ boxes to $\nu$ in two vertical strips. With the two determinant parts restored the slot weights come from shapes $(q,q,\eta)$. If $\eta_1=q+1$ or $q+2$ a shifted coordinate repeats and the coefficient vanishes by [Borel–Weil–Bott, Theorem 3.1](https://arxiv.org/pdf/2511.03519#page=10). Otherwise every slot weight is bounded by $q$. The $j$ exterior sites append zeros. For $c\ge a\ge q$ all the line degrees $c-\gamma_l$ are nonnegative, so this resolution computes the original graded sections with higher cohomology zero. No assertion about $q\le s-i$ is needed here.

On $X\times_{\mathbf P^s}(\mathbf P^1)^s$ shift the common twist by $s-i$. In the notation of the [diagonal calculation](../binary-diagonal/Diagonal.md#5-the-diagonal-calculation) the Koszul term of index $-h$ for equality of the two products is
$$
 \mathcal O_X(\Delta-h,-h)\boxtimes
       \left(\mathcal O(s-i-\gamma)\otimes g^*\bigwedge^h\mathcal Q^\vee\right)
               \otimes M,                                                     \tag{10}
$$
where $\mathcal Q$ is the universal quotient of rank $s$ on $\mathbf P^s$. Both product maps are flat. We estimate positive cohomology of the resolved term, allowing the extra cases $i=s$ and $s-i<q$.

At $h=0$ we need at least one ordered root in degree one cohomology. Thus $q\ge s-i+2$. A line degree $e\le-2$ contributes weight $-e-2$ instead of the signed degree $e$, and degree $-1$ contributes nothing. Using (9),
$$
 \begin{aligned}
 w+T_i
 &\le (s-i)\Delta+s(s-i)-p-2q+2s(q-s+i-1)+T_i\\
 &= ab-p-2q-2i(u+i)+2s(q-s+i-1).
 \end{aligned}
$$
This is strictly below the bound in (8) since $2i(s-i)\le s^2/2$.

For $h>0$, cohomology on $X$ requires $h>i$ and $h\le\Delta$. Indeed $\Delta-h\ge-(s-i)$, and $h\le s$ rules out any such term if $s=i$. The cohomological degree on $X$ is $i$. Set $x=h-i-1$. Its weight bound is $(s-i)(u+k-1-x)+ix$. Resolve $\bigwedge^h\mathcal Q^\vee=\bigwedge^{s-h}\mathcal Q(-1)$ by the exterior sequence of the universal quotient. In position $-l$ put $d=s-h-l$ and $Z=h+l=s-d$. The extra constant factor is $\bigwedge^d U_s$ and the ordered line degrees are $d+x-\gamma_t$.

If $v$ of the ordered roots contribute degree one cohomology, then $i+v>h+l+r$ is necessary, so $v>0$ and $q-d-x-1>0$. Bound the excess from these roots by $2v(q-d-x-1)$. Adding the weights gives
$$
 \begin{aligned}
 w+T_i
 &\le (s-i)(u+k-1-x)+ix+d(s-d+1)\\
 &\qquad{}+s(d+x)-p-2q+2v(q-d-x-1)+T_i\\
 &= ab-p-2q-Z(Z+1)+2v(q-d-x-1)+i(1-2u-i+2x).
 \end{aligned}
$$
Replacing $v$ by $s$ gives $ab-p-s^2+2sq$ plus
$$
            -2q-d^2-Z-2s-2(s-i)x-i(i-1)-2iu<0 .
$$
Finally $s(s-2q)\ge L(L-2q)\ge2B$. This proves (8). $\square$

## 4. How negative degrees arise

For fixed $s,i$, replace the shear invariants in $\mathcal A_i$ by the full complex of Lie algebra cochains, still extracting the transverse type. Denote the resulting total complex by $\mathcal C_i$. The invariants are the kernel in cochain degree zero. They form a subcomplex. Write $\mathcal R_i=\mathcal C_i/\mathcal A_i$.

Before taking cochains, the outer complex on all sites is the degree-$s$ strand of the Koszul complex on the binary generators of a polynomial ring. It has zero cohomology in all negative degrees. Taking each cochain space and the transverse multiplicity is exact, and the two additional indices, the shear degree and $i-l$, are nonnegative. Taking outer cohomology first therefore gives $H^{<0}(\mathcal C_i)=0$. Thus, for $d<0$,
$$
             H^{d-1}(\mathcal R_i)\longrightarrow H^d(\mathcal A_i)
                                      \quad\text{is onto}.                    \tag{11}
$$
The quotient matters because incidence cohomology need not be exact on subquotients of graded modules.

Filter $\mathcal R_i$ first by the outer index. At fixed $j$ take shear cohomology before incidence. The quotient removes precisely cochain cohomology in degree zero. Every weight in (11) must come from the incidence cohomology of one of
$$
       N_{j,v}(c)=\bigwedge^j U_c\otimes H^v_\nu(n,c),\qquad
                n=s-j,\quad v\ge1,\quad j\ge v+2 .                            \tag{12}
$$
Indeed the total degree supplying the weight is at most $-2$, and the incidence degree is nonnegative. These operations use bounded complexes and the maps are equivariant. The same argument applies for $a<s\le b$ directly to the outer complex at $c=a$, omitting the incidence direction.

For an irreducible of highest weight $\gamma$ in the $n$ symmetric sites, [Kostant's theorem, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13) gives the relevant Levi weights
$$
 \begin{gathered}
  \eta_l=\gamma_{\pi(l)}+l-\pi(l),\qquad
  \pi(1)<\pi(2),\quad\pi(3)<\cdots<\pi(L),\quad \operatorname{inv}(\pi)=v,\\
     (\eta_3,\ldots,\eta_L)=\nu,\qquad d_2=\eta_2,\qquad \eta_1+\eta_2=nc-p .
 \end{gathered}                                                               \tag{13}
$$
Here $\pi$ denotes a permutation only in the shuffle calculation. In particular $d_2\ge2-\pi(2)\ge-v$. A nonzero inversion count puts the second binary index past the first transverse index. The shifted coordinates $\gamma_l-l$ strictly decrease in integers. Hence the first $z$ transverse indices are consecutive, and the second binary index has to pass all $z$. Thus $v\ge z$.

Suppose $n>0$ and $c\ge a$. Then $\gamma_1\ge c$ since $\ell(\gamma)\le n$. If $\pi(1)>1$ then $\pi(3)=1$ and $q=\gamma_1+2$, impossible. Consequently $\pi(1)=1$, $\pi(2)=v+2$ and $1\le v\le L-2$. With $\nu_{L-1}=0$ we get the exact list
$$
 \begin{gathered}
       \nu_{v+1}\le h\le\nu_v-1,\qquad d_2=h-v,\\
       \rho=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}),\\
              \gamma=(nc-p-d_2,\rho),\qquad |\rho|=p+d_2.                    \tag{14}
 \end{gathered}
$$
All parts of $\rho$ are at most $q$. If $\ell(\rho)\le n-1$, then $p+d_2\le(n-1)q$ and $nc-p-d_2\ge c$. Thus no dominance or length condition changes as $c$ varies in this range. For $n=0$ the only possible $\gamma$ is zero, independent of $c$. An internal crossing with $v<L-2$ is then impossible since it would have $\pi(L)=L$ and $\nu_{L-2}=0$. We retain (13) for this case.

**Lemma 4.** Under (2)(b) any nonzero contribution in (12) has $v\ge L-2$.

**Proof.** Otherwise $n>0$ and (14) has $\ell(\rho)=L-1$ and at least $f$ parts of size one. Indeed a strict drop before the end of $\nu$ cannot split its final ones. The multiplicity of $\gamma$ embeds in the transverse highest vectors of type $\rho$ of symmetric polynomials on $n$ centered points in $L-1$ coordinates. To see this, set the first letter at every site to one. Homogeneity gives injectivity, and the highest-weight shears from this first letter imply translation invariance.

The centered invariant algebra is a quotient of
$$
             \operatorname{Sym}\left(\bigoplus_{e\ge2}
                          \operatorname{Sym}^e\mathbb C^{L-1}\right).
$$
Here a generator is the sum of a degree-$e$ monomial over sites. Products of sums generate by induction on the number of distinct sites, subtracting terms with coincidences. Restriction to the centered subspace is onto invariants by averaging, and the degree-one sums vanish.

In a term with $r_e$ generators of each degree, the total number $\sum r_e$ is at least $\ell(\rho)$ by the horizontal strip rule. The degree-two group $\operatorname{Sym}^{r_2}(\operatorname{Sym}^2)$ has only even row lengths. For instance a highest polynomial on symmetric matrices is determined on diagonal matrices by triangular elimination on the open set of nonzero leading minors. Its torus weight is therefore even in every coordinate. This even shape must fit inside $\rho$ and has length at most $\ell(\rho)-f$. Each of the remaining horizontal strips can increase length by at most one. Hence $\sum_{e\ge3}r_e\ge f$ and
$$
         p+q-1-z\ \ge\ |\rho|=\sum_e e r_e\ \ge\ 2(L-1)+f .
$$
This contradicts (2)(b). $\square$

Combining (2), (12) and (13), every contribution of interest satisfies
$$
             j(j-1)+2d_2\ge(v+2)(v+1)-2v=v(v+1)+2>2B .                        \tag{15}
$$
Under (b) the last inequality follows from $(L-2)(L-1)+2>L(L-2q)$. Under (a) it follows from $v\ge z$. For $a<s\le b$ this already suffices. After tensoring with $G(a,b-s)$ the largest weight available from (12) is at most
$$
        j(a-j+1)+na-p-2d_2+a(b-s)=ab-p-j(j-1)-2d_2<t_0,                     \tag{16}
$$
omitting a zero exterior factor. For $s\le a$ the same saving must survive the incidence calculation.

## 5. The graded action on higher shear cohomology

**Lemma 5.** Fix $s\le a$ and $j,v$ as in (12). For $c\ge a$ the module $N_{j,v}(c)$ has a filtration by graded submodules whose quotients, up to constant multiplicity, are the sections of
$$
    \mathcal O_Y(nc-p-2d_2,c+1-j),\qquad
    Y=\mathbf P^1\times\mathbf P^j,\qquad
           g(x,W)=x^n W\in\mathbf P^s .                                      \tag{17}
$$
The coefficient action is pullback by $g$. Both twists are nonnegative. For $n=0$ the first factor is auxiliary and the map ignores it.

**Proof.** Consider first the $n>0$ symmetric sites by themselves. The summands of (13) in degree $v$ have binary highest weight $nc-p-2d_2$. The coefficient action of $U_n$ takes such an isotypic part only to parts with $d'_2\ge d_2$, since the new highest weight cannot exceed the old one plus $n$. Thus the sums with $d_2$ above each fixed threshold give a filtration. For a fixed $d_2$, (14) determines the entire tail $\rho$. On this quotient the only possible action is multiplication of binary forms
$$
              U_n\otimes U_{nc-p-2d_2}\longrightarrow U_{n(c+1)-p-2d_2}
$$
tensored with a linear map between the multiplicity spaces, by uniqueness of the top component. It remains to prove that this linear map is invertible. Equality of the dimensions alone would not prove the assertion about the graded action.

Write $X_1,\ldots,X_n$ for the first binary letter in the $n$ sites. On full highest vectors of type $\gamma=(nc-|\rho|,\rho)$ multiplication by $\prod X_l$ identifies the multiplicity space at $c$ with that for $\gamma'=(n(c+1)-|\rho|,\rho)$ at $c+1$. In fact at a single site the degree in all letters other than the first is at most $\rho_1$. For a site of degree $c+1$ this follows by viewing the highest polynomial as a highest vector in the letters other than the first, expanding by the other sites' first-letter degrees and using Pieri. More explicitly, a component of degrees $e_l$ in the other letters belongs to $\bigotimes_l\operatorname{Sym}^{e_l}\mathbb C^{L-1}$, and each horizontal strip of length $e_l$ must fit in $\rho$. Since $\rho_1\le q\le c$, every term is divisible by $\prod X_l$. Division preserves the highest conditions and the site symmetry. Use $\rho_1=0$ for the empty tail.

We check the passage to cohomology. In one isotypic summand of type $\gamma$ the largest first-letter weight is $\gamma_1$. Its space is the $\mathrm{GL}_{L-1}$ type $\rho$ with the same multiplicity, by the branching rule. It is generated by the full highest vectors under changes of the remaining letters. Multiplication by $\prod X_l$ commutes with those changes, hence is an isomorphism onto this space for $\gamma'$ too. In the Lie algebra cochains on this summand the duals of shears from the first letter lower its weight by one, and all other shear duals preserve it. At weight $\gamma_1$ we therefore see just the cochains on the maximal space involving only shears from the second binary letter. This is a subcomplex because the differential preserves the first-letter weight. The isomorphism above intertwines these cochains in every degree, including the transverse extraction.

By $\pi(1)=1$, the binary highest part in (13) has precisely first-letter weight $\gamma_1$. For the target $\gamma'$ it has weight $\gamma_1+n$. The preceding cochain isomorphism is thus an isomorphism on the indicated highest spaces. This proves invertibility on the filtration quotient. Identifying consecutive multiplicity spaces by these isomorphisms gives the ordinary section module on $\mathbf P^1$ with the coefficient action of the degree-$n$ Veronese map. When $n=0$, the shear cohomology is constant and the binary weight $-p-2d_2$ is nonnegative by dominance in (13). Use a constant copy of $H^0(\mathbf P^1,\mathcal O(-p-2d_2))$.

Finally, $\bigwedge^j U_c$ is the space of alternating binary polynomials on $j$ sites. Division by all pair brackets gives the sections of $\mathcal O_{\mathbf P^j}(c+1-j)$ by binary factorization. The coefficient action is the usual one on the free degree-$j$ factor. Splitting a symmetric multilinear coefficient between $n$ sites and $j$ sites is pullback along multiplication of forms. In combination with the first factor this is exactly $g$ in (17). Since $j\le s\le a$, the second twist is nonnegative. $\square$

The filtration of Lemma 5 is used **after fixing $j$ and taking shear cohomology**. Neither its terms nor the splittings of the multiplicity spaces have to commute with the outer differential. The incidences (5) only use the graded coefficient action, for $c\ge a$.

## 6. Divisors of a form with a repeated root

We now calculate the incidence groups for one quotient of (17). By Section 2 they are the cohomology on the scheme
$$
       HL'=x^nW,\qquad \deg H=s-i,\qquad \deg L'=i                             \tag{18}
$$
of the line bundle with twists $(D,s-i)$ on $(H,L')$ and $(-p-2d_2,1-j)$ on $(x,W)$. We use $L'$ for the second factor to distinguish it from the length $L$.

**Lemma 6.** The twisted structure sheaf in (18) has a filtration indexed by words of length $n$ in two letters $H,L'$. Write $r$ for the number of $L'$ letters, $t=i-r$, and $R$ for the number of pairs with $H$ before $L'$. Retain only words with $0\le t\le j$. The quotients are direct images from
$$
                  \mathbf P^1\times\mathbf P^{j-t}\times\mathbf P^t
$$
of line bundles of degrees
$$
 \begin{gathered}
       e=(n-r)(D-t)+r(s-i)-p-2d_2-2R,\qquad
                     D+1-j,\qquad 1-t .                                      \tag{19}
 \end{gathered}
$$
The map sends $(x,H_0,L_0)$ to $H=x^{n-r}H_0,\ L'=x^rL_0,\ W=H_0L_0$. In particular $t\ge2$ gives no cohomology.

**Proof.** Split off one linear factor with the remaining form temporarily arbitrary. For current degrees $h',i'$ use the equation $HL'=xW'$ with $\deg W'=h'+i'-1$. On monic charts one eliminates $W'$ by division by $x$, with sole equation $H(\alpha)L'(\alpha)=0$ where $\alpha$ is the root of $x$. The restriction to the component $x\mid L'$ is onto. Its kernel is the structure sheaf on $x\mid H$ multiplied by the equation $L'(\alpha)$. Indeed in the polynomial ring the ideal of this second factor modulo the product is a free rank-one module over the quotient by the first factor. Globally that equation is the resultant of $x,L'$, of bidegree $(i',1)$ in their coefficients. Thus the kernel carries twists $-i'$ on $x$ and $-1$ on $L'$. A branch trying to divide a degree-zero form is absent. When $i'=0$ the twist on the point has no effect and the cost on $x$ is zero.

This exact sequence survives imposing any further factorization of $W'$ and identifying roots. Both component sheaves, before the extra twists, are obtained by smaller finite flat product maps over $(x,W')$. Twisting by a line bundle preserves flatness over that base. In particular the quotient is flat, which ensures exactness after base change. Iterating with $W'=x^{n-1}W$ and then its successors therefore retains the scheme multiplicities at coincident roots. Each final map is a closed immersion, as is seen by the successive divisibility conditions.

A letter $L'$ pulls the current second twist onto $x$. A letter $H$ pulls $D$ onto $x$, subtracts the current $i'$ there and reduces the twist on the remaining $L'$ by one. Each such $H$ costs $t$ plus the number of later $L'$ letters at the time of the step, and each later $L'$ loses one more from its reduced twist. Thus the total subtraction is $(n-r)t+2R$. The twist on the final $L_0$ is $s-i-(n-r)+1-j=1-t$, while $H_0$ has degree $D+1-j$ after pulling back the twist on $W$. This proves (19). On $\mathbf P^t$ the twist $1-t$ is acyclic for $t\ge2$. $\square$

**Lemma 7.** Under (1)–(2), every highest weight $w$ in the incidence cohomology of (12) for $s\le a$ satisfies $w+T_i<t_0$.

**Proof.** We can bound each quotient of the two filtrations separately by the long exact sequences. For $t=0,1$ the last factor of (19) is trivial in cohomology and the middle factor has weight at most $(j-t)(D+1-j)$. First use the signed degree $e$ on the line. From $sD+T_i-i\Delta=ab-2i(u+i)$,
$$
 \begin{aligned}
 e+(j-t)(D+1-j)+T_i
  &=ab-p-2d_2-j(j-1)-2i(u+i)-2R-2t(n-r).
 \end{aligned}                                                               \tag{20}
$$
This uses $t(t-1)=0$. If $e\ge0$ the estimate follows from (15). If $e=-1$ there is no contribution.

If $e\le-2$, the true line weight is $-e-2$. Since $R\le(n-r)r$, $D\ge s+i$ and $i=r+t$, we have
$$
          e\ge n(s-i)-p-2d_2 .
$$
For $n>0$, (14) gives $p+2d_2\le nq$, and for $n=0$ the left side is nonpositive by (13). Hence $e<0$ requires $i>s-q$, and
$$
       -e-1\le n(q-s+i)\le s(q-s+i)\le i^2 .
$$
For the last step use $q\le s/2$ and $i(s-i)\le s^2/4$. The correction $2(-e-1)$ is paid for by $2i(u+i)$ in (20), leaving the whole saving in (15). This proves the lemma. $\square$

## 7. The ordinary inequality

**Proof of Theorem 1.** Lemmas 3 and 7 with (11) exclude positive and negative total degrees from $|w-t_0|\le T_i$. Hence $Z_i$ has nonnegative highest multiplicities throughout that interval for $i>0$. In (6) the $i=0$ terms agree by binary reciprocity. For the other terms put
$$
        D_i=G(u+i,k-i)-\mathbf1_{\{i\le u\}}G(k+i,u-i).
$$
Its weights lie in $[-T_i,T_i]$ and their coefficients are nonnegative by [the binary Gaussian comparison](../binary-diagonal/Diagonal.md#6-the-required-binary-weight). This calculation requires only $0\le u<k$ and $1\le i\le k$. In outline, when $i\le u$ use the Vandermonde to compare exterior orders $u+i,u-i$ of $U_{u+k-1}$. For even $u+k$ exterior Lefschetz gives an injection. For odd $u+k$ take complements to bring both orders below the middle and use the consecutive Gaussian differences in the cited calculation. At odd gap we only use positivity of the weight coefficients.

Write $y$ for the binary torus parameter. By (7) and the binary string rule,
$$
   [U_{t_0}]\,(U_w D_i)
      =[y^{t_0-w}]D_i-[y^{t_0+w+2}]D_i=[y^{t_0-w}]D_i\ge0 .
$$
The result is zero outside the interval, proving nonnegativity of the contribution for each $s\le a$. When $a<s\le b$ only the target term of (4) occurs. Equation (16) excludes all its negative cohomological degrees at $t_0$. This proves $T\ge S$. $\square$

**Proof of Corollary 2.** We give the asymptotic dependencies separately. On any sequence of failures with $a\to\infty$, the [quadratic second row result](../quadratic-second/Second.md#1-result-and-outline) implies $B=o(a^2)$. With $q\le(1-\delta)a$, we have $p\le (a-2)(1-\delta)a$, so $A\ge\delta a^2/2$ eventually. The [first row estimate](../binary-minors/Minors.md#1-the-first-row) therefore implies $p<a^{9/5}(\log a)^5$ eventually. The [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) gives $q+64\lceil80\sqrt B\log a\rceil+1>a$, so $\sqrt B\ge \delta a/(10^4\log a)$ eventually.

If (3) holds, $L\ge z\ge(1+\epsilon)\sqrt{2B}$, and $q/z\le p/z^2=o(1)$. Thus $L(L-2q)\ge z(z-2q)>2B$ eventually, and (2)(a) also holds. This contradicts Theorem 1. Under the other hypotheses $A\ge\delta a^2$ and $z\ge\epsilon a$ the same first row bound immediately gives $q=o(a)$, and $B=o(a^2)$ suffices for (1) and (2)(a). The cases $q\le1$ follow from [the column comparison](../polarized-quotient/Comparison.md#5-endpoints). $\square$

In particular a sequence of failures with $q\le(1-\delta)a$ would have
$$
              \limsup \frac{z}{\sqrt{2B}}\le1 .
$$
Whenever (1) holds, failure also requires $p+q-1-z\ge2(L-1)+f$. These restrictions supplement [the earlier bounds on the area and missing rows](../binary-diagonal/Diagonal.md#7-consequences-for-a-possible-sequence-of-failures).

## 8. Examples and limits of the argument

**Finite examples.** At $a=11,b=13,\nu=(3^4,2^3)$ and $B=10$ we have $2B=z(z+1)$, $L(L-2q)=27$, and equality in the bound of (b). Only (a) applies. The two multiplicities are $5$ and $32$.

For (b) take $a=15,b=16$ and $\nu=(3,2^6,1^2)$. Then $L=11$, $p=17$, $q=3$, $z=1$, $f=2$. At $B=27$ the tests are $54\le55$ and $18<22$. For $\lambda=(196,27,3,2^6,1^2)$ the two ordinary multiplicities are $268\,164$ and $332\,153$. The [calculation](examples.py) compares a transposed character extraction with (4) and (6) evaluated by mixed characters.

**A boundary of the proof.** Take $a=8,b=11$, $\nu=(3,2^5)$ and $B=7$. Here $L=8$ and $p=13$. Condition (1) holds but (2)(a) fails and the two sides of (2)(b) are both $14$. At $t_0=61$ the four target contributions in (4), ordered by $s=8,9,10,11$, are
$$
                         2,\qquad19,\qquad9,\qquad -1 .
$$
Thus the last coefficient is genuinely negative. The [direct check](shuffles.py) gives $S=1,T=29$ for the whole partition. Replacing the strict inequality in (b) by a weak one would invalidate termwise positivity. This example does not disprove that strengthened ordinary inequality.

**Two families with positive source.** Let $N\ge128$ be an integer. Set
$$
    a=2^N,\quad b=a+1,\quad d=\lfloor a/N\rfloor,\quad r=\lfloor a/(10N)\rfloor .
$$
In both examples use $A=ab-B-p$. We use the polynomials $H_j,F$ of [the binary diagonal examples](../binary-diagonal/Diagonal.md#8-a-family-with-positive-source). For $a$ column arguments write $X_i,Y_i$ for their first two entries and $[I]$ for the leading minor on the ordered columns $I$. Then
$$
       H_j=\sum_{|I|=j}[I]^2\prod_{l\notin I}X_l^2,\qquad
       F=\sum_{\text{perfect matchings}}\prod_{\{i,l\}}[i,l]^2 .
$$
Both are nonzero highest polynomials of degree two per site, symmetric in the sites, with weights $(2(a-j+1),2^{j-1})$ and $(a,a)$.

1. Take $L=\lfloor a/3\rfloor$, $q=2N^2$, $\nu=(q^{L-2})$ and $B=q+ad$. Now $z=L-2$, so (2)(a) holds, and (b) fails. Use the source vector $H_L^{q/2}F^d$.
2. Put $L=\lfloor3a/5\rfloor$, $t=5r$ and take
$$
        \nu=(2+4r,2+2r,2^{L-t-4},1^t),\qquad
        B=2+4r+\binom t2+2t+ad .
$$
Here $p=2(L-2)+r$, $z=1$ and $p+q-1-z=2(L-2)+5r<2(L-1)+t$. Thus (b) holds and (a) fails. We construct a highest polynomial $J_{L,t}$ of uniform degree $2t$ with tail $(2^{L-t-2},1^t)$ and second part $2+\binom t2+2t$. The desired vector is $J_{L,t}H_3^rH_4^r F^d$.

In both cases the displayed degree per site is at most $b$, so complete the vector by a nonnegative power of $\prod_l X_l$. For the size estimates, $2N^2<a/1000$ by monotonicity from $N=128$, $r\le a/1280$, $t\le a/256$, $d\le a/128$, and $L>.32a$. These give $q<a/100$, $p<a^2/100$, $B<a^2/100$ and (1), as well as dominance and the asserted degree bounds.

To construct $J_{L,t}$, work on the chart $X_i=1$ with $y_i=Y_i$. For every size-$L$ subset $I$ of the columns and anchor $l\notin I$, take the product of $[I]$ with the following second determinant on $I$. Its first $L-t$ rows are the original first $L-t$ rows. Its last $t$ rows consist of
$$
               (y_i-y_l)^2,\ (y_i-y_l)^3,\ \ldots,\ (y_i-y_l)^{t+1}
$$
as functions of the column index $i$. Sum the products. The order of the columns in $I$ does not matter. In the second determinant expand in the last $t$ rows. On a size-$t$ subset $T'$ the minor is, up to a consistent sign,
$$
           \prod_{i\in T'}(y_i-y_l)^2
                        \prod_{i<j\text{ in }T'}(y_j-y_i).
$$
Homogenize by replacing differences by the corresponding binary brackets, restoring the complementary minor of height $L-t$, and padding each site with its first letter to degree $2t$. The anchor has degree $2t$, the sites of $T'$ have degree $t+2\le2t$ including $[I]$, and the other sites of $I$ have degree two. Each term is a product of leading minors and first letters, so is highest with exactly the stated weight. The uniform homogenization is symmetric because the chart expression is symmetric.

Finally the second determinant is unchanged upon replacing $y_i-y_l$ by $y_i$ in all its powers. The rows $1,y_i$ are already present and the change of rows is unit triangular. Choose real columns whose last $t$ entries are $y_i^2,\ldots,y_i^{t+1}$ and whose remaining rows complete the matrix to rank $L$, possible for distinct $y_i$. Every summand is now a square and at least one is positive.

**Overlap.** In both examples $B\sim a^2/N$, $b-L$ is linear in $a$ and $p=O(aN^2)$. In the first, $b-L>L$ defeats the numerical condition of the [earlier diagonal test](../binary-diagonal/Diagonal.md#1-the-comparison). In the second, $z=1$ and $B\le q+a(b-L)$ defeat its other requirement. Here $p>a$ even though the third part occurs only once. Neither family meets either asymptotic alternative of that draft, and $q$ grows in both. This compares specific criteria only. We make no claim of priority or disjointness from all earlier arguments.
