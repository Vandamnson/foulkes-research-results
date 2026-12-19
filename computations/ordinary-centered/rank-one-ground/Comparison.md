# Lifting restricted polynomials for Foulkes multiplicities

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. When setting variables to zero is exact

For $\lambda\vdash nd$ let $F(n,d,\lambda)=[s_\lambda]h_n[h_d]$ over $\mathbb C$. Assume $\ell(\lambda)\le n$ and append zeros to length $n$. Otherwise the coefficient vanishes by Pieri. Consider the ordinary comparison
$$
             F(a,b,\lambda)\le F(b,a,\lambda),\qquad a\le b.           \tag{1}
$$
On the right there are at least $b-a$ trailing zeros whenever the left side is nonzero. We use those equal rows to simplify the equations for the right side.

Here is the construction. Choose $D\ge1$ so that $c=d+D$ is even. Form the partitions
$$
 \gamma=(c-\lambda_n,\ldots,c-\lambda_1)_+,\qquad
 \theta=(\lambda_1-c,\ldots,\lambda_n-c)_+ ,
$$
keeping only positive entries. Write $p=\ell(\gamma)$ and $r=\ell(\theta)$. We have $p+r\le n$ and $|\gamma|-|\theta|=Dn$. Use letters $Y$ and $X$ in dimensions $p,r$. Introduce one independent variable for each bracket
$$
    [Y^\alpha X^\nu],\qquad |\alpha|=D+|\nu|,\qquad |\nu|\ge0 .       \tag{2}
$$
A bracket of $X$ degree zero will be called a ground variable. On polynomials of degree $n$ in the brackets, take the joint kernel of the following derivations. Each acts inside one bracket at a time and extends by the product rule.
$$
  \partial_{Y_i}\partial_{X_j},\qquad
  Y_i\partial_{Y_{i+1}},\qquad X_j\partial_{X_{j+1}}.                 \tag{3}
$$
Use weights $\gamma,\theta$ for the two alphabets. This space has dimension $F(n,d,\lambda)$ by the [mixed identity](../mixed-center/Mixed.md) and its [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). Indeed, taking the dual of the site representation and twisting by $\det^c$ gives the rational label with positive part $\gamma$ and negative part $-\theta$ in reverse order. Its constant site weight is $D$, and $c$ even preserves permutation invariants. Each degree and weight used here involves only finitely many variables.

**Theorem 1.** Suppose the smallest $L$ rows of $\lambda$ are equal. Choose $1\le h\le L$ and $t\ge0$. Set to zero every bracket supported on the first $h$ letters of $Y$ and arbitrary $X$, through $X$ degree $t$. Put
$$
       M=\sum_{u=0}^{t}
          \binom{D+u+h-1}{h}\dim\operatorname{Sym}^u\mathbb C^r .
$$
If $h+M\le L$, restriction is an isomorphism from the kernel (3) at the prescribed weights to the kernel of the induced equations on the remaining variables. In particular every restricted solution lifts uniquely.

The deleted span is stable under (3), so one just drops the terms producing a deleted bracket. At $t=0$ this gives the following choices.

* For odd $d$, take $D=1$ and delete the first $L-1$ linear ground variables.
* For even $d$, take $D=2$ and delete the entire symmetric block $[Y_iY_j]$ with $1\le i,j\le\lfloor(L-1)/2\rfloor$.

An empty deletion does nothing. These choices apply on the right of (1) with $L=b-a$ for $b>a$. They work without a bound on the size or number of the other rows.

There are two ways restriction could fail. At $D=2,n=3,\gamma=(3,3),\theta=\varnothing$, deleting $[Y_1^2]$ leaves the new solution $[Y_1Y_2]^3$. The original kernel is zero since $\operatorname{Sym}^3(\operatorname{Sym}^2\mathbb C^2)$ has types $(6,0)$ and $(4,2)$. Here $L=2$ falls one short. At $D=1,n=3,\gamma=(2,2),\theta=(1)$ deleting through $t=1$ on the first letter kills the one-dimensional kernel. With $Y=(x,z)$ its generator is $[x]^2[z^2X]-2[x][z][xzX]+[z]^2[x^2X]$. Each summand contains a deleted variable.

Sections 4 to 7 give a second use of the lifting argument. They compare widths differing by two, including the corrections when a restricted solution fails to lift. The unrestricted inequality (1) remains open here.

## 2. A vanishing argument for the raising operators

Write $Y=H\oplus Z$ with $H$ spanned by the first $h$ letters, $l=p-h$. The operators $E_{ia}=Y_i\partial_{Y_a}$ for $i\le h<a$ span an abelian Lie algebra $\mathfrak u$. For an irreducible polynomial $GL(Y)$ module of highest weight $\eta$ use its cochain complex
$$
  V_\eta\otimes\bigwedge^q\mathfrak u^*,\qquad
      d_{\mathfrak u}=\sum_{i,a} E_{ia}\epsilon_{ia},
$$
where $\epsilon_{ia}$ wedges on the left by the dual basis element. In this section $\xi$ denotes a highest weight for $GL(H)\times GL(Z)$, written as one list with the first $h$ entries followed by the last $l$. Its entries within each block decrease weakly. Put $\rho_i=(p+1-2i)/2$.

**Lemma 2.** Nonzero cohomology of type $\xi$ requires that $\xi+\rho$ be a permutation of $\eta+\rho$. In particular equal entries in $\xi+\rho$ exclude all degrees. If $\xi$ is dominant across the cut, only degree zero is possible, at $\xi=\eta$, with multiplicity one.

**Proof.** We include the argument to keep track of the shifts. Choose unitary forms so $E_{ia}^*=E_{ai}$ and take the dual basis orthonormal in the exterior algebra. The Laplacian acts on the indicated block type by
$$
  2(d_{\mathfrak u}d_{\mathfrak u}^*+d_{\mathfrak u}^*d_{\mathfrak u})
           =\|\eta+\rho\|^2-\|\xi+\rho\|^2 .                         \tag{4}
$$
Indeed before doubling the left side the expansion is
$$
 \sum_{i,a}E_{ai}E_{ia}+
     \sum_{i,a,j,b}(\delta_{ab}E_{ij}-\delta_{ij}E_{ba})
                                      \epsilon_{ia}\iota_{jb},
$$
where $\iota$ is contraction. Write $\Omega_B=\sum_{i,j\in B}E_{ij}E_{ji}$ and $T_B=\sum_{i\in B}E_{ii}$ on a block. The doubled expansion equals $\Omega_Y$ on the first factor minus
$$
                 \Omega_H+\Omega_Z+lT_H-hT_Z
$$
on the diagonal action. For the cross terms use $E_{ij}=-\sum_a\epsilon_{ja}\iota_{ia}$ and $E_{ab}=\sum_i\epsilon_{ia}\iota_{ib}$ on the exterior factor. There the two quadratic sums add to $pq$, since their terms with two exterior multiplications cancel, and the two trace terms give $-pq$. Evaluating the remaining Casimirs on highest vectors gives (4).

Cohomology is the kernel of the Laplacian by orthogonal decomposition. A weight in cochain degree $q$ has the form $\xi=\omega-\beta$ where $\omega$ is a weight of $V_\eta$ and $\beta$ is a sum of $q$ distinct roots $e_i-e_a$. On any $k$ positions the sum of $\omega$ is at most $\eta_1+\cdots+\eta_k$ by highest weight theory and permutation symmetry. The corresponding sum of $\rho-\beta$ is at most $k(p-k)/2$, since this vector is a half sum of the positive roots with some signs reversed. Only pairs crossing the chosen set contribute. Thus $\xi+\rho$ is majorized by $\eta+\rho$. Equality of squared norms forces a permutation, by strict convexity. For dominant $\xi$ this requires $\xi=\eta$. Any nonempty $\beta$ would then put $\omega$ above the highest weight. In degree zero the highest line gives exactly one copy.

We need one additional observation. If $l>0$ and $\xi_{h+1}-\xi_h\le2$, the only possible strict inversion of $\xi+\rho$ is the adjacent pair at the cut. In the absence of ties, its reversal when $\xi_{h+1}-\xi_h=2$ gives
$$
                  \eta=\xi+e_h-e_{h+1}.                             \tag{5}
$$
There is exactly one copy, in degree one, whenever this $\eta$ is the given polynomial highest weight. Indeed $\omega=\xi+\beta$ has at most the first-block sum of $\eta$, so $q\le1$. Degree zero is excluded since a block highest vector killed by $\mathfrak u$ is highest for the whole group. In degree one, dominance of $\eta$ over $\omega$ forces the root $e_h-e_{h+1}$ by the partial sums before $h$ and at $h+1$. The tensor of the highest vector with this dual root is block highest and (4) vanishes on it. This proves the observation.

## 3. Proof of the deletion theorem

Let $R$ be the polynomial algebra in (2) and $W$ the span of the brackets to be deleted. The mixed contractions in (3) span an abelian algebra $\mathfrak l$. It is preserved by the positive letter group, so the two families together form $\mathfrak u\ltimes\mathfrak l$. On a module $V$ take the two cochain complexes in succession, using the induced $\mathfrak u$ action on the $\mathfrak l$ cochains, including their exterior factor. In total degree zero the kernel imposes exactly the contractions and cross-block raisings. Taking the indicated highest types in the three blocks $H,Z,X$ imposes the other raisings. This last operation is exact by complete reducibility. All complexes are finite at the chosen weights and bracket count. In particular the duals to contractions add one $X$ letter, and the cross-block duals do not change $X$ degree.

Resolve $R/(W)$ by the Koszul complex with terms $R\otimes\bigwedge^jW$, counting a wedge variable as one bracket. This is exact in positive homological degrees because $W$ consists of independent variables. Multiplication intertwines all the actions, including contractions. We show that after taking the specified types the total cohomology of each term with $j>0$ vanishes.

Filter the wedge factor by its total $X$ degree, in increasing order. The contractions on it strictly lower that degree, and $\mathfrak u$ kills the entire factor. Thus on the associated graded both act only on $R$. First taking $\mathfrak l$ cohomology of $R$ gives genuine polynomial $GL(Y)$ modules, since the duals of the contractions transform as $Y\otimes X$. Decompose the wedge factor into block types, with $GL(H)$ type $\tau$. It involves no $Z$. Every nonzero wedge uses at least one $H$ letter. Each one of the $h$ individual exponents in the wedge is bounded by the total across all the deleted variables, namely $M$ by symmetry and the monomial count. Hence $1\le\tau_1\le M$.

Write $P=\gamma_1$. To obtain $\det^P$ in the first block after tensoring with this wedge type, the $\mathfrak u$ cohomology must supply
$$
         \xi=(P-\tau_h,\ldots,P-\tau_1,\gamma_{h+1},\ldots,\gamma_p).
$$
But $\xi+\rho$ has equal entries at positions $h$ and $h+\tau_1$, because the first $L$ parts of $\gamma$ equal $P$. Lemma 2 kills every term. This proves the vanishing by the two finite filtrations, first on cochains and then on the wedge.

Finally one can take Koszul homology first, leaving the cochains of the restricted algebra, or cohomology first, leaving only $j=0$. The map between them is the restriction itself, by the augmentation of the resolution. This proves Theorem 1.

## 4. A restriction of degree two

Now use $D=1$ or $2$ and take $h=D$, assuming $p\ge D$. Write
$$
     \gamma=(\alpha,\sigma),\quad \ell(\alpha)=D,\quad g=\alpha_D\ge3,
     \qquad \delta=n-p-r,\quad m=g-\sigma_1 ,
$$
with zero for a missing first part. Assume $n\ge3$. Use $x$ for the first letter when $D=1$, and $x,y$ for the first two when $D=2$. Define
$$
  \Delta_1=[x]^2,\qquad \Delta_2=[x^2][y^2]-[xy]^2 .
$$
Let $K_D$ be the dimension of the kernel (3) at the required weights in $R/(\Delta_D)$. The subscript specifies the construction, and we suppress the other parameters. Both restrictions have degree two in brackets. In particular the first keeps both the constant and linear terms in $[x]$.

For any partition $\mu$ write $H_s(\mu,\theta)$ for the dimension in the original polynomial model (2), (3) with $s$ brackets, the same $D$ and types $\mu,\theta$. When their lengths add to at most $s$, the [mixed coefficient formula](../mixed-center/Mixed.md) computes this number. The definition allows auxiliary labels larger than the reference width.

**Theorem 3.** Put $s=n-2$ and let $\xi$ be the list obtained by subtracting two from each part of $\alpha$ in $\gamma$. Then
$$
              F(n,d,\lambda)=K_D+O_D-E_D .                           \tag{6}
$$
Start with both $O_D,E_D$ zero. Apply the following mutually exclusive rules.

* If $\delta\ge2$ and $m\ge2$, put $O_D=H_s(\xi,\theta)$.
* If $\delta=0$, $m\ge2$ and $\xi,\theta$ both end in a part one, put $E_D=H_s(\widehat\xi,\widehat\theta)$, deleting that last part from each.
* If $\delta\ge2$ and $m=0$, form $\mu=\xi+e_D-e_{D+1}$, where $e_i$ denotes a unit vector. If $\mu$ is weakly decreasing, put $E_D=H_s(\mu,\theta)$.

In the first rule the old space injects by multiplication by $\Delta_D$ and every restricted solution lifts. In all cases $E_D$ is precisely the dimension of the cokernel of restriction on the highest kernels.

**Proof.** At bracket count $n$ use the same two cochain families as in Section 3. First recall the bound on contraction cohomology at an arbitrary site count $u\ge p+r-2$. On ordered sites, multiplication by the $pr$ forms
$$
                 Q_{ij}=\sum_{k=1}^{u} Y_{ik}X_{jk}
$$
is adjoint to the summed contractions for the factorial inner product. At $u\ge p+r-1$ the forms are a regular sequence. At $u=p+r-2$ and $r>0$ omit the single pair $(p,r)$ to obtain a regular sequence again. Indeed the [leading term argument](../harmonic-products/Algebra.md#1-harmonic-realization) uses column $i+j-1$ and the retained leading monomials are pairwise coprime. Adding the last relation to the Koszul complex leaves homology only in degrees zero and one. Restriction to site degrees $D$ and permutation invariants is exact and commutes with the adjoint identification, giving these same bounds for the contraction cohomology of $R_u$. For $r=0$ there are no such equations.

In particular the original count $n$ has no positive contraction cohomology and Lemma 2 leaves only degree zero after taking the required highest types. The exact sequence given by multiplication by $\Delta_D$ has first term $R_s$ twisted by $\det^2$ on $H$, middle term $R_n$ and last term the restricted space. The twist is trivial on both Lie algebras. Taking cohomology at the prescribed types gives the exact sequence
$$
  0\longrightarrow C^0_s\longrightarrow \mathcal F_n
    \longrightarrow \mathcal K_D\longrightarrow C^1_s\longrightarrow0,    \tag{7}
$$
where the middle spaces have dimensions $F(n,d,\lambda),K_D$. Here $C^i_s$ denotes total cohomology at the shifted block list $\xi$ and $X$ type $\theta$.

Compute the contraction cohomology first. In the subsequent $\mathfrak u$ cohomology only column zero can survive for $m\ge2$. At $m=1$ the two shifted entries at the cut tie after adding $\rho$. At $m=0$ only column one can survive, with precisely the type (5) if dominant. These conclusions follow from Lemma 2 and the observation following it. Thus no differential between surviving columns is possible. In particular at a strict inversion only the original harmonic space of the reflected label can contribute to $C_s^1$.

A harmonic space of full positive and negative lengths $p,r$ vanishes for $s<p+r$. For a direct proof, polarize in the row variables. Highest type on the rows realizes the corresponding Schur functor on the site space and its dual by Cauchy. The contractions impose zero trace across every positive and negative pair of tensor positions, by symmetry in the polarized copies of each row. This condition is preserved by permutations of like positions. Apply a Young symmetrizer with column antisymmetrization last on both sides. On a nonzero vector of these types some such symmetrizer acts nontrivially, since the intersection of the kernels of its permutation conjugates on each corresponding Specht module is a proper invariant subspace. The two first columns then give a trace-free tensor in $\bigwedge^p\mathbb C^s\otimes\bigwedge^r(\mathbb C^s)^*$ with spectator positions. On this tensor product the summed contraction is injective for $p+r>s$. Indeed if $L$ wedges with the identity tensor and $\Lambda$ is its adjoint, the exterior relations give $[\Lambda,L]=(s-p-r)I$. A vector in $\ker\Lambda$ would have $\|Lv\|^2=(s-p-r)\|v\|^2$. This proves the vanishing, also when a single column is too long.

Since $g\ge3$, the dominant labels in (7) have all $p$ entries positive. The preceding argument accounts for both the old term and the tie rule. The only remaining possibility is contraction cohomology in degree one, at $m\ge2$ and $s=p+r-2$. Its dimension is the negative of the signed mixed coefficient at $\xi,\theta$, since degree zero vanishes. Section 5 evaluates that coefficient and finishes the proof.

## 5. Two more rows than sites

We give the calculation before taking the site weight. Let $U=(u_1,\ldots,u_s)$, $s=p+r-2\ge1$, $p,r>0$, and let $\xi,\theta$ have lengths $p,r$. In the rational Cauchy expression
$$
 \prod_{i,j}(1-Y_i X_j)
       \prod_{i,k}(1-Y_i u_k)^{-1}\prod_{j,k}(1-X_j/u_k)^{-1}
$$
the coefficient of $s_\xi(Y)s_\theta(X)$ vanishes unless $\xi_p=\theta_r=1$. In that case it is the negative of the coefficient for $\widehat\xi,\widehat\theta$ with $p-1,r-1$ letters.

Indeed the coefficient is $(-1)^{pr}$ times the determinant of a matrix of size $s+2$ with columns $k=1,\ldots,s+2$ and rows
$$
 \begin{aligned}
   A_{i,k}&=h_{\xi_i-i-r+k}(U),              && i=1,\ldots,p,\\
   B_{j,k}&=h_{\theta_j-j+r+1-k}(U^{-1}),    && j=r,r-1,\ldots,1 .
 \end{aligned}                                                       \tag{8}
$$
Here $h_i=0$ for $i<0$. To see the sign, take the Vandermonde on $(Y_1,\ldots,Y_p,X_r^{-1},\ldots,X_1^{-1})$ in descending powers $s+2-k$. Multiply row $X_j^{-1}$ by $X_j^{s+1}$. This gives the determinant of the monomial rows $Y_i^{s+2-k}$ and $X_j^{k-1}$. Its product form is $(-1)^{pr}$ times the two descending Vandermondes in $Y,X$ and the cross factor $\prod(1-Y_iX_j)$. Multiply each row by its complete-function series and extract the exponents $\xi_i+p-i,\theta_j+r-j$.

By partial fractions, for $a\ge1-s$ one has
$$
          h_a(U)=\sum_{i=1}^s
                   \frac{u_i^{a+s-1}}{\prod_{j\ne i}(u_i-u_j)} .
$$
The same expression at $a=-s$ gives $(-1)^{s-1}/\prod_i u_i$ instead of zero, by evaluating the partial fractions of $1/\prod_j(z-u_j)$ at zero. Use the formula also for $U^{-1}$. The matrix using these expressions everywhere has rank at most $s$, since all rows are combinations of the same sequences $u_i^k$. The only possible exceptional entries are $A_{p,1}$ and $B_{r,s+2}$, exactly when the respective last parts are one. Both must be corrected to get a nonzero determinant. Their two corrections multiply to one. Expanding on these two entries leaves the smaller determinant (8) with cofactor sign $(-1)^s$. The change of prefactor contributes $(-1)^{pr-(p-1)(r-1)}=(-1)^{s+1}$, giving the minus sign. This proves the assertion. Taking the site weight and permutation invariants now gives the height rule of Theorem 3.

## 6. One operator on a rank one matrix

For $D=2$ write $\alpha=(P,g)$ and $e=P-g$. We describe $K_2$ on a polynomial ring independent of $n$ at fixed $\sigma,\theta,e$. This turns the successive differences in (6) into dimensions of graded pieces of one kernel.

Set
$$
                   [y^2]=1,\qquad [xy]=[x^2]=0 .                    \tag{9}
$$
In addition set the following variables to zero for all $i,j$.
$$
         [y Z_i],\quad [y^3 X_j],\quad [xy^2 X_j],
                                       \quad [y^2 Z_i X_j].        \tag{10}
$$
Take the polynomial algebra on the remaining brackets, tensored with $\operatorname{Sym}^e\langle x,y\rangle$. In weight $j$ for $x$, including the tensor factor, let $W_j$ be the subspace highest of types $\sigma,\theta$ for $Z,X$ and killed by all $x\partial_{Z_i}$. These spaces are finite since every remaining bracket contains a small letter in $Z$ or $X$. Use the operator
$$
 \begin{aligned}
 N={}&x\partial_y-\sum_i[xZ_i]\, y\partial_{Z_i}
             -2\sum_j[x^2yX_j]\,\partial_x\partial_{X_j}\\
     &\qquad -2\sum_{i,j}[xy Z_i X_j]\,\partial_{Z_i}\partial_{X_j} .
 \end{aligned}                                                       \tag{11}
$$
As in (3) each derivative expression acts inside a bracket and extends by the product rule. Substitute (9), (10) after acting on a generator. Only $x\partial_y$ also acts on the auxiliary tensor.

**Proposition 4.** One has $N W_j\subset W_{j+1}$ and
$$
                    K_2=\dim\ker(N:W_P\longrightarrow W_{P+1}).     \tag{12}
$$

**Proof.** First take the invariants of the mixed contractions and both sets of cross-block raisings, keeping the highest types of $Z,X$. Their space carries the binary group. Taking highest type $(P,g)$ there is equivalent to tensoring with $\operatorname{Sym}^e\langle x,y\rangle$ and extracting $\det^P$, by duality.

The three ground coordinates modulo $\Delta_2$ are the even polynomial algebra of a vector $(u,v)$, by sending the coordinates to $u^2,uv,v^2$. Indeed reduce to degree at most one in $[xy]$ and compare distinct monomials. Off the origin this space of matrices is a single orbit. The stabilizer of (9) is generated by scaling $x$, replacing $y$ by $y+t x$, and changing the sign of $y$. The determinant character therefore prescribes $x$ degree $P$, invariance under the shear, and sign $(-1)^P$ for $y$. The last follows automatically because in a product with $k$ remaining brackets the total binary degree, including the tensor factor, is
$$
                2k+|\theta|-|\sigma|+e=2P-2(n-k).
$$

These stabilizer conditions suffice for extension on the ground cone. A value at (9) satisfying the conditions extends uniquely on the orbit by the group action and the prescribed determinant character. On the vector cover this is regular on $u\ne0$ and on $v\ne0$, since one can complete the vector to an invertible matrix there with a constant complementary column. The two polynomial localizations intersect in $\mathbb C[u,v]$. Apply this coefficient by coefficient in the other bracket variables. The extension is even, hence polynomial on the cone. Under scalar multiplication the required vector degree for the coefficient with $k$ other brackets is $2(n-k)$. In particular no term with $k>n$ can remain. The operation commutes with imposing the contractions and cross-block equations collectively because these fix the ground coordinates and their span is binary stable.

It remains to take the equations at (9). The derivations
$$
 y\partial_{Z_i},\qquad \partial_y\partial_{X_j},\qquad
 \partial_x\partial_{X_j},\qquad \partial_{Z_i}\partial_{X_j}
$$
span a Lie algebra normalized by the $x\partial_{Z_i}$. Together with those operators they span an ideal in the larger algebra including $x\partial_y$. The distinction matters since $[x\partial_y,y\partial_{Z_i}]=x\partial_{Z_i}$. On (10) their respective diagonal translation coefficients are $1,3,1,1$. The first two families can also change the last group of coordinates. Set the first three groups to zero in order, then the last. This gives a polynomial normalization. Indeed all the derivations are locally nilpotent, their mutual commutators are central contractions in the last group, and the ordered translation parameters are uniquely determined. Thus restriction to (10) identifies their invariant algebra with the free polynomial algebra there, by extension along the orbits. The normalization respects the small letter groups and scaling of $x$.

The operators $x\partial_{Z_i}$ preserve (10). Impose their kernel now, so that $x\partial_y$ acts on the joint invariants. To compute this action, $x\partial_y$ on the four groups in (10) gives respectively
$$
             [x Z_i],\quad 0,\quad 2[x^2 y X_j],\quad 2[xy Z_i X_j]
$$
on the slice. Subtracting the translating directions gives precisely (11). Since $x\partial_y$ commutes with $x\partial_{Z_i}$ before passage to invariants, the induced operator preserves their kernel. It raises the $x$ degree by one. This proves (12).

## 7. Width increments for the ordinary comparison

Take $b=a+1$ odd, $c=b+1\ge6$ and pad the partition of $ab$ to $a$ parts. Put $e=\lambda_a$ and $g=c-e\ge3$. The positive deficits and excesses among the first $a-1$ rows from width $c$ give $\sigma,\theta$, respectively. Thus $e+|\theta|-|\sigma|=2$. Hold these data fixed as $c$ varies. The source $S_c$ uses $D=1$, $\gamma=(g,\sigma)$ and the target $T_c$ uses $D=2$, $\gamma=(c,g,\sigma)$. Both have
$$
           \delta=c-3-\ell(\sigma)-\ell(\theta),\qquad m=g-\sigma_1 .
$$
When both are at least two the smaller label fits at $c-2$. By Theorem 3,
$$
    S_c-S_{c-2}=K_1,\qquad T_c-T_{c-2}=K_2.                        \tag{13}
$$
The source calculation uses brackets of degree difference one with $[x]^2=0$. In particular a single factor $[x]$ still participates in the equations. The target calculation uses (11) at degree $c$. No upper bound on $|\sigma|+|\theta|$ is required.

When either parameter is less than two the starting values are $K_D-E_D$. For example take $c=6,\sigma=(1),\theta=(2,1)$. Both kernels have dimension one, but the height rule subtracts one from each, giving zero on both sides. For a tie take $c=8,\sigma=(5),\theta=(4)$. The kernels have dimensions two and seven. Subtracting one and three gives one and four.

For $\sigma=(3),\theta=(5)$ the first label is $(11,6,3,0)$, the example in the [rotation calculation](../orthogonal-flags/Comparison.md#8-what-cancels). The [direct reductions](https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/rank-one-ground/residual.py) give the following table. Here $K_{\mathrm{lin}}$ uses only the first term of (11).
$$
\begin{array}{c|rr|rr|rrr}
 c&S_c&T_c&K_1&K_2&\dim W_c&\dim W_{c+1}&K_{\mathrm{lin}}\\ \hline
 6 &2& 3&2& 3&105&114&10\\
 8 &6&20&4&17&110& 94&26\\
10 &7&44&1&24& 74& 50&28\\
12 &7&59&0&15& 34& 19&16\\
14 &7&65&0& 6& 11&  5& 6\\
16 &7&67&0& 2&  3&  1& 2\\
18 &7&68&0& 1&  1&  0& 1
\end{array}
$$
At $c=6$ the true rank is 102. The two dimensions alone give a lower bound of zero on the kernel. The linear part leaves seven extra vectors. Even at $c=8$, where the dimension difference is positive, it misses one of the seventeen.

A sufficient route to (1) in this adjacent family would compare the corrected initial values and prove $K_1\le K_2$ at all subsequent steps. Only the cumulative inequality is necessary. Formula (13) reduces the proposed stronger step to comparing a first-order restriction with one explicitly given derivation on a polynomial algebra. We have no general injection between those two kernels.
