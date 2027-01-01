# Paying for a maximal site by exchanging quadratic brackets

Work over $\mathbb C$. This is a proposed proof for independent review. Use the notation of [the site differential](../site-differentiation/Proof.md) and [the shear filtration](../missing-scalar/Proof.md). Let the tail be $\mu=(B,\nu)$ with $q=\nu_1$, $p=|\nu|$, $l=\ell(\nu)$ and $\eta=(\nu_2,\ldots)$.

**Theorem.** Let $q\ge5$ and
$$
       s=x+q,\quad a=s+q-3,\quad B=2s-2,\qquad
                 q-1\le l\le x,\quad 2l\le s+q .                 \tag{1}
$$
For $b\ge a$ the ordinary Foulkes comparison holds at $(ab-B-p,\mu)$. In particular $B+2q=2a+4$ here. For $x\ge5$ we prove the first-difference inequality $J^T\ge I_{a-1}(x,\nu)\ge J^S$ at $b=a+1$.

Only the adjacent step $b=a+1=s+q-2$ is needed. Indeed, at each subsequent step $i\le B$ we have $B-i+q\le a-1$ and $B-i+2q\le i$. Use the site differential. For $i>B$ the source is constant by Pieri and the target nondecreasing. Below we fix $b=a+1$ and put
$$
                        \alpha=b-1=s+q-3 .
$$
Then $B-b=x$. Assume $x\ge5$ until the finite endpoint.

## 1. Reduction to one residual transverse type

Use letters $W=(y,Z)$ and the symmetric algebra on positive brackets $[u]$ of site monomials $u$. Let $Q_{n,c}$ be its part with $n$ brackets each of degree at most $c$, and $K_{n,c}$ the joint kernel of simultaneous derivatives, which kill the linear brackets. Omit the cap when unlimited. A subscript in brackets denotes multiplicity on the full letter group, whereas $(x,\nu)$ denotes scalar degree $x$ and transverse highest type $\nu$ without requiring the raises to $y$.

From Sections 1 and 4 of the site differential we have
$$
 J^T=[K_{b,a}]_\mu,\qquad J^S\le I_{a-1}(x,\nu),\qquad
 [K_{b,r+1}]_\mu-[K_{b,r}]_\mu\ge \dim K_r(x,\nu)
                         \quad(s\le r\le a-1).
$$
Indeed $x+q=s\le a-1$ and $l\le a-2$. The differences of $I_r(x,\nu)$ are $\dim K_r(x,\nu)$. Thus after using the displayed marker inequalities at $r>s$, it suffices to fit the following three terms into $K_{b,s+1}[\mu]$:
$$
        I_s(x,\nu)\le \dim K_s(x,\nu)
            +\dim\mathcal I_{s-1,s-1}(x,\nu)
            + \sum_{d=l}^{s-2}\dim K_d[\eta].                      \tag{2}
$$
Here $K_d[\eta]$ uses only $Z$. To see (2), first subtract the difference at $s$. In the remaining centered space on $s-1$ sites, the cap $s$ is automatic by Pieri. A site of degree $s$ uses all $x$ scalar letters and $q$ transverse letters. Its leading coefficient is centered on the other sites and has transverse type $\eta$, from the unique horizontal removal of size $q$ from $\nu$. The kernel of this extraction is precisely the centered space with cap $s-1$, by symmetry. The coefficient costs at most $I_{s-2}(0,\eta)$, which is the sum in (2) by the same consecutive-difference identity and $\ell(\eta)=l-1$.

### 1.1. The differential contribution

On $n=s-1$ sites set $Y=x+n=2s-q-1$. The centered differential with cap $s$ is onto $\mathcal I_{n,s-1}(x,\nu)$. Moreover its shear degree can be reduced to $q-1$ inside the kernel of differentiation. This is the top-degree construction at $j=0$ of the shear filtration, with this different site count and the actual target cap. Here are the numerical checks.

We have
$$
                   p\le ql<(q-1)s .
$$
Indeed $2l\le s+q$ and $(q-2)s-q^2\ge q^2-5q+2>0$ by $s\ge2q-1$. The top shear piece has tail $\rho=(Y+q,\eta)$ of size $D=Y+p<(q+1)n$, so each dehomogenized monomial has a site of degree at most $q$. The cohomology conditions for the ordered-site resolution are
$$
             D+\rho_{r-1}\le ns-r(s-q)+r-1\qquad (2\le r\le n).
$$
At $r=2$ this asks for $p\le s^2-7s+3q+3$. This follows from $p\le q(s-q)$ since the margin is increasing in $s\ge2q-1$ and at that endpoint is $3q^2-14q+11$. It also implies the differential condition $2Y+p\le(n-1)s+1$. For $3\le r\le n-1$ use $\rho_{r-1}\le q$ and the smallest right side there, $(q+2)s-2q-3$. The required $p\le q(s-2)-2$ follows from $l\le s-q$. At $r=n$, $\rho_{n-1}=0$ and the right side is $(q+1)n-1$, which suffices.

The ordered-site resolution, binary exchange and row replacement of the shear filtration therefore apply to the top degree. Padding with $b-n=q-1$ linear sites and applying the recovering differential now supplies the middle term of (2) in $K_{b,s}[\mu]$. Every monomial of these vectors has at least $q-1$ linear brackets.

### 1.2. The largest bracket

Write $P=[y]$. If we impose a single largest bracket of degree $j$, with the remaining brackets of cap $C=j-1$, we may use any multiplicity on the path
$$
                  W_j\otimes K_{\alpha,C},\qquad
                  W_j=\operatorname{Sym}^j W
$$
inside $K_{b,j}[\mu]$, independently modulo $K_{b,j-1}$, provided
$$
              2B+p\le bC+1,\qquad B+p+q\le(b-1)C+2 .             \tag{3}
$$
This is the single-marker lift of Section 4 of the site differential. In all uses below $C\ge l+2$, which suffices. Substitution of $p\le ql$ gives margins at least $s(l-2)-2l+2q+1$ and $sl-3l+q-2$.

At $j=s+1$ pay for the first term of (2) as follows. Each contributing type $\xi$ in $K_s(x,\nu)$ is obtained by adding a horizontal $x$-strip to $\nu$. Thus $\xi_1\le s$ and $\mu/(\xi+(q-3))$ is a horizontal $(s+1)$-strip, where $+(q-3)$ adds to the first part. Multiplication of highest vectors by $P^{q-3}$ sends $K_s[\xi]$ injectively into $K_{\alpha,s}[\xi+(q-3)]$, since $P$ is killed by the derivatives. This spends only vectors divisible by $P^{q-3}$ at each path.

The remaining cost in (2) will use the paths
$$
                  \sigma=(\beta,\eta),\qquad
                  \beta=2s+q-2-j,\qquad q\le j\le s+1.            \tag{4}
$$
Indeed $\mu/\sigma$ is then horizontal of size $j$. At $j=s+1$ we have $\beta=\alpha$, and we count additional residual highest vectors modulo $P^{q-3}$. At $j\le s$ we count residual highest vectors visible on monomials with at most $q-2$ linear brackets. The projection to this count commutes with letter changes. Thus independence on residual highest vectors implies independence after tensoring with $W_j$ and taking the indicated Pieri path. Since $j>1$, the count does not change on adjoining the marker. In a relation, taking the marker degrees in descending order separates all the contributions, including from Section 1.1.

## 2. Exchanging whole quadratic brackets

This section proves the detection principle used on the paths (4).

A scalar polynomial $F$ of degree $a_0$ in $y$ alone, made of positive brackets and killed by the derivative, defines an equivariant map from degree-$a_0$ polynomials in a donor $(Y,U)$ to the letter algebra on $W$. It takes $Y^{a_0}$ to $F(y)$ and $(Y+\sum v_i U_i)^{a_0}$ to $F(y+\sum v_i Z_i)$ by polarization. For $h\in K_d[\eta]$ form
$$
                       Y^{a_0}h(Z-yU/Y) .                         \tag{5}
$$
Use $a_0\ge\eta_1$. The expression is polynomial since the degree in $U$ is at most $\eta_1$ by Pieri. Replace the donor by the stated equivariant map and multiply the bracket products. The result is a highest vector of type $(a_0,\eta)$ in the derivative kernel. Indeed the simultaneous shear to $y$ on both alphabets leaves (5) unchanged. Linear changes preserve the derivative kernel and the operations respect the transverse letter action.

Fix monomials of $F$ and $h$, viewing their individual letter positions as labeled. The term of degree $e$ in $U$ chooses $e$ letters of $h$, replacing them by $y$. It puts the chosen transverse letters in a uniformly chosen $e$-subset of the $a_0$ scalar positions of $F$, averaging over all bijections. The sign is $(-1)^e$. This follows by expanding (5) and comparing coefficients in the polarization formula.

Discard $P$ and every mixed bracket, meaning any bracket containing both $y$ and $Z$. The surviving transfers have to exchange whole brackets in both directions. A transverse linear bracket of $h$ cannot be exchanged, since it would give $P$. Every original $P$ of $F$ must move and increases the count of transverse linear brackets by one. Thus if $h$ has minimum linear count $m$, at count $m$ only the part $F\bmod P$ is used and only the $m$-linear part of $h$ contributes.

Put $A=[y^2]$. Suppose the scalar monomial in this test is $A^t$ and the output is restricted to the same pure scalar monomial. Allow also an unchanged additional scalar factor $[y^D]$ of degree $D>q$, if present in both the input and the requested output. Such a factor cannot come from $h$ by the width bound, so it must stay fixed. Thus every exchanged bracket is quadratic. We claim that the resulting operator on the indicated part of $h$ is injective.

Indeed fix the nonquadratic transverse brackets and let $u$ be the number of quadratic transverse brackets. Regard their space $\operatorname{Sym}^u(\operatorname{Sym}^2 Z)$ as a subspace of $Z^{\otimes 2u}$ by symmetrization, with the usual tensor Hermitian form. The exchange of $i$ quadratics from each side, for a fixed subset of $i$ of the $u$ transverse brackets, fully symmetrizes the $2i$ corresponding transverse positions. This is the orthogonal projection averaging all bijections of those positions. The scalar choice gives the nonnegative multiplier
$$
                         \binom ti\Big/\binom{a_0}{2i}.
$$
The sign is positive. The sum over subsets preserves the subspace by permutation symmetry of the pairs and of the two positions of each pair. Hence the sum of all exchanges is the identity plus a positive semidefinite operator. This proves the claim, including linear combinations of the transverse monomials.

We will also use a scalar input $F$ of $t\ge3$ brackets, of degree $a_0=2(t-1)+D$, $D\ge5$, with nonzero coefficient on $A^{t-1}[y^D]$. Such an input can be taken with cap $a_0-t+1$. To see this, on symmetric polynomials in $t$ scalar variables apply the once-per-site centered differential of Section 2 of the site differential with sufficiently large cap. Choose a centered lift of $\sum_i(z_i-\bar z)^{D-2}$. The coefficient of $z_1^{D-2}$ is nonzero since $t\ge3$ and $D-2\ge3$. Thus in the lift the coefficient of $z_1^{D-1}\prod_{i>1}z_i$ is nonzero. Send the lifted monomials to brackets by
$$
                \prod_i z_i^{u_i}\longmapsto
                         \prod_i\frac{[y^{u_i+1}]}{u_i+1}.
$$
This linear map on symmetric polynomials intertwines simultaneous differentiation and gives the desired scalar input. Positivity implies the stated cap. For $a_0=2t$ we use instead $F\bmod P$ equal to a nonzero multiple of $A^t$, with cap at most four. Take products of scalar factors formed by this same rule from pairs with squared differences and, for odd $t\ge3$, one triple with the product of the three centered scalar variables. The coefficient of the product of the three variables in that centered product is $4/9$, so these factors have nonzero reductions.

## 3. Residual terms at marker $s+1$

Here the path in (4) is $(\alpha,\eta)$. First, if $2d=\alpha$, take (5) with $t=d$, $a_0=2t$ and $F\bmod P$ a nonzero multiple of $A^t$. This uses $\alpha$ brackets. It is injective modulo $P$ by Section 2, taking the minimum linear count of any nonzero input before applying the quadratic test.

Next take all $d$ with $2d\ge\alpha+3$. Put
$$
        N'=s+1,\qquad t=N'-d\ge3,\qquad
        D=2d-s+1\ge q+1,\qquad a_0=N'=2(t-1)+D .
$$
Use the scalar factor of Section 2 with the specified nonzero coefficient at $A^{t-1}[y^D]$. Its cap is at most $d+1\le s-1$. Apply (5) and then multiply by $P^{q-4}$, obtaining the required $\alpha$ brackets and first weight $\alpha$.

These contributions are jointly independent modulo $P^{q-3}$. After division by $P^{q-4}$ test modulo $P$. In a proposed relation take the minimum linear count among the nonzero transverse inputs and select the largest $d$ contributing at that count. On the output discard mixed brackets and keep that count. All scalar brackets in the contributing scalar inputs have degree at least two by Section 2. Hence their largest possible degree is $a_0-2(t-1)=D$, attained only with every other scalar bracket quadratic. For smaller $d$ the corresponding maximum is strictly smaller. A bracket of degree $D$ cannot come from $h$, so testing $A^{t-1}[y^D]$ now gives the quadratic test for the selected nonzero part, a contradiction.

Since $q-4\ge1$, these contributions are divisible by $P$ before the division, separating them from $2d=\alpha$. This proves the required independence on this path, including from the cost paid in Section 1.2.

## 4. An operation for reducing the number of linear brackets

On the positive bracket algebra without cap define the derivation $U_5$ on a generator by
$$
                U_5[f]=(y(z)-y(z'))^5\big(f(z)-f(z')\big).
$$
Identify a two-site monomial with the product of its two brackets, setting it to zero if either site is constant. This is well-defined since the formula kills the constant input. Simultaneous translation fixes the difference in the first factor and translates the two arguments in the second, so the derivation commutes with the simultaneous derivatives. It also commutes with transverse letter changes and the shears $Z\mapsto Z+yv$.

For an integer $r\ge0$ we may therefore apply $U_5^r$ to the brackets of $h$ in (5) **before** replacing the donor. Only the $h$ factor is acted on. The resulting highest type is $(a_0+5r,\eta)$, on $t+d+r$ brackets. A single application raises the cap by at most four since both resulting brackets must be positive.

Here is a useful test on this construction. Discard $P$, all pure scalar brackets except $A$, and all mixed brackets except the vector $M=[y^3Z]$. Take the part of exact degree $r$ in $M$. In one application to a positive generator, every surviving term is obtained by the replacement
$$
                         [Z_i]\longmapsto20 A M_i.                 \tag{6}
$$
Indeed after expansion one of the two brackets is pure scalar, so it must be $A$. The other is then the input multiplied inside its bracket by $y^3$, and can survive only for a linear transverse input. In particular an application to a nonlinear input always produces at least one forbidden factor. No later application can rescue that term. If it acts on the forbidden factor, (6) is still impossible, and if it acts elsewhere the forbidden factor remains. The same argument applies with coefficients in the donor variables.

Consequently exactly $r$ different linear transverse brackets of $h$ must be selected, and there were no other surviving mixed brackets before those selections. A linear bracket replaced by $y$ in (5) would give $P$ and cannot be selected or survive. For the detector at the output count $m-r$, assume that $m\ge r$ is the smallest number of linear brackets at least $r$ in a nonzero part of $h$. Then the only contributions use the part of $h$ with exactly $m$ linear brackets and the part of $F$ without any $P$. In fact the higher linear counts cannot decrease further, counts below $r$ give zero by (6), and each $P$ of $F$ would have to be exchanged, supplying an additional transverse linear. In the applications $F\bmod P$ is a nonzero multiple of $A^t$, so the detector gives precisely the quadratic exchange of Section 2 on this part of $h$, followed by
$$
               20^r A^r \left(\sum_i M_i\partial_{[Z_i]}\right)^r .
$$
Here $M_i$ are independent of the original variables. The polarization on a homogeneous polynomial of degree $m$ in the linear brackets is injective for $r\le m$, by setting $M_i=[Z_i]$ after taking it. This verifies the detector even when the zero-linear part of $h$ is allowed and $r=1$.

## 5. Lifting a bound on the number of linears

Let $J_M(N,C)\subset Q_{N,C}$ be spanned by monomials with at least $M$ linear brackets. On the type $\sigma=(\beta,\eta)$ of length $l$ in (4) we need the following statement, with $M=q-1$ and $N=\alpha$:
$$
\begin{aligned}
  2\beta+|\eta|-M&\le(N-M)C+1,\\
  \beta+|\eta|+3-2l&\le(N-l-M+1)C
\end{aligned}
\quad\Longrightarrow\quad
                [H^1(J_M(N,C))]_\sigma=0 .                        \tag{7}
$$
We only use $C\ge3$, $N\ge l+M$. It follows that a derivative-invariant class modulo $J_M$ of this type lifts to an actual invariant at the indicated cap.

For a proof put $J_0=Q$. Resolve a positive $J_M$ by the alternating multiplication complex whose term at index $i\ge1$ is
$$
               \bigwedge^i W\otimes J_{\max(M-i,0)}(N-i,C).
$$
This is the Koszul complex on the variables $[W]$ restricted to total linear count at least $M$, including exterior positions. It is exact since on each fixed monomial degree it is the augmented simplex complex on the nonempty set of linear variables occurring. Every map commutes with the simultaneous derivatives.

By successive long exact sequences one need only prove vanishing on terms of index $i$ in cohomological degree $i$. Resolve any smaller positive $J$ in turn. Each resolution step of index $i$ adds $i-1$ to the required cohomological degree, and adds an exterior tensor factor of size $i$. After at most $M$ steps this requires $H^t(Q_{N-v,C})$ with exterior factors totaling $v\ge M$ and $t\ge v-M+1$. Its contributing types $\theta$ have $|\theta|=\beta+|\eta|-v$ and $\theta\subseteq\sigma$.

Use the exact sequence for the constant bracket from the site differential. It suffices to test $H^u(P_{N-i,C})$ with $(i,u)=(v,t)$ or $(v+1,t+1)$. By the ordered-site bound of Section 3 of the shear filtration and exactness of taking finite permutation invariants, $|\theta|+\theta_u\le (N-i)C+u$ suffices. At $i=M$ use the first inequality of (7). For $i\ge M+1$ we have $u\ge i-M+1\ge2$, and can assume $u\le l$ by exterior Pieri. Hence $i\le l+M-1$ and
$$
        |\theta|+\theta_u\le\beta+|\eta|+1-i+q
                                   \le(N-i)C+i-M+1.
$$
The last inequality is strongest at $i=l+M-1$ and follows there from (7) since $q=M+1$. This proves (7).

## 6. The remaining assignments

Section 3 leaves the indices
$$
            l\le d\le s-2,\qquad
              2d<\alpha\quad\text{or}\quad 2d\in\{\alpha+1,\alpha+2\}.
$$
Call the latter two values exceptional. Filter $K_d[\eta]$ by minimum number $m$ of linear brackets in the following sense. At an ordinary index use the least count present, including zero. At an exceptional index use the least **positive** count present.

The latter test detects nonzero invariants. If no term contains a linear bracket, then the polynomial is also invariant before killing the constant bracket, since differentiation cannot create a constant site. It vanishes when one site is zero, hence everywhere by translating that site to zero. More generally, if terms with one linear bracket are absent, the part with no linear brackets is invariant by itself. Its derivative has at most one linear bracket, and terms with at least two cannot contribute to it. Thus that part vanishes as well. In particular the exceptional filtration differs from the ordinary one only at its first level. For each filtration choose representatives of bases of successive quotients. Their parts at count $m$ are independent at each $(d,m)$.

By Pieri every monomial in the given type has
$$
                           m\le q,\qquad m\le d-l+2,               \tag{8}
$$
since all linear brackets merge to a single row and $\ell(\eta)=l-1$. Assign
$$
 r=
 \begin{cases}
    \max(0,m-q+2)&\text{at an ordinary index},\\
    \max(1,m-q+2)&\text{at an exceptional index}.
 \end{cases}
$$
Thus $0\le r\le2$, $r\le m$ and $m-r\le q-2$. Use the parameters
$$
       t=\alpha-d-r,\quad a_0=2t,\quad
       j=2d-q+4-3r,\quad C=j-1,\quad
       \beta=2t+5r=2s+q-2-j .                                     \tag{9}
$$
In particular $t+d+r=\alpha$. We have $\alpha\ge12$ and $2d\le\alpha+2$, so $t\ge3$ and $2t\ge\alpha-6=s+q-9\ge q$. Take the scalar factor of degree $2t$ from Section 2 with cap four and reduction a nonzero multiple of $A^t$. Apply (5) with the modification of Section 4.

We verify that the marker and cap in (9) are valid.

* At $r=0$ we have $2d<\alpha$, so $j\le s$ and $C\ge2l-q+3\ge l+2>q$. The cap holds directly.
* At an exceptional index with $r=1$, $j=s-1$ or $s$. Here $C\ge s-2\ge l+2$. The cap $q+4$ of the modified construction suffices. Indeed if $x\ge6$ then $q+4\le s-2$. At $x=5$, $\alpha=2q+2$ is even, so only $2d=\alpha+2$ is possible and $j=s$.
* At the other indices with $r>0$, we have $m=q-2+r$ and $d\ge l+q-4+r$ by (8). Hence $j\le s$ and
$$
            C\ge 2l+q-7\ge l+2,\qquad
            \beta\le 2s+4-2l .
$$
Now use the construction first without a cap. The entire input has at least $m$ linear brackets, even at an exceptional index, since $m\ge q-1\ge4$. Every application of $U_5$ can lower the count by at most one, and doing so requires acting on a linear bracket. Thus modulo $J_{q-1}$ only terms at count $q-2$ survive, and in these terms every application acts on a linear bracket and produces two nonlinear brackets. Both new brackets have degrees at most four. All other brackets have cap $q$. The resulting class modulo $J_{q-1}$ is therefore defined at cap $C$ and is derivative-invariant there, since discarded terms cannot affect the derivative below that linear count. Lift by (7). Indeed $N-M=s-2$, $N-l-M+1=s-l-1$, and $|\eta|\le q(l-1)$. The first margin of (7) is at least
$$
            s(2l+q-11)-ql+6\ge0 .
$$
At $q=5,l=4$ this is $2s-14$, and it increases in $l$ at fixed $s,q$. Substitution of $l=q-1$, $s\ge2q-1$ proves the bound for all $q\ge5$. The second margin is at least
$$
       s(2l+q-9)-2l^2+(9-2q)l
               \ge q(l+q-9)\ge0 ,
$$
using $s\ge l+q$.

In each case Section 4 detects the assigned representatives at count $m-r\le q-2$. At fixed $j,r$ the index $d$ is recovered by (9), and the different $m$ at that index are separated by reading counts in increasing order. In the exceptional case with $r=1$, zero-linear input parts are invisible to the detector, as required for that filtration. Lifting modulo $J_{q-1}$ has not changed any of these readouts.

If two different $r$ occur at the same $j$, they must be $0,2$ by parity. First use the test with no mixed brackets, no $P$ and only $A$ as pure scalar bracket, retaining at most $q-2$ linears. This kills the $r=2$ assignment by (6), and detects the full $r=0$ assignment by Section 2. The $r=2$ detector then applies without interference. This proves independence at all paths (4). The separation by marker degrees and the count of linear brackets in Section 1.2 completes (2).

## 7. Finite endpoint

At $x=4$ the hypotheses force $q=5$, $s=9$, $l=4$. For this endpoint alone use [dense_small.py](dense_small.py) with the independent [Newton recurrence](../linear-output/characters.py) in the Schur basis for $h_n[h_c]$. It checks the adjacent inequality for each of the 35 choices of $\nu$ at $(a,b,B)=(11,12,16)$. The sums of the two multiplicities are respectively $11172083$ and $16419370$. This finishes the theorem. $\square$
