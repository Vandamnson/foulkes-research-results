# The cubic of a regular simplex and filtered Foulkes multiplicities

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$.

For a shape with first row displayed separately, the ordinary Foulkes comparison asks whether
$$
       [s_{(ab-|\mu|,\mu)}]h_a[h_b]
       \ \le\ [s_{(ab-|\mu|,\mu)}]h_b[h_a]\qquad(a\le b).
$$
There is a stronger question. How many highest vectors can be written with at most $k$ cumulant factors? In the [power-sum presentation](../moment-deformation/Moments.md) this counts all orders up to $k$ together.

We give three results.

1. For any number of sites the order filtration has a geometric model. After polarization it is polynomial degree on the orthogonal orbit of one cubic tensor, with the degree reindexed explicitly. The stabilizer of this tensor is the permutation group of the sites.
2. Multiplication on the same sites by any nonzero homogeneous polynomial in centered quadratic power sums raises cumulant order by exactly its number of quadratic factors. This gives a determinant shift for arbitrary height.
3. For three source sites we compute every filtered dimension and prove the cumulative comparison for every $b\ge3$. A family where both ordinary multiplicities are one shows that the comparison at individual orders fails.

The last result is a filtered statement. The usual three-site Foulkes inequality is classical. The unrestricted comparison remains open here.

## 1. Two descriptions of order

Use a first letter and a transverse space $V$. For fixed tail $\mu$ of size $d$ let $H(n,c;\mu)$ be the space of transverse highest vectors of weight $\mu$ among symmetric polynomials on $n$ vector sites, of degree at most $c$ at each site, invariant under common translations. Its dimension is the multiplicity of $(nc-d,\mu)$ in $h_n[h_c]$. Indeed homogenize each site in the first letter. The raises to that letter are the translation derivations. Set a negative or nondominant padded label to have multiplicity zero.

Use normalized raw moment symbols $M_I$ for symmetric products of the letters indexed by a nonempty finite set $I$, with $M_\varnothing=1$. On a list of $n$ sites a monomial of $l$ moments means the **average** over injections of its $l$ blocks among the $n$ sites. This identifies the raw-moment count at most $n$ and block size at most $c$ with the corresponding symmetric polynomials. In particular evaluating the moment polynomial at the moments of any probability law gives the expectation on $n$ independent samples. The product in the moment ring before this identification places the blocks on distinct sites, with the corresponding averaging.

Write $\kappa_I$ for the cumulant, so $1+\sum_{I\ne\varnothing}M_I z_I=\exp(\sum_{I\ne\varnothing}\kappa_I z_I)$ with squarefree bookkeeping variables ($z_i^2=0$), followed by polarization or specialization of letters. These are freely related by a triangular change in block size. A translation adds only a linear term in the exponent. Therefore the translation kernel uses only $\kappa_I$ with $|I|\ge2$. Let $H_{\le k}$ be the subspace whose expression as a polynomial in the cumulants uses at most $k$ factors.

For a nonzero translation-invariant symmetric polynomial $f$ write $o(f)$ for its largest number of cumulant factors, with $o(1)=0$. This number is independent of the chosen upper bound on degrees at the sites. Multiplication in the moment polynomial ring means averaging on disjoint sets of sites. Ordinary multiplication of two polynomials **on the same sites** is a different operation, used in Section 3.

This increasing filtration is dual to the decreasing order filtration on the capped centered power-sum quotient. Here are the details. First label every occurrence separately. Let $m_\pi$ be the normalized injection average of the products for a set partition $\pi$ and $P_\pi$ the product over blocks of the corresponding unnormalized power sums. Under the labeled monomial pairing,
$$
    \langle m_\pi,P_\sigma\rangle=\mathbf1_{\sigma\le\pi},
$$
with $\sigma\le\pi$ meaning refinement. Thus the coefficient of $\prod_{B\in\sigma}\kappa_B$ in a raw polynomial is exactly its pairing with $P_\sigma$, by the exponential formula. The same statement holds with $n,c$ bounds since any term paired on the left is already supported on at most $n$ sites of local degree at most $c$. Singleton power sums pair to zero by translation invariance. Restricted products with more than $k$ factors span order at least $k+1$. The perfect duality of the translation kernel with the centered quotient now gives the assertion on each Schur type by polarization. Equivalently $H_{\le k}$ computes the sum of orders through $k$.

A sufficient condition for every ordinary comparison is therefore the family of inequalities
$$
          \dim H_{\le k}(a,b;\mu)\le\dim H_{\le k}(b,a;\mu).          \tag{1}
$$

The last comparison, at $k=\lfloor|\mu|/2\rfloor$, is ordinary Foulkes itself. Equivalently the inequalities ask for an injection of the multiplicity spaces carrying each filtered part into the corresponding filtered part. Indeed one may extend bases starting at the smallest order.

### 1.1. Working without the cap in the test space

For $n\ge2$ put
$$
  W=\{v\in\mathbb C^n:\textstyle\sum_i v_i=0\},
  \qquad w_i=e_i-\tfrac1n{\bf1}.
$$
Use the Euclidean bilinear form extended complex linearly for contractions and the usual Hermitian metric for orthogonality. A transverse letter gives a variable in $W$. For a linear combination $X$ of the letters put $p_j(X)=\sum_i X_i^j$ in centered coordinates. Use all its polarizations as well. Let $\mathcal R$ be the algebra of symmetric polynomials on these centered sites. In total degree $d$, let $F_d^k$ be the span of products of at least $k$ power sums of sizes at least two. The notation suppresses the number of sites and the number of transverse letters.

Use the Fischer inner product, in which monomials on orthonormal coordinates are orthogonal with squared norm the product of their factorials. For homogeneous $0\ne f\in\mathcal R_d$ we have
$$
            o(f)=\max\{k:\ f\not\perp F_d^k\}.                              \tag{2}
$$
Indeed the labeled pairing above is the multilinear version of this inner product. Orthogonal projection to centered variables replaces each site coordinate by its difference from the mean, without changing pairings with $f$. Power sums of size one disappear. Products of power sums span by expansion of distinct-site orbit sums. If $f$ has site bound $c$, terms of degree greater than $c$ at one site pair to zero before centering. Thus in (2) we may keep all products in the test space even with a cap on $f$.

For a given highest weight only the corresponding highest part of the test space is needed. This follows from orthogonality of isotypic components under unitary changes of the transverse letters, followed by weight orthogonality inside that component.

## 2. One cubic and an orthogonal orbit

After labeling $d$ letter occurrences separately, the coefficient space is $(W^{\otimes d})^{S_n}$. Put
$$
                T_j=\sum_i w_i^{\otimes j},\qquad C=T_3.
$$
Here $T_1=0$ and $T_2$ is the metric tensor on $W$. The tensor $C$ is the third moment, without normalization, of the vertices of a centered regular simplex. In the multilinear space $F_d^k$ is spanned by permutations of $T_{j_1}\otimes\cdots\otimes T_{j_l}$ for $l\ge k$, all $j_i\ge2$ and $\sum j_i=d$.

Let $K$ be the real orthogonal group of the real centered space, acting complex linearly on $W$. The stabilizer of $C$ in $K$ is exactly $S_n$. In fact the metric and cubic recover the product
$$
                 x*y=\operatorname{proj}_W((x_i y_i)_i)
$$
by pairing its output with a third vector. Adjoining the identity $\mathbf1$ recovers the coordinatewise algebra $\mathbb C^n$, since the removed term is $\langle x,y\rangle\mathbf1/n$ using the bilinear form. Every orthogonal symmetry preserving $C$ therefore permutes the primitive idempotents. Conversely those permutations preserve $C$.

For any invariant tensor $A\in(W^{\otimes d})^{S_n}$ we consequently have a well-defined map
$$
                     f_A:K C\longrightarrow W^{\otimes d},
                    \qquad f_A(k C)=k A .
$$
Degree on this orbit means the least degree of a polynomial extension in the entries of a symmetric cubic. For a negative bound only the zero map is allowed.

**Theorem 1.** In the labeled space the following three conditions are equivalent.

1. $A\in F_d^k$.
2. $A$ is a linear combination of contractions and permutations of copies of the metric and at most $d-2k$ copies of $C$, with $d$ free indices.
3. $f_A$ has polynomial degree at most $d-2k$ on the orbit.

**Proof.** Contracting one index of $T_j$ with one of $C$ gives
$$
              T_{j+1}-\frac1n T_{j-1}\otimes T_2
$$
because $\langle w_i,w_l\rangle=\delta_{il}-1/n$. Starting with $T_2,T_3$ gives $T_j$ with at most $j-2$ cubics. This proves the first implication.

For the reverse implication between 1 and 2, remove metric vertices by joining indices. A loop made of metrics alone gives a scalar. Any pair of free indices paired directly gives $T_2$. In the remaining contraction give each cubic vertex a site index and expand every internal edge as $\delta_{il}-1/n$. In a given term join just the edges where the delta was selected. A connected component of $v$ vertices has at least $v-1$ selected edges, and therefore at most $3v-2(v-1)=v+2$ free indices. If it has $j$ free indices, summing its common site gives $T_j$, with $T_0=n$. Sites in different components are summed independently. Terms with $j=1$ vanish. In a surviving term the total $\sum_{j_i\ge2}(j_i-2)$ is at most the number of cubics. Hence at least $k$ factors remain.

Every contraction in 2 defines an equivariant polynomial in the cubic, giving 3. Conversely average a polynomial extension in 3 over $K$ to make it equivariant. Averaging preserves its degree and its restriction to the orbit. Polarize each homogeneous term. By the [orthogonal first fundamental theorem, Lehrer and Zhang, Theorem 4.1](https://arxiv.org/pdf/1207.5889#page=19), all invariant tensors here are spanned by pairings. Symmetrizing the input indices and evaluating at $C$ gives 2. This proves the theorem.

### 2.1. The cap as a condition at one vertex

On $W$ let $P$ be orthogonal projection onto the line of $w_1$. Set $J(z)=I-P+zP$. For a partition $\mu\vdash d$ let $\mathcal B_{\mu,e}$ be the space of tensors $A\in(\mathbf S_\mu W)^{S_n}$ for which $f_A$ on the orbit has degree at most $e$. This is the Schur projection of the space in Theorem 1 for $e=d-2k$. Indeed permutation of the $d$ tensor positions commutes with the orthogonal action, and a Schur projection and its inclusion transport polynomial extensions in both directions.

Equation (2) gives the exact expression
$$
 \dim H_{\le k}(n,c;\mu)=
 \dim\left\{A\in(\mathbf S_\mu W)^{S_n}:
    \ \deg_z\big(\mathbf S_\mu J(z) A\big)\le c,\quad
                  A\perp\mathcal B_{\mu,d-2k-2}\right\}.                     \tag{3}
$$
In fact varying just site one changes centered coordinates along $w_1$ in each letter. The degree in that site equals the largest number of tensor positions in this direction. For the converse part of this equality, one can vary all other sites to set the perpendicular coordinates arbitrarily before varying site one. The degree condition is the same for the other sites by permutation symmetry. This proves (3), using the matrix Cauchy decomposition for the transverse highest weight and the Fischer metric on its multiplicity space.

The two sides of (1) therefore involve a change in the simplex itself and an exchange of the cap. The orbit description alone does not order the two dimensions.

## 3. Exact shifts under multiplication by quadratic forms

Write $U(X,Y)=\sum_i X_iY_i$ for centered linear combinations $X,Y$ of the transverse letters. These are the polarizations of the quadratic power sum.

**Theorem 2.** Let $Q$ be a polynomial homogeneous of degree $s$ in the $U(X,Y)$, nonzero on the centered space. For every nonzero homogeneous symmetric translation-invariant $f$ on the same sites,
$$
                            o(Qf)=s+o(f).                                    \tag{4}
$$
The product on the left is ordinary polynomial multiplication at the given sites.

**Proof.** Multiplication $M_Q$ carries $F_d^k$ to $F_{d+2s}^{k+s}$. Its Fischer adjoint carries $F_{d+2s}^{k+s}$ to $F_d^k$. To see this for one quadratic, its adjoint is a sum of paired derivatives in an orthonormal basis of $W$. Differentiating twice within one block $T_j$ contracts two of its indices and gives a scalar multiple of $T_{j-2}$, since $\|w_i\|^2=1-1/n$. Differentiating two different blocks $T_i,T_j$ contracts one index of each, giving
$$
                      T_{i+j-2}-\tfrac1n T_{i-1}\otimes T_{j-1}
$$
up to ordering. Either operation loses at most one block, with $T_0$ a scalar and $T_1=0$. Iterate and take linear combinations. This proves the adjoint inclusion.

The operator $M_Q^*M_Q$ is positive definite on each homogeneous piece of $\mathcal R$, since multiplication by $Q$ is injective. It preserves $F_d^k$ and is therefore onto that space. In particular
$$
                        M_Q^*F_{d+2s}^{k+s}=F_d^k.
$$
Now (2) gives (4). The proof takes place in the uncapped test spaces, so it also computes the order of a capped input and of the product under any cap accommodating it.

### 3.1. Determinants and propagation

Use $m=n-1$ transverse letters and let $D$ be the determinant with columns $(1,X_{1i},\ldots,X_{mi})^{\mathsf T}$ for the $n$ sites $i$. Centering the rows and taking the Gram determinant gives
$$
                         D^2=n\det\big(U(X_i,X_j)\big)_{i,j=1}^m.
$$
Here $X_i$ denotes a whole letter row. Thus multiplication by $D^{2t}$ increases order by exactly $tm$. In fact for $e=2t$ multiplication identifies
$$
  H_{\le k}(n,c;\mu)
        \ \simeq\ H_{\le k+tm}(n,c+e;\mu+(e^m)).                            \tag{5}
$$
To see surjectivity, homogenize in the first letter. Every highest vector of the shifted shape on the square matrix is divisible by $D^e$ by matrix Cauchy, or by the description using leading minors. The quotient is symmetric since $e$ is even. Dehomogenizing gives the original site bound and (4) gives the filtration bound.

Suppose (1) holds through all orders at $(a,b;\mu)$, where $\mu$ is padded to length $a-1$. If $(e^a)$ occurs in $h_e[h_a]$ for even $e>0$, (1) also holds at $(a,b+e;\mu+(e^{a-1}))$. Indeed apply (5) on the source. On the target multiply in the **moment ring** by a nonzero vector for the rectangle on $e$ new sites of cap $a$. Its order is at most $e(a-1)/2$ by degree, and multiplication is injective because the moment variables are independent and the combined site and degree bounds are respected. These two multiplications have different meanings. The first is on common sites and the second on disjoint sites.

In fact this propagation holds for **every even $e\ge a$**. We use the rectangular occurrence proved in [the mixed-tensor calculation, Section 1](../dual-count/Slices.md). The condition $e\ge a$ is necessary for this particular multiplier by the length bound.

### 3.2. A filtered complement on the site space

The orbit description also gives a duality involving a lower bound on the degree in a vertex direction. For $m=n-1$, an even integer $q\ge\mu_1$ and $\mu$ padded to length $m$, put
$$
                 \mu^*=(q-\mu_m,\ldots,q-\mu_1),\qquad
                 t=\tfrac12(|\mu^*|-|\mu|).
$$
Complementation and the bilinear form on $W$ give a $K$-equivariant isomorphism
$$
                 \mathbf S_\mu W\ \simeq\ \mathbf S_{\mu^*} W ,
$$
since the determinant twist $\det^q$ is trivial on $K$. It may be chosen unitary. Indeed the usual isomorphism with the determinant twist of the dual is unitary up to scalar by irreducibility for the full unitary group. Identification of the dual with the original space by the Euclidean form is unitary in a real orthonormal basis.

On $S_n$-invariants this map preserves the degree bound $e$ on orbit maps in both directions by composition with a fixed linear map. Thus it sends $\mathcal B_{\mu,e}$ onto $\mathcal B_{\mu^*,e}$ and likewise for orthogonal complements. In the absence of a cap, order $k$ goes to order $k+t$ by (3). With a cap $c$, the image has **minimum** exponent at least $q-c$ under $\mathbf S_{\mu^*}J(z)$. In fact the complement sends exponent $j$ for this line to $q-j$, since the determinant of $J(z)$ is $z$ and its transpose equals itself. All assertions remain true with the other vertex lines.

### 3.3. Lower bounds on the two simplices

For a nonzero homogeneous polynomial put $j(f)=\deg(f)-2o(f)$. Both (4) and the complement preserve this integer. In (4) one may use arbitrary $Q$ for this numerical assertion. To obtain a shifted highest weight as well, take $Q$ highest.

Choose even $q\ge\max(b,\mu_1)$, put $g=b-a$, and write $\rho=(q-\mu_{a-1},\ldots,q-\mu_1)$. The two sides in (1) now have the following equivalent description.
$$
 \begin{array}{c|c|c}
 \text{space of invariants}&\text{minimum exponent along each vertex}
    &\text{lower bound on }j\\\hline
  (\mathbf S_\rho W_a)^{S_a}& q-b & |\mu|-2k\\
  (\mathbf S_{(q^g,\rho)} W_b)^{S_b}& q-a & |\mu|-2k
 \end{array}
$$
Here $W_n$ denotes the centered site space for $n$ sites, and each subspace includes zero. In polynomial coordinates the minimum exponent bound $l$ asks for vanishing to order at least $l$ when the centered vector at a site is zero. Indeed the coordinates along the corresponding vertex are nonzero scalar multiples of its centered entries.

For example let $g=1$, $b$ even and $\mu_1\le b$. Put $q=b$. For the ordinary comparison the first side uses all invariants, the second the kernel of setting a centered site to zero. On all symmetric polynomials this restriction to $b-1$ centered sites is surjective, by lifting products of power sums. It is equivariant for transverse letters, so also surjective on each highest part. Thus with $C_n(\alpha)=\dim(\mathbf S_\alpha W_n)^{S_n}$ the ordinary comparison becomes
$$
             C_{b-1}(\rho)\ \le\ C_b((b,\rho))-C_{b-1}((b,\rho)).
$$
The unfiltered dimension subtraction alone gives no such formula after imposing a lower bound on $j$.

### 3.4. Averaging orthogonal intertwiners between different site counts

There is a family of maps for which the last column of the table is automatic. For $2\le a\le b$, embed $W_a$ into $W_b$ on the first $a$ coordinates, acting by the identity on its orthogonal complement when embedding $K_a$ into $K_b$. Let
$$
       T:\mathbf S_\alpha W_a\longrightarrow \mathbf S_\beta W_b
$$
be any linear $K_a$-intertwiner, and let $P_b$ denote averaging over $S_b$. For $S_a$-invariant $f$, whenever the image is nonzero,
$$
                         j(P_bTf)\ \ge\ j(f).
$$
To see this, denote the two simplex cubics by $C_a,C_b$. The first $a$ vertices of the larger simplex are the vertices of the smaller plus a fixed vector in $W_a^\perp$. The remaining vertices are fixed by $K_a$. On expanding the cubes, the linear sums of the smaller vertices vanish and their quadratic sum is the metric. Consequently $C_b=C_a+C'$ with $C'$ fixed by $K_a$, viewing the smaller cubic in the larger space.

If $A\in\mathcal B_{\beta,e}$ for $b$ sites, the orbit map for $T^*A$ on $a$ sites is obtained by substituting $X+C'$ in an extension for $A$ and applying $T^*$. This uses equivariance of the adjoint and gives degree at most $e$. Thus pairing $P_bTf$ against $A$ gives zero for $e<j(f)$, as claimed, by Theorem 1 and (2). Here orbit degrees of nonzero homogeneous tensors can be tested at the parity of their tensor degree, since $-I$ negates the cubic.

For the inclusion with $\alpha=\beta$ and no change of tensor degree this recovers averaging a polynomial on $a$ sites over subsets of $b$ sites. It preserves $j$ exactly because the normalized raw moment expression is unchanged. For arbitrary intertwiners one still needs to prove injectivity and the vertex degree condition to apply this rule to (1).

## 4. Exact orders on three sites

Now take $n=3$. From here on $C$ denotes the third part of a partition. A nonzero source requires at most three rows. Write the padded shape as $(3b-B-C,B,C)$ with $B\ge C\ge0$. Use the transverse coordinates $X_i,Y_i$ at site $i$, $i=1,2,3$. Denote by $D$ the determinant of the three columns $(1,X_i,Y_i)^t$, and put
$$
    \Delta=(X_1-X_2)(X_1-X_3)(X_2-X_3),\qquad
    U=\sum_i (X_i-\bar X)^2,\qquad V=\sum_i (X_i-\bar X)^3.
$$
Here $\bar X$ is the mean of the three $X_i$. Set
$$
  C=2t+\delta,\quad \delta\in\{0,1\},\quad
  q=B-C-3\delta,\quad c=b-C-2\delta,\quad
  L=\max(0,\lceil(q-c)/2\rceil),\quad d=q-6L .
$$

**Theorem 3.** For $b\ge3$ and every $k$,
$$
 \dim H_{\le k}(3,b;(B,C))
   =\#\{(i,s)\in\mathbb Z_{\ge0}^2:
       2i+3s=d,\quad k_{i,s}:=C+\delta+3L+i+s\le k\}.                    \tag{6}
$$
Use zero if $q,c$ or $d$ is negative. The orders in this formula are distinct.

### 4.1. Site degrees

All source vectors have the form
$$
                D^C\Delta^{2L+\delta} f(U,V),\qquad \deg f=d,           \tag{7}
$$
where $U,V$ have degrees two and three. Conversely all such polynomials belong to the source. Negative $q,c,d$ mean zero.

Indeed in the homogeneous model on three columns divide by $D^C$ using matrix Cauchy and the determinant character. The remainder is binary and is alternating precisely for odd $C$, so in that case divide once by $\Delta$. The remainder is symmetric and translation invariant in the $X_i$, hence a polynomial in $U,V$ of degree $q$. Its degree at each site is bounded by $c$ since degrees add under multiplication of nonzero polynomials. A basis of the binary space before imposing this last bound consists of $U^i V^\epsilon\Delta^{2l}$ with $2i+3\epsilon+6l=q$, $\epsilon=0,1$. This uses $\Delta^2=U^3/2-3V^2$. These monomials have respective degrees $q-2l$ at each individual site, all distinct at fixed $q$. Thus the bound forces exactly $l\ge L$. This proves (7).

### 4.2. Frequencies without the cap

In the uncapped test space the highest vectors of type $(B,C)$ have basis
$$
                   A_{i',s}=D^C\Delta^\delta U^{i'}V^s,
                         \qquad 2i'+3s=q.
$$
Indeed on the two-dimensional centered plane we may divide by the determinant character as above. We claim that the part in $F_{B+C}^k$ is spanned by exactly those with
$$
                     C+\delta+i'+s\ \ge k.                                \tag{8}
$$
To see membership, in centered coordinates put $U_{xy}=\sum_i X_i Y_i$ and $V_{xxy}=\sum_i X_i^2 Y_i$, with analogous subscripts for other polars. Then
$$
         D^2=3(U_{xx}U_{yy}-U_{xy}^2),\qquad
         D\Delta=3(U_{xy}V_{xxx}-U_{xx}V_{xxy}).
$$
The identities follow by expansion. This expresses $A_{i',s}$ using $C+\delta+i'+s$ factors.

For the reverse implication rotate the centered site plane, acting simultaneously on $X$ and $Y$. The metric has frequency zero, and each cubic tensor has frequencies of absolute value at most three. By Theorem 1 a tensor in $F_{B+C}^k$ has frequencies of absolute value at most $3(B+C-2k)$. The polynomial $A_{i',s}$ has largest absolute frequency $3(\delta+s)$. Indeed $D,U$ are fixed by rotations and $V,\Delta$ are nonzero harmonic cubics on the plane. Their Laplacians vanish since neither the trivial nor the sign representation occurs in the linear polynomials there. Each real harmonic cubic has nonzero coefficients in both extreme frequencies. Products of the extreme coefficients remain nonzero. These maxima are distinct for distinct $s$. Therefore the term having the largest maximum cannot cancel with the others, proving (8) by $B+C-2(C+\delta+i'+s)=\delta+s$.

### 4.3. Pairing after imposing the cap

Let $N$ be the total number of pairs in (6) without the order bound. The $N$ largest values on the left of (8) come from $i'\ge3L$, precisely $i'=3L+i$ with $2i+3s=d$. These $N$ tests still give independent linear functionals on (7).

Indeed suppose (7) pairs to zero with every one of those tests. In both sides remove $D^C$. This only rescales the Fischer pairing by a common positive constant. On polynomials in $X$ of degree $B-C$ the inner product induced by multiplication by $D^C$ is invariant under unitary changes of the centered plane, since $D$ transforms by the determinant. This space is an irreducible symmetric power, proving proportionality. Consequently
$$
             \Delta^{2L+\delta} f\ \perp\ U^{3L}\Delta^\delta g
                             \qquad(\deg g=d,\ g\in\mathbb C[U,V]).
$$
Apply the plane Laplacian $3L$ times to the left polynomial. It now has degree $d+3\delta$ and is symmetric if $\delta=0$, alternating if $\delta=1$. Every such polynomial lies in $\Delta^\delta\mathbb C[U,V]$, so adjointness forces this Laplacian power to be zero.

On the real unit circle $U=1$ this leaves only frequencies of absolute value greater than $d+3\delta$. Indeed for real orthonormal coordinates $x,y$ and $z=x+iy$ the Laplacian is $4\partial_z\partial_{\bar z}$, and a monomial surviving the kernel condition has one exponent less than $3L$. Thus the left polynomial is orthogonal on the circle to $\Delta^\delta f$. But their inner product there is
$$
                  \int_{U=1}\Delta^{2L+2\delta}|f|^2,
$$
positive for $f\ne0$. This proves independence, including $L=0$ where the condition already gives zero.

By (8), any cutoff on the order from below either retains an initial segment of the $N$ largest tests or contains all of them. After pairing with (7) its rank is therefore the smaller of $N$ and the uncapped count. Equation (2) proves (6). In particular the pairings with
$$
                   A_{3L+i,s},\qquad 2i+3s=d,                                \tag{9}
$$
taken linear in the source polynomial, give independent coordinates. At order at most $k$, exactly the coordinates indexed by $k_{i,s}\le k$ are available.

## 5. Cumulative comparison for every three-site source

**Theorem 4.** For every $b\ge3$, $\mu$ and $k$,
$$
                    \dim H_{\le k}(3,b;\mu)
                       \ \le\ \dim H_{\le k}(b,3;\mu).
$$
We construct a filtered injection.

### 5.1. Generators for the target

Use the centered cumulants through size three,
$$
     u=\kappa_{xx},\quad w=\kappa_{xy},\quad t_0=\kappa_{yy},\qquad
     v=\kappa_{xxx},\quad z=\kappa_{xxy},\quad l=\kappa_{xyy}.
$$
These variables are algebraically independent. In the following table, “sites” is an upper bound on the raw moment count, “weight” is the transverse pair and “order” an upper bound on cumulant degree. Every listed generator uses only raw moments of size at most three.
$$
\begin{array}{c|c|c|c}
 \text{generator}&\text{sites}&\text{weight}&\text{order}\\ \hline
 u &2&(2,0)&1\\
 v &3&(3,0)&1\\
 J=v^2+4u^3 &4&(6,0)&3\\
 H=wv-uz &3&(4,1)&2\\
 P=ut_0-w^2&3&(2,2)&2\\
 R=2uP+vl-z^2&4&(4,2)&3\\
 S=vP-2(u^2 l-2uwz+v w^2)&5&(5,2)&3
\end{array}
$$
The highest conditions follow from invariance under $y\mapsto y+\tau x$. To verify the raw counts, write $A=M_x,B_0=M_y$. Then
$$
\begin{aligned}
 u&=M_{xx}-A^2,&w&=M_{xy}-AB_0,& t_0&=M_{yy}-B_0^2,\\
 v&=M_{xxx}-3A M_{xx}+2A^3,\\
 z&=M_{xxy}-B_0 M_{xx}-2A M_{xy}+2A^2B_0,\\
 l&=M_{xyy}-A M_{yy}-2B_0 M_{xy}+2AB_0^2.
\end{aligned}
$$
Substitution gives the bounds for $J,H,P$. To see the last two cancellations let $D_0=A^2 M_{yy}+B_0^2 M_{xx}-2AB_0 M_{xy}$. The highest possible nonzero pieces of $P,vl-z^2,u^2 l-2uwz+v w^2$ have respective raw orders $3,5,6$ and coefficients $-D_0,-2A^2D_0,-A^3D_0$. This proves the remaining bounds directly.

For each even $e\ge0$ other than two there is also a nonzero generator $I_e$ on $e$ cubic sites of transverse weight $(e,e)$, cumulant order at most $e$. Use $I_0=1$ and products of $I_4,I_6$. For $m=4,6$ the invariant is obtained from the $m$th power of an $m$ by $m$ determinant by extracting the all-ones exponents in the bottom $m-3$ rows. The resulting bracket expression in three rows has degree three in each column, transforms as $\det^m$, and is symmetric in the columns since $m$ is even. It is nonzero by the all-ones coefficient modulo $m+1$. To recall the calculation, in characteristic $m+1$ modulo $z_i^{m+1}$ the product of all $z_i^m$ transforms by the determinant to power $m$, checked on elementary matrices. Comparing the all-ones coefficient gives $(m!)^m$ modulo $m+1$. The cumulant bound follows from transverse degree $2e$ with first cumulants absent.

### 5.2. The assignment

For each coordinate (9) form
$$
                   Q_{i,s}=H^\delta J^L u^i v^s,
                 \qquad f_0=c-q+2L\ge0 .
$$
The basic product uses $3\delta+4L+d=3\delta+q-2L$ sites. If $C-\delta\ne2$, multiply by $I_{C-\delta}$ and leave $f_0$ further sites unused. The total site count allowed is exactly $b$. Its weight is $(B,C)$ and its order at most $k_{i,s}$. Independence follows by factoring out the common nonzero factors and using the independence of $u,v$.

It remains to add weight $(2,2)$ when $C-\delta=2$, now with two more sites plus $f_0$ available.

* If $f_0\ge1$, multiply by $P$.
* If $f_0=0$ and $L\ge1$, replace one $J$ by $H^2$. Its site cost increases by two and its order by at most one relative to the table bounds.
* If $f_0=L=0$ and $d>0$, replace one $u$ by $R$ when $i\ge1$. When $i=0$ replace one $v$ by $S$. The increase in the site count and order bound is two in each case. The $R$ products are independent after factoring out $H^\delta R$. There is at most one $S$ product. After removing $H^\delta$ it is independent of the others because the coefficient of $z^2$ in $R$ is $-1$ and $S$ has no $z^2$ term.
* Finally $f_0=L=d=0$ forces $b=C+2\delta$ and leaves only $(b,C)=(5,3)$ for $b\ge3$. The shape is $(6,6,3)$. It occurs once on five cubic sites by the short calculation below. Its order is automatically at most four, as required since $k_{0,0}=4$.

In every case the resulting products have weight $(B,C)$, site bound $b$, order at most $k_{i,s}$, and are independent. Sending each source polynomial to the sum of these products weighted by its coordinates (9) gives an injective linear map by Section 4.3. If the source has order at most $k$, all coefficients with $k_{i,s}>k$ vanish, so its image has order at most $k$. This proves (1).

For the exceptional weight $(6,6,3)$, write $U_j$ for the binary special linear representation of highest weight $j$. At third-letter degrees $1,2,3$ in $S^5(S^3)$ the binary characters are respectively
$$
 \begin{aligned}
 C_1&=S^4 U_3\otimes U_2,\\
 C_2&=S^4 U_3\otimes U_1+S^3 U_3\otimes S^2 U_2,\\
 C_3&=S^4 U_3+S^3 U_3\otimes U_2\otimes U_1+S^2 U_3\otimes S^3 U_2 .
 \end{aligned}
$$
Apply the two crossing Weyl factors, so the answer is the invariant multiplicity in $C_3-U_1\otimes C_2+C_1$. The $S^4 U_3$ terms cancel by $U_1^{\otimes2}=U_2+1$. The remaining multiplicity is
$$
            [1](S^2 U_3\otimes S^3 U_2)-[1](S^3 U_3\otimes U_1\otimes(U_4+1-U_2)).
$$
Use $S^2 U_3=U_6+U_2$, $S^3 U_2=U_6+U_2$ and $S^3 U_3=U_9+U_5+U_3$. The result is $2-1=1$.

## 6. A shift that cannot be avoided

For every $q\ge1$ let
$$
                  b=4q+2,\qquad \lambda=(6q+2,6q+2,2).
$$
Both ordinary multiplicities are one. The source has its only copy at order $3q+2$, the target at order $3q+1$.

For the source this follows directly from (6) with $C=2$, $\delta=0$, $L=q$ and residual degree $d=0$. Its generator is $D^2\Delta^{2q}$. Another check uses independent standard Gaussian $X,Y$ at the sites. The expectation is positive since this is a nonzero square, and only second cumulants contribute. This detects the maximum possible order.

On the target side the assignment gives $H^2 J^{q-1}$. Its order is exactly $4+3(q-1)$ because the top cumulant terms multiply in a polynomial ring. It remains to verify uniqueness.

Write $U_i$ for the binary special linear representation of highest weight $i$. Let $m(r,j)$ be the multiplicity of $U_j$ in $S^rU_3$. In the target, first take third-letter degree two and binary special linear invariants, including the two crossing Weyl factors. This gives the multiplicity of $(6q+2,6q+2,2)$ as
$$
       m(b-2,4)+m(b-2,0)-m(b-1,3)+m(b,0).                         \tag{10}
$$
Indeed, before the crossing correction a third-letter pair can lie on the same cubic site, giving $S^{b-1}U_3\otimes U_1$, or on different sites, giving $S^{b-2}U_3\otimes S^2 U_2$. The negative correction gives $-S^{b-1}U_3\otimes U_2\otimes U_1$ and the last correction $S^bU_3$. Use $S^2 U_2=U_4+U_0$ and $U_2\otimes U_1=U_3+U_1$.

For the four terms let $k=(3r-j)/2$. By the weights of the binary cubic and subtracting the adjacent weight,
$$
  m(r,j)=[z^k]\frac{\prod_{i=1}^3(1-z^{r+i})}{(1-z^2)(1-z^3)}
      =p(k)-\left\lfloor\frac{k-r+1}{2}\right\rfloor ,
$$
where $p(k)$ counts solutions of $2i+3l=k$ in nonnegative integers. The first identity uses the generating function for partitions in a $3$ by $r$ rectangle. For the second, no product of two numerator terms contributes since $k<2r+3$, and $(1+z+z^2)/(1-z^3)=1/(1-z)$. In these four cases $k\ge r-1$. In the order of (10) this gives respectively $1,1,1,0$. Hence the target multiplicity is one.

For example the two lines for $(8,8,2)$ at $(a,b)=(3,6)$ occur at orders five and four. Thus comparing one order at a time is already false for three source sites. The accumulated comparison of Theorem 4 is compatible with these shifts.

## 7. Scope

Equations (3)–(5) work for arbitrary site counts. At three sites the planar rotations give a single highest frequency for each basis vector, and these frequencies are distinct. Neither multiplicity-free behavior nor the description of the cap by a single discriminant power is assumed for more sites. A proof of (1) in general would imply ordinary Foulkes.
