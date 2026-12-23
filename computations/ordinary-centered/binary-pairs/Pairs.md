# Two interacting corrections in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent review of this proof and its inputs is pending. The ordinary Foulkes conjecture remains open in this work.

## 1. Statement

Fix $b>a$, a partition $\lambda=(A,B,\nu)$ of $ab$, $4\le L=\ell(\lambda)\le a$, $q=\nu_1\ge3$ and $p=|\nu|$. Put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                   t_0=ab-p-2B.
$$
We continue to assume
$$
                              2B\le L(L-2q).                                   \tag{1}
$$

**Theorem 1.** Suppose that the parts below row two take the two values $q$ and $q-2$, both present. Write $v$ for the number equal to $q$. Then $T\ge S$ if either
$$
                       v=1\qquad\text{or}\qquad
                  B\le 2a+q-2+\binom v2 .                                    \tag{2}
$$
In particular for $\nu=(q,(q-2)^{L-3})$ the only numerical condition beyond the initial hypotheses is (1).

A more general statement uses [the list of possible corrections](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound). For each $1\le v<L-2$ and $\nu_{v+1}\le h<\nu_v$ form
$$
               \rho_h=(\nu_1-1,\ldots,\nu_v-1,h,\nu_{v+1},\ldots,\nu_{L-2}).
$$
Keep the pair $(v,h)$ when $|\rho_h|\ge 2(L-1)+f(\rho_h)$, where $f$ counts parts equal to one.

**Theorem 2.** Assume (1). Suppose the list consists of exactly $(v,h),(v,h+1)$. Write $r=v+1$, $d=h-v$. Then $T\ge S$ provided
$$
                        r=2\qquad\text{or}\qquad
                    B\le 2a+h+\binom v2.                                      \tag{3}
$$
Section 6 gives an explicit lower bound.

With at most one pair the result is covered by [the tableau comparison, Theorem 2](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound), denoted by C. For Theorem 1 the one internal drop permits just $h=q-2,q-1$ before testing sizes. Thus Theorem 2 and C imply Theorem 1.

The main point is that there can be a map from the first correction in total degree $-1$ to the second in degree zero. Its rank subtracts from the sum of the separate answers. We bound the rank by restriction to one more repeated root. To do this after imposing a divisor we must also bound positive cohomology. The [three-correction example](../binary-interaction/Interaction.md) shows why discarding connecting maps in general would be unsafe.

## 2. The rank in the lower bound

Use [C, Sections 4–7](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree) and [the repeated-root calculation](../binary-veronese/Veronese.md), denoted by V. We recall the inputs explicitly to specify the truncations and signs. Let $U_z=\operatorname{Sym}^z\mathbb C^2$ and $\mathcal G(c,n)=\operatorname{Sym}^n U_c$ as an $\mathrm{SL}_2$ character. Use $G(c,n)$ for the Gaussian polynomial in $x$, with exponents in steps of two down from weight $cn$. Negative sides give zero.

For each $L\le s\le a$ put
$$
 u=a-s,\quad k=b-s,\quad D=a+b-s,\quad
 1\le i\le\min(k,s),\quad \Delta=D-s+i,\quad T_i=(u+i)(k-i).
$$
At this $s,i$ apply the incidence complex of [V (5)](../binary-veronese/Veronese.md#2-the-two-complexes), with site degrees $c=D-l\ge a$, $0\le l\le i$. Use the linear functional on binary characters
$$
 \Phi_i(Z)=[U_{t_0}]\, Z\big(\mathcal G(u+i,k-i)-\mathcal G(k+i,u-i)\big).
$$
By [V, Section 7](../binary-veronese/Veronese.md#7-the-ordinary-inequality) this functional is nonnegative on genuine characters and depends only on the interval $|w-t_0|\le T_i$ of highest weights. For $a<s\le b$ take no incidence, use $c=a$, and take $[U_{t_0}]\,Z\mathcal G(a,b-s)$ with the corresponding radius $a(b-s)$.

At each such index the part of $T-S$ that must be bounded from below is the functional on
$$
                 \sum_{l<0}(-1)^{l+1} H^l(\mathcal R),                          \tag{4}
$$
with the other part nonnegative, by C (11). Here $\mathcal R$ uses the outer Koszul complex on binary sites and the positive shear cohomology, including incidence for $s\le a$. More precisely it is the quotient of the complex of all shear cochains by the subcomplex of shear invariants. C (12) excludes contributions in negative degrees from shear degrees at least $L-2$ under (1). The size test excludes every other internal pair except our two. Take the good truncation through degree $v$ in the shear direction. The quotient has zero cohomology at strictly negative total degrees in the interval, so the inclusion induces isomorphisms there. The truncation projects by a quasi-isomorphism onto the degree-$v$ cohomology row. In that row the part for $h+1$ is a subcomplex and the quotient is the part for $h$. This uses the filtration by second binary weight in C. We retain both parts through degree zero in this row.

For $z=0,1$ let
$$
 I_m^z=\dim(\mathbf S_{\rho_{h+z}} E_m)^{\mathfrak S_m},\qquad
 e_m^z= I_m^z-I_{m-1}^z,\qquad I_{L-1}^z=0,
$$
where $E_m$ is the sum-zero permutation representation. By C, Lemma 4 these are nonnegative increments from nested multiplicity spaces. Write $P=p+2d$. For one copy beginning at $m$, let $J=s-m\ge0$. Before incidence the outer cohomology by C, Lemma 5 lies in total degree $v-J$ including the shear shift and equals
$$
 R_{m,J}(c;P+2z)=
  U_{mc-P-2z-J}\otimes\bigwedge^J U_{c-1}.                                    \tag{5}
$$
An exterior order greater than the dimension gives zero. By C, Lemma 6 incidence for (5) contributes only degree zero in the required interval.

Take the long exact sequence for the two parts. In (4), ranks of connecting maps between two negative degrees cancel. The separate signed answers must be reduced by just the rank, as a character, from degree $-1$ of the quotient to degree zero of the subcomplex. Thus the only loss occurs with
$$
       s=m+r,\qquad
       R_{m,r}(c;P)^{\oplus e_m^0}
          \longrightarrow R_{m+1,r-1}(c;P+2)^{\oplus e_{m+1}^1}.              \tag{6}
$$
For $s\le a$ use the map on degree-zero incidence cohomology. To see this last assertion filter by incidence degree on each side. The connecting morphism respects this filtration, by taking the cone of the inclusion of the subcomplex and projecting to the quotient. At the first page it is the connecting map on outer cohomology at each incidence term. After taking incidence cohomology only filtration degree zero survives at the specified weights. Consequently the map there determines the entire rank, with no extension between filtration degrees. This argument uses concentration on the two separate sides of (6).

## 3. The connecting map

Suppress multiplicity spaces for a moment. Use $X$ for the point on the binary line and $Y_1,\ldots,Y_r$ for the exterior arguments. Put $M=mc-P$. A representative in (5) is an alternating polynomial of degrees $(M,c,\ldots,c)$ divisible by all $[X,Y_l]$, as in C, Lemma 5. Brackets denote two by two determinants. Define $\partial$ by dividing by $[X,Y_1]$ and then setting $Y_1=X$.

**Lemma 3.** In (6) the map is $\partial$ tensored with a linear map between the indicated increment spaces. This linear map can be taken independent of $c$ for $c\ge a$. In particular the rank on incidence cohomology costs at most
$$
                         f_m=\min(e_m^0,e_{m+1}^1)
$$
copies of the rank of the incidence map for $\partial$.

**Proof.** Choose the complements giving C (13) for each part, compatible with raising $c$. At fixed $c$ lift the representative from the first part to the two-part shear row by splitting its two distinct binary types equivariantly. Apply the outer differential. The top binary multiplication vanishes on the cycle. In the second part project at $m+1$ symmetric sites to the increment modulo the space coming from $m$ sites. This computes the target cohomology class. Indeed in the increment decomposition the older copies have zero cohomology in this degree and the new copies have no incoming boundaries in it.

For each inserted site the remaining binary map is from $U_M\otimes U_c$ to $U_{M+c-2}$. By the Clebsch–Gordan rule it is a multiplicity matrix times the first transvectant. For the first slot the operator in coordinates is
$$
   \left.(\partial_{X_1}\partial_{Y_{1,2}}-
          \partial_{X_2}\partial_{Y_{1,1}})\right|_{Y_1=X}.
$$
On $[X,Y_1]F$ it gives $(M+c)F|_{Y_1=X}$ by the product rule and Euler's formula. The other slots give the same operation with their alternating signs canceled by the reordering. All scalars may be absorbed into the matrix.

The coefficient action raising $c$ on (5) is multiplication by a symmetric multilinear form evaluated on $X^mY_1\cdots Y_r$. The restriction $\partial$ changes this evaluation into the one for $X^{m+1}Y_2\cdots Y_r$. The connecting map commutes with this same action by naturality. Therefore consecutive matrices agree, by using a nonzero coefficient multiplication on a nonzero value of $\partial$. Such values exist by (7) below, and the argument takes place in a polynomial ring. This proves the assertion simultaneously on all twists of the incidence complex. $\square$

Define
$$
        J_{m,r}(c;P)=U_{mc-P-2r}\otimes\bigwedge^r U_{c-2}.
$$
There is a short exact sequence of coefficient modules on the twists used here,
$$
 0\longrightarrow J_{m,r}(c;P)\longrightarrow R_{m,r}(c;P)
       \xrightarrow{\partial} J_{m+1,r-1}(c;P+2)\longrightarrow0 .              \tag{7}
$$
The last term includes into $R_{m+1,r-1}(c;P+2)$. Indeed divide out all $r$ brackets in the source. The resulting alternant of site degree $c-1$ is restricted at one site. On the line the evaluation $U_{c-1}\mathcal O\to\mathcal O(c-1)$ has kernel $U_{c-2}\mathcal O(-1)$. Its exterior sequence at order $r$, twisted by $mc-P-r$, gives (7) on sections. The extra bracket in each of the remaining $r-1$ variables comes from alternation after restriction. The kernel has no higher cohomology since $mc-P-2r\ge0$ by $P\le Lq$, $m,c\ge L>2q$, $r\le L-2$. In all applications $q\ge3$, so $L\ge7$.

For incidence on the first term of (7), divide the alternant also by its exterior Vandermonde. On $\mathbf P^1\times\mathbf P^r\to\mathbf P^s$ sending $(X,W)$ to $X^mW$, the line degrees are
$$
                                mc-P-2r,\quad c-r-1.                          \tag{8}
$$
Both are nonnegative. These divisions commute with coefficient multiplication.

## 4. Bounding the rank after incidence

For $s=m+r\le a$ let $H_i^l(N)$ and $\chi_i(N)$ denote incidence cohomology and its Euler character on a coefficient module $N$. In the relevant interval the rank character of $\partial$ on $H_i^0$ is bounded above by
$$
 \chi_i(R_{m,r})-\chi_i(J_{m,r})
                 +\sum_{\substack{l\ge2\\l\ {\rm even}}} H_i^l(J_{m,r}).       \tag{9}
$$
Indeed $H_i^0(J_{m,r})$ injects into the kernel by (7), since the incidence complex starts in degree zero. The middle module has $H_i^0=\chi_i$ in this interval, while $H_i^0(J_{m,r})\succeq\chi_i(J_{m,r})-\sum_{l\ge2,\ l\ {\rm even}}H_i^l(J_{m,r})$ in multiplicities. For $s>a$ use the difference of the two characters at $c=a$ with no extra summands.

The first difference in (9) is the Euler character for the last term in (7). The common-root identity V (6) applies to each of these section modules, since (5) and (8) have higher vanishing at all required twists and the maps to $\mathbf P^s$ are projective. In detail one can sheafify a graded free resolution of the finitely generated section module, pull back along the flat divisor map and take Euler characteristics, as in V. At $c=a,b$ the section spaces give the ordinary inputs to that identity.

For a concise description define
$$
 \begin{aligned}
 U_{m,j}^{(k_0)}(x)
   &=x^{k_0j+\binom j2}
    \bigl(G(a-k_0+1-j,j)G(a,b-m-j)\\
   &\hspace{42mm}{}-G(b-k_0+1-j,j)G(b,a-m-j)\bigr),\\
 M_{m,r}^{(k_0)}(x)
   &=\sum_{j\ge r}(-1)^{j-r}U_{m,j}^{(k_0)}(x)
     =F_{r,k_0}(b-m,a)-F_{r,k_0}(a-m,b).
 \end{aligned}                                                               \tag{10}
$$
The last identity is [the marked-part calculation (8)](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison), hereafter J. All the $M$ used below are coefficientwise nonnegative by J, Corollary 3.

After applying the functionals and summing over incidence indices, the first difference in (9) contributes
$$
                           [x^{B-d}]\,x U_{m+1,r-1}^{(2)}.                     \tag{11}
$$
Indeed the last term in (7) selects $r-1$ distinct exponents in $2,\ldots,c$, with second binary offset $d+1$. The long binary string has highest weight $mc+c-P-2r$, greater than $B-d-1$ by (1) and $m,c\ge L$, $P\le Lq$, $r\le L-2$. Thus its lower endpoint cannot affect the specified coefficient, as in C (18). The same calculation applies directly for $s>a$, when the term from the source is zero.

## 5. The extra incidence terms

Keep $s=m+r\le a$. Apply [V, Lemma 6](../binary-veronese/Veronese.md#6-divisors-of-a-form-with-a-repeated-root) to (8). Let $t$ of the $i$ divisor roots come from $W$ and $i-t$ from $X^m$. The assignment word of length $m$ has $R$ pairs in which a complementary assignment precedes a divisor assignment. The three line degrees on $\mathbf P^1\times\mathbf P^{r-t}\times\mathbf P^t$ are
$$
 \begin{aligned}
 E&=mD-P-2r-(i-t)\Delta-(m-i+t)t-2R,\\
 &\hspace{13mm}D-r-1,\qquad -t-1 .                                           \tag{12}
 \end{aligned}
$$
In particular $0\le t\le r$, $0\le i-t\le m$, $0\le R\le(i-t)(m-i+t)$. The twist on $\mathbf P^t$ has a one-dimensional top group, trivial for the binary group. This is exactly where the previous single-evaluation vanishing would fail.

Put $C_r=\binom{r+1}{2}+r$. The identity $sD+T_i-i\Delta=ab-2i(u+i)$ gives
$$
 E+(r-t)(D-r-1)+T_i
 =ab-p-2\left(d+C_r+i(u+i)+t(m-i)+\binom t2+R\right).                         \tag{13}
$$
If $E\le-2$ one must add $2(-E-1)$ to account for line cohomology in degree one. Such a term is below the required interval. Indeed $E\ge m(s-i)-P-2r$ using the bound on $R$ and $D\ge s+i$. Hence
$$
  2i^2+2E\ge\tfrac32 m^2-2mq+2r(m-2)\ge L(L-2q)+L^2/2.
$$
Also $C_r+t(m-i)+\binom t2\ge0$ since $i\le m+t$ and $t\le r$. Now $d\ge-(L-2)$, and (1) gives the strict exclusion in (13) even after the addition. At $E=-1$ there is no cohomology. Thus in the required interval every contributing line has $E\ge0$ and contributes in degree $t$. The sum of the corresponding multiplicities over words in each degree bounds cohomology in that degree from above by the long exact sequences of the filtration.

For even $2\le t\le r$ set
$$
 \begin{aligned}
 L_{m,r,t}(x)={}&x^{C_r+t(a-r)+\binom t2}G(r-t,D-r-1)\\
          &{}\cdot\bigl(G(a-r+t,k-t)-x^{t(b-a)}G(b-r+t,u-t)\bigr).
 \end{aligned}                                                               \tag{14}
$$
Take all $L_{m,r,t}=0$ for $s>a$.

**Lemma 4.** The extra terms in (9), after applying the functionals and summing over $i$, cost at most
$$
                   [x^{B-d}]\sum_{\substack{2\le t\le r\\t\ {\rm even}}}
                                  L_{m,r,t}(x).
$$

**Proof.** For fixed $i,t$ use (13). The polynomial for $R$ in the assignment words is $G(m-i+t,i-t)$. The binary weight difference in $\Phi_i$, written down from its highest weight $T_i$, is
$$
                 G(u+i,k-i)-x^{i(b-a)}G(k+i,u-i).
$$
It has nonnegative coefficients by V, Section 7. For each $E\ge0$, multiplying by the long string $U_E$ and extracting a highest multiplicity introduces a factor $1-x^{E+1}$. Dropping the subtracted monomial gives an upper bound since the other polynomial factors have nonnegative coefficients. The sum may therefore include all words, even those removed by the line estimate. The full bound for this $i,t$ is the coefficient at $B-d$ of
$$
 x^{C_r+i(u+i)+t(m-i)+\binom t2}G(r-t,D-r-1)G(m-i+t,i-t)
            \left(G(u+i,k-i)-x^{i(b-a)}G(k+i,u-i)\right).
$$
To sum the first product set $j=i-t$. The variable exponent is
$$
 i(u+i)+t(m-i)=t(a-r)+j(u+t+j).
$$
Use the Gaussian convolution
$$
 \sum_j x^{j(U+j)} G(m-j,j)G(U+j,K-j)=G(U+m,K).
$$
It counts a $K$-subset of $U+K+m$ letters with $j$ choices in the final $m$ letters, subtracting the minimum total. Here $U=u+t$, $K=k-t$. For the second product interchange $u,k$ and include $x^{t(b-a)}$. A negative $K$ gives no term. Every permitted $j$ is included, since $t\ge2$, $t\le r$ and $s=m+r$. This gives (14). $\square$

## 6. Restoring the paired contributions

By C, Section 7 the separate contributions are $[x^{B-d}]M_{m,r}^{(1)}$ per copy from the first part, and $[x^{B-d}]x M_{m',r}^{(1)}$ per copy from the second. For each $L\le m\le b-r$ reserve $f_m$ copies at $m$ in the first part and $m+1$ in the second. These reservations are disjoint. Include the latter even when its separate contribution is zero. All unreserved copies contribute their full nonnegative separate bounds.

By Lemma 3, (9), (11) and Lemma 4, each reserved pair contributes at least $[x^{B-d}]$ of
$$
    M_{m,r}^{(1)}+xM_{m+1,r}^{(1)}-x U_{m+1,r-1}^{(2)}
                    -\sum_{t\ge2\ {\rm even}}L_{m,r,t}.
$$
This is a bound on the sum of the contributions using the rank estimate, with no assumption identifying individual copies geometrically. Splitting the selected exponents according as one is present or absent gives
$$
        M_{m,r}^{(1)}=M_{m,r}^{(2)}+x M_{m+1,r-1}^{(2)}.
$$
Also $M_{m+1,r-1}^{(2)}+M_{m+1,r}^{(2)}=U_{m+1,r-1}^{(2)}$ by the alternating sum. Thus the polynomial for a reserved pair is
$$
 \boxed{\quad N_{m,r}=M_{m,r}^{(2)}+x^2 M_{m+2,r-1}^{(2)}
                      -\sum_{\substack{2\le t\le r\\t\ {\rm even}}} L_{m,r,t}.\quad}   \tag{15}
$$
In particular, putting $f_m=0$ outside the reservation range,
$$
 T-S\ \ge\ [x^{B-d}]
  \sum_{m=L}^b\left((e_m^0-f_m)M_{m,r}^{(1)}
       +x(e_m^1-f_{m-1})M_{m,r}^{(1)}+f_m N_{m,r}\right),                       \tag{16}
$$
where terms with zero prefactor can be omitted.

For the second alternative in (3), the first possible exponent in (14) is at least
$$
            C_r+2(a-r)+1=2a+\binom r2+1 .
$$
Since $d+\binom r2=h+\binom v2$, (3) excludes it. Both positive terms in (15) have the required sign by J, Corollary 3.

For $r=2$ only $t=2$ can cost anything. We can assume $s=m+2\le a$ since otherwise there is no incidence. Its cost is
$$
        L_{m,2,2}=x^{2a+2}G(a,k-2)-x^{2b+2}G(b,u-2).
$$
In $x^2 M_{m+2,1}^{(2)}$, the target diagrams have height at most $k$, width at most $a$ and some part at least two. The source uses height $u$ and width $b$. Subtracting the cost removes the diagrams having at least two copies of the maximum permitted part on each side. The diagrams with no such part or just one give, respectively,
$$
 \begin{aligned}
 x^2 M_{m+2,1}^{(2)}-L_{m,2,2}
   ={}&x^2\big(F_{1,2}(k,a-1)-F_{1,2}(u,b-1)\big)\\
    &{}+x^{a+2}\big(G(a-1,k-1)-x^{b-a}G(b-1,u-1)\big).                       \tag{17}
 \end{aligned}
$$
The first difference is nonnegative by J, Theorem 1 since $a-1-u=m+1$. In the second difference the case $u=0$ is immediate. Otherwise the side sums agree, $b-1$ is at least both sides on the left and the area difference is $(b-a)(m+2)$. The indicated shift is allowed by [J, Lemma 2](../binary-jets/Jets.md#2-moving-a-gaussian-polynomial). This proves (17) is nonnegative, finishing Theorem 2. $\square$

## 7. Numerical checks and limits

For instance take $L=15$, $a=18$, $b=19$, $B=19$ and $\nu=(6,4^{12})$. Here $2B=38\le45$, the two corrections are $(1,4),(1,5)$, and the separation hypothesis C (4) fails. The [exact calculation](ordinary.txt) gives $S=2359140$, $T=13296569$. The separate expressions sum to $112$, while the lower bound (16) gives $82$. The smaller number allows for a rank. These numbers do not determine the actual rank.

One check where the extra cost matters has $L=18$, $q=6$, $v=1$, $a=21$, $b=23$, $m=19$. At $B=47$ the two positive terms of (15) contribute $850$ and $1$, while the cost from $t=2$ is $1$. This [calculation](incidence.txt) concerns one reserved pair in the bound.

The [checks](README.md) test the polynomial restriction in Lemma 3, (14)–(17), and ordinary coefficients. They do not verify the full geometric argument. The theorem concerns the two adjacent corrections in one shear cohomology group. With more corrections, one cannot bound the total loss by declaring these pairings independent. Also, for $r>2$ the estimate (15) can have more than one cost outside the stated bound. The unrestricted conjecture remains open.
