# The remaining odd gaps through height $g+1$

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. We work over $\mathbb C$.

**Proposition (proposed).** In the [odd-gap notation](Odd-gap.md) take $b=a+g$ odd, $g\ge3$ odd, $\lambda\vdash ab$ with $\lambda_1=b+2$. If $S>0$ and $h=\ell(\sigma)\le g+1$, then $S\le T$.

The companion proof already covers $g\ge a$, $h\le g-1$, $h=g$ at $g\ge7$, $h=g+1$ at $g\ge9$, and $g\mid a$. We use its polynomial $F$ and its signed shuffle sum. In what follows $a>g$ is even. A large collection of repeated axes eliminates all but finitely many additional cases.

## 1. Repeated coordinate vectors and unused columns

Suppose $a\ge3g+1$. Choose the symmetric polynomial $P$ on $a$ columns of degree $g$ and row character $\det^a$ in the definition of $F$ as follows. Take the symmetric product of the [two-block rectangle of width $2g$](../disjoint-transfer/Surplus.md), §1, and any nonzero such rectangle of width $a-2g$, available since that width is even and at least $g+1$. A scalar normalization is immaterial.

As in [the main proof](Proof.md), §2.2, choose the lexicographically largest counts $m_1,\ldots,m_g$ of columns specialized to $e_1,\ldots,e_g$ in $P$ leaving a nonzero polynomial on the remaining columns. In the polynomial algebra on forms this is the leading exponent vector of the pure generators $x_i^g$. Indeed fixing axis columns extracts the corresponding generators, and the remaining pure powers of arbitrary vectors span the full symmetric power by polarization. Lexicographic degrees add under multiplication, since the other generators form a polynomial ring. The width-$2g$ rectangle has lexicographic degree $(2,\ldots,2)$ by its row weight and its evaluation on two copies of each coordinate vector. In particular $m_i\ge2$ for every $i$.

On the reserve $R$ put $X_R=I$, $Y_R=0$. On $A$ use the specified axis copies in $X$ and leave the rest of $X$ generic. Project to degree two in every column of $Y_A$. We first show that every shuffle with a singular new reserve vanishes in this projection, including at $h=g+1$.

For a shuffle swapping $k>0$ positions, work first at general $X_A$. Permuting positions, we may use the setup of [the scalar calculation](Odd-gap.md), §1. The new reserve has determinant $\det M$, up to sign. In the unswapped arguments of $f$ the original variable is forced by degree. The $k$ swapped arguments transform by $-M^{-1}$ on the right. On their full polynomial space the $k$-column part of $f$ is alternating of degree two per column. Every right $\mathrm{GL}_k$ type it generates thus has width at most $k+1$, by matrix Cauchy and the exterior quadratic identity. For any such type $\theta$ the representation $\det^{g+1}\otimes(\mathbf S_\theta)^*$ is polynomial. Consequently $\det(M)^{g+2}$ times the transformed tensor is divisible by $\det M$, even before projecting to degree two in the swapped arguments. This polynomial identity still holds at the specified $X_A$, proving the claim.

A nonsingular reserve takes at most one copy of each axis from the full list. The complementary columns therefore contain at least $m_i$ copies of each $e_i$. If a count increases, maximality forces $P$ to vanish. Thus the reserve takes exactly one copy of every axis. In particular none of the generic columns can move into it.

Choose the representative that exchanges displaced axes with their matching copies, so the new reserve is again the identity. The remaining $P$ factor has its original value. In the projected $f$, each unswapped argument must contribute the original variable twice, and the swapped arguments have only changed sign. Thus the only sign is $-1$ per transposition in the shuffle. The projected sum is
$$
                     \prod_{i=1}^g(1-m_i)\,P(X_A) f(Y_A).
$$
It is nonzero. This proves the assertion in the stated range, even when $a$ is not divisible by $g$.

## 2. The case $g=7$, $h=8$

By §1 take $a\le20$. In [the odd-gap proof](Odd-gap.md), (5), the sum over $k=1,3,5$ is $415/1859<0.224$. To bound the last term it suffices to use the smaller of two estimates for each strict partition $\beta$ of seven. Write $\theta$ for its exterior quadratic label.

First, the trace of the product of the two projectors in (4) is at most $\dim\Lambda^7 D=\binom a7$. Hence
$$
             U_7(\beta)A_\theta\le
                \frac{\binom{20}7}{\dim\mathbf S_\theta\mathbb C^7}.
$$
Second, use (6) multiplied by $U_7(\beta)$, with the actual degree list of each strict partition $\alpha$ having first part eight and even size at most twenty. There are 27 admissible lists before any repetitions are removed. The first bound gives values below $0.314$ for $(5,2),(4,3),(4,2,1)$. The second gives values below $0.463$ and $0.560$ for $(6,1)$ and $(7)$ respectively. The [rational check](seven.py) gives [both bounds for every label](seven.txt). Thus the left side of (5) is below $0.784$, proving positivity.

## 3. Exact evaluations at $g=3,5$

It remains to take $h=g$ or $g+1$. By §1 and [the complete groups of axes](Odd-gap.md), §4, the possible pairs $(g,a)$ are
$$
                (3,4),(3,8),(5,6),(5,8),(5,12),(5,14).
$$
We specify integral polynomials $P$ for the signed shuffle test. Let $\Delta_I$ denote the minor of $X$ on $g$ columns $I$, in increasing order. On $g+1$ columns $J$ take
$$
                   C(J)=\prod_{i\in J}\Delta_{J\setminus\{i\}} .
$$
Interchanging adjacent columns changes $g-1$ signs and exchanges the other two factors. Thus $C$ is symmetric. At $g=5$ use also the following polynomial on eight columns $J$, summing over unordered decompositions into two sets of four.
$$
      E(J)=\sum_{S\sqcup T=J}
             \prod_{i\in S}\Delta_{T\cup\{i\}}
             \prod_{i\in T}\Delta_{S\cup\{i\}} .
$$
Under an adjacent interchange the number of determinant signs changed is four if the two positions are in the same set and two otherwise. Thus $E$ is symmetric too. Both constructions have degree $g$ per column and row character $\det^{|J|}$.

For $a=g+1$ use $C$, and for $(g,a)=(5,8)$ use $E$. For $(3,8)$ and $(5,12)$ sum the product $C(S)C(T)$ over all ordered decompositions into sets of size $g+1$. For $(5,14)$ use $C(S)E(T)$ summed over all ordered decompositions with $|S|=6$, $|T|=8$.

For each of the six pairs take all strict partitions $\alpha$ of $a$ with $g\le\alpha_1\le\min(a-1,g+1)$. The [finite check](small_odd.py) evaluates the signed shuffle sum of $F$ on one fixed integer matrix per pair, reducing modulo $1000003$. It checks primality and nonvanishing of every reserve minor at that matrix. Thus one can use Cramer's rule for the correction, and the code also verifies each resulting solution by multiplication. In increasing order on the selected reserve $B$ and its complement $A$, the evaluated summand is
$$
    (-1)^{\sum_{i\in B}i-\binom g2}
      \Delta_B^{g+2} P(X_A)
      \det\big(\widehat Y_{ij}\widehat Y_{\ell j}\big)_
         {j\in A,\ (i,\ell)\in\mathcal M_\alpha},
      \qquad \widehat Y=Y_A-Y_BX_B^{-1}X_A ,
$$
with site positions counted from zero and $\mathcal M_\alpha$ the ordered list of quadratic monomials defining $f$. The [transcript](small_odd.txt) gives a nonzero residue in all 15 cases. The integral polynomial therefore does not vanish identically over $\mathbb C$. This proves the proposition. $\square$
