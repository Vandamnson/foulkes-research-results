# The sum of three rows in the ordinary Foulkes comparison

Research draft, 27 December 2026. Byline left blank for review. The argument is in characteristic zero. Independent mathematical review and formal verification are pending.

## 1. The result

Take integers $b\ge a\ge 2$ and a partition $\lambda$ of $ab$. Put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\qquad (m,w,v)=(\lambda_2,\lambda_3,\lambda_4)
$$
with missing parts zero. Here $h_r$ is a complete symmetric function and brackets between symmetric functions denote plethysm.

**Theorem.** For every gap and height,
$$
                 \boxed{\quad m+w+v\le a+2h-4
                              \quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
$$
There is no condition on the gaps between these rows or on the remaining diagram. In particular the three lengths may coincide. The result concerns multiplicities. The unrestricted ordinary conjecture remains open here.

For example, at $(a,b)=(8,9)$ the partition $(44,16,2^6)$ is on the boundary. The multiplicities are $16$ and $108$. At $a=4r+1\ge17$, $b=a+1$ the partitions with tail
$$
                      (2a-4,((a-1)/2)^{a-2})
$$
satisfy $T>S>0$ one box inside the bound. This family has order $a^2/2$ boxes below the first row.

The [earlier comparison by two bounds](../polarized-quotient/Comparison.md) considers the change in multiplicity when the number of vector arguments and the degree allowed in each argument both increase. It treats $m+w\le a+h$. The [next argument](../second-site/Comparison.md) permits a second large degree under extra hypotheses. For positive $k=m+w-a-h$, (1) asks for $h-v\ge k+4$.

**Idea.** Call an argument a site. At a pair of bounds $i>j$ we have to pay for two large sites, of degrees $i$ and $j+x$ with $x\ge0$. Their coefficients use $j-2$ positive sites. We assign them to two sites of degrees $j$ and $j-t$, so the coefficient must acquire $i-j$ more sites and $x+t+i-j$ more letters.

The difficulty is that the same pair of horizontal strips may already be occupied. We arrange that the old contributions use only polynomials divisible by $P^{i-j}$, where $P$ is the linear site on the first letter. We filter the new inputs by divisibility by $P$ as well. An input divisible exactly $k'$ times leaves fewer sites after division. Height bounds $k'$, and the number of sites to be added is now large enough to use explicit scalar polynomials in almost every case. To add just one site we split a bracket into two by a second difference. The two new sites can be interchanged. The effect on terms of largest degree proves injectivity modulo $P$.

## 2. Positive sites and two bounds

Use a complex space of letters $V$ of dimension at least $\ell(\mu)$, where $\mu=(m,w,v,\ldots)$ is the tail of $\lambda$ and $d=|\mu|$. Write $V_l=\operatorname{Sym}^l V$. Let
$$
 f(n,c)=[s_{(nc-d,\mu)}]h_n[h_c],\qquad
 B(n,c)=f(n,c)-f(n-1,c)-f(n,c-1)+f(n-1,c-1).
$$
Use zero for an invalid label or on the axes for nonempty $\mu$. An empty tail gives $S=T=1$. For a nonempty tail we have
$$
 T-S=\sum_{i=a+1}^b\sum_{j=1}^a\big(B(i,j)-B(j,i)\big).             \tag{2}
$$

Here are the details of the representation model, including the lifting conditions used below. In a symmetric algebra write $[f]$ for a generator, linear in the one-site polynomial $f$. Let
$$
 P_{n,c}=\operatorname{Sym}^n\left(\bigoplus_{l=0}^c V_l\right),
 \qquad Q_{n,c}=\operatorname{Sym}^n\left(\bigoplus_{l=1}^c V_l\right).
$$
The derivations $D_k$ differentiate in letter $k$ inside brackets. In $Q$ take $[1]=0$, so every linear bracket is killed. Write $H^0$ for the joint kernel, $L_{n,c}=H^0(Q_{n,c})$ and $[M]_\eta$ for multiplicity in a representation. A highest space of type $\eta$ has this dimension.

We have $f(n,c)=[H^0(P_{n,c})]_\mu$. Indeed the brackets specify polynomials symmetric in $n$ vector sites. Setting an initial coordinate to one after homogenizing to degree $c$ at each site identifies raising operators into that coordinate with the $D_k$. Taking the other highest conditions proves the formula. Averaging over injections into a larger set of sites embeds these symmetric polynomials compatibly with translations. Its image consists of sums of monomial orbits with at most $n$ occupied sites. The two smaller bounds therefore intersect in the space with both smaller bounds, also on the joint kernel. Thus $B(n,c)$ counts a quotient by their sum and is nonnegative. It follows by Pieri that $B(j,i)=0$ if $j<h$ or $i>m$.

We can take $h\le a$, since otherwise the source is zero. We can also take $m\ge a+1$, by (2). For $w\le1$ the multiplicities are equal. To see this, keep the first two letters $1,q$ and extract columns in the remaining alphabet by keeping only the column Schur functions, mapping $s_{(1^u)}$ to $z^u$. This is a ring homomorphism by Pieri. Before multiplying by the Weyl factors the site series for $n$ sites of cap $c$ becomes
$$
 [u^n]\prod_{r=0}^c(1-uq^r)^{-1}\prod_{r=0}^{c-1}(1+uzq^r).
$$
In the column component each site uses at most one remaining letter and distinct occupied levels contribute exterior powers of that letter space. Equivalently apply the column specialization to the symmetric algebra on the site monomials by the symmetric and exterior power identities. The coefficient of $z^t$ is zero for $t>\min(n,c)$ and otherwise equals
$$
 q^{\binom t2}\frac{(q)_{n+c-t}}{(q)_t(q)_{n-t}(q)_{c-t}},
 \qquad (q)_r=\prod_{k=1}^r(1-q^k).
$$
This follows by choosing $t$ distinct levels and $n-t$ weakly increasing levels. It is symmetric in $n,c$. Multiplication by the common Weyl factors involving the first two letters before the same column specialization preserves the equality, which gives the assertion by coefficient extraction.

In what follows $w\ge2$. Condition (1) and $m\ge a+1$ force $h\ge4$, $v\ge1$. For $i> a\ge j\ge h$ we have
$$
                   d+m\le(i-1)(j-1)+1 .                            \tag{3}
$$
Indeed $d+m\le 2a+4h-8+(h-6)v$ by $w\ge v$ and (1). The margin using $a(h-1)+1$ is at least $(h-6)(h-v)-h+9$. This is nonnegative for $h\ge6$ since $v<h$ by $m\ge a+1$ and (1), and for $h=5$ since $v\ge1$. For $h=4$, $m+w+v\le a+4$ and $w+v\ge3$ give $d+m\le 2a+5\le3a+1$.

### 2.1. Lifting through a quotient

For commuting derivatives use the cochain complex $M\otimes\bigwedge^\bullet V$ with differential $\sum D_k\epsilon_k$, where $\epsilon_k$ wedges with the $k$th letter. Count exterior letters in the total type. For a partition $\eta$ of $D$ use the bounds
$$
\begin{aligned}
 D+\eta_1\le nc+1&\quad\Longrightarrow\quad [H^1(P_{n,c})]_\eta=0,\\
 D+\eta_2\le nc+2&\quad\Longrightarrow\quad [H^2(P_{n,c})]_\eta=0.
\end{aligned}                                                       \tag{4}
$$
For completeness, on the homogenized unitary representation with elementary letter operators $E_{kl}$ the derivatives are $E_{0k}$ with adjoints $E_{k0}$. The Laplacian on $p$-cochains is
$$
 \sum_k E_{k0} E_{0k} + p E_{00}
                   -\sum_{k,l} E_{lk}\epsilon_k\iota_l ,
$$
by the commutator formula and exterior anticommutation, with $\iota_l$ contraction. Here $E_{00}=nc-D+p$. On polynomial type $\xi$ with $\eta/\xi$ a vertical strip of size $p$, the subtracted operator acts by
$$
                \sum_{s:\eta_s>\xi_s}(\eta_s-s)+\binom p2 .
$$
Indeed it is half the difference of the quadratic Casimir on the product and the two factors. Substitution of the eigenvalue $\sum_i\xi_i(\xi_i+\dim V+1-2i)$ gives the expression. For $p=1$ the subtracted scalar is at most $\eta_1-1$. For $p=2$ it is at most $\xi_1+\eta_2-1$, and the first sum is at least $\xi_1-E_{00}$ by keeping $E_{10}E_{01}$ and commuting on highest vectors. That sum commutes with the action on $V$, so this last estimate holds on the whole type. Both Laplacians are strictly positive under the respective hypotheses. The kernel of the Laplacian represents cohomology, proving (4).

The exact sequence
$$
 0\longrightarrow P_{n-1,c}\xrightarrow{[1]}P_{n,c}
             \longrightarrow Q_{n,c}\longrightarrow0
$$
therefore gives
$$
 [H^1(Q_{n,c})]_\eta=0\quad\text{if}\quad
       D+\eta_1\le nc+1,\qquad D+\eta_2\le(n-1)c+2.                \tag{5}
$$
Whenever a submodule has vanishing $H^1$ on the type in question, every invariant of that type in the quotient lifts. We use the long exact sequence and complete reducibility.

One useful consequence is
$$
                    [L_{n,c}]_\eta=0\qquad(n\ge2,\ \ell(\eta)\ge n).      \tag{6}
$$
Enlarge the cap arbitrarily by inclusion. At a sufficiently large cap the invariant lifts to $P_{n,c}$ by (4) on $P_{n-1,c}$. Its homogenization would have at least $n+1$ rows, impossible by Pieri.

## 3. The two large degrees

Take $a<i\le b$, $h\le j\le a$, $i\le m$. Put
$$
              g=i-j,\qquad c=j-h,\qquad p=m+w-i-j .
$$
Here $c$ measures a difference in site counts. In a subscript of $L$ we will always specify the actual cap. Suppose first that $p\ge0$. Then (1) gives
$$
              j-v-p\ \ge\ 2c+5,\qquad d\le i+j+p+(j-3)v .          \tag{7}
$$
Indeed $j-v-p=i+2j-m-w-v$ and $i-a\ge1$.

We claim
$$
\begin{aligned}
 B(i,j)-B(j,i)&\ge G-R,\\
 G&=[V_j L_{i-1,j-1}]_\mu-[V_i L_{j-1,j-1}]_\mu ,\\
 R&=\sum_{x=0}^{\min(p,g)}
              [V_i V_{j+x} L_{j-2,j-1}]_\mu .
\end{aligned}                                                       \tag{8}
$$
Juxtaposition denotes tensor product. For $p<0$ the same bound holds with $R=0$ and does not require (7).

For the lower bound on $B(i,j)$, allow at most one site of degree $j$ in $Q_{i,j}$. Modulo $Q_{i,j-1}$ this space is $V_j Q_{i-1,j-1}$ with the derivatives acting only on the latter factor. Its invariants lift by (3), (5), and then lift to $P_{i,j}$ by (3), (4). The coefficient of the distinguished site kills both smaller bounds, proving the lower estimate.

For the upper bound on $B(j,i)$ pass to $Q_{j,i}/Q_{j,i-1}$. This map is injective on the mixed quotient of invariants in type $\mu$. Indeed an invariant going into $Q_{j,i-1}$ lifts there to an invariant of $P_{j,i-1}$ by (3), (4). Subtracting that lift leaves a multiple of $[1]$ with invariant multiplier. In the quotient every monomial has a degree $i$. Two large degrees $i,j+x$ imply $i+j+x\le m+w$ by adding their horizontal strips first. Three degrees $i,j+x,j+y$ with $x,y\ge0$ are excluded since $i+2j>m+w+v$ by (7), or by the exclusion of two degrees when $p<0$.

Filter by the sum of the degrees at least $j$, using the subspaces with this sum bounded above. In each associated grade the derivatives act only on the other brackets. The leading term of an invariant is invariant there. Thus one large degree costs at most $[V_i L_{j-1,j-1}]_\mu$. Two cost at most $R$, where we even allow the two degrees to be ordered when they are equal. This proves (8).

### 3.1. A lower bound on what is left

With separate donor letters $u_k$, the transfer
$$
             \left(\sum_k [X_k]\partial_{u_k}\right)^g
          : V_i L_{j-1,j-1}\longrightarrow V_j L_{i-1,j-1}        \tag{9}
$$
commutes with every $D_k$. It is injective. Indeed, fix the monomial in brackets of degree at least two. There are at most $j-1$ linear brackets. With $s$ of them the ordinary two-position $\mathfrak{sl}_2$ weight is $i-s\ge g$, so the $g$th lowering power is injective by the weight strings. This proves $G\ge0$, finishing the case $p<0$.

Now $p\ge0$. We use grades indexed by $l=j-t$ for integers $t$ with
$$
                t\ge1,\qquad l\ge v+p+3,\qquad l\ge v+4 .          \tag{10}
$$
Filter both spaces in (9) first by the largest degree of a nondonor bracket and then by the number attaining it, using increasing bounds in each case. For levels $l\ge2$ this only depends on the nonlinear brackets. The transfer acts injectively on each of the corresponding grades, since its action on the ambient space is injective separately for each nonlinear monomial. Group the part with no nonlinear brackets as a single grade. Thus we can retain only the grades with exactly one occurrence of a chosen $l$ and add their differences. In particular no assumption that the other grades are empty is needed.

For any set $\mathcal L$ of distinct levels satisfying (10) we obtain
$$
 G\ \ge\ \sum_{l\in\mathcal L}
       \left([V_l V_j L_{i-2,l-1}]_\mu
                          -[V_l V_i L_{j-2,l-1}]_\mu\right).        \tag{11}
$$
For the subtracted term read off the single site of degree $l$. The grade injects into the indicated invariant space. For the positive term the analogous reading is onto. Indeed every needed invariant of $V_l Q_{i-2,l-1}$ lifts to $Q_{i-1,l}$ with at most one degree $l$, by applying (5) to $Q_{i-1,l-1}$ in the types remaining after removing a $j$-strip from $\mu$. These types have size $d-j$ and first two parts at most $m,w$. The required bounds are
$$
       d-j+m\le(i-1)(l-1)+1,\qquad d-j+w\le(i-2)(l-1)+2 .
$$
Using (7) and $m=i+j+p-w$, both margins are smallest at $i=j+1$ for fixed $j,p,v,w,l$. There they are bounded below by
$$
       j(l-v-4)+3v+w-2p-1,\qquad (j-1)(l-v-2)+2v-w-p.
$$
Both are nonnegative by (10), $v\ge1$, $j\ge6$ and $w\le j+p$. For the first expression use $l-v\ge4$ at $p=0$ and $l-v\ge p+3$ at $p\ge1$.

## 4. Separating contributions at the same pair of strips

Write $P=[X]$, with $X=X_1$ the first letter of $V$. Use $\alpha\xrightarrow{r}\beta$ for horizontal removal of $r$ boxes, including the interlacing condition. By Pieri, at fixed $l$ the negative term of (11) sums over
$$
                \mu\xrightarrow{l}\gamma\xrightarrow{i}\kappa .
$$
For every such path $\kappa_1\le v+p+t$. Indeed $\kappa_s\ge\mu_{s+2}$ for every $s$, and $|\kappa|=d-l-i$. Thus $\kappa_1<j$ by (10). Keep $\gamma$ and set $\sigma=\kappa+(g)$, where $+(g)$ adds $g$ to the first part. Since $\gamma_1\ge i$ and $\gamma_2\le\kappa_1$, this gives
$$
                \mu\xrightarrow{l}\gamma\xrightarrow{j}\sigma .
$$
Different old paths give different new ones. Multiplication by $P^g$ embeds the highest space of $L_{j-2,l-1}$ at $\kappa$ into that of $L_{i-2,l-1}$ at $\sigma$, since the linear bracket is killed by the derivatives, is highest and is a nonzero divisor.

Consequently we have paid the entire subtracted term from the subspaces divisible by $P^g$. At **every** positive path in (11) we may still use the first $g$ successive quotients by divisibility by $P$. This is dimension accounting on multiplicity spaces via Pieri. The map used to compare the two terms in this grade need not be the map (9).

For a highest space of $L_{n,l}$ write its $k$th quotient as the subspace divisible by $P^k$ modulo the subspace divisible by $P^{k+1}$. Division by $P^k$ preserves the derivative and highest equations, since the operators are derivations killing $P$. It identifies the quotient with the reduction modulo $P$ of the highest space at $n-k$ sites with first weight lowered by $k$. The reduction takes place in the entire bracket polynomial ring modulo $P$, a domain.

A cost in $R$ uses a path
$$
              \mu\xrightarrow{i}\chi\xrightarrow{j+x}\rho .        \tag{12}
$$
In particular $\rho_1\le v+p-x$ and $\ell(\rho)\ge h-3$. In the present range $h\ge v+p+c+5\ge6$. If the $k$th quotient at $\rho$ in $L_{j-2,j-1}$ is nonzero, the divided polynomial has type $\rho-(k)$, still of length at least $h-3$. It needs at least $h-3$ sites by Pieri and therefore at least $h-2$ sites by (6). Also its first part must be at least two. Otherwise all brackets must be linear by Pieri, giving only a single row. Hence
$$
        0\le k\le c,\qquad \rho_1-k\ge2,\qquad v+p-x\ge k+2 .       \tag{13}
$$
The cap on this divided polynomial is at most $\rho_1-k$, by adding a largest bracket first in Pieri's rule. We next give the operations that will send each of these quotients into one of the unused ones.

## 5. Splitting one bracket into two

Work in the algebra of positive brackets with no cap for the moment. We identify a product $f(z)g(z')$ on two sites with $[f][g]$, extending linearly and dropping terms constant in either site. For $s=2,4$ define a derivation by
$$
 T_s[f]=(X(z)-X(z'))^s
              \left(f(z)+f(z')-2 f\left((z+z')/2\right)\right).     \tag{14}
$$
The factor in parentheses kills constant and linear polynomials. Simultaneous translation leaves the first factor unchanged and translates every argument in the second by the same vector. Thus $T_s$ commutes with $D_k$, also after dropping the constant brackets. It commutes with the simple raising operators, since they kill $X$ and respect linear substitutions. The map adds one site and $s$ letters $X$. A cap $u$ becomes at most $u+s-1$ by positivity of both output degrees. As $T_s P=0$, the map is defined modulo $P$.

**Splitting lemma.** Modulo $P$, either derivation has zero kernel on the span of all monomials containing at least one nonlinear bracket.

**Proof.** Among monomials of a nonzero input choose the smallest number of linear brackets. That number cannot decrease, as the derivation kills linear brackets. In this part of the output we keep only splittings with both new degrees at least two. We analyze the induced map there. Set $A=[X^2]$.

For $f=X^u f_0$ a monomial of degree $D\ge2$ with $f_0$ free of $X$, first distinguish the two slots and look at degrees $s+D-2,2$. The coefficient with second bracket $A$ and first bracket $[X^{s-2} f]$ is
$$
 C_{D,u,s}=(1-2^{1-D})\binom s2+
              2^{1-D}\left(su-\binom u2\right)
              +\mathbf 1_{\{D=u=2\}} .                             \tag{15}
$$
Indeed the second slot takes respectively zero, one or two letters of $f$ in the midpoint term, and the last summand is the possible contribution of $f(z')$. This is positive. For $D\ge3$ use $2^{D-1}\ge1+\binom D2$ and the positive linear term when $u>0$, and for $D=2$ substitute directly. With a different quadratic in the second slot, the first has strictly more than $s-2+u$ copies of $X$. If the two degrees differ, forgetting the order doubles the coefficient in (15).

For $s=4$ let $D$ be the largest degree present among the retained input monomials. Read off a bracket of degree $D+2$. It is unique, comes from a degree $D$ bracket, and leaves a quadratic as partner. With a formal site $z$ the input coefficients are encoded by
$$
                 \sum_{\deg f=D} f(z)\,\partial_{[f]} F
$$
on this retained part $F$. This polynomial is nonzero by the choice of $D$ and characteristic zero. For the smallest $u$ occurring, the terms of $X(z)$-degree $u+2$ in the new bracket can come only from that $u$ and the partner $A$. They recover the corresponding coefficients times $2C_{D,u,4}A$. Multiplication by $A$ is injective modulo $P$, so the output is nonzero.

For $s=2$, take the lexicographically greatest decreasing list of nonlinear degrees present. Replacing $D$ by two degrees at least two of sum $D+2$ gives at most the original list with one additional two, with equality only for $D,2$. This operation of appending a two preserves order. In the maximal list choose the largest exponent of $A$. At the output list with one more two, consider the terms with this exponent increased by one. For $D>2$ these come from the diagonal in (15). At $D=2$ the part with both degrees two is
$$
 A\longmapsto 3A^2,\qquad [XY]\longmapsto 3A[XY],\qquad
 [YZ]\longmapsto A[YZ]+2[XY][XZ],
$$
where $Y,Z$ are letters other than $X$ and may coincide. Thus in the chosen part each input monomial has simply acquired the factor $A$ with a positive coefficient, summed over choices of its differentiated nonlinear bracket. Distinct monomials remain distinct. This proves the lemma.

## 6. Adding several sites

For $q\ge2$ and $E\in\{q,q+2,2q\}$ we need a scalar invariant of $q$ brackets, degree $q+E$ in $X$, nonzero modulo $P$. We can take caps $4,6,5$ respectively.

To construct these, send a polynomial monomial $\prod_i z_i^{b_i}$ in $q$ scalar arguments to
$$
                        \prod_i\frac{[X^{b_i+1}]}{b_i+1}.
$$
Simultaneous scalar differentiation then gives precisely the bracket derivative, including at $b_i=0$. A symmetric polynomial gives a nonzero reduction modulo $P$ if it has any nonzero coefficient with every $b_i$ positive, since the coefficients in one orbit are equal.

Use pairs and, for odd $q$, one triple. At a pair take $(z_1-z_2)^u$ for $u=2,4$. At a triple take $\sum_i(3z_i-\sum_jz_j)^u$ for $u=3,5$ and the squared Vandermonde for $u=6$. All are translation invariant. For the odd powers the coefficient of $z_1^{u-2}z_2z_3$ is $u(u-1)(2^{u-2}+4)$, and for the squared Vandermonde the coefficient of $\prod z_i^2$ is $-6$. The cap for that last polynomial is five, since every degree in an individual variable is at most four.

For $E=q$ use powers two and three. For $E=q+2$ increase one power by two. For $E=2q$ use powers four and six. Multiply the resulting bracket polynomials. Their reductions have nonzero product. This proves the assertion, also for $q=2$ where two descriptions apply. All these polynomials are highest, since they use only $X$.

## 7. Assignment and recovery

Fix a cost (12) and one nonzero quotient indexed by $k$ in (13). Set $s=\max(1,x)$ and use the following value of $t$. Here $s$ counts additional sites after reserving $g-s$ linear ones.

| Condition | $t$ |
| --- | --- |
| $p=0$ | $k+1$ |
| $p>0,\ x\le1,\ k=0$ | $1+x$ |
| $p>0,\ x\le1,\ k\ge1$ | $2k+2-x$ |
| $x\ge2$ | $k+2$ |

We have $1\le s\le g$. For fixed $p$ the assignment $(x,k)\mapsto(t,s)$ is injective. At $p>0$ and $s=1$ the first two levels are used by $k=0$. The subsequent odd levels use $x=1$, the subsequent even levels $x=0$. Also $t\le 2c+2$, and $t\le c+1$ at $p=0$. Thus (7) implies (10) for $l=j-t$.

### 7.1. Moving the strips

Put
$$
 b_0=\min(g+t,\max(0,w-l)),\quad
 \gamma=(\chi_1+g+t-b_0,\chi_2+b_0,\chi_3,\ldots),
 \qquad \sigma=\rho+(x+t+g).                                      \tag{16}
$$
We verify $\mu\xrightarrow{l}\gamma\xrightarrow{j}\sigma$. The sizes follow by addition. Write $\chi_1=j+x+z$. Then $0\le z$, $x+z\le p$ by $\chi_1\le d-i-\sum_{r\ge3}\mu_r=j+p$. Also
$$
 \chi_2\le\rho_1\le v+p-x,\qquad \chi_1\ge w .
$$
If $w\le l$, the first part of $\gamma$ is at most $j+p+g+t\le m$. For $l<w<i$ it is at most $j+p+i-w=m$. For $w\ge i$ it is $\chi_1$. It always dominates $w$. The second part is at most $w$, since if $b_0>0$ then $\chi_2\le v+p<l$ and $b_0\le w-l$. This proves the first interlacing.

For the second, $\gamma_2\le\sigma_1$ since $b_0\le g+t$. We need $j+z\ge \rho_1+b_0$. This follows from $b_0\le t+x+z$ by $w\le j+x+z$, and $v+p+t<j$. The other inequalities follow from the old interlacings. Thus (16) gives a positive path in (11), including when $w=v$ or $w\ge i$.

### 7.2. Moving the multiplicities

Divide the $k$th input quotient by $P^k$ as in Section 4. Use
$$
                       q=k+s,\qquad E=x+t .
$$
We must add $q$ sites and $q+E$ letters $X$ to this divided input, retaining its independence modulo $P$.

* For $q=1$ we have $k=0$ and $E=1$ or $3$. Apply $T_{E+1}$ of Section 5. The input has no purely linear component, since its type has at least two rows. The new cap is at most $\rho_1+E\le v+p+t\le l-1$, where the last inequality follows from $t\le2$ and (7).
* For $q\ge2$ multiply by the invariant from Section 6. At $p=0$ we have $E=q$ and $l\ge v+4$. At $p>0$, $x\le1$ we have $k\ge1$, $E=2q$ and $v+p\ge3$ by (13), so $l\ge6$. At $x\ge2$ we have $E=q+2$ and $v+p\ge4$, hence $l\ge7$. The corresponding scalar caps fit $l-1$, and the original divided input also fits since $\rho_1\le v+p$.

Finally multiply by $P^{g-s}$. The result uses $i-2$ sites, has type $\sigma$, and gives an injection into the quotient of index $g-s<g$ at that path. Indeed changing the divided representative by a multiple of $P$ does not change the reduction, and both constructions preserve the derivative and raising equations. The first part changes in total by $-k+q+E+g-s=x+t+g$.

The target data $l,\gamma,\sigma,g-s$ recover $t,s$, then $x,k$ by the table. With $b_0$ fixed, (16) recovers both $\chi$ and $\rho$. Hence two different demands never use the same quotient at the same path. Adding the dimensions of the successive quotients pays $R$ in full from (11), beyond the contributions divisible by $P^g$. This gives $G\ge R$ and proves (1) by (8) and (2). $\square$

## 8. A strict family

Let $a=4r+1\ge17$, $b=a+1$, $m=2a-4$, $w=v=(a-1)/2$ and $\mu=(m,v^{a-2})$. Here $m+2v=3a-5$ and $d+m\le a(a-2)$. The leading part $ab-d$ is legal.

For the source, pair the columns of $\lambda$ of equal height at least two, which is possible because $m,v$ are even. For each pair of height $s$ take the square of a determinant on the first $s$ letters in $s$ different sites. Assign the sites by consecutive runs around a cycle of length $a$, continuing where the previous run ended. There are $(d+m)/2$ assignments, so each site has degree at most $2\lceil(d+m)/(2a)\rceil\le b$. Complete each degree to $b$ with the first letter and average. The product is highest and the average is positive on generic real sites with positive first coordinates. Thus $S>0$.

In (2) use $i=a+1,\ j=a-1$. The term $B(j,i)$ is zero by height. The lower-bound argument of (8) only requires (3), which holds at this pair by $d+m\le a(a-2)$. After removing $j$ boxes from the first part of $\mu$, it suffices to find
$$
                    \kappa=(a-3,v^{a-2})\quad\text{in } L_{a,a-2}.
$$
The cap is automatic since $\kappa_1=a-3$. Without a cap the multiplicity in $L_{a,\infty}$ is the difference of those on $a$ and $a-1$ centered sites. This follows from (4) and the sequence for $Q$ in a sufficiently large cap, since subtracting the mean identifies translation invariants with polynomials on the centered locus. The smaller count is zero by height. For the larger count, pair the columns of $\kappa$, now including the columns of height one. Use squared determinants of the first $s$ letters at $s$ distinct centered sites for each pair of height $s$. The product averaged over sites is highest, nonnegative on real inputs and positive generically, since $s\le a-1$ and any $a-1$ sites are free. Thus this mixed term is strictly positive. The other terms are nonnegative by the proof above.

The example uses just one contribution for strictness. The comparison itself bounds the terms with two large degrees by counting even equal degrees as distinguishable there. If three such sites are possible the estimate (8) needs additional terms. The assignment given here does not settle that range.
