# Internal audit of the simultaneous determinant lift

A separate model reader checked the proposed bounds in the draft on squarefree products, including both finite tables. The reader found no mathematical gap. This is an internal mathematical review. The argument and its dependencies still await external review and formal verification.

## Squarefree contractions

With $\ell_1,\ldots,\ell_N$ independent in $U^*$, the polynomial $\Phi$ in Section 1 is homogeneous of degree $h$ in its first vector. A squarefree coefficient gives the sum over bijections with coefficient one. Its value is $h!$ times the corresponding polarized multilinear evaluation in characteristic zero. There is no alternating sign between different tensor factors. After adjoining the last $h-1$ vectors in every exterior factor, the first vector can be varied modulo their span. For generic choices each prescribed $N-h+1$ of the projected basis vectors is independent, because its complement can be chosen for the span and there are finitely many nonvanishing conditions. The separating linear forms in the draft then prove the required basis property. Polynomiality extends the result to every choice, which justifies taking the auxiliary vectors in the annihilator of the $u_i$ later. Its dimension inside $P$ is at least $N-d_1\ge h$. Evaluating on dual vectors followed by prefixes recovers the tests on nested wedges. Those tests span the Cartan component by the highest-line orbit. The obstruction given for a rectangle one step outside the hypothesis is also valid.

## Scalar lift

The identity $2vw=v^2+w^2-(v-w)^2$ on a pair of differences with a common origin gives the improved support of at most $x$ sites for $x\ge2$. Re-expanding the other $x-2$ factors around an endpoint adds at most $x-2$ sites. With that occupied origin, the $q$ absent coordinate functionals are independent on the difference space. The marked tensor map spans the whole transverse component since flag-minor multiplication on the marked columns first factors through their Cartan component. The initial transverse letters in every marked minor give the same highest equations as before the insertion. Differentiation on the marked indices forces exactly one derivative on each enlarged determinant. Applying the remaining derivatives only after that step is essential, and all the scalar letters of the determinant product have then disappeared.

For the individual caps one may pick a common origin in $I$ after fixing the contraction. A nonzero assignment consumes at least two marked sites per enlarged determinant except for the determinant assigned this origin. Thus the complementary occupancies after omitting any one complementary index are bounded as in (5). At $x=2$ the difference between $3(r-1)+h-1$ and $2(x+r)-1$ is $s-7$. On each missing-variable subspace this is exactly the range needed for surjectivity on the binary strings. Since the product derivative and simultaneous derivative commute, surjectivity on the sum of missing-variable subspaces corrects the integrated lift to a centered lift. Individual choices of caps and integrals survive the final summation and averaging. The initial use of site 0 in the proof is a renumbering of the $s$ derivatives in the statement.

## First differences and previous results

Writing $p=|\nu|$, the assumptions $s\le a-1$, $\ell(\nu)\le a-2$ give
$$
   b(a-1)+1-2B-p\ge(a-4)(x+1)\ge0 .
$$
Since $b>a$, this gives $2B+p\le(b-1)a$, and hence the needed first gap. It applies also to $(a_0,b_0)=(s+1,s+2)$ when $\ell(\nu)\le s-2$. The hypotheses for the source equality in the marked-site restriction theorem are satisfied. The positive-site kernel equality and the marker quotient from the differentiation argument apply at all the caps used in (6). When $I_{s-1}=0$ one can start with the marker at $r=s$. Otherwise (7) supplies $I_s$ and markers start at $r=s+1$. The auxiliary ordinary comparison compares first differences because its smaller pair is diagonal. Multiplying by a pure scalar linear bracket raises the number of sites without changing the cap or destroying the derivative kernel. The other route through the shear works by the bound $g$ on auxiliary degree. Each nonconstant correction term has a pure transverse linear bracket and vanishes under recovery.

In the wider-tail theorem of the second-width draft the width excess at the auxiliary pair is $x+1$ and the sum used there is $2x+2$. Its row test is exactly $\nu_{2x+2}\ge2x+2$. The $x=1$, $q\ge8$ application has four short columns and $a_0\ge10$, so its proof uses the disjoint-edge argument with at least three short columns, separation by two edges, the exchange identity, and the final covering argument. The two-short-column exceptional branch is irrelevant.

## Endpoint of excess one

If $4\le q\le m$, there is both a short factor and a factor of height at least two. The difference wedge in the latter omits a label. The short edges from this omitted label span the whole standard representation, so a nonzero fixing exists. The two sets then meet in exactly one label. The contraction lemma has $r=2$, excess one, and $m-1\ge3$ remaining factors. It forces all remaining heights to be at most two. At least three of them are pairs. The contracted singleton or pair tests lift to the original covering test, with the extra label $z$ recovered via $v_z$ or $v_z\wedge v_j$. In particular a set without a private label gives zero when the union is full. The pigeonhole count forces a unique nonprivate label, shared by every pair. Replacing a pair by $\{p,t\}$ for $t\ne c,p$ leaves that union full and kills the value because the former owner of $t$ has no private label. This gives the claimed contradiction. The condition $q\le3$ is within the earlier missing-scalar bound.

## Independent finite counts

The separate computation in auxiliary.py uses no project routines. It evaluates centered dimensions by elementary symmetric functions of the standard representation on each cycle type and the dual Jacobi–Trudi determinant. For both $x=1$ and $x=2$, use $a_0=q+x+1$, $b_0=a_0+1$, $B_0=b_0+x$, and $\rho=(B_0,\nu)$. Since $B_0+q=2a_0$, no pair of excessive sites can contribute. A removed site of degree $B_0-j$ leaves all horizontal extensions of $\nu$ by $j$ boxes. This gives the simultaneous numerical check
$$
 S=C_{a_0}(\rho)-\sum_{j=0}^{x-1} I_{a_0-1}(j,\nu),\qquad
 T=C_{b_0}(\rho)-\sum_{j=0}^{x} I_{a_0}(j,\nu).
$$
It reproduces the two sets of counts, 1,077 and 45 labels, all strict. The sums of differences are $13,533,19128,1469965,179096678$ for $x=1$ and $145,7112$ for $x=2$.

At $b=a+1$, condition (B) gives $g-(2x+1)=4a+3-3B-q\ge0$. Its only $g=1$ case is $x=0,q=a$ and is covered by the endpoint. At the other steps the two alternatives in (6) persist because $g$ increases by two and $x$ decreases by one. The parameter order and the first-row legality needed for telescoping hold. The assertions have no implication by themselves for the remaining shapes outside (A) and (B).
