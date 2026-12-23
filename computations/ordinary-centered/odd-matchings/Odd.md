# Pairings in the odd adjacent Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. This argument is subject to independent mathematical review. The ordinary conjecture remains open.

## 1. The result

Let $a\ge3$, $b=a+1$, $\lambda\vdash a(a+1)$ with exactly $a$ parts and $\lambda_a=1$, and put
$$
       \mu=\lambda-(1^a),\qquad p=\sum_{i\ge3}\mu_i,\qquad
       f(p)=\max\left(6p-5,\ 4p-1+\left\lfloor\frac{(p-1)^2}{4}\right\rfloor\right).
$$

**Theorem 1.** For odd $a\ge3$ with $a\ge f(p)$ the ordinary Foulkes inequality holds,
$$
         [S^a(S^{a+1}V)]_\lambda\le[S^{a+1}(S^a V)]_\lambda
$$
in stable dimension. The directional derivative is injective modulo the determinant relations on the full residual type. The [binary inverse](../binary-omissions/Binary.md#1-the-comparison) also covers $p\le3$ for all $a$ and the range $a\ge14p-30$ at even $a$.

For instance, $p=10$ is covered from odd $a=59$ since $f(10)=59$. There is no bound on the difference of the first two parts in the theorem. For every $p\ge4$ choose any qualifying odd $a$ and set $B=\binom{a-p}2+\binom p2$. The family $(a^2-B-p+1,B+1,p+1,1^{a-3})$ has positive source by the same highest wedge as in the binary inverse, since $p<a-p$.

The issue at odd $a$ is that a kernel candidate can contain a single distinguished alternating form $\omega$. We first remove this form. We then prove that each of the remaining exterior variables must pair with a different active factor, modulo terms containing another copy of $\omega$. There is one more active factor than exterior variables. Evaluating the unused factor forces the coefficient of each such pairing to vanish. The last step deals with all powers of $\omega$.

## 2. Profiles and equations

Write $V_i=S^iV$, $d=a-1$ and $N=a+1=2g$. The [determinant reduction](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities) identifies the source and target multiplicities with the multiplicities at $\mu$ in
$$
      \bigwedge^a V_a,\qquad
      \left(V_a\otimes\bigwedge^a V_d\right)/
                 j\left(V\otimes\bigwedge^{a+1} V_d\right)
$$
in $a-1$ letters. On covector arguments
$$
   DF(u;v)=\prod_i(u\cdot\partial_{v_i}) F(v),\qquad
   jT(u;v)=\langle u,T(u,v_1,\ldots,v_a)\rangle .
$$
We prove that $DF=jT$ implies $F=0$ on the subspace of outside degree $p$ relative to a binary plane $U$ in the letter space. This suffices by taking the first two letters of a highest vector. The number of other letters is unrestricted. Polarize them so that there are $p$ distinct outside letters used once each. The maps commute with polarization, and identifying the copies gives back the original component up to nonzero factorials.

Take a least failing outside degree for the given $a$. The case $p=0$ follows from the absence of relations in two letters and injectivity of $D$. We may suppose $p\ge4$ by the preceding [small-degree result](../binary-omissions/Binary.md). The function $f$ is increasing for $p\ge1$. Replacing any nonempty subset of the outside letters by binary linear forms gives zero on $F$, by minimality. In the rest of the proof $p$ denotes this minimal degree.

A profile partitions the outside letters into blocks, one nonempty block per factor containing any such letters. Order the blocks and place these factors last in the exterior product. Write $m$ for their number, $r_i\ge1$ for their sizes, and $d_i=a-r_i$. Strip off their outside letters. Use exterior complement on the $a-m$ binary factors. As in the [inverse formula](../binary-omissions/Binary.md#2-inverting-the-binary-part), this gives
$$
       \gamma\in\bigwedge^{m+1}R\otimes\bigotimes_{i=1}^m Y_i,\qquad
       R=(S^a U)^*,\qquad Y_i=S^{d_i}U .
$$
We realize $c\in R$ as the polynomial $x\mapsto c([x,-]^a)$, where $[s,x]=s_1x_2-s_2x_1$. Use $\iota_s$ for evaluation of the first exterior variable at $s$ and $v_i$ for the argument in $Y_i$. Define
$$
 \omega(x,y)=[x,y]^a,\quad \tau_s(x)=[s,x]^a,\quad
 Q_i(s,v_i)=[s,v_i]^{d_i},\quad E_i(s)=s\cdot\partial_{v_i},\qquad
 \mathcal D_s=\prod_{i=1}^m E_i(s).
$$
By the inverse formula at odd $a$,
$$
    \gamma=\omega\wedge H,\qquad
    H\in\bigwedge^{m-1}R\otimes\bigotimes_i Y_i,\qquad
                         \mathcal D_s\iota_s H=0.                      \tag{1}
$$
Indeed the binary receiver gives $\mathcal D_s\gamma$ divisible by $\omega$, with quotient killed by $\iota_s$. The [transfer inequality](../binary-omissions/Binary.md#1-the-comparison) gives injectivity after projecting modulo $\omega$, since every $d_i\ge m$. Multiplication by the symplectic form is injective in exterior degree $m-1<g$, so cancellation gives (1). Throughout, $\mathcal D_s$ is injective on polynomials starting in degree $t$ in $s$ if every $d_i>t+m-1$.

Choose $m$ maximal among nonzero profiles. For a block $j$ and a binary form $L$ of degree $r_j$, let $W_{j,L}$ replace $f(v_j)$ by the new first exterior factor $L(x)f(x)$. We claim
$$
                 W_{j,L}H=\omega\wedge Z_{j,L}                      \tag{2}
$$
for every such profile and block. We use a zero space for negative exterior degrees.

**Proof of (2).** Replace all letters in block $j$ by binary linear forms, and project to the profile of the other $m-1$ blocks. Any contributing input has either $m-1$ or $m$ blocks. With $m-1$ the replaced letters were in the surviving factors, so (1) makes the result zero modulo $\omega$ on the binary complement. With $m$ there is exactly one block that disappears. Its letters form a nonempty subset of the replaced block. Adding the resulting binary form to the binary wedge contracts $\gamma$ by that form, up to sign. Modulo $\omega$ this gives $W_{i,L'}H$ for the disappearing block $i$, up to a nonzero scalar. This uses $\iota_{[s,-]^a}\omega=[s,-]^a$ in the polynomial realization, and powers span. Any remaining replaced letters multiply surviving active factors.

Induct on the size of the disappearing block, over all maximal profiles simultaneously. Proper subsets now contribute zero modulo $\omega$ by induction. When the entire replaced block disappears the input profile is uniquely the chosen one. The substitution kills $F$, proving (2) for products of linear forms, which span. Choose $Z_{j,L}$ linearly in $L$. If $m=1$, (2) already says $L(x)H(x)=0$ on the single active factor, an impossibility. Henceforth put $h=m-1\ge1$.

## 3. Tests of small degree on a moving quotient

Abbreviate
$$
  P_q=\left(\bigwedge R/(\omega)\right)_q,\qquad
  P_q(s)=\left(\bigwedge R/(\omega,\tau_s)\right)_q .
$$
All assertions about the point $s$ use $s\ne0$. We use two elementary facts.

* Through the degrees $q\le p$ used here, wedging with $\tau_s$ gives an injection $P_q(s)\to P_{q+1}$. Indeed write $\omega=\tau_s\wedge e+\omega'$ in a symplectic basis. If $\tau_s\wedge A=\omega\wedge B$, projecting away $\tau_s$ gives $\omega'\wedge\bar B=0$. The remaining space consists of the $g-1$ symplectic pairs for $\omega'$ and the line of $e$. Since $\deg B=q-1<g-1$, multiplication is injective there, by counting full and empty pairs in the exterior algebra. Thus $B$ contains $\tau_s$, proving the assertion.
* For $q\le p$, the dual of $P_q(s)$ is spanned, at each $s$, by evaluations of polynomial tests of degree $3q$ in $s$ that belong to this dual at every point.

We give details of the second fact. On $R^*$ the form $\omega$ is symplectic. The dual in question consists of wedges in the hyperplane $\tau_s^\perp$ killed by contraction by $\omega$. It is spanned by decomposable wedges of mutually orthogonal vectors for this form.

To verify the spanning statement, split off the one-dimensional radical of the hyperplane and use a symplectic basis $e_i,f_i$ on the complement. Fix the single members of pairs in a basis wedge, leaving some complete pairs $b_i=e_i\wedge f_i$ on the remaining indices. Contraction deletes one complete pair with coefficient one. Its kernel on products of $t$ pairs among $n$ indices is spanned by products of $t$ disjoint differences $b_i-b_j$. In fact for $2t>n$ deletion is injective by the commutator with addition of a pair, which is $n-2t$. For $2t\le n$ and $t>0$ the coefficient of $b_n$ is in the kernel on $t-1$ pairs. By induction write it using disjoint differences, and for each such product use an unused $k<n$ to multiply by $b_n-b_k$. Subtract and induct on $n$, with constants as the base. Each difference is a sum of isotropic wedges by expanding $(e_i+e_j)\wedge(f_i-f_j)$. Disjoint index sets give the assertion, also with the radical or singles included.

Consider a Lagrangian subspace $L\subset R^*$, of dimension $g$. The functions $s\mapsto\tau_s(v)$ for $v\in L$ form a linear system of binary forms of degree $a$. On a nonempty open set of such $L$ its products with forms of degree two span degree $a+2$. Indeed the pairing in monomial coordinates couples only opposite indices. Take the span of $s_1^a+s_2^a$ and the monomials $s_1^{a-i}s_2^i$ for $i=2,4,\ldots,a-1$. This is Lagrangian. The monomials times quadratics cover indices $2$ through $a+1$. Multiplying the binomial by the three quadratic monomials supplies $0,1,a+2$ after subtraction. The condition is open by a matrix minor.

For such $L$ the evaluation $\tau_s|_L$ never vanishes identically at a projective point. Its kernel in $L$ is spanned pointwise by polynomial vectors of degree three. To see this, in degrees $t=2,3$ the space of relations has dimension $(t+1)g-(a+t+1)$ by the product condition. Cubic relations vanishing at a given point are exactly the quadratic relations times the linear form vanishing there. The difference in dimensions is $g-1$ as required.

For completeness, these $L$ suffice for all the decomposable tests by taking limits. An isotropic $q$-plane in $\tau_s^\perp$ avoiding the radical extends to a Lagrangian on which $\tau_s$ is nonzero. First add a vector orthogonal to the plane on which $\tau_s$ is nonzero, then complete a symplectic basis. If the plane contains the radical, perturb that generator in the hyperplane in the orthogonal complement of the plane, possible since $q<g$. The open family above is dense in the Lagrangian Grassmannian. One elementary verification uses a chart of Lagrangians transverse to a fixed Lagrangian, parametrized by symmetric matrices. This chart is dense. In coordinates fixing the latter space as the span of the $e_i$, a subspace meeting it in $k$ dimensions has a basis $e_1,\ldots,e_k,f_{k+1},\ldots,f_g$ after a symplectic change preserving it. This follows by choosing a basis for the intersection and subtracting the symmetric matrix of the remaining graph. Perturb the first $k$ vectors to $e_i+t f_i$. Thus the Grassmannian has a dense irreducible chart. On the locus where $\tau_s|_L\ne0$, the hyperplanes $L\cap\tau_s^\perp$ vary continuously. Taking limits in their exterior powers proves the spanning claim by wedging the cubic vectors.

A useful consequence concerns polynomial tensors $A(s)$ of degree $a$ with values in $\bigwedge^q R$, allowing active factors. Suppose $A(s)$ maps to zero in $P_q(s)$ and $\mathcal D_s A(s)=0$. If $d_i>3(q-1)+m-1$ for all $i$, then
$$
                         A(s)=0 \text{ in } P_q .                   \tag{3}
$$
For $q=0$ this is immediate. Otherwise write $A(s)=\tau_s\wedge B(s)$ in $P_q$, with $B(s)$ uniquely defined in $P_{q-1}(s)$. Locally away from zero one can lift $B$ by solving a constant-rank linear system with columns $\tau_s\wedge b$ for a fixed basis of $P_{q-1}$. Its rank is constant by symplectic changes of basis. Pairing with a polynomial test of degree $3(q-1)$ gives a rational function regular away from zero and homogeneous of degree $3(q-1)$, since $A$ and $\tau_s$ have equal degree. It is polynomial, as any nonconstant denominator in lowest terms would have a divisor of poles. Indeed $\tau_s\wedge\mathcal D_s B(s)=0$ in $P_q$, so $\mathcal D_s B(s)$ vanishes in $P_{q-1}(s)$. Since the test does not involve the active variables, $\mathcal D_s$ kills the resulting scalar pairing with the active tensor coefficients. Transfer injectivity kills every test value. The spanning claim gives (3).

## 4. A pairing at each exterior position

For any active $j$ put $L_{j,s}(x)=[s,x]^{r_j}$, so $L_{j,s}(x)Q_j(s,x)=\tau_s(x)$. With $q=h-1=m-2$, we claim
$$
      A(s):=\iota_s H+\sum_j Q_j(s,v_j) Z_{j,L_{j,s}}=0
                                      \quad\text{in }P_q .            \tag{4}
$$
Here $Z$ has all active factors except $j$. The equation is a polynomial identity of degree $a$ in $s$.

Fix $s$ and write $E_{\hat j}(s)=\prod_{i\ne j}E_i(s)$. By (1),
$$
               E_{\hat j}(s)\iota_s H= Q_j(s,v_j) B_j
$$
since $Q_j$ spans the one-position kernel. Contract (2) at $s$ for $L=L_{j,s}$, then apply $E_{\hat j}(s)$. The new exterior factor evaluates to zero at $s$ and moving through it contributes a minus sign. Modulo $\omega$ this yields
$$
             -\tau_s\wedge B_j =\tau_s\wedge E_{\hat j}(s)Z_{j,L_{j,s}} .
$$
Section 3 now shows that $E_{\hat j}(s)A(s)$ is zero in $P_q(s)$ for every $j$.

Pair $A$ with any test from Section 3. The result has degree $a+3q$ in $s$. At fixed $s$ use bases of the active factors extending the $Q_i$. Every surviving word must have at least two of these special factors. Indeed on the complementary bases $E_i(s)$ is injective, and omitting each $j$ rules out every word with zero or one special factor. Apply the transfers at all positions except $i,j$. The result is divisible by $Q_i Q_j$ as a polynomial, by the fixed-point statement over the rational function field and primitivity of the brackets. This requires degree at least $d_i+d_j$, whereas
$$
        a+3q+m-2=a+4m-8<2a-r_i-r_j .
$$
Here $r_i+r_j\le p-m+2$ and $a\ge6p-5$. Hence all products of $m-2$ transfers vanish on the paired tensor. For $m=2$ this is already the tensor itself. Otherwise continue as follows. If all products at $m-k+1$ distinct positions vanish, then every basis word has at least $k$ special factors. Applying transfers at $m-k$ positions would leave a multiple of the $k$ remaining powers, requiring still higher degree with still fewer transfers. Descending to zero transfers shows that the test value vanishes.

It follows that $A(s)$ is zero in $P_q(s)$. Also $\mathcal D_s A(s)=0$ by (1) and the factors $Q_j$. Apply (3) to conclude (4), since $d_i\ge a-p+m-1$ and $a\ge6p-5$.

Two consequences are needed. Put
$$
 C_{ui}=\{[x_u,v_i]^{d_i} L(x_u):L\in S^{r_i}U\}
                  \subset R_u\otimes Y_i ,
$$
where $u$ labels a copy of $R$. Regard the alternating tensor $H$ as an ordinary tensor with $h$ positions of type $R$ and $m$ active positions.

1. For each exterior position $u$, $H$ belongs to the sum of the spaces containing a $C_{ui}$ and the spaces containing $\omega$ on two other exterior positions. This follows from (4) by making $s$ the variable in position $u$. The multiple of $\omega$ in the remaining positions is interpreted in the ordinary tensor space by expanding the exterior product.
2. Fix an active position $j$. Evaluate it at $v_j=s$, project every other active space to $Y_i/\langle Q_i(s,-)\rangle$, and project every exterior position to
$$
            R/D_{s,j},\qquad
            D_{s,j}=[s,-]^{d_j}S^{r_j}U .
$$
The result belongs to the sum of the spaces containing the projected $\omega$ on a pair of exterior positions. Indeed, for arbitrary $L$ of degree $r_j$, contract (2) at $s$. The left side is
$$
                  L(s)H|_{v_j=s} - W_{j,L}\iota_s H .
$$
On the right the term $\tau_s\wedge Z_{j,L}$ vanishes after projection since $\tau_s\in D_{s,j}$. In the second term on the left insert (4). The terms indexed by $i\ne j$ contain a projected-out active power. The term indexed by $j$ gives the projected-out exterior factor $L(x)Q_j(s,x)$. Multiples of $\omega$ stay in its ideal. Choose $L(s)\ne0$ to obtain the assertion.

## 5. Linear independence of matchings

Here is the linear algebra needed to separate those spaces. Take finitely many Hilbert spaces $A_v$ at the vertices of a finite simple graph. For each edge $e=uv$ let $C_e\subset A_u\otimes A_v$ have dimension $k_e$. Suppose the sum of squared contractions of an orthonormal basis of $C_e$ against any unit vector at $v$ is $k_e/n_v$ where $n_v=\dim A_v$, and likewise at $u$. This condition follows by taking the trace if $C_e$ is invariant under a compact group acting irreducibly at each vertex.

Project each $A_v$ orthogonally away from $c_v$ dimensions, calling the result $A_v'$. For an edge $e=uv$ let $M_e$ be the map inserting a member of $C_e$ after projection and leaving all other factors unchanged,
$$
   M_e:C_e\otimes\bigotimes_{w\ne u,v}A'_w \longrightarrow
                              \bigotimes_w A'_w .
$$
The domain retains the original inner product on $C_e$. Put $n=\min_v n_v$. We require for every $e=uv$
$$
   k_e(c_u+c_v)+\sum_{\substack{f\ne e\\ f\cap e\ne\varnothing}} k_f < n .        \tag{5}
$$

**Lemma 2.** For each vertex subset $S$ choose a complement $B_S$ to the sum of the edge images on its induced graph. The tensor product on all vertices is the direct sum, over matchings $M$, of the images obtained by inserting each $C_e$ for $e\in M$ and a tensor of $B_S$ on the unused vertices $S$. Each such insertion is injective. The sum of the images for a specified subset of edges is spanned by the matching summands containing at least one edge from that subset.

**Proof.** For a relation $\sum_e M_e h_e=0$, choose the representative orthogonal to all elementary relations from disjoint insertions. These relations insert a tensor in $C_e\otimes C_f$ and the remaining spaces in the two possible orders with opposite signs. Consequently the cross term for disjoint edges is nonnegative. In detail, retaining the $C_e$ or $C_f$ coefficient as appropriate,
$$
          M_f^* h_e=M_e^* h_f,\qquad
          \langle M_e h_e,M_f h_f\rangle
                    =\langle M_f^* h_e,M_e^* h_f\rangle
$$
after ordering the free factors consistently.

The squared norm lost by projecting any unit member of $C_e$ is at most $k_e(c_u/n_u+c_v/n_v)$, since this bounds the trace of the loss on $C_e$ by summing contractions over the removed directions. It gives the same relative bound for $h_e$. If two different edges $e,f$ meet at $v$, then
$$
                \|M_e^* M_f\|\le \sqrt{k_e k_f}/n .                \tag{6}
$$
To see this, write the projected tensors of orthonormal bases of $C_e,C_f$ as matrices $B_i,D_j$ with rows indexed at the common vertex. Let $u,w$ be the other ends. We have
$$
    \sum_i B_i^* B_i\le (k_e/n_u)1,\qquad
    \sum_j D_j^* D_j\le (k_f/n_w)1
$$
by the contraction hypothesis and the norm bound of projections. Suppress spectator factors. For tuples $x_j$ at $u$ and $y_i$ at $w$ the cross pairing is
$$
   \sum_{i,j,t,b,c}
     \overline{B_i(t,b)}\,\overline{y_i(c)}\,D_j(t,c)\,x_j(b).
$$
By Cauchy–Schwarz its squared absolute value is at most
$$
   \sum_{i,j}\|B_i\overline{x_j}\|^2\ \cdot\
   \sum_{i,j}\|D_j\overline{y_i}\|^2
      \le \frac{k_e k_f}{n_u n_w}
                      \sum_j\|x_j\|^2\sum_i\|y_i\|^2 .
$$
This proves (6). Thus a cross term including both orders costs at most
$(k_f\|h_e\|^2+k_e\|h_f\|^2)/n$. By (5) the squared norm of $\sum M_e h_e$ is positive unless every $h_e$ vanishes. We have proved that all relations are generated by disjoint insertions.

Induct on the number of vertices. The hypothesis passes to every induced graph. Expanding the unused vertices after inserting one edge gives all the proposed nonempty matchings. For uniqueness, take the direct sum of the domains of $M_e$. By induction this has a separate copy of each nonempty matching for every choice of a distinguished edge of the matching. The relations just proved identify these copies by differences, since the tensors remaining after two disjoint edges can themselves be expanded by induction. This leaves one copy per matching. The empty one is the chosen complement. The same description proves the last assertion. $\square$

## 6. Applying the independence estimate

The vertices are $h=m-1$ exterior positions of dimension $N$ and the $m$ active positions of dimensions $N-r_i$. Every pair of exterior positions has the one-dimensional space generated by $\omega$. Between an exterior position $u$ and position $i$ we use $C_{ui}$ from Section 4, of dimension $k_i=r_i+1$. There are no other edges. These spaces are invariant under the binary special unitary group for the natural metrics. Each vertex is irreducible, so the contraction hypothesis holds.

We need (5) on this graph and on the graph after removing any one active vertex $j$ and taking the projections of Section 4. In the latter graph $c_u=k_j$ at every exterior position and $c_i=1$ at all remaining active positions. In both cases $n\ge N-t$ where $t=p-m+1\ge\max r_i$.

* For an edge between exterior positions the left side of (5) is $2(p+2m-3)$ in either graph. In the second graph the projection cost exactly replaces the missing edges to $j$. Adding $t$ gives $3p+3m-5\le6p-5$.
* For an edge from an exterior position to active position $i$ in the second graph it is
$$
 k_i(k_j+1)+(h-1)+\sum_{b\ne i,j} k_b+(h-1)k_i
                       =p+3m-4+r_i(r_j+m-1).
$$
The first graph gives no larger value for any choice of $j\ne i$, as the removed edge costs $k_j$ and $k_i(k_j+1)\ge k_j$. Adding $t$ gives at most
$$
      2p+2m-3+r_i(p+1-r_i)
           \le 4p-1+r_i(p-1-r_i)
           \le 4p-1+\lfloor(p-1)^2/4\rfloor ,
$$
using $m\le p-r_i+1$.

In each case the bound is strictly less than $N=a+1$. This proves (5).

**Eliminating the matching coefficients.** Expand $H$ in the ordinary tensor space by Lemma 2. Its first property in Section 4 requires each matching containing no exterior-exterior edge to have every exterior position matched to an active one. Indeed for each fixed exterior position every term in that sum of spaces uses either an edge from it to an active vertex or a copy of $\omega$. Hence a matching without $\omega$ has $h$ such edges and one free active vertex.

Fix one of these matchings, with unused vertex $j$. Its coefficient is in the tensor product of the edge spaces and the full free factor $Y_j$. Apply the second property of Section 4. Any matching using an edge to $j$ dies, since substituting $s$ there puts the corresponding exterior factor in $D_{s,j}$. The terms already containing $\omega$ after evaluation stay in the sum of the projected exterior-exterior edge spaces. Of the remaining terms, precisely the matchings with $j$ free give perfect matchings of the smaller graph using only exterior-active edges. Their coefficients there are obtained by evaluating the original coefficients at $v_j=s$. Lemma 2 on the projected graph separates these perfect matchings from the sum of the exterior-exterior edge spaces and keeps their coefficient maps injective. Each coefficient must vanish for every $s$. This removes all matchings without $\omega$.

Consequently $H$ belongs to the sum of spaces containing an exterior-exterior pair. Alternating on the exterior positions shows $H\in(\omega)$ in the exterior algebra. This step uses the actual alternating tensor $H$. An arbitrary tensor with one such pair need not itself be alternating.

## 7. Higher powers of the form

Suppose $H=\omega^b\wedge H_b$ for $b\ge1$, with $H_b$ in exterior degree $u=h-2b\ge0$. Apply the contraction equation in (1) to this expression. The product rule gives
$$
        0=\omega^{b-1}\wedge
                \left(b\,\tau_s\wedge\mathcal D_s H_b+
                         \omega\wedge\iota_s\mathcal D_s H_b\right).
$$
All exterior degrees before multiplication are below $g$, so we can cancel $\omega^{b-1}$. The first fact of Section 3 gives
$$
                       \mathcal D_s H_b=0\quad\text{in }P_u(s).
$$
Pair with the tests of degree $3u$ there. This is $\mathcal D_s$ applied to polynomials of initial degree $3u$, because $E_i(s)$ differentiates only $v_i$. We have
$$
         d_i\ge a-p+m-1>3u+m-1
$$
since $u\le m-3$ and $a\ge6p-5$. By injectivity every test value of $H_b$ vanishes. Hence $H_b=0$ in $P_u(s)$ for every $s$. Equivalently $\tau_s\wedge H_b=0$ in $P_{u+1}$ for every $s$. The powers $\tau_s$ span $R$.

To finish, choose a symplectic basis $e_i,f_i$ and a metric making it orthonormal. The representative $B$ of $H_b$ orthogonal to $(\omega)$ is killed by the adjoint $\Lambda$ of multiplication by $\omega$. If $v$ ranges over that basis, then
$$
 \sum_v\|v\wedge B\|^2=(2g-u)\|B\|^2,\qquad
 \sum_v\|\Lambda(v\wedge B)\|^2=u\|B\|^2 .
$$
The second identity follows because the commutator of $\Lambda$ with multiplication by $v$ contracts by its partner up to sign. On the image of multiplication by $\omega$ in degree $u+1$, $\Lambda$ has squared norm at least $g-u+1$ times the squared input norm. Indeed the opposite map on degree $u-1$ has this lower bound by the full and empty pair commutator, and the nonzero singular values agree. At $u=0$ the image is zero. Since each $v\wedge B$ belongs to that image and $u<g$, these identities force $B=0$. Thus $H_b$ is divisible by $\omega$ again.

Iteration forces $H=0$, contradicting the maximal nonzero profile. This proves Theorem 1. $\square$

The estimate (5) treats each pair of intersecting edges by a separate norm bound. The quadratic term of $f(p)$ enters when one active vertex has a large block and there are many other blocks. This proof does not decide how much of that cost is necessary.
