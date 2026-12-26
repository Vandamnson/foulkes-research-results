# A polynomial frame and the two core degrees

Put
$$
                 \mathcal P=\operatorname{Sym}
            \big((\operatorname{Sym}^n F\otimes\mathbb C_1)
                     \oplus\operatorname{Sym}^3 F\big),
                  \qquad \dim F=f,\quad G=\mathrm{GL}(F)\times\mathrm{GL}_1 .
$$
The extra scalar counts the first generators, denoted by $P$. Denote the other generators by $C$. In the site model $P$ has row determinant exponent $n-1$ and site count $n$, while $C$ has row determinant exponent one and site count one. This notation for the generators is local to the construction. By [independence of the coefficients](Alternating.md#2-independence-of-the-coefficients) this is a polynomial subalgebra for all cases considered here:
$$
       f=2,\ n\ge2,\qquad n=2,\ 2\le f\le4,\qquad f=n=3.
$$
Write $p_f=\binom{f+n-1}n$, $q_f=\binom{f+2}3$. The scalar kernel is
$$
                Z_G=\{(z I_F,z^{-n}):z^3=1\}.
$$
Indeed the positive symmetric powers force a kernel element on the core to be scalar.

## 1. A regular neighborhood

Suppose $s,t>0$ are limiting counts divided by $a$, and $M$ is a positive diagonal core moment with trace $ns+3t$. The pair $(M,s)$ is a regular moment in the generating space. Take sums of pure powers of degrees $n,3$ with squared coefficients $s M_i/\operatorname{tr}M$ and $t M_i/\operatorname{tr}M$ on the unit monomials. This gives the desired moments, including at $n=2$. A Hermitian stabilizer direction kills the cubic. Its mixed monomials detect every off-diagonal entry and the pure monomials the diagonal, so the direction vanishes on the core. The nonzero first form then kills the remaining scalar. Thus the derivative is onto. The squared norm at any moment $(M',s')$ is
$$
                         (\operatorname{tr}M'+(3-n)s')/3 ,
$$
so rational moments have rational squared norm.

A generic dual vector avoids finite-order symmetries outside $Z_G$. For a nonscalar transformation on the core with class dimension $D_F$, every quadratic eigenspace has loss at least $D_F/2$ and every cubic eigenspace loss strictly greater than $fD_F/6$, by [the ordered-pair argument](../fixed-window/Cubic.md#2-avoiding-finite-symmetries). It gives these numerical estimates also below dimension six. The quadratic loss persists at degree $n$ by multiplying by a fixed eigenmonomial. Thus for $f\ge3$ the combined losses exceed $D_F$ even allowing the independent scalar. At $f=2$ pairing consecutive monomials on two eigenletters of different eigenvalues gives losses at least one and two, beating $D_F=2$. Varying over each conjugacy class and avoiding the resulting countable union works as in [the orbit argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials). Requiring both sectors nonzero suffices for scalar pairs.

## 2. Counting multiplicities

Apply [regular moment interpolation](../odd-support/Interpolation.md) with the above inputs. For clarity, let $\mathscr M$ be a torsion-free equivariant $\mathcal P$-module in polynomial representations with finite-dimensional components at each pair of scalar degrees. Suppose $\nu/a\to M$, $j/a\to s$ for desired core and extra labels $(\nu,j)$ and $M,s,t$ as above. Let a homogeneous subrepresentation of total degree $o(a)$ with the desired $Z_G$ character contain $N$ vectors independent over the polynomial field. Then eventually
$$
             \dim\operatorname{Hom}_G(V_{(\nu,j)},\mathscr M)
                            \ge c_* N a^{p_f+q_f-f^2-1},\qquad c_*>0 .      \tag{I}
$$
Indeed take products with the full degree-$\lfloor\epsilon a\rfloor$ piece in each sector for small fixed $\epsilon>0$. Their span has dimension at least a constant times $N a^{p_f+q_f-2}$. In the cited proof the norm identity and regularity give the rational box and rounding, finite avoidance gives evaluations on a closed orbit with stabilizer $Z_G$, and the extension argument uses only this finite central kernel. In the final matrix Cauchy count the scalar degree is fixed, so the sum of squared dimensions of occurring types is at most $\binom{m+f^2-1}{f^2-1}$ in core degree $m=O(a)$. This gives (I).

In particular for $\mathscr M=\mathcal P$, $N=1$, the required character holds if $|\nu|=nj+3c$ with $c$ an integer. The two degrees then select exactly
$$
             \operatorname{Sym}^j(\operatorname{Sym}^n F)\otimes
                         \operatorname{Sym}^c(\operatorname{Sym}^3 F).
$$

## 3. A frame made from the two sectors

Suppose now $f=2$ or $n=2$. We need a basis $b_1,\ldots,b_f$ of $F$ depending polynomially on a point of the dual generating space, independent on an open set. Require that the $b_i$ be tensors in $\mathcal P\otimes F$ transforming by the **same character** of $G$. They must have common degrees $u,v$ in $P,C$. The character under $\mathrm{GL}(F)$ must then be a determinant power $d_*$ with
$$
                             nu+3v+1=f d_* .                               \tag{F}
$$
Here $u,v$ and $d_*$ will be fixed constants.

Take the central dominant label $\Omega=(((n+3)^f),f)$, corresponding to $f$ copies of each sector in the scaling of Section 1. Its kernel character is trivial. The regularity and avoidance above give a dual point for the [prescribed values lemma](../odd-support/Interpolation.md#3-prescribing-values-at-one-degree). Choose nonnegative $u_0,v_0,d_0$ satisfying (F), possible since $\gcd(n,3,f)=1$ and adding multiples of $f$ to $u_0,v_0$ preserves divisibility. In the lemma take the coefficient representation $F$ with extra scalar degree zero, and remaining label $((d_0^f),u_0)$. The two kernel characters agree since $f d_0-nu_0\equiv1\bmod3$.

For sufficiently large fixed $m$, prescribing the $f$ basis values gives tensors in $\mathcal P\otimes F$ of character $m\Omega+((d_0^f),u_0)$, independent at that point. Their degrees are exactly $u=u_0+mf,v=v_0+mf$ by (F) and the extra scalar. Their determinant is a nonzero polynomial. They remain a frame on a dense open set of the original variables by the coefficient dominance in Section 2 of [the alternating calculation](Alternating.md#2-independence-of-the-coefficients).

Replacing a core letter by $b_i$ in a generator therefore contributes a determinant character $\det_F^{d_*}$ in place of that letter, with row character $D^{(n-1)u+v}$ from the coefficients and $nu+v$ extra sites. All directions have identical degrees. This is why the substitution can keep both the core character and the site count homogeneous. Constant linear changes of the whole frame preserve these properties. No such frame is asserted for $f=n=3$. $\square$

## 4. Direct choices of frame

Here are independent explicit formulas for Section 3. Regard $P,C$ at a point as core forms, with $g\in\mathrm{GL}(F)$ acting by precomposition on their arguments. The required tensor relation for a column $b$ is
$$
               b(P\circ g,C\circ g)=\det(g)^{d_*}g^{-1}b(P,C).
$$

**Quadratic $P$.** Write $Q$ for its symmetric matrix and $C$ also for its symmetric trilinear tensor. Form the covector $v_i=\sum_{a,b}C_{iab}(Q^{-1})_{ab}$ and set
$$
 r=Q^{-1}v,\qquad H=Q^{-1}C(r,\cdot,\cdot),\qquad s=v^{\mathsf t}r,\qquad h=3f-1 .
$$
Then take $b_i=(\det Q)^h s^{f-i} H^{i-1}r$, $1\le i\le f$. There are two inverse matrices in $r$ and three in each $H,s$, so the expressions are polynomial. Their common bidegree is $((f-1)h,2f-1)$ and $d_*=2h$, since $r$ transforms by $g^{-1}$, $H$ by conjugation and $s$ trivially. At $Q=I$ and $C=\sum_i c_i X_i^3$ with distinct positive $c_i$, $r$ has entries $c_i$ and $H$ is diagonal with entries $c_i^2$. Independence follows by Vandermonde.

**Binary forms.** Write $x,y$ for the two variables, $H=\det\operatorname{Hess}(C)$ and
$$
   [A,B]_j=\sum_{i=0}^j(-1)^i\binom ji
       (\partial_x^{j-i}\partial_y^i A)(\partial_x^i\partial_y^{j-i} B).
$$
By the chain rule each alternating derivative pairing introduces one determinant factor. The Hessian determinant introduces two. Take the linear form
$$
 L=\begin{cases}
       [P,H^m]_{n-1} & n=2m+1,\\
       [P,C H^{m-1}]_n & n=2m .
    \end{cases}
$$
With $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ put $u=J\nabla L$ and $K=J\operatorname{Hess}(H)$. The identity $Jg^{\mathsf t}=\det(g)g^{-1}J$ shows that $u$ transforms by $g^{-1}$ with determinant exponent $2n-1$, and $K$ by $g^{-1}Kg$ with exponent three. Thus
$$
                        b_1=dC_u(Ku)\,u,\qquad b_2=C(u)\,Ku
$$
are polynomial columns of common bidegree $(4,4n-1)$ and $d_*=8n-1$. Here $dC_u$ denotes the differential of the cubic at $u$.

To test them set $C=x^3+y^3$ and take $P=x^{m+1}y^m+2x^m y^{m+1}$ at odd $n$, or $P=x^{m-1}y^{m+1}+2x^{m+1}y^{m-1}$ at even $n$. Then $H=36xy$, $L$ is a nonzero multiple of $x+2y$, and $K$ is a nonzero multiple of $\operatorname{diag}(1,-1)$. Both scalar factors in the two columns are nonzero and the columns independent. These formulas supply the needed frames without prescribed-value interpolation at this step.
