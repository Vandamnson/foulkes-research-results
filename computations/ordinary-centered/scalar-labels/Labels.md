# A product over all lower rows in the ordinary Foulkes comparison

Research draft of 21 December 2026. This argument awaits independent review. The comparison below concerns multiplicities in characteristic zero. No claim of priority or formal verification is made.

How much can several lower rows contribute together to a possible failure of Foulkes' conjecture? We obtain a single product condition allowing an arbitrary number of factors. The proof uses scalar powers to label vector arguments. We recover the labeled polynomials from highest vectors by taking a coefficient on auxiliary arguments. A bound on permutation characters shows when enough of the space can be labeled this way.

## 1. Two results

Let $1\le a<b$, let $\lambda\vdash ab$ and write
$$
 \begin{aligned}
  S&=[s_\lambda]h_a[h_b],& T&=[s_\lambda]h_b[h_a],\\
  \lambda&=(ab-m-p,m,\nu), &p&=|\nu|,\qquad H=\log a.
 \end{aligned}
$$
Use zeros for missing parts. A failure means $S>T$, which requires $\ell(\lambda)\le a$ by Pieri. For $m>0$ set
$$
               R=a^2/m,\qquad V_c=\prod_{i\ge1}(1+c\nu_i/a).
$$
We work over $\mathbb C$ and use natural logarithms.

**Theorem 1.** For each fixed $\eta>0$ there are $c,C>0$ such that, for all sufficiently large $a$, every failure with $b\ge(1+\eta)a$ has $m>0$ and
$$
                     \boxed{\qquad V_c\le C\max(1,R) .\qquad}                 \tag{1}
$$
There is no height restriction. In particular, in such a failure,
$$
 \begin{aligned}
     \sum_i\min(\nu_i,a)&=O_\eta(a\log\log a),\\
     \sum_{i\ge q}\nu_i&=O_{\eta,q}\big(a(\log a)^{2/q}\big)
                                      \qquad(q\ge1\text{ fixed}).
 \end{aligned} \tag{2}
$$
For the whole tail, $q=1$, the [preceding paper](../degree-histograms/Degrees.md#1-the-result) gives the stronger bound $O_\eta(a\log a)$. The gain here concerns the rows together. For example, below the third row we obtain
$$
          \left(1+c\lambda_3/a\right)
          \left(1+c\sum_{i\ge4}\lambda_i/a\right)\le C\max(1,R).
$$
When $\lambda_3$ is of order $a\log a$ and $R=O(\log a)$, only $O_\eta(a)$ further boxes are possible, allowing dependence on the constants in these hypotheses. The constants in Theorem 1 are ineffective. The full conjecture remains open in this work.

**Theorem 2.** Here is an explicit family with positive source. For integers $h\ge1$, take any multiple $a$ of $200h$ with $a\ge 10^6 h^4$. Set
$$
 \begin{gathered}
   g=\lceil\log(2h)\rceil,\quad m=a^2/(4h),\quad w=4096g,\qquad
   \nu=(w^{a-2}),\qquad p=(a-2)w .\\
   \boxed{\quad b\ge 2a+a/(2h)\qquad\Longrightarrow\qquad
                          T>e^{2000ag} S>0.\quad}
 \end{gathered} \tag{3}
$$
The proof uses explicit estimates from this paper. In particular it does not use a cutoff from Theorem 1. These partitions have full source height. As $h\to\infty$ the second row is $o(a^2)$ and the remaining area is of order $a\log R$.

**Direct comparison.** Sections 2 through 6 use no earlier estimates on failures. Assume
$$
 \begin{gathered}
   0<\eta\le1,\quad b\ge(1+\eta)a,\quad a\to\infty,\quad
   \ell(\lambda)\le a,\quad p=O(a^{3/2}),\\
                     R\to\infty,\qquad R=o(\sqrt a).
 \end{gathered}                                                               \tag{4}
$$
For a suitable $c=c(\eta)>0$, if $V_c/R\to\infty$ in (4) then $T>0$ eventually and $S=o(T)$. Section 7 uses three earlier research drafts to pass to the general statement. Section 8 proves (3).

## 2. Recovering a polynomial after symmetrization

Write $(x_i,Y_i)$ for the coordinates of a vector argument, or site. The scalar $x$ corresponds to row two, and $Y$ to the lower letters. The first letter has been set to one in each site. Under this dehomogenization $T$ counts symmetric polynomials on $b$ sites, of degree at most $a$ at each site. They must meet two conditions.

* They have scalar grade $m$ and are highest of type $\nu$ in the $Y$ letters.
* They are invariant under joint translations of $x,Y$ and the shear $Y_i\mapsto Y_i+x_i v$ for a common vector $v$.

Indeed homogenizing each site recovers degree $a$. The conditions give exactly the required weights and the raising operators into the first two letters, together with those internal to $Y$. One can also work on fewer sites and then multiply by the missing pure first powers in the symmetric algebra of degree-$a$ forms. This is injective. We take enough letters throughout.

**Lemma 3.** Fix integers $n,r\ge1$ with $n+2r\le b$, $ra\ge m$, and a degree cap $d<a$. For each permitted grade $u$, take symmetric polynomials $f$ on $n$ sites, highest of $Y$ type $\nu$, of scalar grade $u$, with degree at most $d$ per site. No translation or shear conditions are imposed on $f$. Require
$$
        M=m-u\ge p,\qquad M=t_1+\cdots+t_{2r},\quad
                 t_i\text{ even},\quad d<t_i\le a .                            \tag{5}
$$
Then the direct sum of these spaces over all permitted grades embeds linearly into the space counted by $T$.

**Two auxiliary sites.** Use $A,B$ with the same coordinates as a site. Put $D=x_A-x_B$ and form
$$
 \begin{aligned}
     Q_i&=D(Y_i-Y_B)-(x_i-x_B)(Y_A-Y_B),\\
     F&=D^{M-p}\, f\big((x_i-x_B,Q_i)_{i=1}^n\big).
 \end{aligned}                                                               \tag{6}
$$
This polynomial has scalar grade $m$ and $Y$ type $\nu$. The differences and determinants in (6) give the required invariances. Each $Q_i$ has degree at most one separately in site $i$, in $A$ and in $B$. In particular the two terms involving $x_B Y_B$ cancel. The original sites still have degree at most $d$. The degrees at $A,B$ are at most $M,M+u=m$, respectively.

Homogenize $A$ and $B$ separately to degree $ra$ and each original site to degree $a$. Polarize each of $A,B$ into $r$ sites of degree $a$, using the equivariant map normalized to recover the original polynomial on the diagonal. Average over all $n+2r$ sites. The resulting polynomial is highest by equivariance.

**Recovery.** Return to the affine coordinates. At $2r$ prescribed positions set $Y=0$ and extract the scalar exponents $t_i$ of (5). All these positions have to be auxiliary, since no original position can reach even the least of these exponents. Before polarization, with $Y_A=Y_B=0$, the expression is
$$
                   D^M f\big((x_i-x_B,Y_i)_{i=1}^n\big).
$$
Its component of scalar grade $M$ on the two auxiliary arguments is exactly $D^M f$. Every term involving a replacement of an original $x_i$ by $-x_B$ has larger auxiliary grade. In the polarization of $D^M$, a division of the $2r$ positions between the two groups gives sign $(-1)^{\sum_{i\in B}t_i}=1$. All binomial and polarization factors are strictly positive since the specified exponents fit and have sum $M$. The recovered coefficient is a positive scalar multiple of $f$, using its site symmetry.

In a linear relation between different grades, take the largest $u$ occurring. Its $M$ is least. Terms with larger $M$ have no contribution to this coefficient. Thus that grade is recovered, and descent gives the claimed direct sum. This also proves that a nonzero input yields a legal highest weight on the intermediate number of sites.

**Why parity matters.** The input $f=1$ with $r=1$ and $M=3$ gives an alternating factor and zero after averaging. Even individual exponents ensure the signs agree also when $r>1$. The [polynomial test](polarize.py) checks the recovery and the ordering of grades.

**A small example.** For $a=9$, $b=10$ and $\lambda=(69,18,2,1)$ take $n=6$, $r=2$ and $d=2$. The exponent lists $(4,4,4,6)$ and $(4,4,4,4)$ recover grades zero and two respectively. The [exact calculation](ordinary.py) gives one dimension at grade zero and five at grade two. Thus Lemma 3 supplies six independent highest vectors. Here $S=491$ and $T=510$, so this particular lower bound alone does not decide the comparison.

## 3. How many scalar labels suffice

Put $D_n(\nu)=\dim\mathbf S_\nu\mathbb C^n$. The $Y$-highest polynomials of type $\nu$ on $n$ ordered sites form a module $E$ isomorphic to $\mathbf S_\nu\mathbb C^n$ by matrix Cauchy, with the symmetric group $\mathfrak S_n$ acting by permutation matrices. Let $E_0$ impose a cap of $k$ on the degree in $Y$ per site. Choose $L$ scalar exponents
$$
                \epsilon,\ 2+\epsilon,\ \ldots,\ 2(L-1)+\epsilon,
                           \qquad \epsilon\in\{0,1\}.
$$
Suppose $k+2L\le d$ and that every sum of $n$ of these exponents, allowing repetition, satisfies (5). By Lemma 3,
$$
          T\ge\dim\big(E_0\otimes(\mathbb C^L)^{\otimes n}\big)^{\mathfrak S_n}.   \tag{7}
$$
Indeed the tensor factors prescribe independent scalar exponents. Their simultaneous invariants with the $Y$ polynomials give exactly the corresponding symmetric inputs.

Write $j=\lfloor L/2\rfloor$, with $1\le j\le n$. Let $A_j$ be the alternating projector on the first $j$ positions in $E$. Put
$$
            \delta_0=1-\frac{\dim E_0}{D_n(\nu)},\qquad
            \delta_1=\binom nj\frac{\operatorname{tr} A_j}{D_n(\nu)}.
$$
We claim
$$
        T\ge (1-\delta_0-\delta_1) D_n(\nu)\frac{(L/2)^n}{n!}.                   \tag{8}
$$
By the branching rule a Specht module indexed by $\theta\vdash n$ with at least $j$ rows contains the sign of $\mathfrak S_j$ on restriction. Within each such irreducible summand the translates of the projector image span the summand. There are at most $\binom nj$ different translated subspaces since the stabilizer of the subset preserves the alternating condition. Working on each copy gives the dimension bound $\delta_1 D_n(\nu)$ for the sum of these types. The bound applies also to the corresponding types in $E_0$.

For a remaining shape $\theta$, the contribution per copy to (7) is $D_L(\theta)$ by Schur-Weyl duality and self-duality of Specht modules. If $f^\theta$ is the Specht dimension then the [hook-content formula](https://www.symmetricfunctions.com/schur.htm) and hook-length formula give
$$
         \frac{D_L(\theta)}{f^\theta}
             =\frac{\prod_{(i,l)\in\theta}(L+l-i)}{n!}
             \ \ge\ \frac{(L/2)^n}{n!}.
$$
This proves (8).

**The cost of the degree cap.** A useful bound for $k\ge2$ is
$$
             \delta_0\le\frac{n\binom p3}{\binom{n+2}3\binom{k+1}3}.            \tag{9}
$$
Sample a weight of $E$ by dimension. Its first coordinate $K$ counts the occurrences of the first basis vector in the tensor model of degree $p$. The normalized identity on one unitary copy of $E$ in that tensor power is a positive operator of trace one. For any three specified tensor positions the reduced operator commutes with $\mathrm U(n)$. The probability of seeing the first basis vector three times is at most $1/\binom{n+2}3$, since this unit tensor lies in the irreducible symmetric cube, on which the compression is scalar and has trace at most one. Summing over triples bounds $\mathbb E\binom K3$. A union bound over the $n$ coordinates proves (9), also for $p<3$. If $k\ge\nu_1$, Pieri gives $\delta_0=0$ directly.

## 4. A character estimate on a small set of positions

We give a bound in which an entire cycle contributes one fewer factor than its length. Denote the length of $\nu$ by $s$. Fix $0<\alpha<1$, assume $s\le\alpha n$, and choose $t,\rho$ with
$$
       \sqrt\alpha<t<1,\qquad 0<\rho<1-t.
$$
Define
$$
 \begin{aligned}
    \beta&=1-(t+\rho)^2,\quad
    B(\alpha,z)=\alpha\log(\alpha/z)+(1-\alpha)\log((1-\alpha)/(1-z)),\\
    E_j&=(1+2/\rho)^{2j}\exp\{-n B(\alpha,t^2)\},\qquad
    V=\prod_i\left(1+\frac{\beta\nu_i}{4n}\right).
 \end{aligned}
$$
For a permutation matrix $\pi$ acting on $j$ of the $n$ coordinates, let $l$ be its number of cycles there, including fixed points. We will prove
$$
                  \frac{|s_\nu(\pi)|}{D_n(\nu)}
                             \le E_j+ V^{-(j-l)} .                            \tag{10}
$$

**The flag integral.** Let $U$ be Haar unitary with columns $u_i$. Write $U_h$ for the first $h$ columns and $P_h=U_h U_h^{\ast}$. For any unitary $G$,
$$
             \frac{s_\nu(G)}{D_n(\nu)}
               =\mathbb E\prod_{h=1}^s
                        \det(U_h^{\ast}G U_h)^{\nu_h-\nu_{h+1}} .                  \tag{11}
$$
In the tensor product of exterior powers take the tensor of the unit initial wedges, one for each column of $\nu$. It generates the irreducible highest weight summand of type $\nu$. Averaging its rank-one projector gives the identity on that summand divided by its dimension. Taking the trace against $G$ gives (11).

Let $F$ be the image of $G-I$, of dimension $q\le j$, and let $P_F$ be its orthogonal projector. Outside an event of probability at most $E_j$,
$$
                       \|P_s P_F\|\le t+\rho .                                \tag{12}
$$
In fact for a fixed unit vector $v\in F$, $\|P_s v\|^2$ has the distribution of the sum of the first $s$ of $n$ independent mean-one exponential variables divided by the full sum, by normalizing a complex Gaussian. For the ratio to exceed $z=t^2$ the sum with weights $1-z$ on the first $s$ and $-z$ elsewhere must be positive. Exponential Markov at parameter $(z-\alpha)/(z(1-z))$ gives at most $\exp(-n B(\alpha,z))$ since $s/n\le\alpha$. A Euclidean $\rho$-net on the unit sphere of $F$ has size at most $(1+2/\rho)^{2q}$ by packing disjoint balls of radius $\rho/2$. Apply the estimate on the net and use $\|P_s\|\le1$. The zero-dimensional case is immediate.

For $h\le s$, the squared singular values of $U_h^{\ast} G U_h$ are at most one. The sum of their deficits from one is $\sum_{i\le h}\|(I-P_h)G u_i\|^2$. In this last sum replace $G u_i$ by $(G-I)u_i\in F$. Thus (12) and $\log x\le x-1$ bound the absolute integrand in (11) by
$$
           \exp\left\{-\frac{\beta}{2}
                       \sum_i\nu_i\|(G-I)u_i\|^2\right\}.
$$

**A Gaussian comparison.** Let $r_1\ge\cdots\ge r_q>0$ be the nonzero values $|z-1|^2$ for the eigenvalues $z$ of $G$, with multiplicities. The sum in the last display has the law of
$$
                 W(Q)=\sum_{i,d}\nu_i r_d |Q_{id}|^2
$$
for a Haar orthonormal $q$-frame $Q$ in dimension $n$. Indeed use the eigenvectors of $G$ in $F$ and apply $U^{\ast}$ to them.

Take an $n$ by $q$ matrix $Z$ of independent standard complex Gaussians of variance one. In its [QR decomposition](https://arxiv.org/pdf/math-ph/0609050#page=9) $Z=QJ$ with positive diagonal in $J$, the frame has the required law and is independent of $J$. This follows by left unitary invariance, since $J$ is determined by $Z^{\ast}Z$. By successive orthogonal projection each upper off-diagonal entry in column $d$ has mean zero and variance one, independently of the other such entries in the column and of its diagonal length, whose mean square is $n-d+1$. Consequently
$$
 \begin{aligned}
   \mathbb E(W(Z)\mid Q)
     &=\sum_{i,d}\nu_i |Q_{id}|^2
                   \left((n-d+1)r_d+\sum_{l>d}r_l\right)
       \ \le\ 2n W(Q).
 \end{aligned}
$$
The eigenvalue ordering is used here. By conditional Jensen and independence of the Gaussian entries,
$$
          \mathbb E e^{-\beta W(Q)/2}
               \le\mathbb E e^{-\beta W(Z)/(4n)}
               =\prod_{i,d}(1+\beta\nu_i r_d/(4n))^{-1}.                       \tag{13}
$$
We used the full expectation after paying $E_j$ for the exceptional flags.

**Cycles.** For a cycle of length $k\ge2$ the product of its $k-1$ nonzero $r_d$ is $k^2$, by evaluating $(X^k-1)/(X-1)$ at one. For $x\ge0$, convexity of $\log(1+x e^u)$ in $u$ therefore gives $\prod_d(1+x r_d)\ge(1+x)^{k-1}$ on this cycle. Apply this at each row of (13) to get (10). This keeps one product factor for every dimension of the image of $\pi-I$, even for long cycles.

## 5. Bounding the alternating component

Average (10) on $\mathfrak S_j$, using absolute values for the signed average. Inserting one symbol either makes a new cycle or joins an existing cycle in one of the available positions. Hence
$$
 \begin{aligned}
  \delta_1&\le\binom nj
      \left(E_j+\frac{1}{j!}\prod_{l=0}^{j-1}(1+l/V)\right)\\
      &\le \binom nj E_j+
                     \left(\frac{e^2 n}{j^2}+\frac{e^2 n}{jV}\right)^j .
 \end{aligned}                                                              \tag{14}
$$
For the first term in parentheses we used just one exceptional probability per permutation. Normalizing the sum by $j!$ is essential.

Assume (4). We will argue along a sequence with $V_c/R\to\infty$, reducing the fixed constant $c>0$ as needed before starting the argument. Take
$$
 \begin{aligned}
 n&=(1+\eta/2)a+O(1)\ \text{odd},\quad r=\lceil m/a\rceil,\quad
 L=\lfloor m/(8n)\rfloor,\quad j=\lfloor L/2\rfloor,\\
             k&=\lfloor a/16\rfloor,\qquad d=\lfloor a/8\rfloor,
                      \qquad\epsilon\in\{0,1\},\quad \epsilon\equiv m\pmod2 .
 \end{aligned}
$$
Then $n+2r\le b$ and $k+2L\le d$ eventually. Every sum $u$ of $n$ chosen exponents has the parity of $m$ and is at most $m/4$. We have $p=o(m)$ by (4). Consequently $M=m-u$ is even and at least $p$, and $M/(2r)$ lies between $a/3$ and $a/2$ eventually. Using consecutive even integers bracketing this average realizes (5). The parity of $n$ accommodates odd $m$.

By (9), $\delta_0=O(p^3/a^5)=o(1)$. Choose $\alpha<1$ with $s/n\le a/n\le\alpha$ eventually, and fix $t,\rho$ as in Section 4, all depending only on $\eta$. Then $j\asymp a/R=o(n)$ and $j/\sqrt n\to\infty$. Thus $\binom nj E_j\to0$ since its logarithm is at most $-n B(\alpha,t^2)+o(n)$ with $B(\alpha,t^2)>0$. Choose $c$ small enough that $V\ge V_c$. The second term in (14) goes to zero since $n/j=O(R)$ and $V_c/R\to\infty$. We conclude from (8) and $n!\le n^n$ that eventually
$$
                     T\ge D_n(\nu)\exp\{-n\log R-O(n)\}>0.                    \tag{15}
$$

## 6. Comparing the two dimensions

A direct upper bound by $D_a(\nu)$ times a scalar partition count would lose too much for a few large parts. We separate exactly the parts larger than a fixed multiple of $a$.

Let $K\ge2$ be a fixed constant to be chosen, and set
$$
 \begin{aligned}
  r_0&=\#\{i:\nu_i>Ka\},&\sigma&=(\nu_{r_0+1},\ldots),\\
  U&=\prod_{i=1}^{r_0}(\nu_i/a),& Q_0&=|\sigma|/a,\qquad x=\log(U/R).
 \end{aligned}
$$
We have $r_0=O(\sqrt a)$. Constants implicit in $O(a(r_0+1))$ in the next two estimates can be taken independently of $K$.

**The source.** Record the multiset of the scalar and first $r_0$ lower exponents at the $a$ sites. For each such multiset take a fixed ordering. By symmetry, the vector is determined by the coefficients at the chosen orderings. At each ordering the remaining letters have highest type $\sigma$ and give at most $D_a(\sigma)$ dimensions by matrix Cauchy. Their degrees determine the exponent of the initial homogenizing letter.

To bound the number of multisets, put $v=(m,\nu_1,\ldots,\nu_{r_0})$, $z_i=v_i/(a+v_i)$,
$$
        B_0=\prod_i(1+v_i/a),\qquad y=\min(1/2,a/(2B_0)).
$$
The logarithm of $\prod_{\gamma\ge0}(1-y z^\gamma)^{-1}$ over all nonnegative tuples is at most $2yB_0\le a$. The factor $\prod_i z_i^{-v_i}$ is at most $\exp(a(r_0+1))$. Also $B_0/a\le 2^{r_0+1}U/R$ eventually. Including $y^{-a}$ gives
$$
            S\le D_a(\sigma)\exp\{a\max(0,x)+O(a(r_0+1))\}.                   \tag{16}
$$

**The target.** In the Weyl dimension $D_n(\nu)$ retain all factors among indices after $r_0$. They give $D_{n-r_0}(\sigma)$. For $i\le r_0$, use the factors against indices with $\nu_l\le a$. Each factor is at least $\nu_i/(2n)$, since $\nu_i>2a$. There are $n-O(\sqrt a)$ such indices since $p=O(a^{3/2})$. The missed logarithms cost $O(\sqrt a\log a)=o(a)$ per row. Thus
$$
         \log D_n(\nu)\ge\log D_{n-r_0}(\sigma)+n\log U-O(ar_0).
$$
For the lower list compare with rank $a$ using only factors against the $n-r_0-a\ge\eta a/3$ extra zeros. Each contributes at least $\log(1+\sigma_i/n)\ge\sigma_i/((2+K)a)$. By (15), with $\kappa=\eta/(3(2+K))$,
$$
         \log T\ge\log D_a(\sigma)+n x+\kappa a Q_0-O(a(r_0+1)).               \tag{17}
$$

**Choice of constants.** There is a fixed $C_1$ independent of $K$ such that for $S>0$ these inequalities give
$$
 \frac1a\log\frac{T}{S}
   \ge \frac na x-\max(0,x)+\kappa Q_0-C_1(r_0+1).
$$
The coefficient of $x$ in the first two terms is in $[\eta/3,2]$ on either side of zero. Take $A>3(C_1+1)/\eta$. Choose $K$ with $1/K\le e^{-A}/2$, and then take $c$ so small that $c\le e^{-A}/2$, $2c\le\kappa$ and the restriction of Section 5 holds. Now
$$
              \log(V_c/R)\le x-A r_0+c Q_0 .
$$
Indeed on a part above $Ka$ the ratio of its factor in $V_c$ to $\nu_i/a$ is at most $c+1/K$. For $\log(V_c/R)>0$ substitution yields
$$
          \frac1a\log\frac{T}{S}\ge
                        (\eta/3)\log(V_c/R)-C_1.
$$
This proves the direct assertion in (4), including the zero source case by (15).

## 7. Consequences for possible failures

Fix $\eta>0$, decreasing it to at most one if necessary. We use the following three earlier proposals from this investigation. We give the dependencies to separate them from the new comparison.

* [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives $p=O_\eta(a^{3/2})$ in a failure. In a deviation bound $\sum_{i=3}^b|\lambda_i-u|\le E$ with $u\ge0$, the $b-a$ padded zeros give $(b-a)u\le E$, so $p\le (1+b/(b-a))E$.
* [Redistribution, (1)](../redistribution/Comparison.md#1-the-proposed-bound) requires $m+p>a^2/(10^{14}H^2)$. Thus $m>0$ and $R=O_\eta(H^2)$.
* [Equal coordinates, Theorem 1](../thin-classes/Thin.md#1-the-comparison) with the same zero argument gives $p=O_{\eta,\delta}(a)$ if $m\ge\delta a^2$ for any fixed $\delta>0$.

If (1) fails for the chosen $c$, take a sequence of failures with $a\to\infty$ and $V_c/\max(1,R)\to\infty$. Since $\log V_c\le cp/a$, the third estimate forces $R\to\infty$. The first two estimates now give (4), contradicting Section 6.

For (2) use $\log(1+cx)\ge\log(1+c)\min(1,x)$ for $x\ge0$. Also the $q$th elementary symmetric polynomial in the numbers $\nu_i/a$ is at most $c^{-q}V_c$. In the ordered sum over $q$ distinct indices, after any fewer than $q$ choices the remaining sum is at least $\sum_{i\ge q}\nu_i/a$. Hence
$$
        \left(\sum_{i\ge q}\nu_i/a\right)^q\le q!\,c^{-q} V_c .                 \tag{18}
$$
This proves (2). The inequality is valid simultaneously for all $q$. In particular for $q$ of order $\log\log a$, the right side after taking the $q$th root is $O_\eta(q)$.

**Scope.** The [single logarithm bound](../degree-histograms/Degrees.md#1-the-result) for $b$ remains the strongest general degree bound in this project. A third row of size comparable to $a\log a$ can still fit (1) when $R$ grows sufficiently fast. The present method needs a positive relative gap for the auxiliary sites, the projection estimate on flags and the dimension gain in (17).

## 8. An explicit full-height family

Use the parameters of Theorem 2. In particular $1\le g\le h$ and $m$ is even. The proposed label is a partition since $w<m$ and $2m+p<ab$. Take
$$
 \begin{aligned}
       n&=2a,\qquad r=a/(4h),\qquad L=a/(100h),\qquad j=a/(200h),\\
       k&=w,\qquad d=a/8,\qquad \epsilon=0 .
 \end{aligned}
$$
We have $ra=m$, $n+2r\le b$ and $k+2L\le d$. At any scalar grade used in (7),
$$
         u\le2nL=0.16m,\qquad p\le4096ah\le0.017m,\qquad
                      0.42a\le (m-u)/(2r)\le a/2 .
$$
Thus (5) holds by rounding to neighboring even integers. We have $\delta_0=0$.

For (14) take $\alpha=1/2,\ t=4/5,\ \rho=1/8$. Then $\beta=1-(37/40)^2>1/8$ and $B(\alpha,t^2)=\log(25/24)>0.04$. Since $j/n=1/(400h)$,
$$
 \begin{aligned}
    \frac1n\log\left(\binom nj E_j\right)
        &\le\frac{1+\log(400h)+2\log17}{400h}-0.04<-0.008,\\
    \log V&\ge (a-2)\log(1+64g/a)\ge63g .
 \end{aligned}
$$
The upper bound in the first line decreases in $h$ and the second line uses $\log(1+x)\ge x/(1+x)$. Now $e^2 n/j^2\le 80000 e^2/(10^6 h^2)$ and $e^2n/(jV)\le 400e^2 h e^{-63g}$. Their sum is below $0.6$ since $g\ge\log(2h)$. Thus $\delta_1<1/2$ and (8) gives
$$
                   T\ge\tfrac12 D_{2a}(\nu)(400h)^{-2a}.
$$

Recording just the multiset of scalar exponents in the source gives $S\le D_a(\nu)\exp(3\sqrt m)$. Indeed the number of partitions of $m$ is bounded by evaluating the partition product at $e^{-1/\sqrt m}$. Its logarithm is $\sum_{l\ge1}1/(l(e^{l/\sqrt m}-1))\le\sqrt m\sum_{l\ge1}1/l^2<2\sqrt m$. By the new factors in Weyl dimension,
$$
       \log\frac{D_{2a}(\nu)}{D_a(\nu)}
        \ge a(a-2)\log(1+w/(2a))
        \ge a(a-2)\frac{4096g}{2a+4096g}
        >2040ag .
$$
Here $g/a\le 10^{-6}$. The cost $\log 2+2a\log(400h)+3\sqrt m$ is less than $16ag$, using $\log(400h)\le\log 200+g$. These estimates imply the strict ratio in (3) once the source is positive.

**A source vector.** Use $a$ sites. Start with the $w$th power of the full determinant, with the first coordinate set to one. On a matching pairing all $a$ positions distribute $(m-w)/2$ edges as equally as possible, allowing repetition. Multiply by $(x_i-x_j)^2$ for each edge. This is highest with the desired lower exponents by the determinant and difference formulas. Its individual degrees are at most $w+2\lceil(m-w)/a\rceil<b$. Homogenize and average. On generic real inputs in the affine chart every summand is positive because $w$ is even. This proves $S>0$.

For instance, with $h=1$ and $a=10^6$, take $b\ge 2\,500\,000$. Then
$$
   \lambda=(ab-250\,000\,000\,000-4096\cdot999\,998,\quad
                  250\,000\,000\,000,\ 4096^{999\,998}).
$$
The ratio is greater than $\exp(2\cdot10^9)$. The comparison uses the count of independent highest vectors together with a bound on the source. It requires no enumeration of weight vectors at these degrees.

The [integer and rational checks](family.py) include the numerical inequalities used uniformly in $h$. The [finite representation tests](labels.py) and [character calculation](characters.py) check the intermediate formulas at much smaller ranks. The argument for all parameters is the proof above.
