# Removing the highest shear terms in a centered lift

Work in characteristic zero. For a partition $\lambda=(A,B,\nu)\vdash ab$ let
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],
 \qquad q=\nu_1,\qquad p=|\nu|,\qquad l=\ell(\nu).
$$
Missing parts are zero. First differences $J^S=S_b-S_{b-1}$ and $J^T=T_b-T_{b-1}$ keep $a,B,\nu$ fixed. An illegal label contributes zero.

**Theorem 1.** Suppose $b\ge a\ge4$. At every height,
$$
 \boxed{\quad B+2q\le 2a+3\quad\Longrightarrow\quad S_b\le T_b.\quad}       \tag{1}
$$
A separate criterion below allows an unbounded further increase in the left side on suitable families. These results are proposed for independent review. The unrestricted ordinary conjecture remains open here.

The construction in [the preceding draft, Lemma 2](../site-differentiation/Proof.md#3-padding-the-lift-and-imposing-the-last-raises) spends one extra site for each power of an auxiliary vector. We change the lift before spending these sites. A term missing one scalar coordinate disappears under the recovering differential. Such terms can still account for a whole highest-weight space at the top of the auxiliary grading. The ability to omit a coordinate is the issue in this proof.

## 1. Criterion for a first difference

Suppose $b>a\ge4,\ l\le a-2,\ q\ge2,\ x=B-b\ge0$, and put
$$
 s=x+q,\quad 3\le s\le a-1,\quad g=b-s,\quad d=q-g>0.
$$
Thus $g\ge2$. Use $\nu'$ for the conjugate partition and set
$$
 w_j=2j+\sum_{i=1}^j\nu'_i,\qquad w_0=0.
$$

**Theorem 2.** If $l\ge s-1$, or if $l\le s-2$ and the following two inequalities hold with $j=d-1,\ k=q-j=g+1$,
$$
     x+p+j< k(s-w_j),\qquad p+2x\le s(s-3)+k-1,                  \tag{2}
$$
then
$$
     \boxed{\quad J^T\ge I_{a-1}(x,\nu)\ge J^S .\quad}           \tag{3}
$$
Here $I_n(x,\nu)$ is the dimension of the space of site-symmetric translation-invariant polynomials in $n$ arguments $(y_i,Z_i)$, of scalar degree $x$ and transverse highest type $\nu$. In (2) decreasing $j$ and increasing $k=q-j$ preserves both inequalities.

Recall the reduction. The unbounded site space has consecutive differences $\dim K_r(x,\nu)=I_r(x,\nu)-I_{r-1}(x,\nu)$ for $r\ge2$. Here $K_{r,c}$ is the kernel of simultaneous derivatives on
$$
 \operatorname{Sym}^r\left(\bigoplus_{t=1}^{c}\operatorname{Sym}^t(y,Z)\right)
$$
where derivatives kill linear brackets. The missing cap means no upper bound. In $K_r(x,\nu)$ no raising condition from $Z$ to $y$ is imposed. Write $\mu=(B,\nu)$ for the full type. By [Sections 1, 4 and 5 of the preceding draft](../site-differentiation/Proof.md), we have $J^S\le I_{a-1}(x,\nu)$, $J^T=[K_{b,a}]_\mu$, and
$$
 [K_{b,r+1}]_\mu-[K_{b,r}]_\mu\ge \dim K_r(x,\nu)\qquad (s\le r\le a-1).
$$
These facts only need $s\le a-1,\ s\ge3$ in the present setting. If $l\ge s-1$ then $I_{s-1}(x,\nu)=0$ since $s-1$ centered sites give only $s-2$ independent arguments, so summation proves (3). Henceforth assume $l\le s-2$. It suffices to show $[K_{b,c}]_\mu\ge I_s(x,\nu)$ at $c=s+1$, and then sum the displayed inequalities from $r=s+1$.

Put
$$
            e=s+x,\qquad A_0=sc-e-p=s^2-x-p.
$$
Use $\mathcal H=\mathcal I_{s,c}(e,\nu)$ for the centered space of this type and degree with each site of degree at most $c$. The second inequality in (2) implies $2e+p\le s^2=(s-1)c+1$. Thus by [Lemma 1 of the preceding draft](../site-differentiation/Proof.md#2-an-onto-differential-on-centered-spaces)
$$
    R=\prod_{i=1}^s\partial_{y_i}:\mathcal H\longrightarrow
             \mathcal I_{s,c-1}(x,\nu)
$$
is onto. The space on the right has dimension $I_s(x,\nu)$ by Pieri since $c-1=s=x+q$. Filter $\mathcal H$ by the degree in a vector $v$ of
$$
                        H(y,Z+yv).                               \tag{4}
$$
We will show that $R$ stays onto on the piece of degree at most $g$. Once this is known, choose a linear lift with that bound and repeat the construction of Lemma 2 there. Namely, project onto positive sites, use $Z-yv$, evaluate $v=[Z]/[y]$, and multiply by $[y]^g$, where brackets denote linear sites. Projection commutes with the shear. The new bound clears all denominators, giving a full highest vector of type $\mu$ in $K_{b,c}$. Differentiation at every one of the $b$ sites recovers the input with $g$ constant sites adjoined. This proves the required dimension inequality.

## 2. The graded pieces

Homogenize every site to degree $c$ with an initial letter $X$. The centered condition is precisely annihilation by all raises to $X$, of weight $A_0$ in $X$. Fix sufficiently many transverse letters. For each $k\ge0$ the dimension of the $k$-th associated graded space for (4) is
$$
 \sum_{\tau} [s_{(A_0,e+k,\tau)}]h_s[h_c],                       \tag{5}
$$
where $\nu/\tau$ is a horizontal strip of $k$ boxes. In particular $k\le q$. We keep the convention that illegal shapes contribute zero.

Indeed, after taking the raises to $X$, each irreducible summand for the remaining letters has type $\rho$ with full shape $(A_0,\rho)$. Branching off $y$ gives the line of transverse highest type $\nu$ and scalar weight $e$ once exactly when $\rho/\nu$ is a horizontal strip of size $e$. Its degree in (4) is exactly $\rho_1-e$. To see equality, apply a longest nonzero product of the commuting raises to $y$. Its result is killed by all these raises and therefore has $y$-weight $\rho_1$. Indeed their common kernel is stable under the transverse group, and every transverse highest vector in it is a full highest vector. The Taylor coefficients in (4) record all the products, up to nonzero factorials. Different summands stay independent under these operations. Finally, $\rho=(e+k,\tau)$ interlaces $\nu$ exactly as asserted because $e\ge q$. This proves (5).

Fix $g<k\le q$, put $j=q-k$, and take a summand in (5) of shape
$$
                   \Gamma=(A_0,e+k,\tau).
$$
Write a highest vector $G$ as a sum of site averages of products of minors. A minor of height $h$ uses the first $h$ letters of $X,y,Z_1,\ldots$ and any $h$ distinct sites. One takes one minor per column of $\Gamma$, with total degree $c$ at each site. This standard spanning fact follows by applying the Cauchy decomposition on the letter and site spaces. The space of letter-highest vectors of fixed type is one irreducible site module, generated by the product with initial site sets. Expanding its site translates by multilinearity and taking the desired site weights gives the spanning claim on ordered sites. Averaging finishes the symmetric case.

Mark the $k$ columns of $\Gamma$ indexed by the columns of $\nu/\tau$. All are among the first $q$ columns. The other $j$ columns among the first $q$ have height $2+\nu'_i\ge3$.

**Spanning claim.** We may require that in each product, before averaging, some site occurs only in marked columns and in columns of height one.

We give the proof below. Assuming this claim, replace the $y$-row of every marked minor in column $i$ by the row $Z_{\tau'_i+1}$, keeping the other rows and their positions. This gives a centered polynomial, because every minor contains $X$, and one highest in the transverse letters, since the transverse rows in every minor form an initial segment. Its transverse weight is $\nu$, with scalar degree $e$. It omits the scalar at the specified site. Therefore the average belongs to $\mathcal H\cap\ker R$.

Only marked columns can contribute to the positive degrees of (4), each at most once by alternation. In degree $k$ the coefficient of $v^{\nu-\tau}$ is the original product, since the replaced row can contribute $y$ in its original position in every marked column. All other degree-$k$ terms have smaller $\sum_i i\delta_i$ for their exponent vector $\delta$, since at least one minor uses a row of smaller transverse index. This description persists on summing and averaging. Thus lifting a basis of each summand of (5) gives independent classes in the degree-$k$ graded space. In a proposed dependence take the largest leading value of $\sum_i i\delta_i$ occurring. Distinct $\tau$ at that value give distinct leading monomials and their coefficients are independent for each $\tau$. By (5) these classes span the graded space. Subtracting elements of $\ker R$ at $k=q,q-1,\ldots,g+1$ in turn now proves the asserted surjectivity.

## 3. Proof of the spanning claim

We first recall an ordered-site vanishing bound. For a tensor product of sites with individual caps $c_i$ of sum $C$, take cohomology of simultaneous translations in the letters other than $X$, counting exterior letters in the type $\eta$. For $t\ge1$,
$$
       |\eta|+\eta_t\le C+t\quad\Longrightarrow\quad H^t_\eta=0.   \tag{6}
$$
Here is a verification in all degrees following [the Laplacian calculation for degrees one and two](../polarized-quotient/Comparison.md#3-lifting-the-equations). With $0$ indexing $X$, $E_{ij}$ replacing a letter $j$ by $i$, and $\epsilon,\iota$ exterior multiplication and contraction, the Laplacian on the homogenized tensor product is
$$
 \sum_i E_{i0}E_{0i}+tE_{00}-\sum_{i,j}E_{ji}\epsilon_i\iota_j.
$$
On a polynomial type $\beta$ contributing to $\eta$, exterior Pieri adds one box in each of $t$ rows $i_1<\cdots<i_t$. The last sum before its minus sign has eigenvalue
$$
 \sum_{h=1}^t(\eta_{i_h}-i_h)+\binom t2
 \le\sum_{h<t}\beta_h+\eta_t-1
$$
by the Casimir computation there and $i_h\ge h$. On a polynomial highest vector retain the first $t-1$ summands of the first sum and commute their factors, obtaining the lower bound $\sum_{h<t}\beta_h-(t-1)E_{00}$. Equivariance of the sum extends the bound over the whole type. Thus the Laplacian is at least $E_{00}+1-\eta_t=C-|\eta|+t+1-\eta_t>0$, proving (6).

Work with an ordered product for $\Gamma$. Set aside the $j$ unmarked columns among the first $q$. Write $w$ for their total height, so that $3j\le w\le w_j$, and let $U$ consist of the sites absent from those columns. Thus $|U|\ge s-w$. The remaining product has first row $A_0-j$ and tail $\eta$ with
$$
   \eta_1=e+k-j,\qquad \eta_2\le k,\qquad
   |\eta|=s+x+p-w+j.
$$
Its individual caps $c_i$ are $c$ minus the respective numbers of appearances in the removed columns. Thus they are $c$ on $U$. We claim the remaining product is a sum of highest products in each of which at least one $i\in U$ occurs in at least $c-k$ singleton columns.

Indeed, dehomogenize by setting $X_i=1$. By (2),
$$
                 |\eta|<(s-w)(k+1)\le |U|(k+1).
$$
Every monomial of this total degree has a site of degree at most $k$ in $U$. For nonempty $J\subseteq U$ let $M_J$ be the ordered space with caps reduced to $k$ on the sites of $J$, and other caps unchanged. The alternating inclusion complex of these spaces, starting with the singleton subsets mapping to the whole space, is exact on cochains of type $\eta$. Indeed on each monomial including exterior letters it is the augmented simplex on the nonempty set of qualifying sites. This applies at all exterior degrees since the polynomial degree only decreases. The maps commute with simultaneous derivatives.

To express the centered highest vector as a sum from the singleton subsets, it suffices by successive long exact sequences to have $H^{r-1}(M_J)_\eta=0$ for $r=|J|\ge2$. The first obstruction is $H^1$ of the kernel of the singleton sum map. Taking highest vectors after the translation kernels is exact by complete reducibility. Since the sum of caps on $M_J$ is $A_0-j+|\eta|-r(c-k)$, condition (6) is
$$
              A_0-j\ge \eta_{r-1}+r(s-k)+1.                       \tag{7}
$$
For $r=2$ this is the second inequality of (2). For $r\ge3$ use $\eta_{r-1}\le k$. If $j>0$ the first inequality gives
$$
                    A_0-j\ge s(s-k)+kw+1
$$
and $w\ge3$. If $j=0$ then $k=q,\ s-k=x$. At $r=s$ we have $\eta_{s-1}=0$, since removing a horizontal strip of length $q$ from $\nu$ leaves its rows after the first and $l\le s-2$. Thus (7) follows again by the first inequality. For $3\le r\le s-1$ use
$$
          A_0\ge 2s+(s-3)x\ge q+(s-1)x+1
$$
from $p\le(s-2)q$ and $q\ge2$. This proves (7).

Homogenize each singleton-subset contribution to its reduced caps, expand it into highest products of minors by the same ordered-site spanning fact, and restore the missing $c-k$ factors of $X_i$. This proves the claim about singleton columns.

The columns of the resulting products can be assigned the same labels as those of the remaining shape, arbitrarily among columns of equal height. At most $k$ nonsingleton columns involve $i$. Among the remaining columns all of height at least three are marked. If some unmarked binary column involves $i$, some marked column omits $i$. Move $i$ to that marked column by the determinant identity
$$
 [i,h]_2 [t_1,\ldots,t_m]_m
  =\sum_{r=1}^m [t_r,h]_2 [t_1,\ldots,t_{r-1},i,t_{r+1},\ldots,t_m]_m ,
$$
where $m\ge2$ and brackets are initial minors at the indicated sites. This is Cramer's rule on the first $m$ letters applied to the binary linear form $[\cdot,h]_2$, hence holds as a polynomial identity. Any repeated site within a minor makes that term zero. Each remaining term has one fewer unmarked binary column involving $i$. Iterate and multiply back the columns set aside, all of which omit $i$. This proves the spanning claim, finishing the proof of Theorem 2. $\square$

## 4. The all-height inequality

We prove Theorem 1. The label has zero source if $l>a-2$. The case $q\le1$ follows by [column specialization](../polarized-quotient/Comparison.md#5-endpoints). Assume $q\ge2$. We may take $b>a$ and $B+2q=2a+3$, since the preceding draft proves all smaller values. At any step $i\ge a+2$ up to $B$, we have
$$
      B-i+2q\le a+1\le i,\qquad B-i+q\le a-1,
$$
so [the first-difference comparison](../site-differentiation/Proof.md) applies. Above $B$ the source stays constant by Pieri and the target can only increase. Thus only the step $b=a+1$ with $B\ge b$ remains. The initial difference at $b=a$ is zero, even for an illegal label.

For $q=2$ use [the adjacent comparison for third part at most two](../super-characters/Adjacent.md). Let $q\ge3$, $x=B-b\ge0$. Now $s=x+q,\ a=s+q-2,\ s\le a-1$ and $d=1$. Theorem 2 deals with $l\ge s-1$. Take $l\le s-2$.

If $x=0$, then $s=q$. Condition (2) holds except possibly for $p=s(s-2)$, so take $\nu=(s^{s-2})$. Here $I_{s-1}(0,\nu)$ is one for even $s$ and zero for odd $s$. Indeed on the sum-zero representation of the site permutation group of degree $s-1$ this Schur module is the $s$-th power of its determinant, with character $\operatorname{sgn}^s$. It suffices to supply that dimension at cap $s$ in $K_{b,s}$ and sum the marker inequalities starting at $r=s$. For even $s$ take the determinant of the $s$ columns $(1,y_i,Z_i)$ with $s-2$ transverse coordinates, and raise it to the power $s$. This is symmetric, centered and highest of type $(s^{s-1})$ with cap $s$. Its positive-site projection is nonzero. For instance the multidegree $s-1$ at every site comes from using each of the $s$ cofactors of the first row once, giving their product times a nonzero scalar. Multiplication by $[y]^{b-s}$ is injective in the positive bracket algebra and gives the required type $(b,\nu)$. This proves the case $x=0$.

Assume $x\ge1$. For $s\ge6$ the second condition of (2) holds, since
$$
       s(s-3)+q-1-2x-p\ge(s-5)x-1\ge0.
$$
If the first condition fails, $x+p\ge sq$, hence $l\ge s-\lfloor x/q\rfloor$ and $x\ge2q$. In this case $x-1\ge2\lfloor x/q\rfloor$, so $2l\ge s+q+1=a+3$. It follows that
$$
       B+q+\nu_2\le 2a+3\le a+2l.
$$
The [three-row-sum comparison](../three-row-sum/Proof.md) gives the desired ordinary inequality directly.

For $s\le5$, the possible pairs $(q,x)$ are $(3,1),(3,2),(4,1)$. Exactly four of the 29 labels with $l\le s-2$ fail (2). Their coefficients are
$$
\begin{array}{c|c|r|r}
(a,b)&\lambda&S_b&T_b\\\hline
(5,6)&(18,7,3,2)&6&12\\
(5,6)&(17,7,3,3)&2&5\\
(6,7)&(24,9,3,3,3)&2&10\\
(7,8)&(35,9,4,4,4)&90&226 .
\end{array}
$$
For reproducibility [the computation](small.py) uses the [Schur recurrence](../linear-output/characters.py) $n h_n[h_c]=\sum_{i=1}^n p_i[h_c]h_{n-i}[h_c]$ with $p_i$ the ordinary power sum. Equivalently for a label $\gamma$ of length $r$, compute the coefficient of $z^{\gamma+(r-1,\ldots,0)}$ in $h_n[h_c](z)\det(z_i^{r-j})$. Expand $p_i[h_c]=\sum_{|\beta|=c} z^{i\beta}$ over weak compositions in those $r$ letters. This gives a finite integer check of the displayed table and completes the proof. $\square$

## 5. More than one extra box

The first condition of (2) gives a family of ordinary inequalities for all gaps. Use the following parameters at the first step, regardless of the final $b$:
$$
   x=B-a-1\ge0,\quad s=x+q\le a-1,\quad
   d=B+2q-2a-2\ge2,\quad j=d-1,\quad k=q-j.
$$
Then $k\ge3$. For $b\ge a\ge4$,
$$
             \boxed{\quad x+p+j<k(s-w_j)\quad\Longrightarrow\quad S_b\le T_b.\quad}  \tag{8}
$$
Indeed at step $a+1+i\le B$, use $x_i=x-i,\ s_i=s-i,\ d_i=d-2i$. As long as $d_i\ge1$ put $j_i=j-2i,\ k_i=k+2i$. The first inequality persists since $s_i-w_{j_i}$ does not decrease. Initially $s>w_j\ge l+3j-1$, so $l\le s_i-3$ since $i\le j/2$. Also $q\ge4$. Thus
$$
       p+2x_i\le(s_i-3)q+2x_i
          =s_i(s_i-3)-(s_i-5)x_i\le s_i(s_i-3),
$$
where $s_i=4$ forces $x_i=0$. Theorem 2 applies. For $d_i\le0$ use the preceding draft and above $B$ argue as in Section 4. This proves (8).

For example take $t\ge2,\ a=8t-1,\ B=11t,\ \nu=(3t,3t)$. Then $d=t,\ w_j=4(t-1)$, and (8) asks for $10t-1<(2t+1)(2t+4)$. Thus these labels satisfy the ordinary comparison for every $b\ge a$, with $B+2q$ exceeding $2a+3$ by $t-1$.
