# Capped growth for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and the earlier results on which it depends await independent mathematical review. There is no formal verification or numerical threshold.

We propose that in characteristic zero a degree ratio of two suffices for all sufficiently large smaller degrees. The remaining difficulty in the earlier binary comparison was a second row close to the first possible degree of a Schur specialization. Here we use exactly this proximity to force rapid growth of scalar coefficients. The argument keeps the degree cap in place while varying the number of sites. It uses only the first cohomology obstruction to lifting translation invariants.

## 1. Statement and dependencies

For $a<b$ and $\lambda\vdash ab$ write
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
 \lambda=(ab-m-p,m,\nu),\qquad p=|\nu|,\quad h=\ell(\nu),\quad e=p-h .
 \end{gathered}
$$
Work over $\mathbb C$, padding with zeros where necessary. Call $S>T$ a failure.

**Theorem 1.** For all sufficiently large $a$,
$$
                  \boxed{\quad b\ge 2a\quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
$$
This is an assertion about ordinary multiplicities. We make no assertion about the kernel of the canonical map. The unrestricted conjecture remains open here.

**Theorem 2.** Fix $C>2$ and $\kappa>0$. For $a$ sufficiently large there is no failure with
$$
 \begin{gathered}
   2a\le b\le Ca,\qquad a<p\le Ca,\qquad e\ge\kappa a,\qquad h\le a-2,\\
                \kappa a^2\le m\le (1/2-\kappa)a^2 .
 \end{gathered} \tag{2}
$$
For (1), the [linear bound, Theorem 1](../linear-degree/Linear.md#1-the-assertions) at relative gap one gives $m\gtrsim a^2$ and $b-a<p=O(a)$ in a failure. The [binary comparison, Theorem 8](../binary-lift/Lift.md#13-the-boundary-at-one-half) gives the margins on $m$ from above and $e$ from below. Pieri gives $h\le a-2$. Thus (2) suffices.

We prove Theorem 2 by supposing there is a sequence of failures in (2), with $a\to\infty$. Pass to a limit $m/a^2\to M$ and pass to further subsequences freely. Denote the binary comparison by [B](../binary-lift/Lift.md) and the linear bound by [L](../linear-degree/Linear.md). Theorem 2 uses B, Lemmas 3 and 5 and its character comparisons, and elementary parts of L. Its proof does not use the conclusions of those two papers about sequences of failures.

**Outline.** We first bound the cost of imposing the cap by one scalar coefficient. Far from the initial degree the binary argument pays for the entire coefficient with exponential room. Close to the initial degree we compare with a slightly lower grade on more sites. Then we prove a lower bound on the growth with the number of sites. The final upper bound uses two sites of equal degree and a family of multiplication maps on a linear factor. The two bounds conflict on successively shorter intervals.

## 2. A scalar count with one generator omitted

Let $X$ consist of a scalar letter $x$ and $h$ further letters $Y$. Put $V_k=\operatorname{Sym}^kY$ and $\mu=(m,\nu)$. A site is a monomial on $X$ inside a symmetric product. Its pair $(i,k)$ records its scalar degree and its degree in $Y$. Write
$$
 W_L(s)=[s_\nu(Y)q^s]\,h_L\left[
       (1+q+\cdots+q^b)\sum_{k\ge0}h_k(Y)-h_1(Y)\right] .                     \tag{3}
$$
The subtraction omits the pair $(0,1)$ only. In $W$ the cap $b$ is on the scalar exponent. In the original multiplicity the cap is on the total degree. A profile with counts $c_{ik}$ contributes the $\nu$ multiplicity in $\bigotimes_{i,k}\operatorname{Sym}^{c_{ik}} V_k$. It is permissible to split off ordered positions from one group when their new pairs have no other occurrences.

Put $F(j,f)=[s_{(jf-m-p,\mu)}]h_j[h_f]$, and put $K_j=F(j,b)-F(j-1,b)$. We use $j\ge a$ and $f\ge a$ with legal first rows by (2). As in [L, Section 2](../linear-degree/Linear.md#2-sites-and-centering), $F$ counts type $\mu$ in symmetric polynomials invariant under translation of all arguments, with individual degree at most $f$. In particular it increases weakly in either parameter. Set
$$
                          s_0=m-a-1,\qquad Z=W_a(s_0).
$$
For $a\le n\le b$ we claim
$$
 \begin{aligned}
 F(n,b)-F(n,a)&\le W_{n-1}(s_0),\\
 F(n,b)-F(n,a)&\le 2b W_{n-2}(s_0).
 \end{aligned} \tag{4}
$$

At each cap $i=a+1,\dots,b$ take the homogeneous part of degree $i$ in the last argument. Its kernel is the preceding space by symmetry. Its coefficients are translation invariant on $n-1$ sites, where we can enlarge the cap to $b$. Pieri bounds the increment by the sum of their multiplicities at types $\rho$ with $\mu/\rho$ horizontal of size $i$. Such types branch to $\nu$ at scalar grade $m-i$.

Write $P_u$ for the symmetric product of $u$ sites of total degree at most $b$, and $E(D)=\prod_{y\in D}(1-y)$. Let $C(s)$ count the $\nu$ component at scalar grade $s$ on $P_{n-1}$ killed by all $Y$ translations. Through $s_0$ this is the corresponding coefficient of $E(Y)P_{n-1}$. Indeed at fixed scalar grade homogenize the remaining letters with the initial letter. Their total degree including that letter is $(n-1)b-s\ge p+\nu_1$. Thus the initial-letter Weyl formula applies. The full translation kernel at scalar grade $s$ in type $\nu$ has dimension $C(s)-C(s-1)$. To see this use $E(X)P_{n-1}$ and branch, since every relevant $\rho$ has $2|\rho|\le 2(m+p)<(n-1)b$. Sum over $i$ to get the bound $C(s_0)$.

In the dual description of this kernel in the $Y$ letters, take the quotient by the coordinate sums in $Y$, truncating each site above total degree $b$. This follows by pairing monomials with factorial norms, so multiplication is adjoint to differentiation. The same multiplicities result on dualizing the letter action. In an orbit sum eliminate any single linear $Y$ site by summing its letter over all positions outside the others. This equals minus the sum on the occupied positions in the quotient. Each application removes a nonempty site, so $C(s_0)\le W_{n-1}(s_0)$.

For the second bound use the full translation quotient at each grade $m-i$. Eliminate all linear sites by the same procedure. Terms with at most $n-2$ occupied positions cost at most $W_{n-2}(m-i)$. In the remaining terms every position has degree at least two. Substitute the last position as minus the sum of the others. The resulting polynomials are symmetric in those others, all still of degree at least two. Terms over the cap vanish in the quotient. Thus another $W_{n-2}(m-i)$ suffices, with no injectivity required of the substitution on representatives. The monotonicity in Section 3 proves (4).

In particular, under failure,
$$
           \sum_{j=a+1}^n K_j<W_{n-1}(s_0),\qquad
           \sum_{j=a+1}^n K_j<2bW_{n-2}(s_0),\qquad Z>0 .                     \tag{5}
$$
Indeed $F(n,a)\le T<S=F(a,b)$, and $Z$ bounds the loss at $n=a$ by adjoining an empty site.

## 3. The product expansion and the binary estimate

We consider $a\le L\le(1+\xi)a$ with a positive constant $\xi$ that can be decreased finitely many times. For each list of vector degrees write $c_k=\sum_i c_{ik}$, $d=\sum_{k>0}c_k$, $l=L-d$. Choose $\theta_k\vdash c_k$ for $k>0$. Cauchy gives the contribution
$$
 \begin{aligned}
 N_\theta&=[\mathbf S_\nu Y]\bigotimes_{k>0}\mathbf S_{\theta_k}V_k,\\
 P_L(q)&=h_l(1,\ldots,q^b)\prod_{k>0}s_{\theta_k}(q^{u_k},\ldots,q^b),
              \qquad u_k=\mathbf1_{k=1},\\
 &\hspace{18mm} N_\theta [q^s]P_L(q).
 \end{aligned} \tag{6}
$$
Use $u_0=0$. Write $H$ for the maximum column height and
$$
                 \beta=c_1+\sum_{k,j}\binom{\theta'_{k,j}}2 .
$$
This is the initial scalar grade. The product is symmetric and unimodal about $(Lb+c_1)/2$ by the binary strings on each alphabet. This proves the monotonicity used in (4), also for $L\ge a-2$ and through $m+O(a\log^3 a)$. Adjoining an empty site gives monotonicity in $L$. The number of products is $\exp(o(a))$ as in B, Section 6.

**A comparison space inside the target.** Fix an even integer $D=4a$. Use eight extra sites for the pure factor $G$ obtained by multiplying four copies of the symmetrized pair $(x_1-x_2)^a$ when $a$ is even. For odd $a$ use $D=4(a-1)$ and exponent $a-1$ instead. This is bracket multiplication, or averaging over all positions. The factor is nonzero, translation invariant and unaffected by $Y$ shears. Multiplication embeds the highest space at $b-8$ sites of degree $a$ with lower rows $(m-D,\nu)$ into the target. Denote its dimension by $T'$.

In the ambient symmetric polynomials with ordered monomials orthonormal, setting the last $b-a$ arguments to zero is adjoint to adjoining that many empty sites and averaging. The kernel of this evaluation inside the image just constructed is orthogonal to the copy of dimension $F(a,a)$. Evaluation has rank at most $8Z$. Indeed sort terms by the number of sites of $G$ among the surviving positions. Zero gives nothing. At each other count the remaining factor in type $\nu$ has scalar grade $m-D$ and at most $a-1$ sites of cap $a$. Shift all its vector-linear sites up one scalar step, distinguishing them as a group by their vector degree. This embeds each fixed vector count at grade $m-D+c_1\le s_0$ into (3). Different counts stay separate and monotonicity in (6) applies. Hence
$$
                       T'\le T-F(a,a)+8Z<9Z .                                \tag{7}
$$

**Lemma 3.** There are $\gamma,\xi>0$ such that through grade $m+O(a\log^3 a)$ the sum of all terms in (6) with $d-H<\gamma a$ is at most $\exp(-c a)Z$ for some $c>0$. For each fixed $\epsilon>0$ the same estimate holds when $m-\beta\ge\epsilon a^2$, on possibly decreasing $\xi$ depending on $\epsilon$.

**Proof.** It suffices first to prove exponential savings along every sequence with $L/a\to1$ and either $d-H=o(a)$ or $m-\beta\ge\epsilon a^2$. Failure of uniform constants would give a sequence with the margins tending to zero and the logarithmic saving divided by $a$ tending to zero or less. Take a contributing product. For $q=e^{-t/a}$ the scalar coefficient is bounded by $q^{-s}P_L(q)$. The target of B, Lemma 3 for $T'$ uses $b-8-r$ sites of degree $a$, with $r=O(\sqrt a)$ even, at binary difference
$$
                 w'=(b-8)a-2(m-D)-p .
$$
At bounded $t$ the scalar comparison is exactly the tilted comparison of B up to $\exp(o(a))$. Indeed replace the alphabet through $b$ by the one through $b-k$ on small degrees. For $k\le\sqrt a$ and $H\le(1-c')a$ the log cost is $O(\sum k c_k/a)=O(1)$ by the hook-content formula. The shift of the lower endpoint at $k=1$ only decreases the old value. Changing the scalar grade by $O(a\log^3 a+ra)$ costs $\exp(o(a))$. Here and below these estimates are uniform on each fixed compact interval. The groups at $k\ge\sqrt a/4$ have $O(\sqrt a)$ sites and are ordered and restored exactly as in [B, Section 7](../binary-lift/Lift.md#7-comparing-the-hook-lengths-in-the-two-orientations), also for the enlarged old alphabet. For the rectangular ratio use sides $L,b$, then decrease the target site degree from $L$ to $a$. Each change to a numerator length costs $O((L-a)/a)$ per box, including in the pure Gaussian. It costs $\exp(o(a))$ when $H\le(1-c')a$. In fact this separation holds here since $\binom H2\le m+o(a^2)$ and $M<1/2$.

If $d-H$ has positive limiting proportion and $m-\beta\ge\epsilon a^2$, B, (18) gives an exponential gain. The target maximum exceeds $w'$ by a fixed positive multiple of $a^2$, and the pure count is comparable to $a$. Thus the gain holds at the minimizing tilt by B, Lemma 5 and gives the required saving by (7).

If $d-H=o(a)$ and $d=o(a)$, use the redistribution in B, Section 8 with a sufficiently small fixed fraction of new sites. The new column cost is then below $m$ by a positive multiple of $a^2$. Otherwise pass to $H/a\to x>0$. There is a single long column in a fixed degree $k$. Use the deletion in [B, Section 13](../binary-lift/Lift.md#13-the-boundary-at-one-half) with $A=\lfloor\alpha a\rfloor$ bottom boxes. At $k=1$ we have $p-c_1\ge\kappa a-o(a)$, since $\theta_1\subseteq\nu$. Rebalance the removed letters and the other groups into $2A$ factors of size at least two. At $k\ge2$ split the removed factors into $kA$ singletons. In both cases the new groups have total size $s'=\rho A+o(a)$ with fixed $\rho=2$ or $k$. The initial column cost drops by at least
$$
             A(H-A)-(s')^2/2-o(a^2)\ \ge\ xAa/2 .
$$
For clarity, the factors in the comparison for $t\ge1$, after removing the largest binary monomials, are as follows. Deletion costs $\exp(O_x(A))$ by the run of $H-o(a)$ unit rows. The retained list costs $\exp(o(a))$ by B, (18). Fill the new groups with distinct entries among the first $\lfloor\sqrt\alpha\,a\rfloor$ levels. Beyond the standard tableau weights used to select the summand this gains at least
$$
       \exp\{s'\log(1/\sqrt\alpha)-O_{x,\rho}(s')-t\sqrt\alpha\,s'-o(a)\}.
$$
Restoring the maximum gives at least $\exp(txA/3)$ on any fixed compact interval for large $a$. For $0\le t\le1$ the same binomial gain holds with an $\exp(O_{x,\rho}(s'))$ cost. Choose $\alpha$ small first, then use the compact interval given by the drop in column cost. This is exponential gain as required. The proof includes the case where the old grade differs from the initial one by $o(a^2)$. This proves the lemma.

## 4. Growth near the initial grade

Fix $\gamma$ from Lemma 3 and disregard exponentially small terms when explicitly indicated. On taking $\xi$ and a fixed $\epsilon$ sufficiently small, the remaining products
$$
                d-H\ge\gamma a,\qquad m-\beta<\epsilon a^2                    \tag{8}
$$
satisfy, for some fixed $\sigma>0$,
$$
                d\ge\sqrt{2m}+20\sigma a,\qquad H\le a-20\sigma a .
                                                                                \tag{9}
$$
Indeed $2\beta\le dH+2d$. We decrease $\sigma$ freely, and take $\xi<\sigma/100$.

We give the growth estimates used below. They apply to each product separately after its initial monomial is removed. For an alphabet of consecutive levels $0,\ldots,F$ the [principal specialization](https://www.symmetricfunctions.com/schur.htm) has one denominator length per hook and numerator lengths $F+1+j-i$ at boxes $(i,j)$. In (6) these numerator lengths are bounded below by a fixed positive multiple of $a$. Write $f_s$ for the shifted coefficients, zero at negative indices. For $u$ an integer with $\sqrt a\le u\le c_0 a$ and $0\le s\le u^2$ we have
$$
                           f_s\ge2 f_{s-16u}.                                 \tag{10}
$$
Here $c_0>0$ is sufficiently small depending on the lower bound on numerator lengths. This holds also without numerators, and for the shortened alphabets below as long as we stay on the increasing side.

Indeed at least $u$ hooks have length at most $u$ by the last boxes in a standard numbering, using at least $u$ boxes altogether. In the logarithmic derivative the positive contribution to $s f_s$ is at least $15u^2 f_{s-16u}$ for $s\ge16u$. Each numerator length $b'$ subtracts $b'\sum_{j\ge1} f_{s-jb'}$. By induction using (10) below $s$ and monotonicity, the total subtraction is $O(a^2\exp(-c a/u)) f_{s-16u}$, less than $u^2 f_{s-16u}$ for small $c_0$. This proves (10).

Also, for $0\le z<s\le c_0^2a^2$ on the increasing side,
$$
                  f_s\le \frac{C_1 a\lceil\sqrt{s+a}\rceil}{s}
                            \exp(C_1az/(s-z))f_{s-z} .                        \tag{11}
$$
Decrease $c_0$ to allow rounding. As in [L, Section 4](../linear-degree/Linear.md#4-lower-and-upper-growth-of-scalar-coefficients), dropping the subtraction gives $s f_s\le 2a\sum_{i<s} f_i$. Iterate the bound on partial sums and use (10) to sum backwards from $s-z$. All applications use $s$ below the indicated upper bound after decreasing $\epsilon$.

## 5. A lower scalar grade

Let $H_0=\log a$, $J=\lceil a^{19/20}\rceil$, $s_-=m-\lceil C_2a\rceil$ with $C_2$ sufficiently large and fixed. Uniformly for $a\le L\le(1+\xi)a$ we claim
$$
 \begin{aligned}
 W_L(s_-)&\le C_3 Z,\\
 W_L(s)_{\text{some }k\ge J}&\le \exp(-a^{1/4})Z
                          \quad(s_-\le s\le m+a H_0^3).
 \end{aligned} \tag{12}
$$
We include details of the changes to L, Sections 3 and 5 to 6.

**Large vector degrees.** First prove the second line with $\exp(-2a^{1/4})W_L(s_-)$ on the right. At a largest vector degree $d'\ge J$ choose $K=\lfloor d'/(2I)\rfloor$, $I=\lfloor a^{2/3}\rfloor$. Include $K-1$ other sites of vector degree at most $H_0^6$. Among them include all such sites in the first $K_0=\lceil H_0^7\rceil$ largest scalar exponents. Redistribute the selected vector degrees into distinct degrees in $[I,4I]$ avoiding all others. There are at least $(I/8)^{K-1}$ ordered choices by the bounded partial sum construction of [L, Section 3](../linear-degree/Linear.md#3-concentration-and-redistribution). The input dominates each new list, by the small proper suffixes. Thus the ordered tensor products inject by successive two-position transfers. Reset the $K_0$ scalar exponents to distinct levels below $m/(20a)$ avoiding all other levels on sites of final vector degree above $H_0^6$. All reset positions are now in those large degrees. Their old sum was at least $K_0 m/(3a)$, so the new grade is below $s_-$. No scalar cap is exceeded and no forbidden pair created. The reverse cost is at most
$$
               (p/I)^K(1+H_0^6)^K\exp(O(H_0^8))
$$
including the old and new data of the reset positions. This follows by identifying the ordered new sites, then undoing the scalar resets and recording the old small degrees. This cost and polynomial grade counts give the assertion since $K\gtrsim a^{17/60}$ and $p/I^2=O(a^{-1/3})$.

**Shortening the alphabet.** Choose a small constant $\delta>0$ compared with $\gamma,\sigma,\kappa$, put $D_1=a-\lfloor\delta a\rfloor$, $q_0=\lfloor2\delta a\rfloor$. In products (8) at grade $s_-$ we can replace the upper scalar endpoint by $D_1$ and add $q_0$ pure positions without decreasing the coefficient. In fact the numerator lengths for the shortened products are at least $l+q_0+\gamma a/2$ by $d-H\ge\gamma a$ and small $\xi,\delta$. Their centers are above $m$ by (2). Choose $\epsilon$ small enough for (10) with $u=\lceil\sqrt{2\epsilon}a\rceil$ for all these products.

For detail, first bound the old product by its infinite specialization. Divide the numerator lengths of the shortened product with $l$ pure positions into $q_0$ batches of bounded size. At a step increasing the pure count from $j-1$ to $j$ the factor is $(1-q^{D_1+j})/(1-q^j)$. If $f$ denotes the current shifted coefficients, the gain at index $s$ is at least $f_{s-j}-f_{s-j-D_1}\ge f_{s-j}/2$. Inverting a batch instead gains at most
$$
                f_{s-j}\sum_{k\ge1} C_\delta^k
                        2^{-\lfloor k\gamma a/(32u)\rfloor}
$$
by (10), since using $k$ parts costs at least $j+k\gamma a/2$. This is smaller for sufficiently small $\epsilon$. Multiply by the remaining inverse factors and repeat, as in L, (14). This proves the comparison through $s_-$.

**Using the target.** The small vector degrees of these shortened products on $L'=L+q_0$ sites have total dimension at grade $s_-$ at most a constant times $T'$. Here are the details for using [L, Section 6](../linear-degree/Linear.md#6-a-bound-independent-of-the-degrees) at the present parameters. Raise every scalar exponent by one. Replace each $Y_i$ by $Y_i-Y_0$, polarize the auxiliary position into $\lceil p/J\rceil$ positions of cap $J$ after homogenization, and average. This is injective by recovering the positions with scalar exponent zero and setting their vectors to zero. The result is invariant under $Y$ translations. All individual degrees are at most $D_1+J+1$. Filter by the order killed by the common scalar derivative. Applying the last nonzero derivative to each graded piece gives a direct sum of translation invariants at distinct grades. Retain a parity with at least half the dimension and, if needed, multiply by the nonzero translation invariant cubic $\sum_{i=1}^3(x_i-\bar x)^3$ on three new sites to match the parity of $m-D$.

At resulting grade $i'$ put $N=m-D-i'$ and $r=\lceil N/(2\lfloor a/2\rfloor)\rceil$. We have $N\ge p$ and $r\ge 10/\delta$ for large $C_2$. With two auxiliary arguments use $z=x_C-x_E$ and send $f$ to
$$
                  z^{N-p} f\big((x_i,zY_i-x_i(Y_C-Y_E))_i\big).
$$
This solves both translations and the shear equations. Homogenize the two arguments to degree $ra$ each, polarize each into $r$ sites of degree $a$ and average, padding up to $b-8$. The count fits since
$$
          L'+\lceil p/J\rceil+3+2r\le (1+\xi+2\delta+2M+o(1))a < 2a .
$$
To recover the largest $N$ in a relation, select $r$ pure exponents even and above $D_1+J+1$, summing to $N$, each at most $a$. They exist by distributing the even deficit from the upper endpoint. Only the auxiliary arguments can supply them and this uses their full scalar degree. The coefficient from $z^N$ is nonzero by evenness, and multiplication by empty sites is injective. Descend in $N$. This proves the dimension bound. By (7), Lemma 3 and the large vector degree estimate just proved, we get (12).

## 6. The first lifting obstruction

We need a lower bound for the increments $K_j$ at cap $b$. Put $R_v=\operatorname{Sym}^v(\bigoplus_{i=2}^b\operatorname{Sym}^i X)$. Derivatives on $R_v$ drop terms falling below degree two in a site. Write $H^q$ for the cohomology with differential $\sum_i\partial_i\epsilon_i$, using common derivatives and exterior multiplication by letter $i$. Include the exterior letters in the weights. We claim, uniformly for $a<j\le(1+\xi)a$,
$$
 K_j\ \ge\sum_{v\in\mathcal V}
       [s_\mu]h_{j-v}(X)\operatorname{ch} H^0(R_v)-\exp(-c a)Z               \tag{13}
$$
for every subset $\mathcal V$ of $0,\ldots,j$.

Indeed $K_j$ counts the common kernel on $j$ positive sites, by the [positive-site sequence](../degree-shift/Comparison.md#3-what-the-increments-count) since $2m+p\le(j-1)b$. Filter by the number $v$ of sites of degree at least two, in increasing order. The graded pieces are $h_{j-v}(X) R_v$. By the long exact sequences the total loss from the sum of the kernel dimensions is at most the sum of the first cohomology dimensions of these pieces. To see the bound without repeated losses, each connecting map uses part of the preceding first cohomology, and its quotient maps into the next first cohomology. Equivalently one may bound each connecting rank by the sum over all the pieces, paying an immaterial factor $j+1$.

**Resolving the low degrees.** The Koszul resolution of $R_v$ by the generators of degrees zero and one has term $P_u\otimes\bigwedge^r(\mathbb C+X)$ in position $r=v-u$. This follows by setting independent polynomial variables equal to zero in the symmetric algebra. The resolution commutes with the derivatives. The exterior term has a two-step filtration with trivial derivative action on the factors $\bigwedge^l X$, $l=r,r-1$. Omit invalid indices. Successive long exact sequences therefore bound $H^1(R_v)$ by contributions
$$
                      H^{r+1}(P_u)\otimes\bigwedge^l X .                        \tag{14}
$$
Throughout keep **only types of length at most $v+1$ before multiplication by $h_{j-v}$**. This is valid on the original one-cochains $R_v\otimes X$ by Pieri, hence also when bounding their cohomology type by type.

In (14) the type $\eta$ on $H^{r+1}(P_u)$ is contained in $\mu$ and has size $m+O(a)$. For $r=0$ it requires $ub\le 2m+O(a)$. For $r\ge1$ it requires
$$
                               ub\le m+O(a).                                  \tag{15}
$$
For completeness, put $t=r+1$ and $A=ub-|\eta|+t$. The Laplacian on $t$-cochains at this weight is
$$
          \sum_i E_{i0}E_{0i}+tA-\sum_{i,k} E_{ki}\epsilon_i\iota_k ,
$$
where zero indexes the homogenizing letter and $\iota$ is contraction. On polynomial type $\rho$ in the $X$ letters the last sum before subtraction has eigenvalue $\sum_{i\in I}(\eta_i-i)+\binom t2$, where $I$ records the rows of the vertical strip $\eta/\rho$. This follows by the quadratic Casimir calculation in [Adding linear sites, Section 3](../polarized-quotient/Comparison.md#3-lifting-the-equations). It is at most $\rho_1+1+p$ since $\sum_{i\ge2}\eta_i\le p$. The first sum is at least $\rho_1-A$ by commuting the first pair on a highest vector. Hence for $t\ge2$ the Laplacian is positive if $(t-1)A>1+p$. At $t=1$ use nonnegativity of the first sum and $\eta_1\le m$. This gives the claims.

**The cost of the exterior letters.** Bound (14) by cochains, keeping the length restriction. For $r\ge1$ expand $\bigwedge^{r+1}X\otimes\bigwedge^l X$ by Pieri before combining with $P_u$. Its shapes $(2^n,1^{D_2})$ satisfy $n+D_2\le v+1$ and $2n+D_2=r+1+l$, hence $D_2\le 2u+2$. After branching off the scalar, the shapes in $Y$ have the same form with $D_2\le 2u+4$ and $n+D_2\le v+1$. The factor $h_{j-v}(X)$ supplies one horizontal factor $V_k$. In $P_u$ the scalar grade is $m+O(a)$. Exchange the initial and scalar variables. This preserves the vector type and leaves scalar grade $O(a)$ by (15). We can bound the requested multiplicity by branching $\mu$ at scalar grade $m$ and type $\nu$. All counts of strip sizes and grades here are polynomial.

We explain why these cochain contributions are exponentially small relative to $Z$. In the reflected $P_u$ we have $u/a\le M/2+o(1)$. At scalar grade $O(a)$ there are $\exp(o(a))$ profiles of scalar and vector pairs. For example evaluate the generating product for nonzero pairs at both variables $\exp(-a^{-1/3})$ and sum its logarithm using $(e^x-1)^{-1}\le1/x$. Empty sites are forced. For one such profile retain its symmetric groups. Put back $(2^n,1^{D_2})$ by $n$ equal double sites at scalar zero and $D_2$ linear sites at distinct levels. Indeed $\operatorname{Sym}^n V_2$ contains $(2^n)$ by the determinant of the symmetric matrix, and vertical Pieri suffices. Raise old double levels by one and old linear levels by $D_2$ to keep them separate. The scalar cost is at most
$$
                 D_2 u+\binom{D_2}{2}+O(a)\le4u^2+O(a).
$$
The new positive site count is at most $u+v+1$. Old scalar exponents or vector degrees above $a/4$ occur at only a bounded number of positions. Split those positions off as ordered factors, divide their vector degrees and the horizontal factor into boundedly many parts of size at most $a/4$ by polarization, and reset their scalar levels. Assign fresh scalar levels in $[0,3a/4]$ for these parts, including the horizontal factor if nonzero. This is possible since each positive degree uses at most $u+D_2+1$ distinct levels before the boundedly many additions and $3M/2<3/4$. The new doubles use just one such level. Zero degree factors can be dropped. All changes cost $O(a)$ in scalar grade. Retain the original linear sites with exponent at most $a/4$ before the shift, which then fit since $D_2\le Ma+o(a)$. These operations are inclusions of vector representations. We may drop pure positions.

There remain a positive fraction of $a$ free sites in B, Lemma 3 for $T'$, since $u+v+1\le(1+\xi+M/2+o(1))a$. The unused scalar grade is at least $(M-M^2-o(1))a^2$ and at most $(M+o(1))a^2$. We need a binary highest multiplicity here. Decompose the occupied product by Cauchy, retaining the chosen scalar weight. Its vector multiplicity times that weight dimension, summed over the labels, dominates the profile count. The free Gaussian has sides $a$ and at least $(1-\xi-M/2-o(1))a$.

The unused grade is therefore in the interior of the free rectangle by a quadratic margin at both ends. At that grade its weight dimension is exponential in $a$, by B, Lemma 5 applied to the nearer end, or by partitions in a smaller square and unimodality. For the latter proof use a square of side $\lfloor c a\rfloor$ of area less than the margin. Its largest coefficient is exponential by the central binomial coefficient and division by the area plus one. Thus at every tilt the product after extracting the requested monomial gains this exponential factor. Its maximum exceeds the requested weight by a quadratic margin, since the specified occupied weight exists. B, Lemma 5 applies to the whole product, of the right parity by the even reserve in B, Lemma 3. This gives the exponential saving by (7).

For $r=0$ we have $u/a\le M+o(1)$. Without reflection, branch off $x$ in the cochains and put the extra linear and horizontal vector factors at fresh scalar levels through $b$. To make room at level zero, first move each occupied linear level up one until the first vacant level, leaving all higher levels unchanged. The cost is at most $u$. The inverse record needs only the first vacancy and the added pairs. This bounds the sum by a polynomial times the sum of $W_a$ at grades $m+O(a)$ with $d\le u+2$. All such products have $\beta\le(M^2/2+o(1))a^2$ and are negligible by Lemma 3. This finishes (13).

## 7. Passing from increments to scalar gaps

Take $a\le L$, $10\le t\le\sigma a/100$ and $n=L+t+2J\le(1+\xi)a$. Put $b_0=n-t+1$ and $g_v=m-b_0+v$. For $1\le v\le L+1$ let $A_v(s)$ be the $\nu$ multiplicity at scalar grade $s$ in $R_v$ killed by $Y$ translations. Then
$$
       W_n(s_0)\ \ge\ \sum_{v=1}^{L+1}
                (A_v(g_v)-A_v(g_v-t))-o(Z).                                  \tag{16}
$$
Here and below $o(Z)$ errors are uniform over the indicated ranges.

To prove this, use (13) for $b_0\le j\le n$ and (5). On the $Y$ kernel the scalar derivative still acts, so its kernel on grade $s=m-j+v$ has dimension at least $A_v(s)-A_v(s-1)$. In type $\nu$ this counts all types in $H^0(R_v)$ that branch to $\nu$ at grade $s$. By Pieri the only extra types beyond the increment have first part $s+u$ with $u>j-v\ge 2J$, and the remaining shape interlaces $\nu$. At fixed $u$ their sum is bounded by the $\nu$ multiplicity after appending a factor $V_u$ to $R_v$ at grade $s+u$ of the old sites, by branching at the full first part. Put this factor at a fresh scalar level through $b$. There are at most $p/(2J)$ previous sites of this degree. The old profiles already omit $(0,1)$. The choice of level costs at most a polynomial and (12) absorbs all these errors after padding with empty positions. Sum the adjacent differences to obtain (16).

We detail two estimates for using (16) with a finite cap. Terms with scalar lists not exceeding $b-J$ can first be computed without the upper total cap, at the expense of the dimension of profiles with some $k\ge J$. Indeed the capped space is a derivative submodule in the uncapped one, and the kernel on it is the intersection. The lost multiplicity is bounded by the ambient quotient. These errors sum to $o(Z)$ by (12). For the uncapped $Y$ calculation use the quotient by the $Y$ coordinate sums, dual to the kernel, at fixed scalar multiset. Order the positions and take invariants under permutations of equal scalar exponents. Each exponent zero requires vector degree at least two and exponent one requires at least one. Exponents at least two are free. Eliminating a free position by the coordinate sum has no relations on the remaining vector letters, since the other minimum degree conditions define an ideal independent of that position before taking the quotient. Equivalently the constrained tensor is free over the coordinate sums by changing that free variable to the sum. If the chosen scalar level occurs only once it is fixed by the stabilizer.

From grade $g_v-t$ add $t$ to the largest scalar exponent. This gives an injection of the uncapped quotient for each list, since the old maximum exceeds two, the stabilizer only decreases, and no lower degree restriction changes. The output list determines the input. It has first gap at least $t$, where the first gap is the difference between the two largest exponents. At $v=1$ the only possible scalar degree is too small for the grades in question with the cap. Use this injection when the original maximum is at most $b-J-t$. Consequently the right side of (16) counts at least the sum of the uncapped quotient dimensions on lists at $g_v$ with maximum at most $b-J$ and first gap below $t$, less $o(Z)$ and the following cost.

**Large scalar levels.** The total cost of the omitted lists at $g_v-t$ with a larger maximum is
$$
                             O(a/t)\,W_n(s_0)+o(Z).                           \tag{17}
$$
We prove this together with a second estimate. Put
$$
                   s_1=s_0+\lfloor\sigma a\rfloor .
$$
At grade $s_1$ in $W_L$ the profiles in which **two** scalar exponents exceed $b-d/2-3\sigma a$ have total dimension at most
$$
                             O((a/t)^2)W_n(s_0)+o(Z).                          \tag{18}
$$

First note a consequence of (6). At a fixed $d$ and fixed vector counts, adding $t$ pure positions dominates the original coefficient at grade $s_0-k(l+t)$ multiplied by $c t^k$, for $k=1,2$, up to a constant and negligible deep terms as specified next. Here $l$ is the starting pure count. The pure Gaussian at $l+t$ divided by the one at $l$ is
$$
                         \prod_{j=l+1}^{l+t}\frac{1-q^{b+j}}{1-q^j}.
$$
For a product (8) the coefficient gain at a single step is at least half the coefficient one step length $j$ earlier by (10), since $b$ is much larger than the doubling length. This holds throughout grades through $s_0$ for all intermediate pure counts. Applying successively the lower bound by the identity plus half this shift, and retaining $k$ distinct steps, proves the assertion. One may use $t-1$ steps instead for $t\ge10$. Terms outside (8) at the lower grade cost exponentially little by monotonicity and Lemma 3.

For (17) drop the kernel condition. At a given $v$ select a largest position in the list. It has scalar exponent at least $b-2\sigma a$. The number of distinct nonnegative scalar levels is at most $\sqrt{2m}+O(1)$ by their sum. Change the selected exponent to an absent positive level at most $\sqrt{2m}+2\sigma a$, keeping the vector degree, with at least $\sigma a$ choices. The new pair is separate. There are still exactly $v$ nonempty sites, so $v$ is recovered on padding to $L+1$. For each resulting profile, identifying the changed position costs $O(a)$ possibilities. Its old scalar value follows from the prescribed grade. Thus after dividing by the choices there is only a constant cost, summing over $O(a)$ possible new grades. If the changed site is pure the count $d$ still stays fixed. The grade has decreased by at least $b-\sqrt{2m}-4\sigma a$. Whenever $d\ge\sqrt{2m}+20\sigma a$ this takes us below $s_0-(L+1-d+t)$, since $g_v\le m$. Apply the one-step gain just proved, using the pure count $L+1-d$. If $d$ violates this bound all resulting terms are negligible by (9) and Lemma 3. This proves (17).

For (18) make the same change at the two indicated positions, using distinct new levels. There are $\gtrsim a^2$ choices, $O(a^2)$ choices of positions for the inverse and $O(a)$ choices of the old first exponent since the sum is determined. Summing $O(a)$ grades gives cost $O(a^2)$. The drop is at least
$$
                   2b-d-2\sqrt{2m}-10\sigma a
                          \ \ge\ s_1-s_0+2(L-d+t)
$$
when (9) holds, by $b\ge2a$ and small $\xi,\sigma$. Use two pure steps. This proves (18). No independence of the different choices at the same output is required in these counts. At each selected pair the old symmetric group embeds in the group on the untouched positions times the ordered factors that were moved.

## 8. The lower bound over an interval

**Proposition 4.** In the setting of Section 7 there is a constant $c>0$ such that
$$
                        W_n(s_0)\ge c(t/a)^3 W_L(s_1).                          \tag{19}
$$
All constants are independent of the interval.

Pass to profiles of $W_L(s_1)$ with $d$ satisfying (9). The other counts cost $o(Z)$. Profiles with first gap greater than $\sigma a$ have total dimension at most $W_L(s_1-\lfloor\sigma a/2\rfloor)$. Lower the uniquely largest exponent by that amount. It is still uniquely largest and the move is reversible. By (10), decreasing $\epsilon$ in (8) if necessary, the bound is at most a quarter of $W_L(s_1)$ plus $o(Z)$. Omit also the profiles in (18).

Delete empty positions, raise each remaining pure exponent by one and call the new number of sites $v-1$. All now have total degree at least two. Let $x_1\ge x_2$ be their two largest scalar exponents. Their difference is at most $\sigma a+2$ and
$$
          x_1\le b-d/2-\sigma a,\qquad
          K=g_v-(s_1+v-1-d)=d+a+2-b_0-\lfloor\sigma a\rfloor .
$$
Here $d-2\sigma a\le K\le d$. We need to spend $K$ scalar steps while adding a position whose scalar exponent is unique. Keep this new position constant in $Y$. At a fixed output scalar multiset with a fixed choice of this position, eliminating its vector by the coordinate sum shows that the remaining profiles give a direct sum in the uncapped quotient of Section 7.

If $x_1<K-3\sigma a$, replace the largest exponent and give the new position an exponent so the new two values sum to $K+x_1$ and have difference in $[1,t-1]$, the new position larger. There are at least $t/3$ choices by parity. The two values exceed the old maximum and are at most $b-J$. The output determines $d,K$, then the old maximum, and the shifted pure sites and the original number of empty positions are recovered.

Otherwise $x_2\ge d-7\sigma a$. Choose the new position at an absent scalar level $I$ between $3$ and $d-10\sigma a$. There are $\gtrsim a$ choices by (9) and the distinct level bound, since the grade is $m+O(a)$. Raise the two largest old levels to a pair summing to $x_1+x_2+K-I$ with difference in $[1,t-1]$. Both exceed $x_1$, are at most $b-J$, and there are at least $t/3$ choices. The splitting of the selected old positions preserves multiplicity. At a fixed output scalar multiset there are $O(a)$ choices for $I$. Once fixed, the two largest positions are recognized. For fixed remaining pairs we know $d,K$ and the old first sum. The old first gap costs $O(a)$ records. Thus the total input dimension in this case times $c t/a$ is at most the sum of the small gap dimensions. The two cases may overlap and a factor two suffices. Combining with (16) to (18), using $Z\le W_n(s_0)$, proves (19), even with the stated weaker power.

## 9. A preliminary bound near the end of the intervals

Put $H_0=\log a$. We will show that, for a sufficiently small fixed $\tau>0$ and $L=\lfloor(1+\tau)a\rfloor$,
$$
                         W_L(s_0)\le\exp(H_0^{10}) Z.                           \tag{20}
$$
This is the only part needing the extra distance between $L$ and the height bound $h\le a-2$.

Suppose the reverse strict inequality holds along a subsequence. For grades $s_0\le s\le s_0+\sigma a$ the terms with $s-\beta\ge a^2/H_0^6$ contribute at most $\exp(H_0^8)Z$ by (11), (12) and Lemma 3. For the remaining terms (10) gives a saving greater than any fixed power of $a$ when comparing the coefficient a fixed positive multiple of $a$ earlier to the current one. Consequently for every fixed $c>0$ and $A>0$,
$$
                    W_L(s-ca)\le a^{-A} W_L(s)                               \tag{21}
$$
eventually, rounding the shift up. Here and below we use $A$ arbitrarily large to absorb fixed polynomial factors.

Set $\omega=\tau/8$ and take $s=s_0+\lfloor 4\tau a\rfloor$, with $4\tau<\sigma$. We can restrict to $d\ge L-\omega a$. Indeed for $l=L-d\ge\omega a$ shorten the pure count by $2J+10$. The loss from each decrement from $l'$ to $l'-1$ at fixed grade is at most the coefficient $l'$ grades earlier with count $l'$. This follows by the Gaussian recurrence, or the ratio $(1-q^{b+l'})/(1-q^{l'})$. For the recurrence, the difference counts partitions having exactly $l'$ positive parts, from which one subtracts one at each part. Sum using (21) and monotonicity in pure counts. Thus those terms are bounded by
$$
        W_{L-2J-10}(s)+o(W_L(s))
              \le O(a^3)W_L(s_0)+o(W_L(s))=o(W_L(s))
$$
by (19) at $t=10$. We may also discard profiles with any $k\ge J$ by (12).

We justify a more detailed description of the remaining scalar profiles. In (6) put a separate variable at each scalar level and vector degree, then apply the semistandard tableau formula. All coefficients are nonnegative. Thus one can discard a set of profiles supported only by exceptional products at the cost of those products. We retain profiles admitting at least one realization with
$$
    s-\beta<a^2/H_0^6,\qquad d-H\ge\gamma a .
$$
In this realization the entries in a column of length $H_j$ are at least $0,\ldots,H_j-1$ in order, shifted by one for linear sites. The sum of all excesses, including pure exponents, is $o(a^2)$. In particular a column of length $x a+o(a)$ occupies all but $o(a)$ of the scalar levels in $[0,xa]$ in its vector degree. Indeed a positive proportion of holes there would force a quadratic excess by distinctness. Also for fixed $c>0$ the number of positions of total degree above $ca$ is at most
$$
                       \sum_j(H_j-ca)_+ +o(a) .                               \tag{22}
$$
For a proof first discard the $o(a)$ positions with an excess or a vector degree larger than $\zeta a$, then move the cutoff by $2\zeta a$ and let $\zeta$ decrease to zero. Only boundedly many columns reach even half the cutoff. We will use the same estimate after increasing each pure degree by one.

## 10. Columns at half the site count

We give a uniform argument for the constants in (20). If the proof of (20) fails for arbitrarily small $\tau$, we may take a sequence $\tau\downarrow0$, say with $\omega=\tau/8$, and for each fixed $\tau$ a sequence of failures of (20). All estimates with polynomial losses or $o(1)$ errors are first used along the sequence at that fixed $\tau$. Passing to the next limit, we show that a positive fraction of the retained profiles must have a description allowing two additional equal degrees. We spell out the compactness argument to avoid any rate assumption on $\tau$.

A change of boundedly many positions that lowers the scalar grade by $c a$, for some fixed $c>0$, with at most polynomially many reverse records, has negligible input dimension by (21) if it stays on $L$ sites. We can also use changes allowing a bounded number of extra sites if they can be repeated a fixed number of times to reach grade at most $s_-$. In this case (12) and monotonicity apply after padding with empty sites. At a step several maps may be used if they are jointly injective. Their number and the number of input profiles per output need only be polynomial. We use this latter rule in the next argument.

Consider any limiting list of column proportions along the two limits, sorted by size, recording the vector degree for each positive proportion. Such degrees are bounded for each positive proportion by $p=O(a)$. The sum of proportions is at most one and the sum of their squares is $2M$, since $2\beta=\sum_j H_j^2+O(a)$ and the small proportions have uniformly small total square. We claim that the following limits are negligible.
$$
 \begin{gathered}
  \text{The largest proportion is at least }1/2.                                        \tag{23}
 \end{gathered}
$$

We prove the claim by operations valid in a neighborhood of each listed limit. Write $x_k$ for the largest limiting proportion at degree $k$, zero if absent. A fresh scalar level at degree $k$ can be found below $(x_k+\delta)a$ for every fixed $\delta>0$ eventually, by (22) applied to that group. Boundedly many such choices are possible, excluding zero at degree one. Each long column supplies a position at level at least $(x_k-\delta)a$. All assertions persist through a bounded number of changes. For a degree outside any fixed finite range we can instead use the bound $c_k\le Ca/k$ to find low levels uniformly.

* If the unique largest proportion $x>1/2$ occurs at degree $k\ge3$, split one such site into degrees $1,k-1$ by polarization. They are distinct and their new scalar levels cost at most $(1-x+2\delta)a$. This saves a fixed positive multiple of $a$.
* At degree two take two sites near the top of the column. Transfer one letter between the two ordered sites to give degrees $1,3$. The kernel on $V_2\otimes V_2$ is the type $(2,2)$ by the two-position strings. It is symmetric by the squared determinant. Use also the map that merges the two **scalar levels**, keeping both degree-two positions at a common lower level. More precisely choose a position near $x a$ and a lower occupied degree-two level near $(x-\delta)a$. For each position of the lower group take the transfer with the top position. The output levels cost at most $(x_1+x_3+2\delta)a$ with $x_1+x_3\le1-x$. In the common kernel the top position is symmetric with every member of the lower group. Moving it to their level and symmetrizing detects that kernel. Choose the bands disjoint so this last move also saves a fixed positive multiple of $a$. The proof works whenever $x=x_2\ge1/2$.
* At degree one choose a position near the top. For each other positive vector position of degree $j$, use multiplication $Y\otimes V_j\to V_{j+1}$, giving the product a fresh level. If $x=x_1>1/2$, or $x=x_1=1/2$ without a tie, then $\sup_{i\ge2}x_i<x$ and all these maps save a fixed positive multiple of $a$. They are jointly injective since $d-1\ge h$ for fixed $\tau$ and large $a$. In polynomial arguments the input is linear in the chosen position. At a generic choice of the other arguments these span the $h$-dimensional space. Vanishing at each of them forces the linear function to vanish identically. This reasoning still applies after a bounded number of operations, since $d-h\ge(\tau-\omega)a-O(1)$.
* In a tie at one half with no degree two, if one degree is one and the other is $k\ge3$, transfer $(k,1)$ to $(k-1,2)$ at fresh low levels, distinct even when the degrees coincide. This is injective by the two-position strings. If both columns are at degree one the multiplication argument applies. If neither degree is one, split a high position of a degree $k\ge3$ into $k$ linear positions at distinct low levels.

In all these maps order just the selected old positions, keeping symmetry in the rest. New pairs are fresh unless the map explicitly symmetrizes on a group. A reverse record of the boundedly many changed pairs and the old grade costs a polynomial. The operations may be repeated until the scalar grade is at most $s_-$ since the savings are linear, the supply bands have linear size and the selected limiting degrees are fixed. They require only boundedly many extra sites. This leaves just a unique largest proportion equal to one half in degree at least three.

**The remaining equality.** For $k\ge4$ at least one of
$$
               x_1+x_{k-1}<1/2,\qquad x_2+x_{k-2}<1/2
$$
holds by the total mass bound, also when $k=4$. Split using that pair. At $k=3$ we can likewise split unless $x_1+x_2=1/2$. Both are positive by uniqueness. Transfer $(3,1)$ to $(2,2)$ if $2x_2<1/2+x_1$, and split a double into singletons if $2x_1<x_2$. The only values left are
$$
                          (x_1,x_2,x_3)=(1/6,1/3,1/2).
$$
These columns account for all the limiting mass. In particular all but $o(a)$ levels of the degree-two column are occupied singly, with the error interpreted in the successive limits.

Choose four singly occupied levels near $a/3$ in degree two, with pairwise separations at least $\delta a$ for small $\delta>0$. Use the six maps symmetrizing a pair by moving the higher position to the lower level. The common kernel is $\bigwedge^4 V_2$. In the ring of symmetric functions
$$
                   e_4[h_2]=s_{(5,1,1,1)}+s_{(4,3,1)} .
$$
For instance this follows by expanding $24e_4=p_1^4-6p_1^2p_2+3p_2^2+8p_1p_3-6p_4$ with $p_i[h_2]=(p_i^2+p_{2i})/2$. Both shapes occur in $V_4\otimes Y^{\otimes4}$ by Pieri. Use the alternating projection followed by this inclusion as one further map. Put its factors at fresh levels costing at most $(4/6+5\delta)a$ altogether. Thus all seven maps save a fixed multiple of $a$ in scalar grade, and they jointly detect the tensor. This proves (23).

**Uniformity.** Here is a precise way to use these arguments. For each positive integer $N$ consider the profiles admitting up to $N$ successive changes, each lowering the scalar grade by at least $a/N$, down to or below $s_-$. Allow changes involving at most $N$ positions at a time, of the forms just described, with all branches required to reach the lower grade. The symmetrization with a group counts as changing one position, with the other positions unchanged. For fixed $N$ polynomial reverse counts and (12) make the total negligible. In the outer sequence take $N$ tending to infinity, choosing $a$ sufficiently large at each fixed $\tau,N$ before moving on. Similarly discard profiles with a single move to a vacant lower level in the same vector degree saving at least $a/N$, at cost polynomial times $W_L(s-a/N)$ by inverse records, hence negligible by (21). All these statements concern total dimensions, including profiles with repeated realizations. One may choose a single realization for each profile.

If some remaining profiles have maximum scalar exponent divided by $a$ tending to at least $1/2$, pass to limits of their column lists. If the maximum column limit is smaller than $1/2$, (22) gives a vacant lower level saving a fixed multiple of $a$, including for pure positions. Otherwise one of the preceding families of changes works with boundedly many steps. Both conclusions contradict the discards. In this diagonal argument one can require $(\tau-\omega)a$ arbitrarily large at each stage. It follows that along the selected sequence the remaining profiles, accounting for $1-o(1)$ of $W_L(s)$, have maximum total degree at most $(1/2-c)a$ for some fixed $c>0$, since every $k<J$. We now use this conclusion on that sequence.

## 11. A pair at the largest degree with a finite cap

For each remaining profile raise every pure exponent by one. This uses $l=L-d\le\omega a$ steps and makes all $L$ positions positive. Put $B=m-s-l$. If this is odd, raise one largest scalar exponent by one and reduce $B$ by one. The changed pair has no previous occurrence. The reverse data, including $l$ and the changed vector degree, have polynomial cost. Thus at some fixed even $B$ with $B/a\to1$ the multiplicity of $\nu$ in scalar grade $m-B$ on the following $L$-site space $\mathcal U$ is at least $a^{-C_4}W_L(s)$ for a fixed constant $C_4$. Take all symmetric products of $L$ positive positions of total degree $m+p-B$, each of degree strictly below $B/2$. The inequality follows from the profile inclusions since the old pairs can be reconstructed and the maximum stays below the indicated bound.

On branching in the scalar this multiplicity counts types $(m-B+u,\rho)$ with $\nu/\rho$ horizontal of size $u$. By Pieri the multiplicity of $\mu$ in $h_B(X)\operatorname{ch}\mathcal U$ keeps exactly $u\le B$. Those with $u>B$ contribute $o(Z)$ in total. Indeed branch at the full first part, append $V_u$ at a separate fresh scalar level through $b$ and use (12) on $L+1$ positions. To remove $(0,1)$ first move all linear levels up one, possible here since the individual degrees are below $B/2$. The total grade changes by only $O(a)$ and the reverse records cost a polynomial.

We use the [two equal largest degrees argument](../redistribution/Comparison.md#3-two-equal-largest-degrees), keeping track of the relations created by the cap. Work in the dual of the translation kernel on $L+2$ positive sites of cap $b$. With the factorial pairing this is the space of symmetric products of positive sites modulo multiples of the coordinate sums and truncation at degree $b$ per site. The multipliers in the coordinate sum relations are themselves positive in every site. By the positive-site sequence this quotient counts $K_{L+2}$ at type $\mu$.

Polarize the factor $h_B(X)$ equally on two sites, multiply by the remaining tensor and average all positions. For recovery put
$$
       X_1=(z,0),\qquad X_2=(-z-\textstyle\sum x_i,-\textstyle\sum Y_i)
$$
with the sums on the remaining $L$ arguments. Take the coefficient of $z^B$ and truncate those $L$ sites at degree $b$. On the original representatives only the distinguished pair can supply that coefficient. It recovers the coefficient of the pure scalar power in the $h_B$ factor, up to a common nonzero factor with sign $(-1)^{B/2}$. On highest vectors this is injective. Indeed the polynomial is invariant under $Y_i\mapsto Y_i+x_i v$ including the distinguished argument before polarization. Vanishing at zero vector part of that argument implies vanishing whenever its scalar coordinate is nonzero. Thus it vanishes identically.

**Relations from truncation.** Coordinate sums vanish on substitution. For a relation it therefore suffices to bound the recovered image of monomials of positive degrees with some degree above $b$, averaged over the last $L$ sites. An excess there is killed by truncation and an excess at the first position cannot contribute. At the second position, write its scalar and vector degrees as $u,k$, so $u\ge B$ and $u+k>b$. The recovered term contains the factors
$$
                    (\textstyle\sum x_i)^{u-B}\quad\text{and}\quad
                         V_k(\textstyle\sum Y_i).
$$
If $k\ge J$, bound its rank by the $\nu$ multiplicity before multiplying the latter factor. Keep that factor at a new site. In the remaining capped symmetric product move the linear levels up one through the first vacancy as in Section 6 and choose a fresh scalar level for the new site. This costs only polynomial records, with grades $m+O(a)$ on $L+1$ sites. Thus (12) bounds this rank by $o(Z)$, also after summing over $u,k$.

For $k<J$, take out $(\sum x_i)^{b+1-B-J}$ from every term. This is a common multiplication in the truncated ring. Its input in vector type $\nu$ has scalar grade $m-b-1+J$. The unrestricted pairs at that grade on $L$ positions, still with scalar cap $b$, can be counted by moving the linear levels through the first vacancy as before. Its rank is bounded by a polynomial times
$$
            W_L(m-b-1+J+L)\le W_L(s-\tau a)
$$
eventually, since $b\ge2a$ and $s=s_0+\lfloor4\tau a\rfloor$. This is negligible even after the polynomial losses by (21). The substitution and coefficient are equivariant in $Y$, so these rank estimates apply on the highest spaces as well. In using the iterated limits in Section 10 choose the estimates of (21) also for this fixed shift at each $\tau$.

We conclude $K_{L+2}\ge \tfrac12 a^{-C_4}W_L(s)$ for large $a$ along the selected sequence. This contradicts (5) at $n=L+2$ by (21). Therefore (20) holds for a sufficiently small fixed $\tau$.

## 12. Finishing the comparison

Let $N=\lceil H_0^{11}\rceil$, $L_0=a$ and
$$
 t_i=\left\lfloor\frac{\tau a}{10i^2}\right\rfloor,\qquad
             L_i=L_{i-1}+t_i+2J,\qquad 1\le i\le N.
$$
All intervals qualify for (19) after taking $\tau$ small enough, and $L_N\le\lfloor(1+\tau)a\rfloor$ since $J N=o(a)$. We show $W_{L_i}(s_0)\ge2^i Z$ by induction. Write $L=L_{i-1}$.

First there is a useful bound for any fixed number of initial steps. Suppose $W_{L_i}(s_0)<2 W_L(s_0)$. Then all but $o(W_L(s_0))$ in $W_L(s_0)$ has $s_0-\beta=o(a^2)$, in the sense that every fixed positive lower ratio gives negligible mass. In fact for $s_0-\beta\ge c'a^2$ in (8), (11) bounds the coefficient by a constant times the one $2a$ grades earlier. The pure count gain of Section 7 pays a factor $\gtrsim t_i$ for this earlier grade in $W_{L_i}(s_0)$, since $l+t_i\le2a$. Terms outside (8) are negligible by Lemma 3. It follows from (10) that $W_L(s_1)/W_L(s_0)\to\infty$ under the supposed bound. Indeed take any sufficiently small fixed positive ratio for the upper cutoff on $s_0-\beta$ and then send that ratio to zero. This contradicts (19) for fixed $i$.

For $i$ tending to infinity use $U_i=a^2/\sqrt i$. Contributions with $s_0-\beta\ge U_i$ are bounded by
$$
                      C_5\sqrt i\,\exp(C_6\sqrt i) Z
$$
by (11) at shift $s_0-s_-=O(a)$ and (12), discarding exponentially small terms as before. Since $U_i\gg a$ uniformly and this bound is $o(2^{i-1}Z)$, the inductive hypothesis leaves at least half the dimension with $s_0-\beta<U_i$. Use (10) with $u=\lceil\sqrt{2U_i}\rceil$ to get
$$
                       W_L(s_1)\ge\tfrac12\exp(c_7 i^{1/4})W_L(s_0).
$$
This beats the polynomial loss in (19), since $t_i/a\gtrsim i^{-2}$. The two arguments exclude a sequence of first failed induction steps, bounded or tending to infinity. Thus $W_{L_N}(s_0)\ge 2^N Z$, contradicting (20) and monotonicity. This proves Theorem 2 and hence the proposed comparison (1).

The proof supplies no size for the exceptional finite interval of smaller degrees. The region $a<b<2a$ and a proof for all finite degrees are still needed for the ordinary conjecture.

## 13. A finite consequence of the pair argument

The last pair also gives an estimate that can be used without knowing the onset in (1). Let $a<b$, $a\ge3$, $m\ge a+1$ and $2(m+p)\le ab$. Put $L=a-1$. Let $Q_{L,f}$ denote the symmetric product of $L$ positive positions of degrees at most $f$ on $X=(x,Y)$. Write $[x^s]$ for scalar extraction, zero at negative indices. For any even $4\le B\le b$ put
$$
 \begin{aligned}
 U&=[s_\mu(X)]\,h_B(X)\operatorname{ch} Q_{L,B/2-1},\\
 E&=\sum_{k=0}^p [s_\nu(Y)x^{m-B-(b+1-B-k)_+}]
                        h_k(Y)\operatorname{ch} Q_{L,b} .
 \end{aligned}
$$
**Proposition 5.** With $W_a$ defined by (3),
$$
        K_{a+1}\ge U-E,\qquad
        T-S\ge U-E-W_a(m-a-1).                                                \tag{24}
$$
The first inequality uses the same quotient as Section 11, valid since $2m+p\le ab$. Fix the vector degree $k$ of the second argument in a truncation error. A common scalar factor of degree $(b+1-B-k)_+$ can be taken out, together with the degree $k$ factor on the vector sum. The remaining product on $L$ positions is positive and can be truncated at $b$. This gives the $k$th rank bound in $E$, with no choice of the original scalar exponent charged. The designated pair in the input can still be recovered since all other degrees are strictly less than $B/2$. This proves the first inequality. For the second use (4) at $n=a+1$ and $T\ge F(a+1,a)$, since increasing the number of positions is injective even if the initial padding happens to be invalid. Under the stated hypotheses the cap comparison uses only legal first rows at cap $b$ for the residual $a$ positions. At an invalid padding the translation kernel for that type is zero by the raising equations.

For example let $a=32,b=64$ and $\lambda=(1982,33,33)$. Take $B=12$. We get $U=164388$, $E=0$, $W_a(0)=1794$ and so $T-S\ge162594$. A direct three-letter calculation gives
$$
       S=2137322867,\qquad T=2140096202,\qquad T-S=2773335 .
$$
The [integer calculation](finite.py) also checks (24) on small inputs. This single example has a stronger lower bound in the [earlier degree calculation](../degree-histograms/Degrees.md#10-a-finite-comparison-at-gap-one-and-above). The point here is to isolate the effect of truncation on the pair.
