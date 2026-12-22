# A transfer at the first equal degree and the ordinary Foulkes comparison

Research draft of 22 December 2026. Work over $\mathbb C$. We give an injectivity criterion for a transfer in which the last donor and receiver start their step at equal degrees. We use it after averaging in the adjacent ordinary Foulkes problem. Independent review and formal verification are pending.

## 1. Two statements

Write $S^r$ for a symmetric power and $[X]_\lambda$ for the multiplicity of the Schur module of shape $\lambda$. Use stable multiplicities. For $a\ge4$ and $\lambda\vdash a(a+1)$ with $a$ rows and $\lambda_a\ge2$, put
$$
                t=\sum_{i=4}^a(\lambda_i-2).
$$

**Theorem 1.** Put $s=a-2t-2$. If $t=0$ or
$$
                       \boxed{\quad s\ge3,\qquad
                              \binom{s}{2}\ge a-t-2 \quad}           \tag{A}
$$
then
$$
             [S^a(S^{a+1} V)]_\lambda
                    \le [S^{a+1}(S^a V)]_\lambda .                   \tag{1}
$$
More precisely the following map is injective on the entire input component of type $\lambda$. Represent the input by a symmetric polynomial in $a$ covectors $v_i$ of degree $a+1$ each. With a new covector $u$, use
$$
          E_i=u\cdot\partial_{v_i},\qquad
          D=\prod_{i=1}^a E_i,\qquad
          M=\operatorname{Av}_{a+1}D,                               \tag{2}
$$
where the average permutes all $a+1$ arguments including $u$. This is an ordinary comparison using a particular map. No claim about the canonical Foulkes–Howe map is needed.

Both the second and third rows in (1) can be quadratic in $a$. The bound on $t$ is asymptotic to $a/2$. Equivalently (A) says $s\ge1+\sqrt{a-1}$, since $2(a-t-2)=a+s-2$ and $s$ is an integer. Section 7 gives examples at equality with growing source multiplicity. The proof uses the following statement about smaller degrees.

**Theorem 2.** Set $d\ge3$ and $a=d+1$. For a partition $\mu$ of $d(d+1)$ put $t=\sum_{i\ge4}\mu_i$. Under $t=0$ or $2t\le d-2-\sqrt d$, the transfer
$$
       D:S^{d+1}(S^d V)\longrightarrow S^{d+1} V\otimes
                          S^{d+1}(S^{d-1}V)                          \tag{3}
$$
is injective on type $\mu$. In particular it is injective in three letters. Equivalently, no nonzero polynomial of degree $d+1$ on ternary forms of degree $d$ vanishes on every form having a linear factor. Indeed polarization identifies (3), up to a nonzero constant, with $P\mapsto ((u,Q)\mapsto P(uQ))$.

The last transfer in (3) reaches a receiver already of degree $d$. The usual positive commutator proves injectivity of the preceding steps. At the last step a possible kernel gives a polynomial on two-dimensional subspaces. Coincidences and a determinant of derivatives impose two conditions on this polynomial. A three-dimensional restriction then lets us use interpolation in a plane.

## 2. Why the two columns survive averaging

Here is a direct version of the [separation of the switched terms](../switched-coefficients/Switched.md#2-changing-the-receiving-arguments). Work in dimension $a$ and write $\Delta=\det(v_1,\ldots,v_a)$ and $\Delta^*$ for the determinant of the corresponding derivatives. The latter commutes with $D$. We claim
$$
                 (a+1)(\Delta^*)^2 M F = D(\Delta^*)^2 F .           \tag{4}
$$

It suffices to take the symmetrized products of $\ell_i(v_i)^{a+1}$ as the $\ell_i$ vary. The initial transfer gives a constant times $\prod_i\ell_i(u)$ times the symmetrized product of the $\ell_i(v_i)^a$. In the average the term with no change of receiver gives the right hand side. In each changed term one old position carries the product of all the $\ell_i$, and the other $a-1$ old positions carry powers belonging to all but one of them. In differentiating by $\Delta^*$ the product must supply the missing form. Every other choice gives a determinant with a repeated column. There is no missing form left in the product for the second application, so every changed term vanishes.

Use the Fischer product, where monomials are orthogonal and their squared norms are products of exponent factorials. Thus $\Delta^*$ is adjoint to multiplication by $\Delta$. Multiplication by $\Delta^2$ identifies the component of shape $\mu=\lambda-(2^a)$ at degree $d=a-1$ per slot with the full component of shape $\lambda$ at degree $a+1$ per slot, up to determinant twist. Indeed by matrix Cauchy decomposition it shifts both labels by $(2^a)$, injectively between summands of equal dimension. It preserves slot symmetry and shifts all slot degrees by two. Its adjoint therefore gives the reverse isomorphism up to twist, since distinct components are orthogonal for the unitary group. Equivalently one may use divisibility of all highest vectors of type $\lambda$ by the two determinants. Equations (3) and (4) now give Theorem 1. The dimension $a$ detects all these multiplicities by Schur stability.

## 3. What vanishes at the last transfer

Suppose a nonzero symmetric $F$ of degree $d$ in each of the $d+1$ old slots satisfies $DF=0$. Write
$$
         H_i=\prod_{k\ne i} E_k F,\qquad
         P_{ij}=\prod_{k\ne i,j} E_k F\quad (j\ne i).
$$
Each $H_i$ is nonzero. Indeed the Fischer adjoint is $E_k^*=v_k\cdot\partial_u$ and
$$
        \|E_k f\|^2-\|E_k^*f\|^2=(\deg_{v_k}-\deg_u)\|f\|^2.
$$
The receiver has degree at most $d-1$ just before each of the first $d$ transfers. At equal degrees $E_iH_i=0$ implies $E_i^*H_i=0$. Thus $H_i$ is invariant under determinant-one substitutions on $u,v_i$, since it is killed by the two infinitesimal shears.

The next observation applies with any spectator variables. Use $v=v_i$, $w=v_j$.

**Lemma 3.** Suppose $P(u,v,w)$ is symmetric in $v,w$, with degrees $(c-1,c,c)$ for $c\ge1$. Write $H=(u\cdot\partial_w)P$ and assume $(u\cdot\partial_v)H=0$. Then $P$ and $H$ vanish at $w=v$. Moreover $H$ vanishes whenever $w\in\langle u,v\rangle$ for independent $u,v$.

**Proof.** On the diagonal write $P_0=P(u,v,v)$ and $H_0=H(u,v,v)$. Then $2H_0=(u\cdot\partial_v)P_0$. Also $(v\cdot\partial_u)H=0$ by the equal degrees, so $(v\cdot\partial_u)H_0=0$. By adjunction $H_0=0$, and injectivity on degrees $(c-1,2c)$ gives $P_0=0$. Invariance of $H$ under determinant-one changes of $u,v$ gives the assertion on their span. $\square$

In particular $F$ vanishes on every pair diagonal. Indeed the diagonal restriction of $P_{ij}$ is obtained by applying the indicated injective partial transfer to the same restriction of $F$. This statement is valid in all dimensions.

## 4. A second condition on a three-dimensional subspace

Fix a three-dimensional subspace $W$ of covectors and a volume form on $W$. Restrict $u,v_i$ and any $m$ of the other slots to $W$, keeping all remaining slots arbitrary. Write $v=v_i$ and relabel the $m$ slots as $y_1,\ldots,y_m$. For each $j$ in this list the corresponding $P_{ij}$ is restricted in exactly the same way. The transfers from $v$ and $y_j$ commute with this restriction because their direction is $u\in W$. No such assertion is needed about the earlier transfers from the unrestricted slots.

Set $p=\det(u,v,-)\in W^\vee$. On this restriction $H_i$ is a polynomial $H(p;y)$ of degree $d$ in $p$. To see this directly, all nonzero $p$ occur, and two pairs over the same $p$ differ by a determinant-one basis change. On each $p_s\ne0$ we can choose such a pair rationally with denominators powers of $p_s$ only, by solving for two vectors with the given minors. For example when $p_3\ne0$ use $(1,0,-p_1/p_3)$ and $(0,p_3,-p_2)$. The three charts have no common denominator factor. Scaling one vector gives the asserted degree.

By Lemma 3 this polynomial is divisible by each $p(y_j)$. These are pairwise nonassociate irreducibles, so
$$
        H=\left(\prod_{j=1}^m p(y_j)\right) B,\qquad
        \deg_p B=L=d-m,\quad \deg_{y_j}B=d-2 .                       \tag{5}
$$
For a fixed $j$ write $w=y_j$ and define
$$
           C_j=\sum_{s=1}^3\partial_{p_s}\partial_{w_s},
            \qquad \Omega_j=\det(\partial_u,\partial_v,\partial_w).
$$

**Lemma 4.** For distinct $j,k$ in this list,
$$
        (y_k\cdot\partial_{y_j})B=0
                  \qquad\text{when }p(y_j)=p(y_k)=0 .                \tag{6}
$$
The derivative is taken with $p$ held fixed, before the restriction.

**Proof.** The operator $\Omega_j$ commutes with the transfers from $v,w$ to $u$. For example the commutator with the transfer from $w$ replaces the $u$ column of derivatives by the $w$ column, giving zero. Its square preserves symmetry in $v,w$. Consequently $\Omega_j^2 P_{ij}$ satisfies the hypotheses of Lemma 3 with $c=d-2$, which is positive. Its transfer $\Omega_j^2 H_i$ vanishes on $p(w)=0$.

For a polynomial $f(p,w)$ homogeneous of degree $q$ in $p$, the chain rule gives
$$
           \Omega_j f(\det(u,v,-),w)=(q+1)C_j f(p,w).
$$
Indeed the $s$ component of the cross product of the first two derivative columns acts as $2\partial_{p_s}+\sum_r p_r\partial_{p_r}\partial_{p_s}$. Thus $C_j^2 H$ vanishes on $p(w)=0$. Put $H=p(w)Q$. Using $[C_j,p(w)]=3+N_p+N_w$, with $N$ denoting the degree operator and $Q$ of bidegree $(d-1,d-2)$, gives
$$
               C_j^2 H=p(w) C_j^2 Q+(4d-2) C_j Q.                   \tag{7}
$$
It follows that $C_j Q=0$ there. By (5) we have
$$
 C_j Q=\left(\prod_{\ell\ne j}p(y_\ell)\right) C_j B+
     \sum_{k\ne j}\left(\prod_{\ell\ne j,k}p(y_\ell)\right)
                                     (y_k\cdot\partial_{y_j})B .
$$
Set $p(y_k)=0$ also. For general such data only the displayed term indexed by $k$ can remain and its product factor is nonzero. This proves (6) for nonzero $p$ by polynomial continuation on the incidence space, a vector bundle over the nonzero $p$. It also holds at $p=0$ by scaling, since some nonzero $p$ kills any two given vectors. $\square$

## 5. Interpolation

**Proposition 5.** In the setting of Section 4 put $N=m-1$, $s=N-L$. The restriction of $H_i$ is zero if
$$
                         s\ge3,\qquad\binom{s}{2}\ge N .             \tag{8}
$$
It is also zero for $m=d=3$.

**Along a line.** Fix an index $j$ and leave $w=y_j$ variable. Keep all other $y_k$ general and fix arbitrary spectators. For nonzero $p$ with $p(y_k)=0$ and $k\ne j$, (6) means that $B(p;w)$ on the plane $\ker p$ is invariant under translation by $y_k$. Indeed that whole line of translation stays in the plane, and (6) holds at every point of the line. This is a homogeneous binary form of degree $r=d-2$. Its values are determined by one value off the line spanned by $y_k$.

Take a general vector $e$, use coordinates with $e=(1,0,0)$ and write the remaining points, after individual rescaling, as
$$
              y_k=(\alpha_k,1,\beta_k),\qquad k\ne j.
$$
The rescalings preserve vanishing by multihomogeneity. Let $v(z)=(0,1,z)$ and $p_z=(0,-z,1)$. Define polynomials $f_i$ by
$$
     B(p_z;e+xv(z))=\sum_{i=0}^r \binom ri(-x)^i f_i(z),\qquad
                          \deg f_i\le L+i .                          \tag{9}
$$
At $z=\beta_k$ subtract $x y_k$ from the last displayed argument of $B$. Translation invariance and homogeneity give
$$
           f_i(\beta_k)=\alpha_k^i f_0(\beta_k)
                    \qquad(0\le i\le r,\ k\ne j).                    \tag{10}
$$

**Recovering the first coefficient.** Let $c_k=\prod_{\ell\ne j,k}(\beta_k-\beta_\ell)^{-1}$. For any polynomial $f$ of degree at most $N-2$, Lagrange interpolation at the $N$ distinct nodes gives $\sum_{k\ne j} c_k f(\beta_k)=0$ by comparing coefficients of degree $N-1$. Apply this to $z^h f_i(z)$ for $i,h\ge0$ and $i+h\le s-2$. The degree is at most $L+s-2=N-2$, and $s-2\le r$. We obtain
$$
         \sum_{k\ne j} c_k f_0(\beta_k)\alpha_k^i\beta_k^h=0
                                   \quad (i+h\le s-2).              \tag{11}
$$
The evaluation of bivariate polynomials of total degree at most $s-2$ at $N$ general points has rank $N$ under (8). Indeed evaluations span the dual since a polynomial zero everywhere is zero. Select $N$ independent evaluations and use openness, intersecting with the open set of distinct second coordinates. The unknown coefficients in (11) may depend on every point. The full column rank still forces all of them to vanish.

Thus $f_0=0$, since $\deg f_0\le L<N$. Varying $z$ and using homogeneity in $p$ shows that $B(p;e)=0$ whenever $p(e)=0$. This was for general $e$ and general remaining vectors, which are dense data on the incidence hypersurface. Hence $p(y_j)$ divides $B$. Apply the argument for every $j$. The $m$ factors have total degree $m>L$ in $p$, so $B=0$.

If $d=m=3$, then $B$ is independent of $p$. Equation (6) gives $(y_k\cdot\partial_{y_j})B=0$ identically for every pair. The polynomial is trilinear, so this states it vanishes when two arguments agree. It is symmetric by (5), hence zero. This finishes the proposition.

## 6. Returning to arbitrary dimension

Suppose the kernel in Theorem 2 has a nonzero highest vector $F$ of weight $\mu$. We can enlarge the alphabet to at least three letters. Then $H_i$ is a nonzero highest vector of the same weight. Let $W$ be the subspace where all coordinates after the third are zero.

First restrict just $u,v_i$ to $W$. This does not kill $H_i$. In fact for a generic tuple their first two coordinates form an invertible two-by-two matrix. Adding linear combinations of the first two coordinates to each later coordinate simultaneously in all slots puts $u,v_i$ in $W$, preserving the value by the highest vector equations.

In this nonzero restriction take a nonzero monomial. Only $t$ letters after the third occur, so at least $m=d-t$ of the other $d$ slots have none. Restrict those $m$ slots to $W$ as well. The chosen monomial survives. Now $L=t$, $N=d-t-1$ and $s=d-2t-1$. The numerical hypothesis for $d\ge4$ is precisely (8). For $d=3$ the case $t=0$ gives the extra case of Proposition 5. This proves Theorem 2.

## 7. Sharpness of the count and a family

The size condition in (8) is exact for equations (9)–(10) considered just as constraints on univariate polynomials at general points. Indeed take $N>L$ and $s=N-L\ge 2$ with $s-2\le r$. For $i\le s-2$, prescribed values of $f_i$ come from a polynomial of degree at most $L+i$ if and only if their $N-1-L-i$ Lagrange relations above hold. Necessity was proved above and sufficiency follows from independence of these weighted Vandermonde rows and dimension. For $i\ge s-1$ there are no conditions. Thus if $\binom{s}{2}<N$, the relations (11) have a nonzero solution for the values of $f_0$, including the constraints with $i=0$ on $f_0$ itself. This need not lift to a polynomial $B$ satisfying all the original equations.

Here are shapes reaching equality in (A). Let $s\ge7$ be congruent to $3$ modulo $4$ and set
$$
 \begin{gathered}
      d=(s-1)^2,\qquad a=d+1,\qquad n=s(s-3)/4,\qquad
      k=\lfloor d/32\rfloor,\qquad c=d-2-4k, \\
      w=2+c\lfloor a/3\rfloor,\qquad
      \mu=(ad-2w-2n-4k,\ w+4k,\ w,\ 2^n),\qquad
      \lambda=\mu+(2^a).
 \end{gathered}                                                       \tag{12}
$$
Pad $\mu$ by zeros. Here $c$ is positive and even, $n+3\le a$ and $t=2n$. In particular $a-2t-2=s$ and $\binom{s}{2}=a-t-2$.

For the source lower bound work on $a$ covector arguments with first two coordinates denoted by $x,y$. Use one squared initial minor of size $n+3$. Also partition $3\lfloor a/3\rfloor$ of the slots into disjoint triples and on each use the initial minor of size three to power $c$. Pad every slot to degree $d-4k$ by first coordinates, then average this product over slots. The padding is possible even on the overlap since $c+2=d-4k$. Real tuples with positive first coordinates and generic minors give strict positivity of the average. This is a highest vector by invariance of the initial minors under raises.

With $z_i=y(v_i)/x(v_i)$ and $P_l=\sum_{i<j}(z_i-z_j)^l$ multiply the average by any of
$$
           \left(\prod_i x(v_i)^{4k}\right)P_2^{2(k-j)}P_4^j,
                                  \qquad 0\le j\le k .
$$
These are polynomial because the total degree in the $z_i$ is $4k$, and they are highest by translation invariance. They are independent since $P_4/P_2^2$ is nonconstant. It takes the values $1/(l(a-l))$ on a list of $l$ ones and $a-l$ zeros for $l=1,2$. The products with our nonzero average are still independent. They have slot degree $d$ and weight $\mu$ by counting the coordinates, which also proves dominance. Multiplication by $\Delta^2$ gives
$$
                  k+1\le [S^a(S^{a+1}V)]_\lambda
                          \le [S^{a+1}(S^a V)]_\lambda .
$$
For $s=7$ this gives $\lambda=(592,368,364,4^7,2^{27})$ at $(a,b)=(37,38)$. As $s$ grows, the second and third rows are each asymptotic to $7a^2/24$. In particular the [earlier prefix test with two columns](../switched-coefficients/Switched.md#1-two-tests-on-the-diagram) misses the family eventually. For its first prefix $\mu_2$ exceeds $a-1$ and for every longer prefix $\mu_2+\mu_3$ exceeds the maximum threshold $a(a-1)/2$.

## 8. Scope

The assumption $d\ge3$ in Theorem 2 matters. In degree two the determinant of a ternary quadratic form vanishes on products of two linear forms and is a nonzero cubic equation. For $d\ge3$ the restrictions in Proposition 5 apply to the partial transfer of every possible kernel vector. The passage to the number of letters in Section 6 only forces a nonzero restriction in a range. There is no proof here for arbitrary $t$ or for the entire ordinary conjecture.

See the [reproduction guide](README.md) and [internal review](REVIEW.md).
