# A comparison by differentiation and an extra site

Work over $\mathbb C$. The two multiplicities in the ordinary Foulkes comparison at $\lambda=(A,B,\nu)\vdash ab$ are
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a].
$$
Here $a$ is held fixed. Write $q=\nu_1$ with a missing part taken to be zero, and $p=|\nu|$. Set $J^S=S_b-S_{b-1}$ and $J^T=T_b-T_{b-1}$ where the smaller coefficient uses the same $(B,\nu)$ and first row $A-a$. An illegal label has coefficient zero.

**Theorem.** For $b\ge a\ge4$ at arbitrary height,
$$
       \boxed{\quad B+2q\le 2a+2\quad\Longrightarrow\quad S_b\le T_b.\quad} \tag{1}
$$
More precisely, let $b>a\ge4$, $\ell(\nu)\le a-2$, $q\ge2$ and $x=B-b\ge0$. Put $u=x+q$. Then
$$
     u\le a-1,\qquad u+q\le b
       \quad\Longrightarrow\quad J^T\ge I_{a-1}(x,\nu)\ge J^S.       \tag{2}
$$
Here $I_n(x,\nu)$ denotes the dimension of the space of symmetric, translation-invariant polynomials on $n$ vector arguments $(y_i,Z_i)$, of scalar degree $x$ in the $y_i$ and highest type $\nu$ in the transverse letters $Z$. We call the arguments sites. Translation adds the same scalar and the same transverse vector at every site. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open.

The contribution from few occupied sites is obtained by differentiating in every scalar coordinate. In the resolution of its kernel one site loses the scalar coordinate. This site can still absorb all transverse translations. The remaining terms use a different construction, with a single site attaining a prescribed degree.

## 1. Positive sites

In the site constructions put $B=b+x$ and $\mu=(B,\nu)$ with $x\ge0$. Use the notation of [Adding sites](../polarized-quotient/Comparison.md). Let $W$ be the letter alphabet $(y,Z)$, $W_d=\operatorname{Sym}^d W$ and
$$
 P_{n,c}=\operatorname{Sym}^n\left(\bigoplus_{d=0}^c W_d\right),
 \qquad Q_{n,c}=\operatorname{Sym}^n\left(\bigoplus_{d=1}^c W_d\right).
$$
The second space is the quotient by the constant bracket $[1]$, where $[w]$ denotes one site carrying the monomial $w$. The simultaneous derivatives $D$ in the letters act by the product rule and kill all linear brackets in $Q$. Let $K_{n,c}$ denote their joint kernel in $Q_{n,c}$. We omit $c$ for unlimited degree. A notation $(x,\nu)$ on such a space refers to scalar degree $x$ and transverse highest type $\nu$, with no raising condition from $Z$ into $y$. A subscript $\mu$ in brackets denotes multiplicity for the whole alphabet $W$.

Use the following consequences of the positive-site exact sequence. Denote the exterior cohomology of the simultaneous derivatives by $H^k$, with cochains $M\otimes\bigwedge^k W$ on a space $M$ and differential given by summing the site derivatives followed by exterior multiplication by the respective letter. Count the exterior letters in the weight. If $\mu=(B,\nu)$ and $D_0=B+p$, then
$$
\begin{aligned}
 D_0+B\le(b-1)a+1&\quad\Longrightarrow\quad J^T=[K_{b,a}]_\mu,\\
 D_0+B\le br+1,\quad D_0+q\le(b-1)r+2
    &\quad\Longrightarrow\quad [H^1(Q_{b,r})]_\mu=0.                \tag{3}
\end{aligned}
$$
Indeed homogenizing each site to degree $a$ with an initial letter turns translations into the remaining raises into that letter. Passing from $P$ to $Q$ kills exactly the invariants coming from one fewer site. Surjectivity onto the kernel in $Q$ follows from $H^1(P_{b-1,a})$ vanishing in that type. Both statements now follow from [the first and second cohomology bounds](../polarized-quotient/Comparison.md#3-lifting-the-equations) on $P$.

For $r\ge2$, taking a sufficiently large cap in the same argument gives
$$
 I_r(x,\nu)-I_{r-1}(x,\nu)=\dim K_r(x,\nu).                        \tag{4}
$$
To see this, use branching on the scalar letter after taking joint derivatives. All contributing $W$-types $\rho$ are obtained by adding $x$ boxes in a horizontal strip to $\nu$, so $\rho_1\le u$. At each site the degree is at most $u$ by Pieri. Thus the cap disappears once it is sufficiently large, and each of these types permits lifting. In particular $K_r(x,\nu)$ vanishes for $\ell(\nu)>r-1$, since the centered space on $r$ sites uses only $r-1$ independent vector arguments.

The inequality $I_{a-1}(x,\nu)\ge J^S$ follows by extracting degree $b$ at one of the $a$ sites before imposing a cap on the rest. At a fixed degree-$b$ site, translation invariance implies translation invariance in the other sites of the leading coefficient. Its kernel consists exactly of the elements of cap $b-1$, by symmetry. The extracted coefficient has type in $W_b$ tensored with the centered polynomial space on $a-1$ sites. To get $\mu$ one removes a horizontal $b$-strip. The remaining partitions are precisely those obtained by adding a horizontal $x$-strip to $\nu$, since their first rows are at most $u\le B$. This gives the desired bound by branching.

## 2. An onto differential on centered spaces

Write $\mathcal I_{s,c}(x,\nu)$ for the space counted by $I_s(x,\nu)$ with the additional bound $c$ on total degree at each site, measured before restricting to centered configurations.

**Lemma 1.** Suppose $s\ge2$, $c\ge1$, $q\le c$, $x\ge0$ and
$$
                       2(x+s)+p\le(s-1)c+1 .                     \tag{5}
$$
Then the following map is onto.
$$
 \mathcal I_{s,c}(x+s,\nu)\longrightarrow \mathcal I_{s,c-1}(x,\nu),
                 \qquad H\longmapsto\prod_{i=1}^s\partial_{y_i}H.          \tag{6}
$$

**Proof.** Use ordered sites first, before translation invariance. The operator is onto by integrating each scalar separately. It commutes with the simultaneous derivatives and with the transverse letter group. It has scalar degree $-s$, a shift understood in what follows. Its kernel $N$ is spanned by the monomials missing $y_i$ for at least one index $i$. For a nonempty subset $J$ of the indices let $M_J$ consist of polynomials missing every $y_i$ for $i\in J$. Each space is stable under the simultaneous derivatives. Put $M_k=\bigoplus_{|J|=k}M_J$ with alternating inclusion differential to $M_{k-1}$. Then
$$
          0\to M_s\to M_{s-1}\to\cdots\to M_1\to N\to0
$$
is exact. The part on each monomial is the augmented simplex complex on the nonempty set of missing scalar indices.

To lift centered polynomials through (6) it suffices that $H^1(N)$ vanish at scalar weight $x+s$ and transverse type $\nu$. Successive long exact sequences show that it suffices to have $H^k(M_k)=0$ at that weight and type for $1\le k\le s$.

Fix $J$ and choose an index in $J$, numbered $1$ after permuting. In the cochain complex on $M_J$ drop the transverse cap at this site. This affects no cochain of the required transverse type, since by Pieri the degree in $Z_1$ is at most $q\le c$ and there is no $y_1$. This also holds in the presence of exterior letters. With this cap removed make the invertible change of variables
$$
                   Z_1,\quad Z_i-Z_1\quad (i\ne1).
$$
The caps at the other sites are preserved in either direction. In these coordinates the simultaneous transverse derivatives are precisely the derivatives on the free polynomial factor in $Z_1$. The scalar derivative acts on the remaining factor only. The polynomial de Rham complex in $Z_1$ is exact in positive degrees by contraction with the Euler field. Thus the cohomology reduces to that of the scalar derivative on the space on the other sites, evaluated at $Z_1=0$. In particular all degrees $k\ge2$ vanish.

When $|J|=1$ each of the remaining sites has both letters. Fix the degrees $d_i$ of the individual transverse monomials, summing to $p$. Homogenizing these sites in the scalar and an extra letter gives a tensor product of binary symmetric powers of orders $c-d_i$. The scalar derivative acts as the raising operator. It maps scalar degree $x+s$ onto scalar degree $x+s-1$ when
$$
               2(x+s)\le\sum_{i\ne 1}(c-d_i)+1,
$$
by the weight strings of $\mathfrak{sl}_2$. This is exactly (5), so degree one vanishes in this case. The argument uses the entire transverse degree $p$ after passing to the scalar complex, and surjectivity passes to the prescribed type by complete reducibility. Returning to the long exact sequences gives a centered lift on ordered sites. Averaging the lift over the permutations restores site symmetry. $\square$

## 3. Padding the lift and imposing the last raises

**Lemma 2.** Under the assumptions of Lemma 1, if $u\le c-1$ and $b-s\ge q$ then
$$
                  [K_{b,c}]_\mu\ge I_s(x,\nu).
$$

**Proof.** Let $f$ belong to the space counted on the right. The cap $c-1$ holds by Pieri as in Section 1. Choose a linear lift $H$ by (6) and project to $Q_{s,c}$, writing $H^+$ for the result. In the positive bracket algebra write $P=[y]$ and let $L$ be the transverse vector of linear brackets $[Z]$. First apply to $H^+$ the substitution $Z\mapsto Z-yv$ in each bracket with $v$ an independent vector. Then set $v=L/P$ and put
$$
               F=P^{b-s}H^+(y,Z-yv)\big|_{v=L/P}.                \tag{7}
$$
Only the initial substitution acts inside the brackets. The evaluation at $L/P$ is performed on the auxiliary variables. The degree in $v$ is at most $q$ by Pieri on that factor in transverse type $\nu$. Hence (7) is polynomial, of site degree $b$ with cap $c$. Both $P$ and $L$ are killed by the simultaneous derivatives in $Q$. For constant $v$ a linear change of letters preserves the translation kernel. This proves that (7) is in the joint kernel. Under the shear $Z\mapsto Z+yt$, $L/P$ changes by $t$, so (7) is invariant. Its transverse type is preserved by equivariance and its scalar degree is $x+s+(b-s)=B$. These are precisely the highest conditions of weight $\mu$.

The original $f$ can be recovered from $F$. Differentiate every site once in its own scalar variable. On bracket products this operation is the algebra map sending $[y^d Z^\alpha]$ to $d[y^{d-1}Z^\alpha]$ for $d>0$, and killing brackets with no scalar, with constants now allowed in the output. Every correction term in (7) contains at least one factor $[Z_j]$, so it disappears. The result from the constant term in $v$ is exactly $[1]^{b-s} f$, since the projection from $H$ to $H^+$ had discarded only terms already annihilated by this differential. The extra constants are removable by cancellation in the symmetric algebra. This gives injectivity. $\square$

## 4. A single top degree for the larger site counts

**Lemma 3.** Assume $a\ge4$, $b>a$, $q\ge2$ and $x\ge0$. If $\max(3,u)\le r\le a-1$, then
$$
               [K_{b,r+1}]_\mu-[K_{b,r}]_\mu
                     \ \ge\ \dim K_r(x,\nu).                      \tag{8}
$$

**Proof.** We can suppose $\ell(\nu)\le r-1$ since otherwise the right side is zero. Take a vector $f\in K_r(x,\nu)$. It has cap $r$. Introduce an independent donor $(t,U)$ of letters of the same kinds as $(y,Z)$ and form
$$
                  t^b f(y,Z-yU/t)\in W_b\otimes K_{r,r}.
$$
The expression is polynomial by the degree bound $q$ in $U$, and evaluation of $(t,U)$ at $(1,0)$ recovers $f$. As in Lemma 2, the expression is highest for all letters of $W$ when the donor transforms simultaneously with the others. Apply the transfer
$$
                   [y]\partial_t+\sum_j[Z_j]\partial_{U_j}
$$
exactly $b-r-1$ times. This gives a highest vector in $W_{r+1}\otimes K_{b-1,r}$ and is injective. Indeed the transfer commutes with the site derivatives and the letter action. Fix the nonlinear brackets in a monomial and let $l$ be its number of linear brackets, so $l\le r$. On the remaining two groups of variables the transfer is the ordinary lowering operator for a two-position $\mathfrak{sl}_2$ at weight $b-l\ge b-r-1$. Injectivity follows on its strings, independently for each set of nonlinear brackets.

Inside $Q_{b,r+1}$ allow at most one bracket of degree $r+1$. Modulo $Q_{b,r}$ this subspace is $W_{r+1}\otimes Q_{b-1,r}$ with derivatives only on the second factor. This exact quotient works because the distinguished bracket is unique. The vectors just constructed lift to the derivative kernel by the second assertion of (3). In fact $p\le(r-1)q$, $x+q\le r$ and $b\ge r+2$ give
$$
\begin{aligned}
 br+1-2B-p&\ge (r-3)(x+1),\\
 (b-1)r+2-B-p-q&\ge(r-1)x .
\end{aligned}
$$
Taking highest vectors for $W$ is exact after passage to these kernels. Their independence modulo $K_{b,r}$ proves (8). $\square$

## 5. Proof of the theorem

Under the assumptions of (2) the first bound of (3) holds. Indeed apply the first estimate at the end of Lemma 3 numerically with $r=a-1$, using $\ell(\nu)\le a-2$, and observe $b(a-1)\le(b-1)a$.

First suppose $u\ge3$. If $I_{u-1}(x,\nu)=0$, sum (8) over $u\le r\le a-1$ and use (4). This includes $\ell(\nu)\ge u-1$. Otherwise $p\le(u-2)q$. Take $s=u$, $c=u+1$. Then
$$
                 (s-1)c+1-2(x+s)-p\ \ge\ x(u-4).
$$
The right side is nonnegative except possibly at $u=3$, $x=1$, $q=2$. With $\ell(\nu)\le1$ this would give $I_2(1,(2))=0$ since the two centered sites are negatives of one another and the total degree is odd. Thus Lemma 2 applies in every remaining case. It gives the entire $I_u(x,\nu)$ at cap $u+1$. Add (8) for $u+1\le r\le a-1$ and use (4).

For $u=2$ we have $q=2$, $x=0$. If $\ell(\nu)\ge2$ then $I_2(0,\nu)=0$ and we begin (8) at $r=3$. For $\nu=(2)$ use Lemma 2 with $s=3$, $c=4$. We have $b\ge5$ and (5) holds since $8\le9$. Begin (8) at $r=4$. This proves (2).

For (1), labels of length above $a$ have zero source. At $q\le1$ there is equality by [the column specialization](../polarized-quotient/Comparison.md#5-endpoints). Assume $q\ge2$. Start at degree $a$, where the two orientations agree, and increase the larger parameter through the desired $b$ at fixed $(B,\nu)$. At each step $i\ge a+1$ with $i\le B$ the assumption in (1) gives
$$
       B-i+2q\le a+1\le i,\qquad B-i+q\le a-1 .
$$
Thus (2) applies, since the first-gap estimate just checked also guarantees legality. At $i>B$ the source stays constant by the single-site bound $B$ from Pieri, and the target can only increase by adjoining a constant site, equivalently by multiplying by the pure first-letter generator. Telescoping proves (1). $\square$
