# Two common factors with labelled donors

Research draft of 1 January 2027, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$. Let $V$ be finite dimensional. Realize a tensor in $(S^m V)^{\otimes m}$ as a polynomial $f$ in $m$ covectors $x_1,\ldots,x_m$, separately of degree $m$. The symmetric group acts by permuting donors. For a new slot $v$ write
$$
 E_{v,i}=v\cdot\partial_{x_i},\qquad D_v=\prod_{i=1}^m E_{v,i}.
$$
Products indexed by a subset $S$ of donors are written $D_{v,S}$, with $\hat i$ denoting omission of $i$.

The [two-factor restriction](../two-linear-factors/Proof.md) applies to symmetric inputs. Here the permutation type of the labelled inputs can be arbitrary. A [second argument](Marked.md) detects the hook case at the end of the proof and extends that detection to every gap.

**Theorem.** For all $m\ge2$,
$$
              \ker D_uD_w\ \subseteq\ \bigwedge^m(S^m V).          \tag{1}
$$
Equivalently, a labelled multilinear form vanishing on all tuples $(uwR_1,\ldots,uwR_m)$ for $R_i\in S^{m-2}V^*$ must alternate in the donors. Indeed extraction on powers realizes these values up to a nonzero constant, and powers span. The alternating exception is necessary. On two letters the alternating source has dimension $m+1$, while the residual slots would lie in $\bigwedge^m S^{m-2}\mathbb C^2=0$.

Consequently, for every $b\ge m\ge2$ an equation of degree $m$ on degree-$b$ forms is determined by its values on forms having $b-m+2$ linear factors. The labelled version remains injective on every donor permutation type except the column when extracting $b-m+2$ common linear factors. First extract $b-m$ factors injectively, since the donor degrees exceed the receiver degree at every step, then apply (1). The operations commute with donor permutations.

## 1. Two deletion identities

In the Fischer product, for slots $v,x$,
$$
 \|E_{v,x}h\|^2-\|E_{x,v}h\|^2
                  =(\deg_x-\deg_v)\|h\|^2 .
$$
This follows from the adjoints of differentiation and multiplication. Transfers from larger to smaller degrees are injective, and at equal degrees one vanishing direction forces the opposite direction.

We prove (1) by induction. At $m=2$ the first extraction is injective. The second multiplies the two remaining linear donors symmetrically and is injective on their symmetric part. Now take $m\ge3$, $r=m-1$, assume the theorem at $r$, and put
$$
 T_f=D_w f,\qquad V_i(f)=E_{w,i}T_f,\qquad f\in\ker D_uD_w.
$$
We claim the following.

* If $f$ is symmetric in a pair of donors different from $i$, then $V_i(f)=0$.
* Under the same hypothesis, if $r$ is odd, then $f=0$.

Write $x=x_i$ and abbreviate $D_{v,\hat i}$ by $P_v$. Use a third new slot $y$ to form
$$
 h=P_yP_uP_w f,\qquad h_j=E_{j,x}h\quad (j\in\{y,u,w\}).
$$
For $k\ne j$ among the new slots, $E_{k,x}h_j=0$ by applying the third partial extraction to the hypothesis. In $h_j$ both slots $k$ and $x$ have degree $r$, so $E_{x,k}h_j=0$ as well. Thus $h_j$ transforms by $\det^r$ on the three slots excluding $j$ among $x,y,u,w$, since these elementary shears generate $\mathrm{SL}_3$.

For the three distinct new slots $j,k,l$,
$$
 E_{l,x}E_{j,x}E_{x,k}h
       =E_{l,x}(E_{j,k}h+E_{x,k}h_j)
       =E_{j,k}h_l=0 .
$$
The leftmost two transfers are injective, from degrees $r+2$ and $r+1$ to degree $r$. Hence $E_{x,w}h=0$. Commute through $P_yP_u$ and cancel these two operators by induction. Indeed $E_{x,w}P_w f$ has $r$ remaining donors of degree $r$ and retains the assumed pair symmetry. The spectator variables $x,w$ do not affect the induction. We obtain
$$
 E_{x,w}G=0,\qquad G=P_w f .
$$
In degrees $(r+1,r)$ on $(x,w)$ this forces $E_{w,x}^2G=0$ by the two-slot strings. Since $T_f=E_{w,x}G$, this proves the first claim.

For odd $r$, $h_j$ is symmetric in the two new slots other than $j$ by commutation of the transfers. This contradicts the odd determinant character unless $h_j=0$. Since $E_{j,x}$ is injective on $h$, we have $h=0$. Cancel $P_yP_u$ by induction on $P_w f$ as before. Finally $P_w$ is injective, proving the second claim.

## 2. The only remaining donor type

The kernel is stable under $\mathrm{GL}(V)$ and $S_m$. If it has a summand other than sign, there is a nonzero subspace of highest vectors of a fixed letter type $\gamma$ transforming irreducibly by such a donor type $\theta$. Work on this subspace $\mathcal U$. A non-sign irreducible has a nonzero vector symmetric in a pair, since otherwise every transposition acts by $-1$. As $m\ge3$ a third index $i$ is available. The second claim above gives a contradiction at even $m$. Henceforth $m$ is odd.

For each $i$, the first claim implies that $V_i$ factors through the sign projection for permutations of the other $m-1$ donors. Indeed the span of all their pair-symmetric spaces is the orthogonal complement of their alternating space. If all $V_i$ vanish on $\mathcal U$, then $T_f$ is killed by all raises from the old slots into $w$. Its $w$ degree $m$ must be $\gamma_1$. Here and below we use the elementary highest-block rule. In an irreducible slot module, vectors killed by all raises into the first slot have first degree equal to the first part. Their space is stable under changes of the other slots, and a highest vector for those changes is globally highest. The slot label is the letter label by matrix Cauchy decomposition. Since $\gamma$ has size $m^2$ and length at most $m$ from the source, it must be $(m^m)$. Its donor action is then $\mathrm{sgn}^m$, excluded for odd $m$. We used injectivity of $D_w$, which follows from the degree differences.

Thus some $V_i$ is nonzero. By branching from the sign type on the other $m-1$ labels, $\theta$ must be $(2,1^{m-2})$, the sign twist of the standard sum-zero representation. In that model $V_i$ depends only on coordinate $i$. Indeed the sign projection onto the other labels after twisting is their ordinary averaging, on the sum-zero hyperplane. It follows that
$$
                  E_{w,j} V_i(f)=0\quad (j\ne i,\ f\in\mathcal U).
                  \tag{2}
$$
For $E_{w,j}V_i=E_{w,i}V_j$ by commutativity. The two sides depend only on coordinates $i$ and $j$ respectively, which are independent since $m\ge3$.

## 3. A forced letter type

Pick $i,f$ with $V_i(f)\ne0$, taking the sign projection in the other donors without changing this value. Consider the block of $m$ slots formed by $w$ and the donors other than $i$. By (2), every irreducible type $\delta$ supporting $V_i(f)$ in this block has first part $m+1$, its $w$ degree. Since
$$
                 V_i(f)=D_{w,\hat i}\,E_{w,i}^2 f ,
$$
a nonzero such component already occurs in $H=E_{w,i}^2 f$ and survives projection there. The projection may be taken onto the full $\delta$-isotypic component. It commutes with the displayed partial transfer and with all changes of the $m-1$ donor slots in the block.

In the projected **input $H$**, these $m-1$ donors still have degrees $m$ and sign action. Their possible slot labels $\nu$ have width at most $m+1$ by branching. Complement each inside $((m+1)^{m-1})$, or equivalently take the dual twisted by $\det^{m+1}$. The displayed weight becomes multilinear and the sign action is unchanged because $m+1$ is even. The multilinear space of a Schur module is its Specht module. Hence the complementary label must be $(1^{m-1})$ and $\nu=(m^{m-1})$. The skew shape $\delta/\nu$ is a horizontal strip of size two since $w$ has degree two in $H$. Therefore
$$
                     \delta=(m+1,m^{m-2},1).
$$
In particular the letter rank is at least $m$, and $\gamma$ has length $m$, by restriction from the full slot group. Also the old label $\nu$ must occur on restricting $f$ to the $m-1$ donors because $E_{w,i}^2$ commutes with that group. Adding the $m$ boxes at the omitted donor gives
$$
             \gamma=(m+p,m^{m-2},m-p),\qquad 1\le p\le m-1 .           \tag{3}
$$
The first inequality follows from the width of $\delta$, the last from the length of $\gamma$.

## 4. A single extra transfer detects every vector of (3)

We prove a stronger fact. For any fixed $z\in\{1,\ldots,m\}$, the operator $V_z=E_{w,z}D_w$ is injective on the entire space of letter type (3) at the prescribed donor degrees. This contradicts the first claim of §1 on a nonzero vector symmetric in any pair not containing $z$.

It suffices to check letter highest vectors. They use only the first $m$ coordinates. Write $X$ for the $m\times m$ matrix of old slots as columns, $x$ for its first row, $y=X^{-1}e_m$ for the last inverse column on the full-rank chart. The highest vectors of type (3) and balanced degrees have the form
$$
               f(X)=\det(X)^m F\big((x_j y_j)_{j=1}^m\big),            \tag{4}
$$
where $F$ is a homogeneous polynomial of degree $p$ on the sum-zero hyperplane $H_0$. Indeed $\det(X)^m x^\beta y^\eta$ for multiindices $|\beta|=|\eta|=p$ are polynomials, since $p\le m$. These are letter highest vectors by the expression of $\det(X)y_j$ as a signed initial minor in the first $m-1$ rows. Their span is nonzero and stable under changes of the columns, so it is the full highest space by matrix Cauchy decomposition. The balanced weight requires $\beta=\eta$. Also $xy=0$.

Suppose $V_z f=0$. In $f(X+w t^\mathsf T)$ every coefficient at a monomial $t^\rho$ with all $\rho_i\ge1$ and $\rho_z\ge2$ vanishes. Indeed the corresponding mixed derivative factors through $V_z$. Choose $x=(1,\ldots,1)$ and $w=X\mathbf1$. Then $y$ ranges over all nonzero elements of $H_0$ by choosing the remaining rows of $X$ accordingly. With $s=\sum_i t_i$, the determinant changes by $1+s$, the new first row is $x+m t^\mathsf T$, and the new inverse column is
$$
                        y-\mathbf1\frac{t^\mathsf T y}{1+s}.
$$
Thus the homogeneous part of degree $m+p$ in $t$, divided by $m^p\det(X)^m$, is
$$
 s^{m-p} F\big(L(t)y\big),\qquad
 L(t)=s\,\operatorname{diag}(t)-tt^\mathsf T
       =\sum_{i<j} t_i t_j(e_i-e_j)(e_i-e_j)^\mathsf T .               \tag{5}
$$
The stated coefficients vanish identically as polynomials in $y$.

Identify $F$ with a symmetric tensor on $H_0$ using the real Euclidean form and complexification. The coefficient operators of $s^{m-p} L(t)^{\otimes p}$ on symmetric tensors are positive semidefinite. In fact each is a positive sum of rank-one squares, with generating vectors the symmetrized products of $p$ differences $e_i-e_j$ whose edge degrees $d_i$ satisfy $d_i\le\rho_i$. The extra exponents $\rho_i-d_i$ come from $s^{m-p}$ with positive coefficients. Pairing the zero coefficient in (5) with the conjugate tensor shows that $F$ is orthogonal to each such product separately.

Take any $p$ edges using $l\ge p+1$ labels. After the edge degrees are assigned, the power $s^{m-p}$ supplies at least one factor for every absent label and at least one additional factor. Give that additional factor to $z$ and distribute any remainder arbitrarily. This realizes a $\rho$ of the required kind. Products using at least $p+1$ labels span the full symmetric power. To see this, start with any product using at most $p$ labels. Some edge has both endpoints of degree at least two. Otherwise every component on the incident labels would be a star and there would be more labels than edges. Split that edge through a fresh label $k$ using
$$
                 e_i-e_j=(e_i-e_k)+(e_k-e_j).
$$
Both new products have one more incident label. Iterate, using $m\ge p+1$. Since differences span $H_0$, orthogonality forces $F=0$. This proves injectivity in (3) and completes the induction for (1).
