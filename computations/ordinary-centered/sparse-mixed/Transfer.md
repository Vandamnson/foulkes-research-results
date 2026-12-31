# Transfer with the full negative alphabet

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. This is the character comparison used in the [main proof](Proof.md). All comparisons are over $\mathbb C$ and for sufficiently large $a$.

Use the notation of the [mixed comparison](../mixed-cutoff/Proof.md), §§1–4. In particular $a$ is even, $b=a+g$, $g\in\{1,2\}$, $c=a+2$, $d=2-g$, $H=\ell(\kappa)<10^{-5}a$, and $\delta=(N,\tau)$ is a label for $Y$. We have
$$
             |\kappa|=da+v,\qquad v=|\delta|>a/20.
$$
Take $\dim X=H+g$, $\dim Y=\ell(\delta)\le10^{-5}a$. One may work with only $H$ letters of $X$ until adding $g$ rows. Use polynomial characters in stable alphabets prior to extracting the indicated labels, evaluating at sufficient ranks. Parts of a partition beyond its length are zero.

The ground site has $Y$ degree zero. Other sites are called occupied. The source and target have fixed $X$ degree minus $Y$ degree, respectively $d$ and $2$ at each site. Put $L=2000$ and $K=\lfloor 1.5\cdot10^{-5}a\rfloor$.

For each source profile on $a$ sites with at most $K$ occupied sites and each $X$ degree $i<a/2$, take the full grouped product at $Y$ degrees $j\ge2$ and the joint contraction kernel on the remaining sites with degrees $0,1$, using site invariants. Each group of $e$ identical positions of type $h_i(X)h_j(Y)$ means $h_e[h_i(X)h_j(Y)]$. Add these characters and take the coefficient of $s_\kappa(X)s_\delta(Y)$.

**Proposition.** This coefficient is at most $T/4$, where $T=[s_\lambda]h_b[h_a]$. We will use the [sparse support lemma](Sparse.md) for simultaneous independence of all the target portions.

## 1. The source and one special factor

By the [sparse support lemma](Sparse.md) the source singleton kernel is as follows. At gap two there are no degree-one $Y$ sites. At gap one, suppose there are $l$ such sites and $e$ ground sites. Its label is $(e,\nu)$ with multiplicity character
$$
                 [s_\nu(Z)]h_l[h_2(Z)Y],\qquad |\nu|=2l .
$$
Here $Z$ has $H-1$ letters, enough for the relevant tail. Indeed a contributing label must contain a row of length at least $e$ by the ground sites, and degree $e+2l$ suffices for the Pieri argument in that lemma.

The ordinary low sites are all sites with $j\ge2$ and $i=j+d<L$ and their number is $n$. Other sites with $j\ge2$ have $i\ge L$. Some such site exists since $v>a/20$ and $LK\le .03a$. Take one site of least degree $i_0\ge L$ out of its group. Polarization is injective by multiplication back. Use one of two rules.

* If $i_0\le2L+g$, keep it as one special low factor $h_J(X)h_D(Y)$ with $J=i_0$, $D=J-d$. There is no residual high site.
* If $i_0>2L+g$, set $J=L$, $D=J+g$. Use $h_J(X)h_D(Y)$ as the special factor and put $p_0=i_0-L$ into the high target with $h_{p_0}(X)h_{p_0-2}(Y)$. This follows by top symmetric powers in both alphabets since $J+p_0=i_0$ and $D+p_0-2=i_0-d$. The residual degree $p_0>L+g$ lies strictly below all other final high degrees.

In both cases let $r$ count the other high sites. Their target degrees will be $p=i+g$ with unchanged $Y$ degrees $j=p-2$. Write $\zeta=1$ if there is a residual high site and $0$ otherwise. At gap one $e=a-r-n-l-1$. At gap two set $l=0$.

## 2. Transfer in the first alphabet

After the indicated split, take the low source label $\rho\subseteq\kappa$ including the special factor. For the second rule this gives an upper bound, since the splitting into top symmetric powers was an injection. Denote the low $Y$ multiplicity character there by $B_\rho(Y)$. At gap one set, using symmetric functions before specializing to any rank,
$$
 A(Z,Y)=h_l[h_2(Z)Y]\,
 \prod_{i<L,\ j\ge2}h_{n_i}[h_i(1+Z)h_j(Y)]\,
 h_J(1+Z)h_D(Y).
$$
Writing $\rho=(\rho_1,\mu)$, we have $B_\rho=[s_\mu(Z)]A$ at the required total $X$ degree. The first factor represents the singleton rule above. For the rest the skew diagram $\rho/(e,\nu)$ separates as a first row and $\mu/\nu$ because the entire low degree off the ground is at most $LK+2L+g<e$. In particular $\mu_1<e$, so the two pieces share no column. Thus the stated formula follows by branching off the first letter and Pieri. All retained labels have $\ell(\mu)\le H-1$.

At gap two let
$$
 A(X,Y)=\prod_{i<L,\ j\ge2}h_{n_i}[h_i(X)h_j(Y)]\,h_J(X)h_D(Y).
$$
Here $B_\rho=[s_\rho(X)] A(X,Y)$.

Write the high product, before the transfers and including any residual factors, as $W$. For the $X$ coefficient one has
$$
 [s_\kappa]s_\rho W=[s_{(c^g,\kappa)}]s_{(c^g,\rho)}W
$$
by translation of skew diagrams. Embed $s_{(c^g,\rho)}$ into $h_c^g s_\rho$ by Pieri. From each of the $g$ new rows transfer one unit into each of the $r$ ordinary high sites using the operators $x_i\cdot\partial_{x_{\rm donor}}$ on labelled symmetric powers. All operators commute. At every transfer the donor has degree at least $c-r$ and the receiver has degree below $a/2+g$, so each is injective by the two-position $\mathfrak{sl}_2$ strings. The product respects all required site permutations. Thus the high target product $W_\beta$ is exactly the desired one, preserving its entire joint $X,Y$ multiplicity.

The remaining low label $\eta$ occurs in $h_{c-r}^g s_\rho$ and is contained in $(c^g,\rho)$. The containment follows by factoring through comultiplication on the donors before multiplication into the receivers, so the original irreducible occurs in the tensor product of the remaining low label and the extracted symmetric powers. In particular $\eta_1,\eta_2$ are both close to $c$ and at most $c$, and $\eta'=(\eta_3,\eta_4,\ldots)$ is small. We will use the following upper bound for its low multiplicity, keeping the ordinary counts, $l$, $r$ and the special data fixed,
$$
       \sum_{\rho} [s_\eta]h_{c-r}^g s_\rho\, B_\rho(Y).       \tag{1}
$$
All the contributions in (1) use the same high product after the transfer. The sum over $\rho$ is taken at its required size. We compare (1) as a $Y$ character, then restore the high $X$ multiplicities and extract $\delta$.

## 3. A binary weight upper bound for (1)

Put $\Delta=\eta_1-\eta_2$, and let $P$ have two letters of torus weights $+1,-1$. For both gaps the dimension of $Z$ is $\dim X-2$. Split the ordinary low groups according to the final $Z$ exponent $u$, $0\le u\le i$. At fixed counts $n_{i,u}$ put
$$
 F(P,Z,Y)= \prod_{i,u} h_{n_{i,u}}[h_{i-u}(P)h_u(Z)h_j(Y)] .
$$
For the special factor choose $0\le U\le J$ and put $A_*=J-U$. For the singletons at gap one take counts $l_u$ for $u=0,1,2$, and put
$$
                 G(Z,Y)=\prod_{u=0}^2 h_{l_u}[h_u(Z)Y],
        \qquad Q=\sum l_u(3-u).
$$
At gap two take $G=1$, $Q=0$. Then (1) is bounded above by the sum over these choices of the $s_{\eta'}(Z)$ coefficients in the torus weight $m$ of
$$
                h_\Delta(P)\,G(Z,Y)\,F(P,Z,Y)\,
                         h_{A_*}(P)h_U(Z)h_D(Y),                \tag{2}
$$
where
$$
 m=\begin{cases} -(3+n+Q)&g=1,\\ 0&g=2.\end{cases}          \tag{3}
$$

For gap one Pieri in (1) requires $\eta_2\le \rho_1\le\eta_1$ and $\mu/\eta'$ a horizontal strip. Put $m_0=|\mu|-|\eta'|$. Since $\eta_1+\eta_2=c-r+\rho_1+m_0$, the first condition says that
$$
                    c-r-\rho_1+m_0
$$
is a weight of $h_\Delta(P)$. Branch $A(Z,Y)$ once more, substituting $z+Z$ for $Z$ and keeping $s_{\eta'}(Z)$ and the $z$ degree $m_0$. This gives the horizontal strip exactly. If the substitution admits extra labels of larger length, they only enlarge the bound. Write $m_i$ for the exponent of $z$ at a position. The singleton has $m_i=2-u$. Each ordinary site has $0\le m_i\le i-u$ and the special has $0\le m_*\le J-U$. Using
$$
 \rho_1=e+2l+\sum_{\rm ordinary} i+J-|\mu|,\qquad
 e=a-r-n-l-1,\quad |\mu|=|\eta'|+m_0,
$$
gives
$$
 c-r-\rho_1+m_0
       =3+n+Q+\sum_{\rm ordinary}(2m_i-i+u)+(2m_*-J+U).
$$
The latter terms are precisely the weights of the binary factors in (2). The symmetry of $h_\Delta(P)$ gives (3). The rule for symmetric powers of a direct sum preserves the counts and all $Z,Y$ multiplicities in this computation.

For gap two put $M=c-r$. A Pieri intermediate label $\theta=(\theta_1,\alpha)$ in $h_M^2 s_\rho$ satisfies $\rho/\alpha$ and $\alpha/\eta'$ horizontal, with $\eta_2\le\theta_1\le\eta_1$. Since $\theta_1=M+|\rho|-|\alpha|$ and $\eta_1+\eta_2=2M+|\rho|-|\eta'|$, it follows that
$$
          |\rho|-2|\alpha|+|\eta'|=2\theta_1-\eta_1-\eta_2
$$
is a weight of $h_\Delta(P)$. The pair of horizontal strips is a term of $s_\rho(P+Z)$ with $Z$ label $\eta'$ and this binary weight up to sign. Summing over $\rho$ gives (2)–(3) by substitution in $A(X,Y)$. Ignoring containment restrictions only enlarges the bound.

## 4. The low target

All ordinary high target degrees are at least $L+g$. For the other sites use the low target formula of [the mixed comparison](../mixed-cutoff/Proof.md), §3, through degree $C=L+g-1$, inserting a separate scalar variable at every $4\le p\le C$. This refinement is valid since only $p=2,3$ enter the two cancellations. Keep the scalar variables until the end. In particular the formula computes each choice of the counts at $4\le p\le C$ separately, with the singleton harmonic character on the remaining sites. We will use only terms with a total of at most $K+O(L)$ occupied sites, including all high sites. They are therefore legitimate simultaneous target portions by [the sparse support lemma](Sparse.md). This applies without a bound of that size on the total low $Y$ degree
$$
                         V=l+\sum_{\rm ordinary} j+D,
$$
which is at most $.03a+O(L)$. The degree identity is $|\eta|=2(b-r-\zeta)+V$, since the factors in the high target have degree difference two. After the degrees $p\ge4$ are specified, $V$ fixes the number of degree-three sites, which will be exactly $l$. The scalar refinement is important here.

At $\eta=(\eta_1,\eta_2,\eta')$ use $\eta_1$ in place of $c$, $t=\Delta$, and $\det(P)^{\eta_1}$ on the binary invariants. For an odd first part the twist imposes the opposite reflection sign. Indeed the determinant extraction selects the binary labels whose parts have the parity of $\eta_1$. The size condition $\Delta+3V+|\eta'|\le\eta_1$ holds since in gap one $\rho_1\ge e$, in gap two the original first two parts are $c$, and at most $2r$ boxes are removed in §2. The smallest possible $\eta_2$ is at least $a-4K-O(1)$, and $|\eta'|\le 2LK+O(L)$.

The low alphabet at degree $p\ge4$ contains, for every $0\le u\le p$,
$$
                    h_{p-u}(P) h_u(Z) h_{p-2}(Y).
$$
At $p=3$ there is a pair of pure weights $\pm(3-u)$ on $h_u(Z)Y$ for $u=0,1,2$. Choose the positive weight for the singleton factors of $G$. For each ordinary site take $p=i+g$. Fix a sign $\epsilon_p=+1$ except $\epsilon_6=-1$.

* At gap one put the binary $h_{i-u}(P)$ into $h_{p-u}(P)$ by multiplying by the isotropic letter of weight $-\epsilon_p$.
* At gap two multiply instead by the product of both isotropic letters.

For every $p\ge4$, $u\le p$, the pure line of weight $\epsilon_p(p-u)$ is unused by these ordinary assignments. This includes $u=p$, where the line has weight zero and no ordinary assignment is possible. We refer to this line below when specifying a pair $(p,u)$.

Let $\sigma$ be the total weight shift for the ordinary sites, so $|\sigma|\le n$ at gap one and $\sigma=0$ at gap two. At gap one the multiplicity in the weight of (3) is at most the multiplicity in weight
$$
                          -(Q+\sigma+1)
$$
of (2). Indeed $|Q+\sigma+1|\le 3+n+Q$ and $\sigma\equiv n\bmod2$. The binary character is an $\mathfrak{sl}_2$ character on every $Z,Y$ multiplicity space, so its weights of fixed parity are symmetric and weakly decrease outwards. At gap two keep weight zero. After the above assignments the necessary special weight is therefore
$$
  w=\begin{cases}1+z_* &g=1,\\ z_*&g=2,\end{cases}
              \qquad z_*\in\{-A_*,-A_*+2,\ldots,A_*\}.            \tag{4}
$$
This supplies weight zero on the entire low product, including $h_\Delta(P)$, if the factor $h_U(Z)h_D(Y)$ can be realized at (4) using unused lines.

## 5. Encoding the special factor

The following ten choices for each term will also account for the reflection. Use only the lines left unused in §4.

* Take $\lfloor U/4\rfloor$ positions $(4,4)$, and when $u_0=U\bmod4$ is positive take one position $(4,u_0)$. These supply $U$ units of $Z$, cost $2\lceil U/4\rceil$ units of $Y$ and have binary weight $w_0$ between $0$ and $3$.
* Take $m$ positions $(8,0)$. For the whole special site use $1\le m\le10$. For the site with a high residual use $11\le m\le20$.
* Use positions $(5,0),(6,0),(7,0)$ with counts $x,y,z$ chosen to solve
$$
      x(3,5)+y(4,-6)+z(5,7)
         =(D-2\lceil U/4\rceil-6m,\ w-w_0-8m).                  \tag{5}
$$

To check solvability, both entries on the right have the same parity by (4) and the formula for $D$. The lattice generated by the first two vectors has index $38$ in $\mathbb Z^2$. The third has order $19$ modulo it (its coordinates in the first two are $29/19,2/19$). The full lattice is the equal-parity lattice, so one can take $0\le z\le18$ uniquely. After subtracting its contribution the residual $(A_0,B_0)$ satisfies
$$
       A_0\ge J-U/2-273,\qquad |B_0|\le J-U+370
$$
for either rule. Thus $1.5A_0-|B_0|\ge J/2+U/4-780>0$, using $J\ge L$. The remaining integral solution is nonnegative because $-6/4\le B_0/A_0\le5/3$.

In each fixed multiset of these unused lines the grouped symmetric powers together contain $h_U(Z)h_D(Y)$ with the specified binary weight. Indeed multiply the $Z$ polynomials together and the $Y$ polynomials together. This is invariant under the required permutations, nonzero and onto the irreducible tensor product. Complete reducibility gives the inclusion. Other multiplicities in these positions are unneeded. The added positions number at most $D=O(L)$, giving the occupancy estimate used in §4.

## 6. Multiplicities and reversal

Fix a high profile $\beta$ and low label $\eta$. In the two ordinary rules of §1, the assigned low weight subspaces are separate for different initial data and for all ten choices. To check this, refine the torus decomposition by the counts at each $(p,u)$ and each binary weight line separately. The ordinary counts and their binary weights are recovered by removing the designated unused lines, reversing the shifts in §4. The singleton counts are read at $p=3$. On the unused lines the count at $(8,0)$ recovers the rule and the value of $m$. Their total $Y$ degree recovers $J$ for the whole-site rule, and their total $Z$ degree and binary weight recover $U,z_*$. In the residual rule $J=L$ and the least high degree is the distinguished residual $p_0$. Invert the other high degrees by subtracting $g$. Thus the original site counts and special choices are determined. The summation over original low labels has already taken place in (1)–(3), with every allowed horizontal strip accounted for. There is no further independent record for those labels.

Reflection preserves $Z,Y$ and exchanges opposite binary lines, including those in $h_\Delta(P)$. For each fixed regular torus multidegree in (2), and fixed $U,z_*$, at most one of the ten choices can give a reflection-fixed target multidegree. In fact the count at weight $+8$ for $(8,0)$ is exactly $m$, and at weight $-8$ it is determined by the ordinary assignments. Discard a fixed multidegree if it occurs. Every remaining orbit of multidegrees has size two. Either reflection character on the direct sum of the two whole spaces then has precisely half the combined $Z,Y$ character. This remains a lower bound by half the assigned subcharacters on all retained multidegrees, even if both members of an orbit were used. In particular the target supplies at least four times the required low coefficients. This argument is independent of the sign twist $\det(P)^{\eta_1}$.

Extracting $s_{\eta'}(Z)$ and restoring the high modules preserves the inequalities by nonnegativity of tensor product multiplicities. The low $X$ labels $\eta$ contribute additively, as do the high profiles by Sparse.md. The required sum is therefore bounded by $T/4$. $\square$
