# The adjacent transfer at even width with one short row

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Statement

Work over $\mathbb C$. Let $b=a+1\ge4$ be even. Write $X_i$ for a vector slot in $V^*$, $E_{ij}=X_i\cdot\partial_{X_j}$, and $F_{\widehat u}$ for a symmetric input $F$ evaluated on the $a$ labels other than $u$. Define
$$
     M_u F=\left(\prod_{j\ne u}E_{uj}\right)F_{\widehat u},\qquad
     M=\sum_u M_u,\qquad
     N=\sum_u\sum_{j\ne u}E_{uj}E_{ju}M_u .
$$
Both maps go from $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$ and commute with $\mathrm{GL}(V)$. The sum $M$ is $b$ times the averaged one-letter transfer. The map $N$ exchanges a letter before the sum over receivers.

**Theorem (proposed).** Among the types $\lambda\vdash ab$ with $\lambda_{a-1}\ge b$, the kernel of $M$ consists of one copy of each of the following types that fits in $V$.

* For every even $b\ge4$, the type $(2b,b^{a-2},0)$.
* Only at $b=6$, the additional type $(8,8,8,6,0)$.

On the sum of all source components with $\lambda_{a-1}\ge b$, the pencil $M+\tau N$ is injective for every transcendental $\tau$. For a fixed $b$ at most finitely many parameters fail.

The [ordinary multiplicity comparison](../one-deficit/Comparison.md) in this range was already established in the project. Here we classify the losses of a particular transfer and obtain a single explicit family of maps realizing the comparison. These operators differ from the canonical Foulkes–Howe map.

By Pieri a source type has at most $a$ rows. Pad with zeros as needed. The [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) treats $\lambda_a\ge2$. Thus write
$$
     \lambda=(b+\sigma_1,\ldots,b+\sigma_{a-1},\epsilon),
             \qquad |\sigma|=b-\epsilon,\quad \epsilon=0,1 .
$$
Sections 2–7 treat $\epsilon=0$. The key observation is that differentiating by $b$ minors leaves precisely the omitted degrees at the old positions. Perfect matchings of the active positions then give a necessary identity for the largest support. Sections 8–11 treat $\epsilon=1$ by replacing one bracket with a mark, extending the [marked plane calculation](../marked-plane/Proof.md) to an unrestricted added partition $\sigma$. Section 12 deals with the pencil.

## 2. Coefficients and harmonicity

Let $F$ be a nonzero highest vector in the kernel, symmetric on its $a$ old slots, of degree $b$ on each. Only the first $a-1$ letter coordinates occur. Use $[i]$ to denote the signed determinant differential on those rows omitting $i$, signed by listing $i$ first and then all other labels in order. For every list $\nu$ of $a$ nonnegative entries of total $b$ put
$$
                          H_\nu=\prod_i[i]^{\nu_i} F.
$$
There is a nonzero $H_\nu$ by the initial-minor argument at $\lambda_{a-1}\ge b$. Indeed $F$ is in the span of products of initial-row minors with at least $b$ factors of height $a-1$. If all these differentiations killed it, factorial adjunction would make it orthogonal to that span. The degrees of $H_\nu$ are exactly $\nu_i$ since the order is $b$. Each $H_\nu$ is highest of type $\sigma$ by determinant covariance. Relabeling slots simply relabels the entries and variables because $b$ is even. Thus zero entries stand for unused positions, and we may regard a coefficient as a polynomial on any list of at most $a$ positive entries, with arbitrary distinct labels. If more than $a$ labels are used we assign the formal value zero.

For every list $\delta$ of total $b-1$ on exactly $a$ old positions (including zeros) we have the vector identity
$$
                       \sum_j\partial_{X_j}H_{\delta+\mathbf e_j}=0.    \tag{1}
$$
This follows from the formal cofactor identity $\sum_j\partial_{X_j}[j]=0$ after applying the remaining bracket factors. This identity is essential for the averaging below.

Let $s$ be the largest support of any nonzero $H_\nu$. If a coefficient with this support is fully symmetric in all $b$ **letter** positions after polarization, it belongs to $\operatorname{Sym}^b V$. The only possible highest type is then $\sigma=(b)$. This symmetry of individual letters is stronger than the given symmetry of equally sized slots.

## 3. The graph rule

On the $b$ output labels prescribe a list of nonnegative integers $d_i$ of sum $b$. Use a binary bracket graph $P$ of $b$ factors, of degree $d_i+1$ at each label. In this paragraph binary test brackets are
$$
                      [i,j]=z_i x_j-x_i z_j,
$$
where $z$ is the physical color and $x$ the ordinary old scalar. For a chosen receiver $u$, take the pure color there, and use at most one mark $z_j$ at every other position. Each bracket contributes one mark. If the unmarked old positions are $B$, necessarily $|B|=d_u$. The old profile is
$$
              \nu_j=d_j+\mathbf1_{j\in B},\qquad j\ne u .
$$
The transfer equation for $M(F)=0$ is the sum over $u,B$ of the corresponding polynomial coefficients of $P$ times
$$
                    (-1)^{d_u+1}\prod_{j\in B} E_{uj} H_\nu.            \tag{2}
$$
Here the coefficient means the ordinary scalar after setting the old $x_j=1$. This is the signed complementary coefficient rule [fixed-centers (15)](../fixed-centers/Proof.md) at $K=b$ even and rank one. In particular there is no factorial for a demanded mark on a repeated label beyond the coefficient in the binary bracket expansion. Every step is ordinary differentiation on the already selected old polynomial. Section 9 gives a derivation applying to both tests, with or without the extra mark.

When the number of positive $d_i$ is $s+1$, a term can survive only if the receiver is one of these positive positions and every label with $d_i=0$ is marked. Indeed the old support already contains all positive positions except possibly the receiver.

## 4. Even support and the averaged equation

Suppose $s$ is even. Take any list $d$ of support $s$. Write $J$ for the positive positions, $e=b-s$, $q=\#\{d_i\ge2\}$, and $h_2=\#\{d_i=2\}$. Give each $i\in J$ its own $d_i-1$ leaf labels among the $e$ zero positions, using brackets $[i,l]$. Pair the labels of $J$ in an arbitrary perfect matching, using $[i,j]^2$ at each pair. This is an admissible graph.

Write $H=H_d$ on the active positions. Define the following polynomials in the same arguments as $H$.

* $V_i$ replaces part $d_i$ by $d_i$ singleton labels and evaluates their arguments all at $X_i$.
* For $d_i\ge2$, $W_i$ replaces that part by one double and $d_i-2$ singletons, evaluated at $X_i$. In particular $W_i=H$ for $d_i=2$. Put $W_i=0$ when $d_i=1$.
* $U_{ij}$ deletes $i$, raises $d_j$ by one, inserts $d_i-1$ singletons evaluated at $X_i$, and applies $X_i\cdot\partial_{X_j}$ to the part at $j$.

These conventions include $V_i=H$ for $d_i=1$. By the support maximum $V_i=0$ for $d_i\ge2$ and $W_i=0$ for $d_i\ge3$. To apply (1) for fixed $i$, take the remaining parts unchanged and replace $i$ by $d_i-1$ singleton positions. This uses $s+d_i-2\le b-1$ positions. Evaluate those singletons at $X_i$ and contract (1) with $X_i$. The $d_i-1$ singleton choices give $2W_i$ each by differentiation of degree two, and the $e-d_i+1$ unused positions give $V_i$ each. Hence
$$
           \sum_{j\ne i} U_{ij}=-2(d_i-1)W_i-(e-d_i+1)V_i.                \tag{3}
$$
The index $j$ in such sums runs over $J$.

An untouched pair with leaf satellites has all its positions marked and contributes scalar $-2(-1)^{d_i+d_j-2}$. Divide the graph equation by the product of these untouched scalars. Every leaf receiver gives $-H$, since its mark is the same as in the untouched coefficient and the sign in (2) is negative. A receiver $i$ in a pair with $j$ forces all its own leaves unmarked. If $j$ is unmarked its leaves are all marked, and the contribution is $-U_{ij}/2$. If $j$ is marked then one of its leaves is unmarked, giving $V_i/2$ per choice. Indeed in the first case the raw scalar is $(-1)^{d_j-1}$ before the sign $(-1)^{d_i+1}$ in (2), while in the second case one leaf bracket reverses its sign. An unmarked singleton donates by substitution of $X_i$, exactly as in the definitions above.

Multiply by $-2$ and average over all perfect matchings. Each possible partner occurs with probability $1/(s-1)$. This gives
$$
            2e(s-1)H+\sum_i\sum_{j\ne i}
                        (U_{ij}-(d_j-1)V_i)=0 .
$$
Substituting (3) gives
$$
                e(s-1)H=\sum_i\big((d_i-1)W_i+(e-d_i+1)V_i\big).
$$
Using maximality on the right, a nonzero $H$ requires
$$
                            (q-1)e=h_2.                                 \tag{4}
$$
Here $e\ge q\ge1$ as the old support is at most $b-1$. If $q\ge3$, the left side exceeds $q$. If $q=2$, both parts must be doubles and $e=2$. If $q=1$, the only repeat must have odd degree $d=e+1\ge3$, since $b$ and $s$ are even.

## 5. Odd maximal support is impossible

Now suppose $s$ is odd. Take an arbitrary positive list $d$ of length $n=s+1$ and total $b$. Call its entries at least two heavy, and let $r$ be their number and $m=n-r$ the number of singletons. For each singleton $i$ put
$$
                     Y_{ij}=E_{ij}H_{d-\mathbf e_i+\mathbf e_j}
                        \qquad (j\ne i),
$$
where deleting the zero at $i$ is understood. Put $Y_{ij}=0$ if $i$ is heavy. For a singleton $i$, apply (1) to the list with $i$ removed, contracting with $X_i$. Every unused position yields support $n>s$ and hence zero. Therefore
$$
                         \sum_{j\ne i}Y_{ij}=0.                           \tag{5}
$$
If $i,j$ are singletons, $Y_{ij}=Y_{ji}$ by polarization of the same quadratic argument.

Use the paired graph of Section 4 on the even number $n$ of positive positions. All zero positions must be marked, by Section 3, so a receiver with its own leaves is impossible. A singleton receiver $i$ paired with $j$ leaves $j$ unmarked. By the same scalars as in Section 4 every perfect matching $\mathcal P$ therefore satisfies
$$
                     \sum_{\{i,j\}\in\mathcal P}(Y_{ij}+Y_{ji})=0.      \tag{6}
$$

If $n=2$, every singleton row is zero by (5), enough to kill the sole possible old support-one profile by taking $d=(1,b-1)$. For even $n\ge4$, comparing matchings on four labels shows that the symmetric array in (6) has the form
$$
                   Y_{ij}+Y_{ji}=c_i+c_j,\qquad \sum_i c_i=0.             \tag{7}
$$
Indeed for $S_{ij}=Y_{ij}+Y_{ji}$ all pairings on a four-set give the same two-edge sum, so $(S_{ij}+S_{ik}-S_{jk})/2$ is independent of distinct $j,k\ne i$ and gives $c_i$. The sum condition follows from (6). These statements hold in the vector space of polynomials on the indicated arguments.

Suppose $r\ge2$. At two heavy indices $h,k$ we have $c_h+c_k=0$, so the sum over heavy indices is zero, and every heavy $c_h$ vanishes if $r\ge3$. For a singleton $i$, summing its row in (5) and using (7) gives
$$
                  \left((m-2)/2+r\right)c_i=0,
$$
since both groups sum to zero. Hence $c_i=0$. In particular $Y_{ij}=0$ on singleton pairs and every $Y_{ij}=0$ when $r\ge3$.

To use these consequences, take an old profile of support $s$ and split a part $d\ge2$ into $1,d-1$ to form the new list. The corresponding $Y$ at the new singleton and the other piece is an injective polarization of the old coefficient. If the old profile has at least three repeats, splitting a double leaves at least two heavy entries and gives a singleton pair, while if no double is present, any split leaves at least three heavy entries. Thus all such coefficients vanish.

### 5.1. Exactly two repeats

Write their degrees as $p,q\ge2$ with $p+q=b-s+2$ odd. One is at least three. Consider each list with two heavy entries $p-1,q$ for $p\ge3$ and $m=s-1$ singletons. Here $s\ge3$, so $m\ge2$. Denote the two heavy positions by $h,k$. For every singleton $i$ equation (7) gives
$$
                         Y_{ih}=c_h=-c_k=-Y_{ik}.                        \tag{8}
$$
The polarized tensor of $c_h$ is symmetric in the $p-1$ letters at $h$ together with the letter at $i$ by the first equality. Since this holds for each $i$, it is symmetric in the union of $h$ and all singletons. The last equality proves symmetry in the union of $k$ and all singletons. These two sets overlap, so the tensor is fully symmetric.

Now write $T_{p,q}(X)$ for the old coefficient with repeats $p,q$, evaluated at a common argument $X$ in every position. By (8),
$$
                    pT_{p,q}+(q+1)T_{p-1,q+1}=0,\qquad p\ge3.
$$
But $T_{p,q}=T_{q,p}$ by relabeling. Iterating the recurrence between $(b-s,2)$ and $(2,b-s)$ takes an odd number of steps since $p+q$ is odd, and every ratio is negative. Thus every $T_{p,q}=0$. By full symmetry the diagonal determines each polynomial in (8), so the corresponding $Y_{ih}$ vanishes. This kills every profile with two repeats by splitting a repeat of size at least three.

### 5.2. One repeat

If the only repeat is a double, split it into two singletons. All $Y_{ij}$ are symmetric and (5), (7) give $(n-2)c_i/2=0$. If the repeat is larger, splitting off a singleton leaves one heavy index. Every $Y_{ij}$ on two singletons now comes from an old coefficient with two repeats, already zero. Equation (5) kills the remaining entry in each singleton row. In either case the putative coefficient vanishes. This excludes odd $s$.

## 6. The top even profiles

Return to even $s$. We first finish the argument for $b\ge8$ and then return to the two smaller widths. By Section 4 an old profile at the maximum can only have one odd repeat $d\ge3$ or exactly two doubles. If $d\ge5$, take the new positive list on $s+1$ vertices with one heavy position $h$ of degree $d-1$ and $s$ singletons. Select two different singletons $i,j$. Use
$$
            [h,j]^2 [h,i][i,t]\prod_{l=1}^{d-3}[h,t_l]                 \tag{9}
$$
on these three positions and fresh zero positions, pairing all other singletons by squared brackets. The degrees of the binary test are one more than the listed entries, including the zeros. By Section 3 all the leaves are marked and neither $h$ nor $i$ can receive. A receiver in a remaining pair leaves an old profile with repeats $d-1,2$, impossible by (4). The receiver $j$ leaves $h$ or $i$ unmarked. With $i$ unmarked one obtains the same impossible repeat pattern, so only the term with $h$ unmarked remains. It is a nonzero scalar times the polarization $E_{jh}$ of the old profile having the lone repeat $d$. Thus that profile is impossible as well.

Consequently $s=b-2$. Use the new list of positive parts $\{2,1^{b-2}\}$, with heavy label $h$ and singleton set $S$ of size $b-2\ge6$. For any $i\ne j$ in $S$ define
$$
 \begin{aligned}
       A_j&=E_{jh} H_{\text{triple at }h,\ \text{singles on } S\setminus\{j\}},\\
       B_{ij}&=E_{ij} H_{\text{doubles at }h,j,\ \text{singles on }S\setminus\{i,j\}},\\
       C_{ij}&=E_{hi}E_{hj}
                   H_{\text{doubles at }i,j,\ \text{singles on }S\setminus\{i,j\}} .
 \end{aligned}
$$
The slots missing from each coefficient begin empty. We have $B_{ij}=B_{ji}$ and $C_{ij}=C_{ji}$. Applying (1) with the position $i$ removed as in (5) gives
$$
                            A_i+\sum_{j\ne i} B_{ij}=0.                   \tag{10}
$$

Take (9) at $d=3$, with $t$ the sole zero label, and pair the other singletons $S\setminus\{i,j\}$ by an arbitrary perfect matching $\mathcal P$. After division by the common factor $(-2)^{|\mathcal P|}$ the graph equation is
$$
                    A_j-B_{ij}+C_{ij}
                              +2\sum_{\{k,l\}\in\mathcal P}B_{kl}=0.      \tag{11}
$$
Indeed $t$ must be marked, so $i$ cannot receive. At receiver $j$ the unmarked choices $h,i$ have signs $+,-$ respectively. At $h$ both $i,j$ are unmarked and the raw minus from $[i,t]$ is canceled by the minus in (2). These give the first three terms. An untouched triple block has all-marked scalar $-2$, as does each untouched ordinary pair, giving the last terms.

Exchanging $i,j$ in the graph and subtracting proves $A_i=A_j$ as polynomials. The polarization argument of Section 5.1 makes the triple coefficient fully symmetric in all letters. To see this explicitly, the common polynomial is symmetric on the letters at $h$ and any singleton $j$, since $A_j$ splits the triple. These symmetries generate all permutations. Identifying the split letters recovers the original triple coefficient up to a nonzero scalar.

Similarly (11) implies the equality of the three pairing sums of $B$ on any four-set in $S$, by choosing $i,j$ outside that four-set. Thus $B_{kl}=c_k+c_l$ by the same four-set argument as above. Its row sums are constant by (10), whence every $c_k$ is the same. The common polynomial $B_{ij}$ after polarization is therefore symmetric in **all** the singleton letters on $S$, since it is symmetric in any selected pair of them. Identifying two of them recovers the original two-double coefficient up to scalar. That coefficient is consequently symmetric on all letters except possibly the two at $h$. Relabeling the two doubles gives the same statement with the other double excepted. There are other letters common to the two symmetry sets, so the original two-double coefficient is fully symmetric.

At least one coefficient at the maximum support is nonzero. We have proved full letter symmetry for both possibilities. Therefore $\sigma=(b)$, proving the claim.

## 7. Sharp multiplicity and the small widths

In fact for $b\ge8$ the map from a kernel vector to the common $A_i$ is injective. For if all $A_i=0$, (10) and the constancy of $B_{ij}$ give $B_{ij}=0$, contradicting the proved maximal support $b-2$ for a nonzero vector. In particular this gives multiplicity at most one in the kernel even for $\sigma=(b)$, without needing the planar kernel computation. It is attained by the [cofactor vector](../adjacent-kernel/Proof.md) $\sum_i x_i^b D_i^b$, where $x_i$ is the first coordinate and $D_i$ the maximal minor omitting $i$ on the first $a-1$ rows. This also recovers the [planar kernel calculation](../planar-kernel/Proof.md).

Everything up to and including the conclusion on $A_j$ in Section 6 works also for $b=4,6$, with $|S|=b-2$. For $b=4$, (10) already determines the sole $B_{ij}$, so the same conclusion holds.

### 7.1. The additional possibility at $b=6$

Here $|S|=4$. Consider any kernel highest vector for which the common $A_i$ is zero. Equation (10) says the edge array $B$ on the four labels has all row sums zero. Adding the rows at two vertices and subtracting those at the other two shows equality on opposite edges.

Polarize the old two-double coefficient to a tensor $T$ with six arguments grouped in three pairs. The first two pairs correspond to the doubles and the third pair to the two singletons. It is symmetric within pairs and in the first two pairs by old slot symmetry. The values of $B_{ij}$ are twice the evaluations $T(x,x;v_i,v_j;v_k,v_l)$ at a complementary pair $k,l$. Equality on opposite edges therefore gives symmetry in the last two pairs as well. By (10),
$$
                           T(x,x;y,y;y,y)=0.
$$
Polarizing in $y$ gives $T(x,x;y,y;y,z)=0$. Hence $T(x,x;y,y;z,z)$ is unchanged by adding a multiple of $y$ to $z$. By symmetry of pairs the same holds for any two of the three column arguments. Scaling an argument scales the result quadratically, so the polynomial transforms as the square of the determinant under changes of the three columns. By matrix Cauchy its highest type, if nonzero, can only be $(2,2,2)$. Here the triple coefficient is zero, so a nonzero kernel vector requires this two-double coefficient to be nonzero. The only extra possibility is therefore $\lambda=(8,8,8,6,0)$.

### 7.2. An exact check of the extra copy

The [centered source description](../one-deficit/Comparison.md) shows this type has multiplicity at most one. Indeed degree six symmetric polynomials on centered vectors are generated by polarized power sums of degrees at least two. To see a type of height three requires at least three factors by Pieri, so only the product of three quadratics is possible. In $\operatorname{Sym}^3(\operatorname{Sym}^2\mathbb C^3)$ the highest type $(2,2,2)$ has multiplicity one, since its polarization on three vector columns transforms by determinant squared.

For five old columns let $D_i$ denote the four-row determinant omitting position $i$ and let $X_T^{(3)}$ denote the first three rows of a triple of columns. Use
$$
             F_*=\sum_{|T|=3}
                   \left(\det X_T^{(3)}\prod_{i\in T}D_i\right)^2.
$$
It has the indicated highest weight and every old degree is six. We obtain
$$
                       MF_*=0,\qquad NF_*\ne0.
$$
Here is the [integer certificate](six.py) and its [output](six.txt). The full test for $M$ is by interpolation. On a dense open set, use row operations in the first three rows to make their first three columns the identity, and clear the last row in these columns by adding multiples of the first three rows. Normalize the last entries of the remaining three columns to one by column scaling. Every operation changes the value by a nonzero scalar, by the row character of the formula and separate homogeneity in the columns. The matrix is now
$$
                    \begin{pmatrix}I_3&Y\\0&1\ \ 1\ \ 1\end{pmatrix}.
$$
Each of the three rows of $Y$ occurs in homogeneous degree $8-5=3$, because the corresponding identity column uses degree five. It suffices to test each row at $(p,q,1)$ with nonnegative integers $p+q\le3$. These ten evaluations determine a homogeneous ternary cubic, by dehomogenization and the triangular basis $\binom{x}{i}\binom{y}{j}$ for $i+j\le3$. The program obtains zero on all $10^3$ tests.

For $N$ take the six columns
$$
             e_1,e_2,e_3,(-1,0,-1,1),(-1,1,-2,1),(2,1,-1,1).
$$
The unnormalized sum is $139968$. The computation for each $M_u$ uses simultaneous substitutions $X_i\mapsto X_i+t_i X_u$ on old columns, extracting each $t_i$ once. Every determinant has only a constant and first derivatives in these variables by repeated columns. For the exchange at $j$ make the substitutions
$$
       X'_j=X_j+r X_u,\qquad X'_u=X_u+s(X_j+rX_u)
$$
before evaluating $M_u$, and extract $rs$. The program also extracts this last coefficient independently by ordinary numerical substitutions using the centered differentiation rule with numerators $(-1,9,-45,45,-9,1)$ at $(-3,-2,-1,1,2,3)$ and denominator $60$. This is exact since the degree in $s$ is at most five and, after extracting $s$, the degree in $r$ is at most six. Both methods agree separately at every receiver.

Thus at $b=6$ there is exactly one extra kernel copy. In this type the entire source is killed, so $NF_*$ is outside the image of $M$. As a separate check, the [Weyl character computation](dimensions.py) gives multiplicities $1$ on both sides. It counts multisets of monomials in four variables and extracts the indicated highest weight by the Weyl denominator.

## 8. One mark and the cofactor identity

We now take $\epsilon=1$. Suppose $F$ is a nonzero highest vector of this type in the kernel of $M$. We may work with the first $a$ letters. Put $t=b-1=a$. On the old slots use $\Delta$ for the full determinant differential on all $a$ rows, and $[j]$ for the differential on the first $a-1$ rows omitting $j$, with sign given by listing $j$ first. For any nonnegative list of total $t$ put
$$
                      H_\nu=\Delta\prod_j[j]^{\nu_j} F.
$$
At least one such polynomial is nonzero. By the standard initial-minor description, $F$ lies in the span of products containing one full determinant and at least $b-1$ determinants on the first $a-1$ rows, with the remaining factors on smaller initial row sets. If all the indicated operators killed $F$, factorial adjunction would give $\langle F,F\rangle=0$.

Each $H_\nu$ has the indicated slot degrees $\nu_j$, has no letter in row $a$, and is unchanged under simultaneous relabeling of its entries and slots since the $b$ determinants give even total sign. Positions of degree zero can be ignored. For every list $\delta$ of total $t-1$ on $a$ labels, the signed cofactor identity gives
$$
                 \sum_j\partial_{X_j} H_{\delta+\mathbf e_j}=0 .       \tag{12}
$$
Indeed this is the identity $\sum_j\partial_{X_j}[j]=0$ on the first $a-1$ rows after applying the remaining factors. Row $a$ is automatic.

Choose a list with $H=H_d\ne0$ and maximum support size $s$. Put $J=\{i:d_i>0\}$ and
$$
     e=t-s,\qquad q=\#\{i:d_i\ge2\},\qquad h_2=\#\{i:d_i=2\}.
$$
We keep the same list on $b$ labels by adjoining one extra zero. Thus there are $e+1$ inactive positions.

For $i\in J$ let $V_i$ be the polynomial obtained from the profile with part $d_i$ replaced by $d_i$ singletons, all evaluated at $X_i$. For $d_i\ge2$ let $W_i$ use instead a double and $d_i-2$ singletons, all evaluated at $X_i$. Set $W_i=0$ for $d_i=1$. For distinct $i,j\in J$, form $U_{ij}$ by deleting $i$, increasing $d_j$ by one, adding $d_i-1$ singletons at $X_i$, and applying $E_{ij}$ to the resulting polynomial. All these profile sizes are at most $a$. Maximality implies
$$
       V_i=\mathbf1_{d_i=1}H,\qquad W_i=\mathbf1_{d_i=2}H.              \tag{13}
$$

In (12) replace part $d_i$ by $d_i-1$ singletons, retaining all other parts, and complete by zeros. Contract with $X_i$ and evaluate the new singleton variables at $X_i$. There are $t-s-d_i+2=e-d_i+2$ zero positions. Hence
$$
       \sum_{j\in J\setminus\{i\}} U_{ij}
       = -2(d_i-1)W_i-(e-d_i+2)V_i .                                  \tag{14}
$$

## 9. The marked graph rule

Use $t$ bracket factors and a single mark
$$
                  P=z_m\prod_{ij\in G}(z_i x_j-x_i z_j)
$$
of total degree $d_i+1$ in label $i$. The coordinates $z_i,x_i$ are formal scalar coordinates. For each receiver $u$, take pure $z_u$ there and at most one $z_j$ at each old position. Write $B$ for the set of old positions having no $z$. Thus $|B|=d_u$. Denote the coefficient in $P$ by $c(u,B)$. Then
$$
        0=\sum_{u,B}(-1)^{d_u+1}c(u,B)
                  \left(\prod_{j\in B} E_{uj}\right)H_{\nu},
       \qquad \nu_j=d_j+\mathbf1_{j\in B}\quad(j\ne u).                \tag{15}
$$

Indeed apply to $MF$ the signed complementary differential for each bracket, omitting $i,j$ in that order on the first $a-1$ rows, and for the mark omit $m$ on the first $a$ rows. This last differential is the one change from [the complementary rule](../fixed-centers/Proof.md#71-the-coefficient-rule).

To check (15), test on products of powers of linear forms, which span before symmetrizing. Each original donation creates a linear factor at the receiver. Whenever a determinant differentiates that receiver, it must consume the factor donated by one of its omitted labels, since otherwise a column repeats. This donor provides the $z$ in that determinant and cannot be used twice. If the determinant omits $u$, that position already provides its $z$. In a binary bracket, the remaining omitted index provides $x$ and thus the old omission. For the mark there is no remaining omission, giving the full old determinant $\Delta$. In particular a mark at an old position forces it to donate to this determinant.

Ordering the $z$-position first among the omissions gives the sign in $P$. Moving the receiver to the front of the full label list contributes the same sign in each of the $b$ determinants, hence no net sign. A determinant differentiating the receiver requires one additional interchange with the chosen donor. There are $b-(d_u+1)$ such interchanges in all. The argument without the mark uses $b$ binary brackets and gives (2) in just the same way. Evenness of $b$ gives the stated sign. The product rule gives one term per assignment, and all factorials agree. In fact the donor $j$ has total differentiation count $b-d_j$ on either side, yielding the same falling factorial on a power. The donors in $B$ still have their transfers to perform, as in (15).

## 10. Contributions of a pair

Each ordinary pair $i,j\in J$ uses the factor
$$
               [i,j]^2\prod_{\ell\in L_i}[i,\ell]
                          \prod_{\ell\in L_j}[j,\ell],
         \qquad [i,j]=z_i x_j-x_i z_j.
$$
Here $L_i,L_j$ are disjoint sets of $d_i-1,d_j-1$ inactive labels, called leaves. No leaves are shared. All our blocks have as many $z$ letters as labels. Thus a block not containing $u$ has every position marked. The all-marked scalar of this pair is $-2(-1)^{d_i+d_j-2}$. Divide (15) by the product of all all-marked scalars.

Any inactive receiver contributes $-H$, since the all-marked pattern already uses pure $z$ there. When $i$ is the receiver its own leaves are unmarked. An unmarked $j$ gives $-U_{ij}/2$ after division, because the raw coefficient is $(-1)^{d_j-1}$ and (15) supplies $(-1)^{d_i+1}$. A marked $j$ uses its mark on exactly one of its $d_j-1$ leaf edges and thus leaves that leaf unmarked. This reverses the preceding scalar sign and gives $V_i/2$ for each choice. A donation from an old singleton is simply evaluation at the receiver. Thus after further multiplication by $-2$ the contribution for receiver $i$ paired with $j$ is
$$
                           U_{ij}-(d_j-1)V_i .                          \tag{16}
$$

## 11. The two parities of the support

If $s$ is even, use one **isolated** inactive mark $z_m$ and pair all active labels. This uses $e$ leaves in addition to the mark. Average over all pairings. Each possible partner occurs with probability $1/(s-1)$. The equation after multiplying by $s-1$ is
$$
       2(e+1)(s-1)H+\sum_{i\ne j\in J}\bigl(U_{ij}-(d_j-1)V_i\bigr)=0 .
$$
By (13)–(14) and $H\ne0$ this says
$$
                        2(e+1)(s-1)=2h_2+(2e+1)(s-q).
$$
Equivalently $s-1+(2e+1)(q-1)=2h_2$. Since $t$ is odd, $e$ is odd and $q\ge1$. For $q=1$ the left side is odd. For $q\ge2$ the left side exceeds $2q$, using $e\ge q$. Both alternatives are impossible.

If $s$ is odd, choose one active $m$ for the block
$$
                           z_m\prod_{\ell\in L_m}[m,\ell],
                              \qquad |L_m|=d_m.
$$
Pair every other active label, using all $e+1$ leaves in total. The marked block has all-marked scalar $(-1)^{d_m}$. A receiver at $m$ gives $-V_m$ after division and thus $2V_m$ after the further multiplication by $-2$.

Average over the choice of $m$ and all pairings of the other positions. Each oriented pair appears with probability $1/s$, and each active mark with probability $1/s$. For $s=1$ there are no pairs. Multiplying by $s$ gives
$$
             2s(e+1) H+2\sum_{i\in J}V_i+
                \sum_{i\ne j\in J}\bigl(U_{ij}-(d_j-1)V_i\bigr)=0.
$$
Now (13)–(14) give
$$
                          2s(e+1)=2h_2+(2e-1)(s-q).
$$
The difference of the two sides is $3s+(2e-1)q-2h_2>0$, since $h_2\le q\le e$ and $q\le s$. This contradicts the equation in the last remaining case and proves injectivity for $\epsilon=1$.

## 12. Repairing the transfer

On the first exceptional type the [exchange calculation](../adjacent-casimir/Proof.md) proves that $N$ takes the missing highest vector outside the full image of $M$. Section 7.2 proves the same assertion for the second exceptional type. The two types are distinct even at $b=6$. By equivariance and semisimplicity, $N$ followed by the quotient map to the cokernel is therefore injective on the kernel of $M$ throughout the stated range.

On each highest weight space choose a basis beginning with a basis of the kernel, of size $k$. In the exterior product of the columns of $M+\tau N$ the coefficient of $\tau^k$ is the product of the $N$-images of those $k$ vectors and the $M$-images of the others. It is nonzero by the cokernel assertion. All spaces and maps admit rational forms, so a nonzero maximal minor can be chosen over $\mathbb Q[\tau]$. There are only finitely many types at fixed $b$, and a transcendental parameter works for all $b$ at once. This proves the theorem. $\square$
