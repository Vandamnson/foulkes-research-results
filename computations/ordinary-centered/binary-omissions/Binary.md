# A binary inverse in the adjacent Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. The ordinary conjecture remains open.

## 1. The comparison

Let $b=a+1$ with $a\ge2$, let $\lambda$ be a partition of $a(a+1)$ with exactly $a$ parts, and suppose $\lambda_a=1$. Put
$$
       \mu=\lambda-(1^a),\qquad p=\sum_{i=3}^a \mu_i .
$$
Thus $p$ counts the boxes below the first two rows that remain after deleting the first column. Write $V_j=S^j V$.

**Theorem 1.** The ordinary inequality in stable dimension
$$
         [S^a V_{a+1}]_\lambda \ \le\ [S^{a+1} V_a]_\lambda
$$
holds if either
$$
 \boxed{\quad p\le3\qquad\text{or}\qquad
          a\text{ is even and } a\ge14p-30 .\quad}                    \tag{1}
$$
In these ranges the single map $D$ defined below is injective modulo the relations on the entire residual type $\mu$.

The [exterior count](../exterior-transfer/Exterior.md#2-removing-a-determinant) identifies the quotient used here. The [binary character estimates](../binary-holes/Comparison.md) already address fixed changes for sufficiently large degrees. Our aim here is to detect inputs by a specific map, with finite hypotheses. The [two-column comparison](../four-slot-transfer/Four.md) concerns $\lambda_a\ge2$. We make no priority claim.

**A family with positive source.** For each $p\ge4$ take $a=14p-30$ and put $B=\binom{a-p}2+\binom p2$. The partition
$$
             (a^2-B-p+1,\ B+1,\ p+1,\ 1^{a-3})
$$
is covered by (1). In the residual source take the exterior product of $x^{a-i}y^i$ for $0\le i<a-p$ and $zx^{a-1-i}y^i$ for $0\le i<p$. These are distinct, and every elementary raising operation either vanishes or repeats a factor since $p<a-p$. This gives a nonzero highest vector of the required type. At $p=4$ the partition is $(436,238,5,1^{23})$.

Write $d=a-1$ and use
$$
 X=\bigwedge^a V_a,\qquad E=V_a\otimes\bigwedge^a V_d,\qquad
 J=V\otimes\bigwedge^{a+1} V_d.
$$
With covector arguments and unnormalized alternating determinants let
$$
 \begin{aligned}
 (DF)(u;v_1,\ldots,v_a)&=
       \left(\prod_i u\cdot\partial_{v_i}\right)F(v_1,\ldots,v_a),\\
 (jT)(u;v_1,\ldots,v_a)&=
       \langle u,T(u,v_1,\ldots,v_a)\rangle .
 \end{aligned}                                                       \tag{2}
$$
The [determinant reduction](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities) gives the two sides as $[X]_\mu$ and $[E/jJ]_\mu$ in $a-1$ letters. In brief, divide the input by the determinant in dimension $a$. In the output use the signed maximal minors on $a+1$ arguments. Their coefficient at the omitted argument has degree $a$ there and alternates in the others. Relations come from the rows of the argument matrix and give exactly $jJ$. After the determinant twist is removed one may decrease the dimension to the length of $\mu$.

We prove a stronger statement about the kernel. For any splitting $V=U\oplus W$ with $\dim U=2$,
$$
             DF=jT,\quad F\text{ of total } W\text{-degree }p
                   \quad\Longrightarrow\quad F=0                     \tag{3}
$$
in (1) for $a\ge3$, independently of $\dim W$. The letters in $U$ are called binary. A highest vector of type $\mu$ has the required degree when $U$ uses the first two letters. At $a=2$ the residual space in one letter is zero. The case $p=0$ follows since $\dim S^d U=a$ and $D$ is injective.

We will repeatedly use the following elementary injection. In the Fischer product on polynomials a monomial has squared norm the product of its exponent factorials. For $E_{sv}=s\cdot\partial_v$ one has $E_{sv}^*=E_{vs}$ and
$$
       \|E_{sv} f\|^2-\|E_{vs} f\|^2
                      =(\deg_v-\deg_s)\|f\|^2 .                      \tag{4}
$$
This follows by commuting the two operators. In particular $D$ in (2) is injective. For $p>0$ we may use distinct outside letters $z_1,\ldots,z_p$, once each. Indeed one can split a repeated letter into separate copies and take the multilinear part, then identify the copies to recover the original weight times a product of factorials. The maps in (2) commute with these operations.

## 2. Inverting the binary part

Write $U_i=S^i U$, choose coordinates on $U^*$ and put $[s,x]=s_1 x_2-s_2 x_1$. Split the outside letters into $m$ nonempty blocks and fix their order. Take the part of $F$ with the product of letters of each block in one factor, the indicated factors placed last in the wedge. Call this a profile. Strip off the outside letters. For block sizes $r_i$ and $n=a-m$ we get a tensor
$$
          \bigwedge^n U_a\ \otimes\ \bigotimes_{i=1}^m U_{a-r_i}.
$$
We call the last $m$ arguments $v_i$ active. Put $\mathcal D_s=\prod_{i=1}^m E_{sv_i}$. We will always have $a-r_i>m-1$ when using injectivity of $\mathcal D_s$, except for cases treated separately by full matrices.

Take $u=s$ binary in (2). Profiles then stay separate. On the right the marked letter has to be binary and the alternating product has $n+1$ binary factors. On the left operate on the active factors first. The remaining map
$$
 U_m\otimes\bigwedge^n U_a
     \longrightarrow U_a\otimes\bigwedge^n U_d,\qquad
                  h(s)\longmapsto (\bigwedge^n\partial_s)h(s)         \tag{5}
$$
is an isomorphism. Here $\partial_s$ denotes binary directional differentiation. Equation (4) gives injectivity through the last step. Both dimensions are $(m+1)\binom{a+1}n=(a+1)\binom a n$.

Use the exterior complement in $U_a$ relative to a fixed volume to write the profile as
$$
          \gamma\in \bigwedge^{m+1} R\ \otimes\ \bigotimes_i U_{a-r_i},
                       \qquad R=U_a^* .
$$
Realize a covector $c\in U_k^*$ as the binary polynomial $c([x,-]^k)$ in $x$. This is an isomorphism since powers span. Exterior factors in the complement will have variables $x,y,\ldots$. For example $\iota_s$ on them means insertion of $[s,-]^a$, or evaluation of the first variable at $s$. Write
$$
 \tau_s(x)=[s,x]^a,\qquad R_s=\{c\in R:c(s)=0\}.
$$

**Lemma 2.** If $DF=jT$, there are tensors $\beta_\ell$ with $m-1$ exterior variables of degree $d$ and active degrees $d-r_i$ such that
$$
 \mathcal D_s\gamma
     =\sum_{\ell} K_{s,\ell}\wedge
         \left(\prod_{i=1}^{m-1}[s,x_i]\right)\beta_\ell(x_1,\ldots,x_{m-1}),
                                                                        \tag{6}
$$
where $\ell$ runs over two binary coordinate letters and
$$
 K_{s,\ell}(x,y)=
 \begin{cases}
     [x,y]^a\ell(s), & a\text{ odd},\\
     [x,y]^{a-1}\big([s,x]\ell(y)+[s,y]\ell(x)\big),&a\text{ even}.
 \end{cases}
$$
The exterior product in (6) includes all $m+1$ variables. A tensor with a negative active degree is interpreted as zero.

**Proof.** For fixed $s\ne0$, $\partial_s:U_a\to U_d$ has kernel spanned by $[s,-]^a$. On exterior complements, taking $\bigwedge^n\partial_s$ corresponds to contracting by this kernel vector and identifying $U_d^*$ with its image by $\partial_s^*$. More precisely, the pullback of the complement of the output is a fixed nonzero multiple of the contracted input complement. This follows by completing the kernel vector to a basis. The scalar is independent of $s$ by determinant-one equivariance and transitivity on nonzero $s$.

On the relation side, evaluating a binary wedge at $s$ corresponds to wedging its complement with evaluation at $s$, up to a fixed sign. The pullback by $\partial_s^*$ acts on each exterior variable by multiplication by $a[x,s]$, since $\partial_s[x,-]^a=a[x,s][x,-]^d$. Thus the pulled-back relation is, up to an overall constant, the wedge of $\ell(s)\tau_s$ with the product in (6) times the complement of the $n+1$ binary factors. Now $\iota_s K_{s,\ell}=\ell(s)\tau_s$ and contraction kills that product times the complement. Absorb the fixed constants into $\beta_\ell$. This verifies (6) after contraction. Both proposed preimages have degree $m$ in $s$, so uniqueness in (5) gives equality before contraction. $\square$

## 3. Three exterior forms at even degree

Assume $a$ even, $N=a+1$. Let $K\subset\bigwedge^2 R$ be the three-dimensional space of forms
$$
             [x,y]^{a-1} L(x,y),\qquad L\text{ symmetric bilinear}.
$$
Use the ideal $I=(K)$ in the exterior algebra. Write $P_q(R)=\bigwedge^q R/I_q$ and use the projected forms to define $P_q$ on quotients of $R$.

We need to distinguish the formal products of the three forms, including after some exterior variables have been removed. Here are the details.

**Lemma 3.** Take the invariant unitary metric for $\mathrm{SU}_2$ on $R$. Choose an orthonormal basis $k_i$ of $K$ for the exterior metric. Project onto $R/D$ using the orthogonal complement of a subspace $D$ of dimension $c$. Suppose the Gram matrix of the projected $k_i$ is at least $g$ times the identity, $g>0$. Through exterior degree $q$ with
$$
                         g>6(q-2)/N,                                \tag{7}
$$
the distinct monomials in the three projected forms, multiplied by lifts of bases of the $P_i(R/D)$, form a basis. Equivalently, in each degree $t\le q$ the multiplication map after choosing lifts is an isomorphism
$$
        \bigoplus_{j=0}^{\lfloor t/2\rfloor}
            S^j K\otimes P_{t-2j}(R/D)
                     \longrightarrow \bigwedge^t(R/D).
                                                                        \tag{8}
$$
The terms of order at least $j$ correspond to the $j$th ideal power. One can take $g=1-6c/N$ if positive. If $D$ is stable under a unitary subgroup acting irreducibly on $K$, one can take $g=1-2c/N$ if positive.

**Proof.** Write a two-form in an orthonormal basis as a skew matrix $B$ with entries its coefficients at ordered pairs. Before projection,
$$
        \sum_i B_i B_i^*=\frac6N\,1 .
$$
Indeed the sum is invariant on the irreducible $R$, with trace $2\dim K=6$. After projection the same formula holds with $\le$ on the projected space. For a unit combination of the original forms, the discarded squared norm is at most the sum of squared contractions by an orthonormal basis of $D$. The loss operator is positive semidefinite. Summing the squared losses of the three orthonormal forms gives at most $6c/N$. This proves the first Gram estimate. In the invariant case the loss matrix is scalar, so its norm is at most one third of this trace.

Let $L_i$ denote exterior multiplication by the projected forms, $\Lambda_i=L_i^*$. On exterior degree $r$ the commutator $[\Lambda_i,L_j]$ is the Gram entry times the identity minus the sum over the $r$ tensor positions of $B_j B_i^*$ in that position, using projected matrices. This follows by expanding each two-form as a sum of pairs of exterior multiplications and using $\iota_u(e\wedge -)+e\wedge\iota_u=u(e)$. The block matrix of the subtracted term in one position has norm at most $6/N$. In fact for a tuple $h_i$ its absolute quadratic form is bounded by
$$
  \left|\sum_{i,j}\langle B_j^* h_i,B_i^* h_j\rangle\right|
       \le\sum_{i,j}\|B_j^*h_i\|^2\le(6/N)\sum_i\|h_i\|^2 .
$$
Using tensor positions before restriction to alternating tensors gives the bound $6r/N$.

If $\sum L_i h_i=0$, take the representative orthogonal to all relations $h_i=L_j w,\ h_j=-L_i w$ for $i\ne j$. Thus $\Lambda_j h_i=\Lambda_i h_j$. The squared norm of the sum is
$$
 \sum_{i,j}\langle h_i,[\Lambda_i,L_j]h_j\rangle+
 \sum_{i,j}\langle\Lambda_j h_i,\Lambda_i h_j\rangle
       \ \ge\ (g-6r/N)\sum_i\|h_i\|^2 .
$$
The last sum on the left is nonnegative. Under (7) the representative vanishes whenever $r\le q-2$. Hence only the displayed pair relations are needed. Expansion (8) follows by induction on $t$. Reduction modulo the ideal fixes the term of order zero. Write the remaining relation as $\sum L_i h_i=0$ and expand the pair relations at lower degree. By uniqueness there, the coefficients cancel already in the formal symmetric powers of $K$. Surjectivity follows by repeated reduction. This also proves the assertion about powers. $\square$

**Using exterior factors in $D$.** Under the hypotheses of the lemma the quotient $P_t(R)$ through degree $q$ has a basis consisting of products of basis vectors of $D$ wedged with lifts from $P_{t-k}(R/D)$, where $k$ factors are taken in $D$. Indeed, the analogous products including formal powers of the original $K$ form a basis of the entire exterior power. Filter by the number of factors in $D$. On each successive quotient this assertion is (8) on $R/D$. Removing products with positive powers of $K$ gives the stated basis because those products span exactly the ideal. In particular for a subspace of $D$ spanned by a subset of the chosen basis, its exterior ideal in $P_t(R)$ is spanned by the products using at least one member of that subset.

## 4. Interpolation on the binary line

For $s\ne0$ let
$$
           D_s=\{[s,x]^{a-1}h(x):h\in U_1\}\subset R .
$$
At $q_0$ distinct projective points with $2q_0\le N$ these planes are independent. By duality this is ordinary interpolation of a value and first derivative at each point. A form annihilating the planes has the specified double zeros, which impose $2q_0$ conditions by division by their product.

We can choose $q_0=2m$ points for any $m\ge3$ so that their union is stable under a subgroup acting irreducibly on $K$. To see this, use the rotations of a regular tetrahedron on the projective line identified with the unit sphere. The usual action of $\mathrm{SU}_2$ on the sphere can be seen by conjugating traceless Hermitian two-by-two matrices of norm one, identifying a point with its positive eigenline. Diagonal unitaries give the rotations about one axis, and changing the eigenbasis gives every axis. The complexification of this three-dimensional action is $S^2 U$, by identifying $U^*$ with $U$ via the determinant and removing the scalar line in $\operatorname{End} U$. It is also the representation on $K$. The tetrahedron with vertices $(\pm1,\pm1,\pm1)/\sqrt3$ of positive sign product has half-turns about the coordinate axes and the cyclic permutation of axes. Any invariant complex subspace must be a sum of coordinate axes and then either zero or the whole space. The vertices, opposite vertices, edge midpoints projected to the sphere, and generic orbits have sizes $4,4,6,12$ respectively. The sums of subsets of the first three include $0,4,6,8,10,14$, covering every even residue modulo $12$. Adding disjoint generic orbits gives every even cardinality at least four.

**Lemma 4.** Let $m\ge4$, $N>14m-30$, $0\le l\le m-3$. A homogeneous polynomial $b(s)$ of degree $m+2$ with values in $P_l(R)$ that maps to zero in $P_l(R/D_s)$ for every $s\ne0$ vanishes identically. Extra coefficient spaces are allowed.

**Proof.** Use the $2m$ points above and let $D$ be the direct sum of their planes. We have $N>4m$. In degrees $l\le1$ use an ordinary exterior basis extending the indicated bases of the planes. Otherwise $N>8m+6(l-2)$, so $g=1-8m/N$ works in Lemma 3 with $c=4m$. Use its basis for $P_l(R)$ adapted to $D$. The kernel of passage to $P_l(R/D_s)$ is the ideal of $D_s$ in this quotient. Each basis coefficient therefore vanishes at every chosen point except possibly the at most $l$ whose planes it uses. There are at least $2m-l\ge m+3$ zeros, proving the claim. $\square$

## 5. Applying the inverse at even degree

Suppose $a$ is even. For the moment assume $m\ge4$, $N>14m-30$ and every active degree is at least $m+2$. The last hypothesis makes $\mathcal D_s$ injective even with an initial polynomial of degree two in $s$. In Lemma 2 each two-form $K_{s,\ell}$ belongs to
$$
       K_s=\ker\big(\epsilon_s:K\longrightarrow\mathbb C\big),
             \qquad \epsilon_s([x,y]^{a-1}L)=L(s,s).
$$
Moreover, contraction $\iota_s$ kills all the other exterior factors in (6). It sends $K_s$ into the line of $\tau_s$. Thus
$$
        \mathcal D_s\gamma\in K_s\wedge\bigwedge^{m-1}R,\qquad
        \iota_s\mathcal D_s\gamma\in \tau_s\wedge\bigwedge^{m-1}R.     \tag{9}
$$
Here and below we set $s$ only in the exterior conditions. We retain the entire polynomial in $s$ when using (4). The first inclusion and (4) give $\gamma\in I$ after projection modulo $I$. If $\gamma\ne0$, take its first nonzero order $j\ge1$ in (8),
$$
       G\in S^j K\otimes P_l(R)\otimes\bigotimes_i U_{a-r_i},
                       \qquad l=m+1-2j .
$$
Indeed $N>6(m-1)$ allows expansion through degree $m+1$. For $j=1$, projecting the first inclusion of (9) to $I/I^2$ gives
$$
                       \mathcal D_s(\epsilon_s G)=0 .
$$
Equation (4) applies with initial degree two. The $\epsilon_s$ span $K^*$ by polarization. This contradicts $G\ne0$.

Let $j\ge2$. Pass to $R/\langle\tau_s\rangle$ in the second inclusion of (9) and take order $j-1$. Expansion (8) through degree $m$ is valid there since $N>6(m-1)$. Contraction lowers ideal order by at most one, and only contractions of a two-form in the leading term contribute. Modulo $\tau_s$ we have
$$
                 \iota_s k=\epsilon_s(k)\,w_s,\qquad
          w_s(x)=[s,x]^{a-1}h(x),\qquad h(s)=1 .
$$
This follows by splitting $L(s,x)$ as $L(s,s)h(x)$ plus a multiple of $[s,x]$. Consequently
$$
               w_s\wedge\mathcal D_s(\partial_{\epsilon_s}G)=0
                   \quad\text{in }S^{j-1}K\otimes
                       P_{l+1}(R/\langle\tau_s\rangle) ,             \tag{10}
$$
with the active factors understood. Here $\partial_{\epsilon_s}$ is the derivation on $S K$ taking $k$ to $\epsilon_s(k)$. Thus representatives of the $P_l$ coefficients cause no choices in (10).

The pair $\tau_s,w_s$ spans $D_s$. Apply the exterior basis observation of Section 3 to this pair through degree $l+1$ if $l\ge1$, using $N>6(l+1)$. At $l=0$ the assertion follows from linear independence. After setting $\tau_s=0$, multiplication by $w_s$ kills precisely the part using $w_s$. Hence (10) implies
$$
       \mathcal D_s(\partial_{\epsilon_s}G)=0
           \quad\text{after passage to } P_l(R/D_s).
$$
Before passage this is a polynomial of degree $m+2$. Lemma 4 gives its vanishing in $P_l(R)$. Applying (4) again gives $\partial_{\epsilon_s}G=0$ for every $s$. Every first derivative of a positive-degree polynomial on $K^*$ now vanishes. This is impossible for the nonzero $G$ in characteristic zero.

**Small profiles.** At $m=1$ the first-order argument needs only independence of the three forms. At $m=2$ it needs injectivity of $K\otimes R\to\bigwedge^3 R$. This follows from Lemma 3 at $N>6$. At $m=3$ take $a\ge8$. The expansion through degree four holds by Lemma 3 at $a\ge12$ and by the [matrix check](forms.txt) at $a=8,10$. More explicitly the ranks in exterior degrees three and four are $27,105$ at $a=8$ and $33,162$ at $a=10$, leaving exactly the three commutativity relations in degree four.

At $m=3$ the order-one argument works as above. At order two, (6) expresses $\mathcal D_s\gamma$ in $K_s\wedge\bigwedge^2 R_s$. In a basis $k_1,k_2$ of $K_s$ this means $k_1\wedge c_1+k_2\wedge c_2$ with $c_i\in\bigwedge^2R_s$. Reduction modulo $I^2$ shows $c_i\in K$ by (8). But $K\cap\bigwedge^2 R_s$ is the line with $L(x,y)=[s,x][s,y]$, by evaluating at $x=s$. In particular both $c_i$ belong to $K_s$. Therefore $\partial_{\epsilon_s}\mathcal D_s G=0$ in $K$ and the derivative argument finishes this case.

This proves the even assertion of (3) for $p\ge4$, since $m\le p$, $a\ge14p-30$ and $a-r_i\ge a-p\ge m+2$. For $p\le3$, $a\ge8$ even, the needed inequality is $a-r_i\ge m+2$, which also follows from $r_i\le p-m+1$. Section 9 gives the two smaller even degrees.

## 6. The first two outside letters at odd degree

Suppose $a$ odd, $a\ge3$. Put $\omega(x,y)=[x,y]^a$. This is a nondegenerate alternating form in the exterior complement, by the binomial expansion. Whenever all active degrees are at least $m$, Lemma 2 and (4) give
$$
                           \gamma=\omega\wedge H .                   \tag{11}
$$
Indeed reduce (6) modulo $\omega$ before applying (4). For $m=1,2,3$ multiplication by $\omega$ on exterior degree $m-1$ is injective when $m-1<(a+1)/2$. To see this, use a basis of symplectic pairs made orthonormal. The commutator of adjoint multiplication with multiplication is $(a+1)/2-r$ in degree $r$, by counting empty and full pairs. Hence in that range
$$
                   \iota_s\mathcal D_s H=0                            \tag{12}
$$
by cancellation in (6).

**One outside letter.** Write $P=\bigwedge_{i=0}^d x^{d-i}y^i$ in binary coordinate letters $x,y$. Let $\Omega\in\bigwedge^{a-1} U_a$ correspond to $\omega$ under exterior complement, normalized so that
$$
            (\bigwedge^{a-1}\partial_s)\Omega
                         =\iota_{\mathrm{ev}_s}P .                    \tag{13}
$$
This is the calculation of Lemma 2 for the form $\omega$ alone. The constant is nonzero since $\iota_s\omega=\tau_s$. Explicitly, in the increasing order of the index $i$,
$$
 \Omega=\frac1{d!}\sum_{h=0}^{d/2}
       \frac{(-1)^h}{\binom ah}
       \bigwedge_{i\notin\{h,a-h\},\,0\le i\le a} x^{a-i}y^i .
$$
The coefficients follow by expanding the form in the dual power basis. At $s=(1,0)$ only $h=0$ survives, fixing the normalization.

By (11) we have $F=\Omega\wedge z f$, $f\in U_d$. The only possible relation has the form $\sum_{\ell=x,y}\ell\otimes(P\wedge z f_\ell)$ since the binary space in the relation has dimension $a$. At binary $u=s$, (13) gives $f_\ell=\partial_\ell f$ by comparing the coefficient of the outside factor and using that $\iota_{\mathrm{ev}_s}P$ is nonzero for $s\ne0$. Now put $u=s+t z^*$ and project to all binary low factors. The coefficient of $t$ in $DF$ is
$$
           (\iota_{\mathrm{ev}_s}P)\wedge f
                           =(-1)^d f(s)P .
$$
In $jT$ it is $(-1)^a\sum_\ell\ell(s)f_\ell(s)P=(-1)^a d f(s)P$. These differ by a nonzero multiple of $f(s)P$. Thus $F=0$. This explains why the [relations passing the mixed symmetry test](../mixed-extraction/Mixed.md#6-exactly-one-letter-beyond-a-binary-alphabet) have a binary preimage yet fail to lift in all letters.

**Raising an outside letter.** Proceed by induction on $p$ in (3). Suppose a kernel vector exists at degree $p$ and (3) holds at all smaller degrees. The operation $z_j\mapsto\ell$ on the part multilinear in the outside letters gives zero on $F$, for either binary letter $\ell$. Its image still satisfies the kernel equation and has outside degree $p-1$. Suppose $p=m=2$ or $3$, with $a\ge7$ when $m=3$. In the profile with all letters separate write $\gamma=\omega\wedge H$ as in (11). All active degrees are $d$. For $H$ define $W_{j,\ell}$ to move the $j$th active factor $f$ to the front of the exterior product as the form $\ell(x)f(x)$ in $R$.

After raising $z_j$, take the profile in which the remaining letters are all separate. Contributions besides the fully separate input must come from one pair containing $z_j$. Their exterior complements are divisible by $\omega$ by (11), which applies to their degrees as well. On the separate input, adjoining $\ell f$ to the binary factors contracts the exterior complement by $\ell f$, up to an overall sign. Contracting $\omega$ gives the polynomial $\ell(x)f(x)$ up to a fixed nonzero scalar. Indeed, on the spanning inputs $[s,-]^a$ this contraction gives $[s,x]^a$. The other contraction term is a multiple of $\omega$. We conclude
$$
                     W_{j,\ell}H=\omega\wedge Z_{j,\ell},              \tag{14}
$$
where $Z_{j,\ell}$ has exterior degree $m-2$ and is linear in $\ell$.

**Two separate letters.** Here $H(x;v_1,v_2)$ has one exterior variable. With $v$ denoting the active variable in position $j$ and suppressing the other, (14) reads
$$
       \ell(x)H(y;x)-\ell(y)H(x;y)=[x,y]^a Z_{j,\ell}.
$$
Use the two coordinate choices of $\ell$ and eliminate $H(y;x)$. The determinant is $[x,y]$, so $H(x;v)$ is divisible by $[x,v]^d$. This works for both active variables. The factors are relatively prime and $2d>a$, forcing $H=0$. The sole remaining profile has both letters in the same factor. Raising one multiplies its binary coefficient by $\ell$, hence this profile also vanishes.

## 7. Three separate letters at odd degree

Let $p=m=3$, $a\ge7$ odd, $d=a-1$. Write $Q_s(v)=[s,v]^d$, $\ell_s=[s,-]$ and $E_i(s)=s\cdot\partial_{v_i}$. Use a hat for the product omitting one index, $E_{\hat j}(s)=\prod_{i\ne j} E_i(s)$. The tensor in (11) is now $H(s,x;v_1,v_2,v_3)$, alternating in $s,x$ of degree $a$ each. Its active degrees are $d$. Equation (12) reads
$$
                 \prod_i E_i(s)\,H(s,x;v_1,v_2,v_3)=0 .             \tag{15}
$$
In this section $x,y,s$ are binary arguments. We retain the active variables implicitly where convenient.

**A polynomial identity.** We claim
$$
               H(s,x)=-\sum_{j=1}^3 Q_s(v_j) Z_{j,\ell_s}(x).        \tag{16}
$$
For fixed $s\ne0$, (15) implies $E_{\hat j}(s)H(s,x)=Q_s(v_j)B_j(x)$, since $Q_s$ spans the kernel of $E_j(s)$ in degree $d$. Evaluate (14) at $s,x,y$ with $\ell=\ell_s$ and apply $E_{\hat j}(s)$. Since $\ell_s(s)=0$, the exterior expansion gives
$$
  -\tau_s\wedge B_j=\tau_s\wedge E_{\hat j}(s)Z_{j,\ell_s}
                     +\omega\, E_{\hat j}(s)Z_{j,\ell_s}(s).
$$
The last scalar coefficient is zero. Indeed $\omega$ has rank $a+1$ while a multiple of $\tau_s$ in exterior degree two has rank at most two, and one may test every remaining coefficient separately. Thus $B_j+E_{\hat j}(s)Z_{j,\ell_s}$ is a multiple of $\tau_s$.

Let $A$ be the left side of (16) minus the right side. Contract its $x$ variable by any functional linear in $s$ annihilating $\tau_s$. Such functionals span the annihilator for each $s\ne0$. In the polynomial dual model they are products of a linear polynomial vanishing at the point $[s,-]$ with arbitrary forms of degree $a-1$. Denote the result by $A_0(s)$, of degree $a+1$. For every $j$, $E_{\hat j}(s)A_0(s)=0$, since terms with $Q_s(v_i)$ for $i\ne j$ are killed.

For fixed $s$ extend $Q_s$ to a basis of the active space. The last three equations require at least two factors $Q_s$ in each basis word, since $E_i(s)$ is injective on the complementary span. Hence $E_i(s) A_0(s)$ contains $Q_s$ at both remaining positions. Polynomial divisibility holds also with $s$ variable, by clearing denominators over $\mathbb C(s)$ and primitivity of the brackets. But $a+2<2d$, so every $E_i(s)A_0(s)$ vanishes. Three factors would require $a+1\ge3d$, so $A_0=0$. It follows that $A(s,x)=\tau_s(x)P$ for a tensor $P$ independent of $s,x$, by the same divisibility and homogeneity. Applying all $E_i(s)$ and using (15) gives $\mathcal D_s P=0$. Equation (4) gives $P=0$, proving (16).

**Matching the second argument.** For a fixed pair of remaining active positions $k,l$, write
$$
                     Z(s,x)=Z_{j,\ell_s}(x;v_k,v_l).
$$
Then
$$
                    E_k(x)E_l(x) Z(s,x)=0.                          \tag{17}
$$
In fact apply all $E_i(x)$ to (16), using alternation and (15) on the left. Cancel $d[s,x]$ on the right. The result is a sum over $j$ of $[s,v_j]^{d-1} E_{\hat j}(x) Z_{j,\ell_s}(x)$. Apply $E_{\hat j}(s)$ for the desired $j$. It kills the other two terms. It is injective on the coefficient of $[s,v_j]^{d-1}$ by (4), since that coefficient has degree one in $s$ and the donor degrees are $d-1$. This proves (17).

For fixed $s\ne0$ we further claim that
$$
  E_k(s)E_l(s) Z(s,x)
      =[x,v_k]^{d-1} A_s(x;v_l)+[x,v_l]^{d-1} B_s(x;v_k)              \tag{18}
$$
with polynomial coefficients of degree two in $x$. Apply $E_{\hat j}(s)$ to (16) and to its expression with $s,x$ exchanged and the sign reversed. On the first side only the $j$ term survives. On the second side the $j$ term is killed by (17) at the exchanged arguments. Each remaining term has the factor $d[x,s][x,v_i]^{d-1}$ with $i=k$ or $l$, and the rest has degree one in $x$. Evaluate $v_j$ where $Q_s(v_j)=1$ to obtain (18).

## 8. Removing denominators on the binary line

We show that the preceding $Z$ itself can be written
$$
        Z(s,x)=[x,v_k]^d A(s,x;v_l)+[x,v_l]^d B(s,x;v_k),             \tag{19}
$$
with polynomial coefficients of degree one in each of $s,x$. This step needs care because (17) initially makes such a decomposition only pointwise in $x$.

**Lemma 5.** For $d\ge6$, (17) and (18) imply (19) when $Z$ has degrees $1,d+1,d,d$ in $s,x,v_k,v_l$.

**Proof.** On each of $x_1\ne0$ and $x_2\ne0$ use the basis extending $Q_x$ obtained by adjoining all monomials except the one whose coefficient in $Q_x$ is the nonzero pure $d$th power of the inverted coordinate, up to sign. By (17) only pairs with at least one $Q_x$ occur. This gives a representation (19) on each chart with only powers of the indicated coordinate in denominators, homogeneous and linear in $s$.

On the overlap the difference of the coefficient pairs is
$$
                    \big(Q_x(v_l)c_s(x),-Q_x(v_k)c_s(x)\big),
$$
since a tensor in both lines of products must use $Q_x$ twice. Here $c_s$ is a Laurent polynomial, linear in $s$ and homogeneous of degree $1-d$ in $x$. Changing the choices on the two charts removes exactly the terms with at least one nonnegative exponent. Thus only terms with both exponents negative obstruct a global polynomial decomposition. If these vanish the two coefficient pairs can be made to agree and the intersection of the chart rings is the polynomial ring.

Applying $E_k(s)E_l(s)$ to the chart expressions multiplies the overlap scalar by $d^2[x,s]^2$ in the corresponding problem with powers $d-1$. This follows by differentiating each occurrence of $Q_x$ once. By (18) the resulting overlap scalar has no terms with both exponents negative, since we can compare each chart with the global pair there.

For clarity let $c_i(s)$ be the coefficient of $x_1^{-1-i}x_2^{-(d-2-i)}$ in $c_s(x)$, $0\le i\le d-3$. Taking the negative terms of $[x,s]^2 c_s(x)$ gives
$$
           s_1^2 c_i-2s_1s_2 c_{i+1}+s_2^2 c_{i+2}=0,
                              \qquad 0\le i\le d-5 .
$$
Writing $c_i=A_i s_1+B_i s_2$ gives $A_i=B_{i+2}=0$, $B_i=2A_{i+1}$ and $A_{i+2}=2B_{i+1}$. Two successive triples force all four entries to vanish. Since $d\ge6$ these overlapping groups cover all entries. This proves (19). $\square$

**Finishing the odd case.** Equations (16) and (19) now give
$$
     H(s,x)=\sum_{j\ne k} Q_s(v_j)Q_x(v_k)R_{jk}(s,x;v_l),
                   \qquad \{j,k,l\}=\{1,2,3\},                     \tag{20}
$$
where $R_{jk}$ is bilinear in $s,x$. The expression is unique. In a zero expression first fix $j$ and apply $E_{\hat j}(s)$ to remove the other first indices. This operation is injective on the coefficient of $Q_s(v_j)$ by (4), since it starts at degree one in $s$. Then fix $k$ and apply $E_l(x)$ to remove the other second index, again with injectivity on the coefficient. Thus $R_{jk}(s,x)=-R_{kj}(x,s)$.

For each active position $l$ let $L_l\subset U_d$ be the span of the coefficients at that free position. Its dimension is at most four by bilinearity and the last sign identity. These spaces contain the free coefficients of (19) as well, by the construction of (20). For generic $s,x,y$ the three powers $Q_s,Q_x,Q_y$ are independent modulo each $L_l$. Indeed powers span and $\dim U_d=a\ge7$. Each independence condition holds on a nonempty open set, so they hold together.

In (14) raise the letter in position $l$ and evaluate the exterior variables at $y,s,x$. In position $j$ use a functional killing $L_j,Q_x,Q_y$ and taking $Q_s$ to one. In position $k$ take $Q_x$ to one and kill $L_k,Q_s,Q_y$. Every term on the right of (14) vanishes by (19), since one remaining active position is free. On the left, terms with a free position among $j,k$ vanish too. The only surviving coefficient is $\ell(y)R_{jk}(s,x;y)$, since the two assigned powers must have arguments $s,x$ in that order. Hence every $R_{jk}$ is zero by polynomiality.

It remains to remove the profiles with fewer than three active factors. After raising $z_1$, the part with $z_2,z_3$ separate has just two possible contributions, from the blocks $\{1,2\},\{3\}$ or $\{2\},\{1,3\}$. With consistent ordering the equation has the form $\ell(v_2)A+\ell(v_3)B=0$ for both coordinate letters. The determinant $[v_2,v_3]$ is a nonzero polynomial, so both coefficients vanish. Permute the indices to eliminate all pairs. The single remaining block vanishes by raising one of its letters. This proves (3) for odd $a\ge7$.

## 9. Small degrees

For $a=3,4,5,6$ we use [direct ranks](ranks.txt) on $p$ distinct outside letters for $0\le p\le3$. Take the binary weight $\big(\lceil(a^2-p)/2\rceil,\lfloor(a^2-p)/2\rfloor\big)$. Each irreducible binary polynomial representation of degree $a^2-p$ has this weight, by its description as a determinant power times a symmetric power. The kernel in (3) is binary invariant. It therefore suffices to check this one weight.

The columns are given in [ranks.py](ranks.py). In a source wedge, choose one letter from each monomial, multiply by the product of the chosen exponents, and put the chosen letters into the receiver. Sort the remainders with exterior signs and discard repetitions. For $j$, successively delete one member of the sorted wedge into the receiver with the marked letter and alternating sign. These are exactly (2). For $p=3$ the results are

| $a$ | input dimension | rank of $j$ | combined rank |
|---:|---:|---:|---:|
| 3 | 27 | 40 | 67 |
| 4 | 114 | 122 | 236 |
| 5 | 384 | 299 | 683 |
| 6 | 1054 | 606 | 1660 |

In every required weight the combined rank equals the input dimension plus the rank of $j$. At $a=3,p=3$ the relation matrix itself has a kernel in the enlarged alphabet. The check there is over $\mathbb Q$. Whenever reduction modulo $10009$ is used the combined matrix has full column rank, which certifies the same rank in characteristic zero. This finishes Theorem 1.

The even argument uses only the binary restriction of (2) beyond the small matrices. In particular, its proof for $m\ge4$ applies to a single profile with $a\ge14m-30$ and every active degree at least $m+2$, irrespective of the total outside degree. At odd $a$ the binary restriction alone already fails to exclude the single outside letter in Section 6. The main unresolved step in extending that argument is to control the analogues of (14) and (15) when the number of separate letters increases.
