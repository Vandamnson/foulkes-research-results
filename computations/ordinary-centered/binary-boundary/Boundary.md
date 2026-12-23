# Generators and first relations in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent mathematical review of this argument and its inputs is pending.

## 1. A drop of arbitrary size

Let $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $q=\nu_1\ge3$ and $p=|\nu|$. Write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Throughout assume
$$
                            2B\le L(L-2q).                                     \tag{1}
$$
In particular $L\ge2q+1$.

**Theorem 1.** If $\nu=(q,r^{L-3})$ with $1\le r\le q$, then $T\ge S$.

There is no bound on $q-r$ apart from the displayed hypotheses. The [previous consecutive-drop criterion](../binary-ties/Ties.md#1-statement) treated drops of size at most three, with conditions on their sums. Here the potentially large drop is from the third row to the fourth. The gap $b-a$ and the number $a-L$ are unrestricted.

For a more precise statement use the following internal pairs from [the tableau calculation](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound), denoted by C. For $1\le v<L-2$ and $\nu_{v+1}\le h<\nu_v$, put
$$
       \rho_{v,h}=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}).
$$
Retain the pair if $|\rho_{v,h}|\ge2(L-1)+\#\{j:(\rho_{v,h})_j=1\}$.

**Theorem 2.** Under (1) suppose every retained pair with $v\ge2$ satisfies
$$
                          v(v-1)+2h>2B .                                      \tag{2}
$$
Then $T\ge S$. A quantitative bound is given in Section 6.

For Theorem 1 there are no internal pairs with $v\ge2$. The proof allows all the pairs at $v=1$ to interact. Such interactions can actually lower the answer, as [a forced rank-one differential](../binary-interaction/Interaction.md#1-a-failure-of-addition) shows.

The argument uses only the first two homology groups of an outer Koszul complex. At fixed site degree the later alternating terms together measure the second syzygies of a graded module. We compare these at an auxiliary site degree $c_*$ and use a marked partition count to change the degree in each of the two orientations. An alternating lift with one extra free argument controls the dependence of the first relations on the degree. It also bounds the rank that must be subtracted after imposing a divisor.

## 2. The shear row and its two maps

We recall the [reduction to negative degrees](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree) and [the incidence construction](../binary-veronese/Veronese.md#2-the-two-complexes) of the repeated-root calculation, denoted by V. Let $U_d=\operatorname{Sym}^d\mathbb C^2$ and use binary characters. Write
$$
             t_0=ab-p-2B,\qquad {\cal G}(c,n)=\operatorname{Sym}^n U_c ,
$$
with zero for $n<0$. For each positive integer site degree $c$ let $N_m(c)$ be the multiplicity space of transverse type $\nu$ in degree-one Lie algebra cohomology for the shears adding the two binary letters to the transverse letters in $\operatorname{Sym}^m(\operatorname{Sym}^c\mathbb C^L)$. Multiplication by pure binary sites gives $N(c)=\bigoplus_m N_m(c)$ the structure of a graded module over $\operatorname{Sym}(U_c)$. At fixed total site count $s$ put
$$
 C_j(s,c)=N_{s-j}(c)\otimes\bigwedge^j U_c,\qquad
 d_j:C_j\longrightarrow C_{j-1},\qquad D_s(c)=\operatorname{im}d_2.            \tag{3}
$$
Use the outer Koszul differential, multiplying one free site into $N$. These terms have cohomological degree $1-j$. Let $\beta_j(s,c)$ denote their homology at exterior order $j$. Thus $\beta_0$ is the space of minimal generators and $\beta_1$ that of first relations. Symmetric multilinear coefficient multiplication at $s$ sites raises $c$ by one, commutes with the shears and the differential, and acts on all images and quotients.

**Input from the reduction.** For $L\le s\le a$ take $u=a-s$, $k=b-s$, $1\le i\le\min(s,k)$, $T_i=(u+i)(k-i)$. Apply the divisor complex $\mathcal I_i$ of V (5) to (3). It is termwise exact as a functor on coefficient modules. It uses twists $c=a+b-s-l\ge a$ at incidence degrees $i-l$ for $0\le l\le i$. Write $\chi_i$ for the incidence Euler character and $H_i^d$ for incidence cohomology. Use the functional
$$
       \Phi_i(Z)=[U_{t_0}]\,Z\big({\cal G}(u+i,k-i)-{\cal G}(k+i,u-i)\big).
$$
Under (1) this functional is nonnegative on genuine characters and uses only highest weights $w$ with $|w-t_0|\le T_i$, by [V, Section 7](../binary-veronese/Veronese.md#7-the-ordinary-inequality). For $a<s\le b$ omit incidence, evaluate at $c=a$ and use $[U_{t_0}]\, Z{\cal G}(a,b-s)$.

On summing over these indices, $T-S$ is bounded below by the sum of the respective functionals applied to
$$
                     \sum_{l<0}(-1)^{l+1} H^l(\mathcal I_i C_\bullet).         \tag{4}
$$
Indeed C (11) gives this statement first for the full shear quotient by degree-zero kernels. Include its good truncation through shear degree one, using the kernel there. The quotient above this truncation cannot contribute at strictly negative total degrees. At shear degree $v$ such a contribution needs $j\ge v+1$ and hence costs at least $v(v-1)+2h$ in C (12) for internal pairs. This is excluded by (2) for $v\ge2$. The degrees $v\ge L-2$ are excluded by $(L-2)(L-3)>L(L-2q)$ and (1), as in C. The long exact sequence now identifies all strictly negative cohomology groups with those for the truncation. The latter projects by a natural quasi-isomorphism onto the single shear row (3) with its degree shift. We have kept every offset in this row.

**Binary offsets.** We will also use (3) at site degrees down to $c=2q-2$, without incidence. The [shear description V (13)–(14)](../binary-veronese/Veronese.md#4-how-negative-degrees-arise) and [C, Lemma 4](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term) give
$$
       N_m(c)=\bigoplus_{d=0}^{q-2} U_{mc-p-2d}\otimes V_{m,d},
                 \qquad d=h-1,\qquad m\ge L,                                \tag{5}
$$
and zero for smaller $m$. Missing pairs have zero multiplicity. Here the second binary weight of the highest vector is called the offset. For an allowed $h$ the dimension of $V_{m,d}$ is the dimension of $\mathfrak S_m$ invariants in $\mathbf S_{\rho_{1,d+1}}E_m$, with $E_m$ the sum-zero permutation representation.

For the lower twists in (5), the same arguments work since $c\ge q$ excludes a shuffle moving the first binary index past a transverse index. Indeed that would give $q=\gamma_1+2$ for a full shape with $\gamma_1\ge c$. At positive site count the contributing full shapes have length $L$ and tail $\rho_{1,h}$, of size at most $(L-1)q$ and largest part at most $q$. Their first row is at least $c$ when $m\ge L$. First-letter dehomogenization and its inverse therefore apply, since no individual transverse degree can exceed $q$. At site count zero the degree-one cochains have no such transverse type. This proves the same multiplicity assertion at the lower twists.

Filter by offsets at least $d$, in decreasing order of $d$. Coefficient multiplication preserves this filtration by the binary highest-weight bound. On each graded piece it is multiplication at $m$ copies of a binary argument $X$, with the identity on $V_{m,d}$, by the highest-slice calculation of C, Lemma 4. In particular multiplication by the product of the first coordinates is an isomorphism on each fixed second-weight space up through weight $2q-2$ between successive twists for $c\ge2q-2$. This follows on the graded spaces from the lengths of the strings in (5), since $p+2d\le Lq-4$. It holds also on (3) by the exterior monomial basis. Indeed all offsets are nonnegative, so each exterior exponent is at most $2q-2\le c$. On the other factor the action is triangular for the offset filtration, with the stated isomorphisms on its diagonal.

In Theorem 1 there is no need to bound $B$ by $2q-2$. The use of $2q-2$ here concerns the weights of intermediate spaces.

## 3. An alternating lift

Write $N_m^+(c)$ for the image of $U_c\otimes N_{m-1}(c)\to N_m(c)$. Then $N_m/N_m^+=\beta_0(m,c)$. Let $W_{m,d}(c)\subseteq V_{m,d}$ be the multiplicity subspace in (5) for $N_m^+(c)$. This is a decomposition of binary modules at each $c$. The coefficient action need only preserve the filtration. Its first-coordinate transition is an isomorphism on the images and quotients in weights up through $2q-2$, since it is so on the source and target of multiplication. The same is true on intersections with the offset filtration and hence on the associated graded pieces. We can therefore write $W_{m,d}$ independently of $c$ for $c\ge2q-2$.

Set $m=s-1$, $P_d=p+2d$, $K=q+1$. We have
$$
                   D_s(c)\subseteq N_m^+(c)\otimes U_c.                       \tag{6}
$$
Filter both sides by the offset of $N_m^+$. Use $X$ for its binary argument and $Z$ for the free one, and denote the determinant by $[X,Z]$.

**Lemma 3.** For $c\ge2q-2$ the graded piece of $D_s(c)$ at offset $d$ contains the entire subspace
$$
          [X,Z]^K\big(U_{mc-P_d-K}\otimes U_{c-K}\big)\otimes W_{m,d}          \tag{7}
$$
in the graded piece of (6).

**Proof.** We may suppose $m\ge L+1$. Take a highest vector in $N_m^+$ at offset $d$, with multiplicity vector $w\in W_{m,d}$. Choose a highest preimage under multiplication by one site, using complete reducibility at fixed $c$. Write $Y$ for the site to be multiplied in. The terms of that preimage, including their multiplicity vectors, are
$$
          [X,Y]^e X_0^{D-e}Y_0^{c-e}\otimes v_f,\qquad
          D=(m-1)c-p-2f,\quad e=d-f\ge0,\quad v_f\in V_{m-1,f}.             \tag{8}
$$
Here $X$ initially denotes the argument of the string at $m-1$ sites. Formula (8) is the highest-vector form of the binary tensor product rule. For each term replace the polynomial by
$$
           [X,Y]^e[X,Z]^K X_0^{D-e-K}Y_0^{c-e}Z_0^{c-K}                       \tag{9}
$$
and alternate by subtracting the expression with $Y,Z$ interchanged. The exponents are nonnegative since $e\le q-2$, $c\ge2q-2\ge K$ and
$$
            D\ge L(q-2)+4\ge 2q-1.
$$
Identify the exterior square with alternating tensors by $t^i\wedge t^j\mapsto Y^i Z^j-Y^j Z^i$ on the affine chart. Then $d_2$ multiplies the first free argument into the symmetric sites. Thus (9) contributes the difference between multiplication in $Y$ and the corresponding operation on the exchanged term.

For the unexchanged expression the factor $[X,Y]^e$ excludes output offsets below $f+e=d$. On the summand at offset $d$ the projection in $X,Y$ simply divides by $[X,Y]^e$ and restricts $Y=X$, followed by the same multiplicity map as in (8). Indeed after division the largest binary type is the product on the diagonal and occurs once. This normalization agrees with (8) even with coefficients in the spectator variable $Z$. After summing over $f$, the result in the graded piece is
$$
                   [X,Z]^K X_0^{mc-P_d-K}Z_0^{c-K}\otimes w .
$$
In the exchanged term the factor $[X,Y]^K$ forces offset at least $f+K>d$. Thus it cannot change this result.

To obtain the whole of (7), replace $K$ in (9) by any integer $l$ with $K\le l\le c$. This still works since $D-e\ge c$ by $(m-2)c\ge (L-1)(2q-2)\ge p+2f+e$. Each such $l$ gives the highest vector of the corresponding summand in (7). Binary equivariance proves the lemma. $\square$

**Corollary 4.** The coefficient module $D_s$ has a filtration with factors (7) and strings
$$
                   U_{sc-p-2(d+l)},\qquad 0\le l<K,                           \tag{10}
$$
all with constant multiplicities. The coefficient action on (7) is evaluation at $m$ copies of $X$ and one $Z$, and on (10) at $s$ copies of one argument.

**Proof.** The ambient graded piece in (6) has the two-argument coefficient action from (5). Indeed one can expand a symmetric multilinear coefficient in the two coordinates of the free site. Its two coefficients are symmetric multilinear on the other sites. Filter it further by bracket powers in $X,Z$. Its subspace (7) is a coefficient submodule, and each lower bracket quotient is (10) with the diagonal action. Intersect this filtration with the graded image. On each quotient the multiplicity subspace is constant because $d+l\le 2q-2$. In detail, in such a second weight the first-coordinate transition is an isomorphism on the ambient terms and on $D_s$ by (3). It preserves every offset step and induces isomorphisms there by (5). On the associated two-argument spaces it also induces isomorphisms on every bracket step in the same weight range, by the monomial basis after division. Isomorphisms on an ambient space carrying each of two subspaces onto its counterpart do the same on their intersection. Taking the top weight of each surviving string gives the assertion. $\square$

## 4. Bounding the rank after incidence

Fix $s\le a$ and $i>0$ as in Section 2. All statements about incidence cohomology in this section are on $|w-t_0|\le T_i$.

**Lemma 5.** The modules $C_j(s,-)$ and $D_s$ have no positive incidence cohomology on this interval.

**Proof.** For $C_j$, filter using (5) and apply the [word filtration of V, Lemma 6](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root) to each term. In its notation $n=s-j\ge L$, the first twist before incidence is $nc-P_d$ and the second is $c+1-j$. The same calculation applies to each string (10) with $n=s,j=0$ and $d$ replaced by $d+l$. In both uses write $d'$ for the offset, so $d'\ge0$ and $P_{d'}\le nq$. For (10) this follows from $s\ge L+2$ when the image is nonzero and $p+2(2q-2)\le(L+2)q$.

Only words taking $t=0,1$ roots of the free factor can contribute, since the twist on their projective space is $1-t$. All positive cohomology requires line degree $e\le-2$. By V (19)–(20), $e\ge n(s-i)-P_{d'}$, and any resulting highest weight satisfies
$$
          w+T_i\le ab-p-2d'-j(j-1)-2i(u+i)-2e-2.
$$
But $2i^2+2e\ge2i^2+2n(n-i-q)\ge 3n^2/2-2nq>L(L-2q)$. This excludes the interval by (1).

For (7) use [the simultaneous incidence theorem](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility) at $j=1$, $m=s-1\ge L+1$, $K=q+1$ and $P=P_d\le Lq$. Its degree-one test holds since
$$
                     mK-P_d-K\ \ge\ L(q+1)-Lq\ge0.
$$
The exterior power has order one, so its module is exactly (7) after the invariant bracket is removed. The lemma follows by the long exact sequences of the filtrations. $\square$

Define the virtual coefficient module
$$
                  R_s(c)=\sum_{j\ge2}(-1)^j C_j(s,c)-D_s(c).                  \tag{11}
$$
In the spectral sequence taking incidence first, Lemma 5 leaves only degree zero on the interval. Thus (4) there is
$$
        \sum_{j\ge2}(-1)^j\chi_i(C_j)
          -\operatorname{im}\big(H_i^0(C_2)\longrightarrow H_i^0(C_1)\big) .
$$
The image factors through $H_i^0(D_s)$, which equals $\chi_i(D_s)$ there. It follows that (4) dominates $\chi_i(R_s)$ on the required interval. This argument only bounds the rank. It does not require that incidence sections map onto those of the image. At $s>a$ formula (11) gives (4) exactly.

The [common-root identity V (6)](../binary-veronese/Veronese.md#2-the-two-complexes) applies additively to (11). Indeed its terms have filtrations by the section modules in (5) tensored with the exterior sites, or by (7) and (10). They have the multiplication action of the displayed repeated root and free factor and nonnegative section twists at every $c\ge a$. Thus their incidence Euler characters reassemble the two degree evaluations, with the $i=0$ pieces cancelling. Define
$$
        P(n,c)=[U_{t_0}]\sum_{s\le n}R_s(c)\,{\cal G}(c,n-s)
                                  \qquad (n,c)=(a,b),(b,a).
$$
The positivity of the functionals in Section 2 now gives
$$
                            T-S\ge P(b,a)-P(a,b).                              \tag{12}
$$

## 5. Changing the degree using only the first relations

For a binary representation at $s$ sites and twist $c$, encode each string $U_{sc-p-2w}$ by $x^w$. This records its highest vector. Use $y$ to mark the site count. Let $N(y,x)$ and $g(y,x)$ encode $N_s(c)$ and $\beta_0(s,c)$, respectively, summed over $s$. They are independent of $c\ge2q-2$ by (5) and Section 3. Let $r_c(y,x)$ encode $\beta_1(s,c)$.

**Lemma 6.** For $c\ge c_*\ge2q-2$ we have
$$
                    r_c=r_{c_*}+y\,g\sum_{l=c_*+1}^c x^l .                    \tag{13}
$$
The coefficient of $y^s$ in $g$ is supported on $s\ge L$ with $w\le q-2$. For $r_c$ the corresponding bounds are $s\ge L+1$ and $w\le c+q-2$.

**Proof.** As a binary character $\beta_1=C_1/D_s-N_s+\beta_0$. By (6), the character of $C_1/D_s$ consists of
$$
           \beta_0(s-1,c)\otimes U_c,\qquad
                \big(N_{s-1}^+(c)\otimes U_c\big)/D_s(c).
$$
The second character has only strings of offsets $d+l$ with $0\le l<K$ and multiplicities independent of $c$, by Lemma 3 and the proof of Corollary 4. For the first character each offset $d$ of $\beta_0$ gives exactly one string at each $d,d+1,\ldots,d+c$ by the binary tensor product rule. Indeed $(s-1)c-p-2d\ge c$ for $s-1\ge L$ and $c\ge2q-2$. This proves (13), and the supports follow already from the first two terms in (3). $\square$

Choose an auxiliary site degree $c_*$ satisfying
$$
      \max\left\{2q-2,\left\lceil\frac{p+2B}{L}\right\rceil\right\}
                          \le c_*\le L .                                      \tag{14}
$$
Such a choice exists since $p\le (L-2)q$ and (1) holds. Put
$$
        G_c(y,x)=\prod_{l=0}^c(1-yx^l)^{-1},\qquad
        \mathcal P_c=N+(r_c-g)G_c .                                           \tag{15}
$$
For $n\ge L$, $c\ge c_*$, we claim
$$
 [y^n x^B]\mathcal P_c
   =[U_{nc-p-2B}]\sum_{s\le n}R_s(c){\cal G}(c,n-s).                           \tag{16}
$$
In particular this gives $P(n,c)$ of (12) at the two original orientations. To check it, rewrite (11) as
$$
          R_s(c)=\sum_{j\ge0}(-1)^j C_j(s,c)-\beta_0(s,c)+\beta_1(s,c).
$$
The full alternating part after convolution gives $N_n(c)$ by the reciprocal exterior and symmetric series. For the other two terms use the binary highest-weight difference. Multiplying the weight polynomial of a string by $1-x$ changes it to $x^w-x^{sc-p-w+1}$. In the generator term $sc-p-w\ge Lc-p-(q-2)$, and the same lower bound holds in the first relation term by Lemma 6. This is at least $B$ by (14) and $B\ge q$. Thus only the first monomial can contribute. The symmetric factor has weight polynomial $[y^{n-s}]G_c$, proving (16).

**Lemma 7.** At the fixed degree $c_*$,
$$
            [x^B y^{n+1}]\mathcal P_{c_*}\ \ge\
                           [x^B y^n]\mathcal P_{c_*}\qquad(n\ge L).             \tag{17}
$$

**Proof.** Choose a minimal homogeneous free presentation of $N(c_*)$ over $\operatorname{Sym}(U_{c_*})$, equivariant for the binary group. The two free modules $F_0,F_1$ are generated by $\beta_0,\beta_1$ at degree $c_*$. For clarity, choose binary equivariant lifts of the generators modulo the positive ideal at each site count. They generate by induction on site count. The kernel modulo that ideal identifies with $\beta_1$ by the Koszul long exact sequence, since the first module is free and the generators are minimal. Lift these classes in the same way. Only finite-dimensional splittings are needed at each site count.

Let $Z=\ker(F_1\to F_0)$. The exact sequence
$$
                   0\to Z\to F_1\to F_0\to N(c_*)\to0
$$
identifies (16) at this degree with the multiplicity of $U_{nc_*-p-2B}$ in $Z_n$. Multiplication by the highest monomial of $U_{c_*}$ maps its highest vectors injectively into the highest vectors of weight $(n+1)c_*-p-2B$ in $Z_{n+1}$. It is injective because $Z$ is a submodule of a free module. This proves (17). $\square$

## 6. The comparison and a strict family

Set $k_*=c_*+1$ and use the [marked partition polynomials](../binary-jets/Jets.md#1-the-comparison)
$$
 F_{j,k_*}(H,W)=\sum_{\mu\subseteq W^H,\ t(\mu)\ge j}
                    \binom{t(\mu)-1}{j-1} x^{|\mu|},
$$
where $t(\mu)$ counts distinct part sizes at least $k_*$. Set the polynomial to zero for a negative side. Put
$$
            M_j(s)=F_{j,k_*}(b-s,a)-F_{j,k_*}(a-s,b).
$$
Since $s\ge L$ implies $s\ge c_*$ by (14), these polynomials are coefficientwise nonnegative for $s\ge L$ by [the marked comparison, Corollary 3](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison).

**Proof of Theorem 2.** Put $E=G_c/G_{c_*}$ and $J=\sum_{l=k_*}^c yx^l$. By (13) and (15),
$$
       \mathcal P_c-\mathcal P_{c_*}
          =r_{c_*}G_{c_*}(E-1)+gG_{c_*}(EJ-E+1).                              \tag{18}
$$
The product $G_{c_*}(E-1)$ counts multisets of parts from $0$ through $c$ with at least one distinct size above $c_*$. In the second term, $EJ$ marks one distinct high size by removing a copy. Subtracting $E-1$ leaves weight $t-1$ for $t\ge1$ such sizes and zero otherwise. The low parts, including zeros, are supplied by $G_{c_*}$ in both cases. These are exactly the two marked polynomials at fixed number of parts, with zeros padding the height.

Combining (12), (16), (17) and (18) proves
$$
 \boxed{\quad
 T-S\ge [x^B]\sum_{s=L}^b\left(
              ([y^s]r_{c_*})M_1(s)+([y^s]g)M_2(s)\right)\ge0 .
 \quad}                                                                       \tag{19}
$$
The two multiplicity polynomials have nonnegative coefficients since they describe actual binary modules. This proves Theorems 2 and 1. $\square$

There is a useful lower bound requiring no ranks. At $s=L$ every summand of (5) is a generator because $N_{L-1}=0$. Thus one may keep just the term
$$
      [x^B]\,M_2(L)\sum_{d=0}^{q-2}x^d\dim(\mathbf S_{\rho_{1,d+1}}E_L)^{\mathfrak S_L}
                                                                                \tag{20}
$$
with invalid offsets omitted.

**Corollary 8.** Take $q\ge6$, $L=3q$, $1\le H\le\lfloor q^2/2\rfloor$, $a=L+H$, any $b>a$, and
$$
                 \nu=(q,2^{L-3}),\qquad B=H+4q-1,\qquad A=ab-p-B .
$$
Then $T>S$.

**Proof.** Here $p=7q-6$, $2B\le q^2+8q-2\le 3q^2=L(L-2q)$ and $p+2B\le q^2+15q-8\le L(2q-2)$. This gives a partition and permits $c_*=2q-2$. At $h=2$, $d=1$ we have $\rho=(q-1,2^{L-2})$. Removing a determinant square, which is trivial on permutations of $E_L$, gives $\operatorname{Sym}^{q-3}E_L$. It has a nonzero invariant because $q-3\ge3$ is a sum of twos and threes, and the degree-two and degree-three power sums on the sum-zero space are nonzero. The product of the required powers is nonzero.

With $k_*=2q-1$, compare the two rectangles in $M_2(L)$. Their common rectangle cancels. The target has the extra diagram $(k_*+1,k_*,1^{H-1})$ of height $H+1$ and area $H+2k_*=B-1$. Its weight is one. A source diagram outside the common rectangle with two allowed distinct sizes has area at least $a+1+k_*>B-1$. Thus (20) is at least one. $\square$

For these shapes the entire interval $2\le h\le q-1$ at $v=1$ passes the size test, since $|\rho_{1,h}|=2L+q+h-7\ge 2(L-1)$ and there are no ones. Its length $q-2$ exceeds three. Hence neither the interval-length hypothesis of [the consecutive-drop theorem](../binary-ties/Ties.md#1-statement) nor [the single retained pair test](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound) applies. The comparison here concerns those criteria. There is no claim of priority over every other method for particular shapes.

For example, $q=6$, $L=18$, $H=1$, $a=19$, $b=20$ gives $\lambda=(320,24,6,2^{15})$. Formula (20) gives one. The [direct ordinary calculation](ordinary.txt) gives $S=118037$ and $T=670990$. The unbounded-site-degree calculation would overcount the two multiplicities by $161$ and $871$, respectively.

The strict family permits an unbounded drop and a number of missing rows quadratic in $q$. The proof of Theorem 2 uses the reduction to shear degree one essentially. With other contributing shear degrees, the terms crossing total degree zero involve more than first relations, and a separate argument is needed. The unrestricted conjecture remains open.
