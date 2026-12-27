# An order bound for every transverse shape in the adjacent determinant lift

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statements

Take $a\ge7$ odd and $b=a+1$. Let $\lambda\vdash a(a+1)$ have length $a$ and satisfy
$$
                 \lambda_a=1,\qquad \lambda_{a-1}\ge a+1.
$$
Write $d=a-1$, $m=a-2$. Omitting the final zero, put
$$
 \mu=\lambda-(1^a)=(a^d)+\sigma,\qquad
 \sigma=(a-p,\tau)\vdash a,\qquad p=|\tau|=2a+1-\lambda_1 .
$$
There is no restriction on $p$ here. Put $\tau_1=0$ if $p=0$ and define
$$
                         q_*=\left\lfloor\frac{p+\tau_1}{2}\right\rfloor .
$$
For $V$ of dimension $d$ put $V_j=\operatorname{Sym}^j V$, $X=\bigwedge^a V_a$. Write $[\mu]$ for the highest weight space. Use the [two-operator lift](../fixed-order/Proof.md#2-the-polynomial-to-be-tested)
$$
 \mathcal L=\pi(D+\mathrm i B),\qquad D=\prod_j E_{u v_j},\qquad
 B=D+\sum_j s_{u v_j}\prod_{l\ne j} E_{u v_l},\qquad \mathrm i^2=-1
$$
with $E_{uv}=u\cdot\partial_v$ and $s$ a swap. Here $\pi$ quotients $V_a\otimes\bigwedge^a V_d$ by the pairings $\langle u,T(u,v_1,\ldots,v_a)\rangle$ for $T\in V\otimes\bigwedge^{a+1}V_d$. By [removing a determinant](../exterior-transfer/Exterior.md#2-removing-a-determinant), the source and target dimensions at $\mu$ are the ordinary Foulkes multiplicities $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

For nonzero $F\in X$ let $r$ denote the order at a pair of coincident arguments,
$$
 F(x+\epsilon z/2,x-\epsilon z/2,Y)
                  =\epsilon^r f(x,z;Y)+O(\epsilon^{r+2}).
$$
Let $X_{\ge j}$ denote order at least $j$, including zero.

**Theorem 1.** If $0\ne F\in\ker\mathcal L[\mu]$, then with $k=(a-r)/2$,
$$
 \boxed{\quad r\ge5,\qquad r>(a-1)/2,\qquad 1\le k\le q_*,\qquad
                               0\le r-p\le k^2 .\quad}                 \tag{1}
$$
In fact the leading polynomial of Section 2 has maximum first-coordinate support at most its maximum individual first-coordinate exponent.

**Corollary 2.** For the largest odd $R\le(a-1)/2$ we have, uniformly in $\sigma$,
$$
                 T\ \ge\ \operatorname{rank}\mathcal L[\mu]\
                            \ge S-\dim X_{\ge R+2}[\mu].
$$
At **every order** we have
$$
        \boxed{\quad a>p+q_*(q_*+2)\quad\Longrightarrow\quad
                        \operatorname{rank}\mathcal L[\mu]=S .\quad} \tag{2}
$$
Indeed (1) gives $a=r+2k\le k^2+2k+p\le q_*^2+2q_*+p$. In particular $a>p^2+3p$ suffices uniformly. For example $p=10$ permits all $\tau\vdash 10$ from $a=131$ onward. At $\tau=(5,5)$ we have $q_*=7$ and the threshold is $a>73$. The [earlier four families](../all-orders/Proof.md#1-result) include the small widths for $p\le2$ as well.

The proof has two independent ingredients. A rank-one substitution keeps track of the receiver when many first coordinates are occupied. A [partial transfer argument](Transfers.md) handles the other inputs whenever the moment products can be treated independently. It also gives the assertion through half the width by itself.

The [ordinary inequality with one short row](../one-deficit/Comparison.md) already applies to these shapes. The result here concerns a specified lift. It leaves open high orders outside (2) and does not prove unrestricted Foulkes.

## 2. A polynomial on the remaining slots

Suppose $F$ is as in Theorem 1. By [orders one and three](../first-and-third/Proof.md#1-result) and the [pair bound](../leading-collision/Proof.md#2-the-equations-before-taking-determinants), $5\le r\le m$ and $r$ is odd. Thus $k\ge1$.

We recall the [three-slot argument](../all-orders/Proof.md#2-a-degree-bound-from-three-slots), spelling out its use for arbitrary $p$. Put
$$
 q_i=(-1)^{i-1}\det(v_1,\ldots,\widehat v_i,\ldots,v_a)v_i,\qquad
                              \sum_i q_i=0 .
$$
Then $F=P(q_1,\ldots,q_a)$ for a symmetric polynomial of degree $a$ and weight $\sigma$ on centered lists. Indeed expand highest vectors in initial minors at the required column degrees. Remove the $a$ full minors of the rectangle $(a^d)$. At each site the number of removed minors omitting it is its remaining degree, so we can absorb these minors up to sign into the arguments. Permutations act on the new arguments by permutation and a common sign. Averaging gives symmetry since $a$ is odd and $F$ alternates.

Use independent variables $u=(q_1-q_2)/2$ and $Q=(q_3,\ldots,q_a)$. The least degree of $P$ in $Q$ is $r$. In fact for $Y=(v_3,\ldots,v_a)$, $\Delta=\det(x,Y)$, $z=t_0x+\sum t_jY_j$, expansion gives
$$
           u=\Delta x+O(\epsilon),\qquad Q_j=-\epsilon\Delta t_jY_j.
$$
Taking all $t_j=1$ on $Y$ detects the least nonzero homogeneous piece by density. Thus $P$ has degree at most $2k$ along each variation of two entries by opposite vectors. On three first coordinates with fixed sum it has total degree at most $3k$. For degree $N>2k$ the top binary form has zeros of order at least $N-2k$ at the three pair directions, so $3(N-2k)\le N$.

Let $P_r$ be the piece of degree $r$ in $Q$. For $C$ the transverse matrix of $Y$, and $z'$ the transverse part of $z$, we get
$$
 H(Q)=(-1)^r P_r(e_1,Q),\qquad
 f(e_1,z;Y)=\det(C)^a H((t_jY_j)_j),\qquad t=C^{-1}z'.               \tag{3}
$$
This $H$ is nonzero since the highest row operations reduce a generic $x$ to $x_1e_1$. It is symmetric in $m$ slots, highest of transverse weight $\tau$, of first-coordinate degree $r-p\ge0$. Taking the coefficient of the $2k$th power of the first coordinate of $u$ in the three-slot bound leaves degree at most $k$ in any one remaining first coordinate.

Write $L$ for the greatest number of slots with positive first-coordinate exponent in a monomial of $H$, and $D_*$ for the greatest such exponent, both zero if $r=p$. Thus
$$
                         r-p\le L D_*,\qquad D_*\le k .                \tag{4}
$$

## 3. Isolating one receiver

Use the [free first coordinates](../all-orders/Proof.md#3-the-free-first-coordinates) in the [necessary equation](../fixed-order/Proof.md#2-the-polynomial-to-be-tested). Take $m+1$ columns $X_i=(c_i,U_i)$ with unrestricted $c_i$ and $\sum U_i=0$ in the transverse coordinates. We can use all $m$ transverse rows, first on the dense set of frames of rank $m$ in those rows. For each $i$ introduce fresh scalar variables $q_j$ for $j\ne i$, independent of the earlier cofactor notation. Put
$$
 T=1-\sum_{j\ne i}q_j,\quad A_j=w_jT-w_i+\sum_{l\ne i} q_l w_l,\quad
 K_i=\left[\prod_{j\ne i}q_j\right]T^{2k}
          H\big(((X_j+q_jX_i)A_j)_{j\ne i}\big).
$$
Then
$$
 \sum_i(\partial_{w_i}-\alpha(\xi+w_i)\partial_{w_i}^2)K_i=0,
                 \qquad \alpha=\frac{2k+2}{2(2k+1)} .                 \tag{5}
$$
Indeed deleting $i$ gives transverse determinant with sign $(-1)^i$ which cancels the deletion sign after the odd power $a$. The perturbation multiplies the determinant by $T$, and the coordinates of the transverse projection of $\sum_l(\xi+w_l)X_l$ become $A_j/T$. This derivation from (3) works for every transverse weight.

Assume $L>D_*$. At $c_i^L$ only receiver $i$ contributes in (5), since another receiver sees $i$ as a donor. First the coefficient of $\xi$, then the constant coefficient, forces the selected expression in $K_i$ to be independent of $w_i$.

Number the donors $1,\ldots,m$. Each occupied first coordinate must have sent one letter to $i$, since $q_j^2$ is discarded. Fix the remaining positive powers $c_j^{n_j-1}$ on a set $B$, with $n_j\ge2$. There were also single first letters on a set $S$ of size $L-|B|$ disjoint from $B$. Write $O$ for the complement of $B\cup S$ and $h=m-L=|O|$. Let $P_S(U)$ be the coefficient in $H$ of the original first powers on $B$ and $S$. Choose $B$ and the powers so that some $P_S$ is nonzero.

Introduce letters $x,y$ of two standard copies of $\mathbb C^m$ and one dual copy per row of $U$. Write $x_O=\prod_{o\in O}x_o$. Form the nonzero polynomial
$$
 G(x,y,U)=\sum_S x_O\prod_{j\in B}y_j^{n_j}\prod_{j\in S}y_j
                      P_S((U_j y_j)_j).                             \tag{6}
$$
Its degrees are $(h,r,p)$, its diagonal weights $x+y-U$ are $n_j$ on $B$ and one elsewhere, and it is symmetric under permutations outside $B$.

For an integer $M$ and $x$-degree $b'$ define
$$
 \begin{aligned}
 T_q&=1+q^t x,\\
 L_M(q)f&=T_q^M f\left(y-x(q^t y)/T_q,\ U+(U x)q^t\right),\\
 \mathcal T_M^{b'}(x^\beta f)&=
       \left.\partial_q^\beta L_M(q)f\right|_{q=0},\qquad
 E=\sum x_j\partial_{y_j}.
 \end{aligned}                                                       \tag{7}
$$
The derivatives include the factorials of repeated powers. Here $f$ has variables $y,U$ only.

Set $x=\mathbf1$, $y_j=w_j-w_i$ and replace $q$ by $-q$ in the remaining extraction for $K_i$. The variables on $B\cup S$ have already been used. Now $A_j=T_q y_j-q^t y$ and $U_j-q_j U_i=U_j+q_j\sum_l U_l$ with the sum over donors. Thus the selected coefficient equals $(-1)^h\prod_{j\in B}n_j$ times $\mathcal T_a^h G$ at $x=\mathbf1$. The parameter $-\partial_{w_i}$ acts there as $E$. All donor $U,y$ are independent. The operator preserves diagonal weights, directly from (7) by giving $q$ opposite weights to $x$. A fixed $y,U$ monomial therefore determines its $x$ monomial uniquely. Vanishing at $x=\mathbf1$ implies
$$
                              E\mathcal T_a^h G=0 .                   \tag{8}
$$

## 4. The substitution and its spectrum

We prove that (8) is impossible. Allow all polynomials with the structure of (6), keeping $B,n_j,L,h$ fixed, and choose a nonzero solution with smallest transverse degree. Continue to write $r,p$ for its degrees in $y,U$. We still have
$$
       1\le L\le r=L+\sum_{j\in B}(n_j-1)+p\le m,\qquad a=m+2 .
$$
The contractions $\Delta_b=\sum_i\partial_{y_i}\partial_{U_{bi}}$ commute with $E$ and with $\mathcal T$. Indeed the two substitutions in (7) are mutually dual, and the prefactor is independent of $y,U$. Each contraction preserves the form (6) by the diagonal weights, $x$ support and symmetry. Hence $\Delta_bG=0$ for every row.

Let $E_{ij}=y_i\partial_{y_j}-\sum_b U_{bj}\partial_{U_{bi}}$. Differentiating (7) gives
$$
 \partial_{q_i} L_M(q)f
   =L_{M-1}(q)\left(Mx_i-\sum_j x_j E_{ij}\right)f .                  \tag{9}
$$
The $x$ letters inside this expression are treated as constants. Apply (9) to $\partial_{y_i} f$ and sum on $i$. The term with $E_{ij}$ before substitution becomes $(r-1)E f-\sum_b(U_b x)\Delta_b f$. Since $L_{M-1}E f=E L_M f$, on our contracted kernel we have
$$
               \mathcal T_a^{h+1}(EG)=(a-r+1)E\mathcal T_a^h G=0.     \tag{10}
$$

In fact $EG\ne0$. Otherwise in each term of (6) the double powers $x_o^2$ show independence of every $y_o$ for $o\in O$, since the underlying $O$ is unique for each such monomial in $x$. By the weights there is then no $U_o$ either. If $B$ is nonempty, moving from any $j\in B$ is uniquely detected by the resulting $x$ monomial and is nonzero. If $B$ is empty, moving from $j\in S$ in a term with a $U$ letter at $j$ is detected by this letter, since every other contributing placement has $j\in O$. Thus there are no $U$ letters. Symmetry leaves a multiple of $\sum_O x_O\prod_{j\notin O} y_j$, on which $E$ is nonzero for $L\ge1$.

**Spectrum of (7).** Write $R$ for the representation on the prescribed $y,U$ degrees. On an irreducible summand of highest weight $\gamma$ in $R$, followed by a final type $\lambda'$ after tensoring with $\operatorname{Sym}^{b'}\mathbb C^m$, the scalar of $\mathcal T_M^{b'}$ is
$$
                 \prod_{i=1}^m\ \prod_{j=\gamma_i+1}^{\lambda'_i}
                                         (M-j+i).                   \tag{11}
$$
Weights may be negative. In particular the kernel contains only types with $\lambda'_1>M$.

Here are details for the order of the factors. Use $b'$ labelled standard copies before multiplying their letters by the symmetric quotient map $\pi_s$. Put $\Omega_{t,R}=\sum_{ij} E_{ji}^{(t)}E_{ij}^{R}$. Iterating (9) in order $t=1,\ldots,b'$ acts first by $M-\Omega_{1,R}$, then by $M-1-\Omega_{2,R}$, and so on, ending with $\pi_s$. Equivalently, use at stage $t$ the operator
$$
       M-\Omega_{t,R\otimes V^{(1)}\otimes\cdots\otimes V^{(t-1)}}
          =M-\Omega_{t,R}-\sum_{j<t}(j\,t)
$$
where $V^{(j)}$ denotes a standard copy for the site group. Indeed replace stages from last to first. Each indicated transposition commutes with the later replaced stages, and $\pi_s$ absorbs it.

On a step adding a box in row $i$, the interaction $\Omega$ has eigenvalue $j-i$ for its new column $j$. To see this, the quadratic Casimir $\sum E_{ij}E_{ji}$ acts on a highest weight $\nu$ by $\sum_i \nu_i(\nu_i+m+1-2i)$ by commuting the raising terms to the right. Subtract from the new eigenvalue the old one and that of the standard copy, and divide by two. Pieri applies to the rational weights by a common determinant twist, with the Casimir computed at the actual weights. Multiplying along the successive decompositions gives (11), independent of the path. Thus it descends through $\pi_s$.

## 5. A restriction on subsets

Put $K=h+1$, $b'=r-1$ and $e=r-L$. The polynomial $EG$ has $x,y$ degrees $K,b'$ with
$$
               K+b'=m+e,\qquad K\ge e+1,\qquad b'\ge e .
$$
By Pieri its $x,y$ part splits into types $(m+e-j,j)$ for $0\le j\le\min(K,b')$. Tensoring with the dual letters cannot increase the first entry of the highest weight, since all their weights are nonpositive. By (10) and (11) only
$$
                                 j\le e-3                             \tag{12}
$$
can occur. Indeed projections to the $x,y$ summands are equivariant, so a type with first entry greater than $m+2$ cannot project to a summand with $j>e-3$. If $e<3$ this already contradicts $EG\ne0$.

Each such $x,y$ summand is in the image of $E^{K-j}$ from $x$-degree $j$. For instance this operator on
$(x_1 y_2-x_2 y_1)^j y_1^{K+b'-2j}$ gives a nonzero highest vector of the required type. Fix a $U$ monomial with nonzero coefficient in $EG$. The diagonal weights fix each combined degree $d_i$ in $x_i,y_i$, with $\sum d_i=m+e$. We can take these multidegrees also in the preimages, since $E$ preserves them.

Polarize the $d_i$ occurrences at each site to $d_i$ distinct labels. The coefficient on a $K$-subset of labels chosen for $x$ is the coefficient at powers $\beta_i$ divided by $\prod_i\binom{d_i}{\beta_i}$, where $\beta_i$ counts the chosen labels at site $i$. Polarization commutes with $E$. Its $(K-j)$th power sums coefficients over $j$-subsets of the chosen set with a common factorial. Thus our function on $K$-subsets is a polynomial of degree at most $e-3$ in the membership indicators. But in $EG$ we have
$$
                         \sum_i(\beta_i-1)_+\le1                    \tag{13}
$$
on the support, since $G$ was squarefree in $x$. The following elementary argument rules this out.

**Subset lemma.** Divide finitely many labels into groups with total surplus $P=\sum_i(d_i-1)_+$. A nonzero function of degree at most $D$ on $k'$-subsets supported on sets meeting each group at most once must satisfy $D\ge P$ if $k'\ge D+2$. With one extra selection allowed as in (13), it must satisfy $D\ge P-1$ if $k'\ge D+4$.

First, if the function vanishes whenever a particular label is included, removing that label reduces the degree bound by one provided $k'>D$. On a set avoiding it, sum the zero values on replacing each member in turn by the label. In a multilinear representative, monomials using the label now have degree at most $D-1$. Each degree $D$ monomial avoiding it occurs $k'-D$ times. This eliminates the top degree, including the constant case.

For the first assertion, if any nonzero value meets a nonsingleton group, fix one such chosen member. Each other member of its group is now forbidden. Remove them successively, dropping the degree bound at every removal. The subset size fell by one and after the group is removed the margin $k'\ge D+2$ is restored or improved. The surplus fell by just the number of degree drops. Iterate. If no nonzero value meets any remaining nonsingleton group, all their members are forbidden and we can finish by removing them. This proves the first assertion. For the second, if a nonzero value has a double selection, fix both labels. Remove the $d_i-2$ remaining forbidden labels in their group and apply the first assertion to the rest. Otherwise apply the first assertion directly.

Here $P\ge e$, $D=e-3$ and $K\ge D+4$. This contradicts (13) and proves
$$
                                  L\le D_*\le k.                       \tag{14}
$$

## 6. When the products of moments are independent

A moment $[X^\beta w^j]$ is the sum of that monomial over the $d$ frame sites. On a list of $d$ unrestricted sites all distinct products of at most $d$ nonconstant moments are independent. Each has a distinct orbit sum of maximal length in its expansion, with the other terms using fewer sites. The analogous statement applies on the $m$ input sites, where degree $r\le m$ suffices. We omit sums of constants, replacing them by the number of sites.

We want the formal equation in products of moments obtained from (5) by dropping every term containing a pure linear vector sum $[X_l]$ in any coordinate $l$. First keep $[c]$ and all transverse sums. For the first moments of $H$ one can use the exact identity
$$
       \sum_{j\ne i}(X_j+q_j X_i)A_j
             =T[Xw]-\left(w_i-\sum_{j\ne i}q_jw_j\right)[X].
$$
Keep $[X]$ as a separate factor. For higher moments expand distinctness of indices by the cycle formula in [the transfer calculation](Transfers.md#2-coefficients). The total degree in $w$ after differentiation and the prefactor is at most $r-1$. If $r\le(a-1)/2$, the total degree is at most $2r-1\le d$, so all products are within the independence range.

There is a second range. If $k\ge q_*+1$, use (14). Each input monomial has at most $k$ sites with a first coordinate. In expressing its orbit sum by products of power sums, indices may merge, so at most $k$ factors use that coordinate. In the output at most $k+1$ factors use $c$, since only the common receiver can be added. At most $r-1$ further factors use $w$. Impose the transverse zero sums by replacing each transverse row by that row minus its mean, keeping the first-coordinate row free. This cannot increase the number of factors involving $c$ or the scalar degree.

Count the remaining nonconstant factors, which involve transverse coordinates alone. Before evaluating on the $d$ sites, the expansion into formal moments and the substitution of the means are equivariant for the transverse group. The result is still highest of weight $\tau$ or zero. Grade the polynomial ring of formal moments by the number $v$ of pure linear transverse moments, a grading preserved by this group. A nonzero component of degree $v$ belongs to a tensor product of $\operatorname{Sym}^v$ on the transverse letters with a polynomial representation, because all those linear sums form a single vector. Pieri gives $v\le\tau_1$. Every other pure transverse factor uses at least two letters. Thus their total number, including the linear ones, is at most $v+\lfloor(p-v)/2\rfloor\le q_*$. The length is at most
$$
                           k+r+q_*\le r+2k-1=d .
$$
In the first range the same centering substitution preserves the bound by total degree. Consequently the centered expression is formally zero by independence on unrestricted lists. Dropping the terms containing linear transverse sums now recovers the original formal expression with these sums set to zero. We can also set $[c]=0$ in this formal identity. This last specialization is made only after establishing independence.

In either range $k\ge2$. Indeed in the second range $k=1$ would give $p=0$ and $r\le1$ by (4) and (14). For the transfer calculation, the number $J$ of higher input moments satisfies $J\le r/2$ in the first range and $J\le k+\lfloor p/2\rfloor$ in the second, since any higher moment without $c$ uses at least two transverse letters. Thus $J+r-1\le m$ in both ranges. The [recovery lemma](Transfers.md#1-recovery-lemma) now forces $H=0$ in either range, a contradiction. With (4) and (14) this proves (1). $\square$

## 7. A multiplicity consequence

For any odd $r\ge3$ with $a\ge 2r+3$ and any $\rho\vdash r$, put $\mu=(a^d)+(a-r,\rho)$. The [two distinguished slots construction](../maximal-moments/Proof.md#6-the-small-transfers-and-two-distinguished-slots) realizes all leading polynomials at order $r$. Its dimension formula and Theorem 1 give
$$
          \operatorname{rank}\mathcal L[\mu]\ \ge\
               [s_\rho]\sum_{\eta\vdash r}\prod_{i\ge1}h_{m_i(\eta)}[h_i] ,
$$
where $m_i(\eta)$ is the multiplicity of $i$. Indeed no element in the kernel can have this leading order, so the quotient by order at least $r+2$ contributes its full dimension. This conclusion has no restriction on $\rho_1$.

For numerical examples of (2), the [centered source model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) gives, with $l=\ell(\sigma)$ and $\delta=(l-1,\ldots,0)$,
$$
  S=[x^{\sigma+\delta}]\ \det(x_i^{l-j})_{i,j=1}^l
                \prod_{\beta\in\mathbb N^l,\ 2\le|\beta|\le a}
                              (1-x^\beta)^{-1}.
$$
Indeed through degree $a$ all products of power sums on $a$ sites are independent and centering removes the linear sums. Multiplying the character by the alternant extracts the indicated Schur coefficient. These [integer counts](ranks.txt) give the following examples of ranks asserted by (2).

| $a$ | $\sigma$ | $p+q_*(q_*+2)$ | $S$ |
|---:|---|---:|---:|
| 19 | $(16,3)$ | 18 | 560 |
| 29 | $(25,4)$ | 28 | 15,908 |
| 75 | $(65,5,5)$ | 73 | 19,474,039,829 |
| 131 | $(121,10)$ | 130 | 31,822,883,075,346 |

The computation counts the source. The conclusion about the lift comes from the argument above.
