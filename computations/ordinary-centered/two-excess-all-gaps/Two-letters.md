# The second row $a+2$ at every gap

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This proof uses earlier research drafts. Independent mathematical review and formal verification are pending.

**Theorem (proposed).** Suppose $b>a$ and $\lambda\vdash ab$ with $\lambda_2=a+2$. Then
$$
                         [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
for all $a\ge2^{120}$. For odd $a$ it suffices that $a\ge2^{85}$. All heights and all multiplicities of the second part are allowed. Together with [Mingchang Liu, *Maps and rank defects in the Foulkes problem*, Theorem A](https://hexagonmath.org/pdf/2612.05491v1#page=1), this covers all $\lambda_2\le a+2$ in the stated ranges of $a$. The thresholds are explicit and large. The argument leaves the unrestricted conjecture open.

We use [Two fresh high degrees](Proof.md) (P). Write $q=a+2$. We may suppose $\ell(\lambda)\le a$ by Pieri. We need only treat $g=b-a=1,2$. If $b>q$, reduce $b$ to $q$ keeping the tail below the first row fixed. The first part is then at least $q$. The source is unchanged and the target can only decrease, as in [the fixed-tail argument](../singleton-angles/Proof.md), Section 1. P Section 8 proves the odd case. In the rest of this proof **$a$ is even**.

Two features are important for the even case. First, a large old degree can be redistributed among several fresh high positions, using just a fraction of the target multiplicity. Second, if every old degree is smaller, many old positions must lie above a lower cutoff. After fixing their representation, the two longest rows of the remaining target can be treated by the orthogonal group on two letters. The number of positions already fixed gives enough freedom to make four copies of the residual source.

## 1. Reduction and accounting

Pad $\lambda$ with zeros through row $a$ and put
$$
 \begin{gathered}
 N=\lambda_1-q,\quad E=\#\{i\ge2:\lambda_i=q\},\quad
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\quad
 \theta=(q^g,\sigma),\quad A=|\theta|,\\
 L=\log(2a),\qquad n=\lceil(1002aL)^{1/3}\rceil,\qquad
 c=n^2,\qquad C=\lceil1100L\rceil,\qquad V_0=a/512 .
 \end{gathered}
$$
Thus $|\sigma|=(2-g)a+N$. On any failure the [small first-row separation theorem](../dual-count/Two-excess.md), Theorem 7, and [the all-height estimates](../all-height-excess/Proof.md), Sections 1 and 5, imply
$$
 N>a/6,\qquad E>a/1201,\qquad
 |\sigma|<1002aL\le n^3,\qquad A+q<1003aL .                      \tag{1}
$$
For the third inequality use $\lambda_1<a+1001(b-1)L$. The last follows since $3q<aL$. We assume (1) henceforth. The numerical estimates used below are collected in Section 8.

At cutoff $c$ use P (2), (3), (5). The target is the sum over high profiles $\beta$ in P (2). Write $T_0$ for the part with no degree $q$. The source is bounded above by the sum over triples
$$
 (j,z,\alpha),\qquad k=a-j-z,\qquad
              [S^j V\, W_\alpha L_{k-\ell(\alpha),c}]_\sigma.       \tag{2}
$$
Here $z=0$ at gap one. The other notation is that of P, now displaying the cutoff in the subscript of the joint kernel. The $j$ singleton and $z$ empty positions are the markers. We have $P_0=\lfloor|\sigma|/(c+1)\rfloor\le n$ old high slots at most, and use $D=c-P_0$ choices of cut.

We compare these contributions as follows.

1. At $j+z<g$, P Sections 4 and 7.1 use only the complementary part of the target, with at least one degree $q$. For the single marker at gap two apply the count directly. There are at least $q-2c-2P_0-2\ge12c$ choices per permitted cut and $(D-P_0)12c\ge D(P_0+1)(P_0+2)$ by P Section 9. This does not depend on any lower bound for $\ell(\sigma)$.
2. For $j+z\ge g$, the cases $k\ge20c$ or $g=2,\ j\ge30c$ use at most $T_0/4$ by P Section 9.
3. In the remaining inputs, those with some degree at least $V_0$ use at most $T_0/4$ by Section 2 below.
4. All other inputs together use at most $T_0/4$ by Sections 3–7.

The bounds apply to sums of multiplicities. In particular the last three parts may refer to some of the same high profiles. Their fractions add to less than one.

## 2. One old position of degree at least $V_0$

Here $k<20c$ and, at gap two, $j<30c$. Let $v=\max\alpha\ge V_0$. Polarize one copy of degree $v$ out of its multiplicity group, leaving a list $\gamma$. This is injective by multiplication back. Work in the transposed alphabet of dimension $q$ from P Section 4. We will obtain $g+1$ separate receivers in addition to the old factor of degree $v$.

* At gap one split off one singleton. Promote the other $j-1$ markers to doubletons by the generic skew map of P Section 4. The determinant and the retained singleton give separate exterior powers of degrees $d_1=q-j+1=k+3$ and $d_2=1$.
* At gap two $z=a-k-j>0$. Set aside one empty position. Split the $j$ singletons into groups $r_1=\lfloor j/2\rfloor,r_2=j-r_1$ and the $z-1$ other empty positions into $z_1=\lfloor(z-1)/2\rfloor,z_2=z-1-z_1$. Use P Section 7.2. This is injective since $r_i+z_i\le(a-k-1)/2+1\le q/2$. The two determinants give $d_i=q-r_i-2z_i$ for $i=1,2$, and the reserved empty position gives $d_3=0$. Indeed $d_i$ differs from $k+j/2+3$ by at most $3/2$.

In both cases $0\le d_i\le36c\le v/100$. The promotion acts by multiplication on the low kernel. Its new site count is
$$
              k-\ell(\alpha)+j+z-1=b-\ell(\alpha)-g-1 .
$$
The empty receiver, when present, is a separate trivial factor until letters are transferred into it.

Choose $1\le t\le D$, $u=q-t$ with $u+1\notin\gamma$. As in P lower all entries of $\gamma$ above $u$ by one to give $\gamma'$ and write $\Delta$ for the total decrease. Choose integers
$$
 v/8\le x_i\le v/6\quad(1\le i\le g+1),\qquad
 y=v+\sum_i(d_i-x_i),\quad X_1=x_1+\Delta,\quad X_i=x_i\ (i>1).
$$
First transfer $x_i-d_i$ letters from the separate old factor to each receiver. The donor ends at $y\ge v/2$, so each step is injective by the two-position strings. Next perform the high shifts on $\gamma$, transferring the $\Delta$ letters to the first receiver. As in P Section 5 this common map is injective, since $X_1\le v/5$ and each shifted donor ends above $u\ge.99q$. We have $y\le.8v$ since there are at least two receivers and $d_i\le v/100$.

Require the $X_i$ to be distinct and require $X_i,y$ to be absent from $\gamma'$. All these new degrees lie in $[v/8,.8v]\subset(c,u]$, and $y$ differs from each $X_i$. The target profile is
$$
                  \beta=\gamma'\sqcup\{X_1,\ldots,X_{g+1},y\}.
$$
It has $\ell(\alpha)+g+1$ entries and none equal to $q$. The high factors therefore embed without any merging, and the low count is exactly right.

There are at least $D-P_0\ge D/2$ cuts. Choose the $x_i$ successively, checking the condition on $y$ only at the last choice. The number at each step is at least $v/24-1-2P_0-2\ge v/64$. Conversely every new degree is at least $V_0/8$, so the number of candidate entries of any target profile is at most
$$
                     R_* =8\cdot512\cdot1003L
$$
by (1). Fix the cut and the ordered $g+2$ entries in the output. This recovers $\gamma',\Delta,\gamma$ and the $x_i$. Specifying $k$ and, at gap two, $j$ gives all marker counts and the $d_i$, hence $v$ and $\alpha$. Equal old maxima did not require a choice of label.

Each input thus has at least $(D/2)(V_0/64)^{g+1}$ assignments, each giving an injection on multiplicities. The number received by any output is at most $D R_*^{g+2}(21c)(31c)^{g-1}$. Their ratio, incoming divided by outgoing, is below $1/4$ by Section 8. Summing proves the third bound of Section 1.

## 3. Splitting a second time

We are left with $k<20c$, $\max\alpha<V_0$ (maximum zero for the empty list), and also $j<30c$ at gap two. We show that the sum of these terms of (2) is at most $T_0/4$. Assume some such term is nonzero and write $H=\ell(\sigma)$. Then $H\le k+1\le20c+1$ by Pieri as in P §3. Hence $E=a-1-H$ satisfies
$$
                          (E+2)C\ge A+q ,
$$
since $A+q\le1002aL+3q$ and $E+2\ge a-20c$. We may apply the exact target formula P (2) at the smaller cutoff $C$.

For precision, the sum over target profiles without degree $q$ at this new cutoff still equals $T_0$. Apply P §2 to the subcomplex imposing the upper cap $q-1$ before splitting. The same proof applies at either cutoff. The surviving high terms are then exactly the profiles without $q$, with the same low groups as in P (2). Alternatively filter the low summands in P (2) at $c$ by the greatest sum of degrees above $C$ and use the same vanishing on the ultimate low sites, with the two high groups together as spectators. Each refined profile has a unique old high part above $c$.

On the source side forget the remaining low derivative conditions in P (3) or (5), giving an upper bound. Split off every degree above $C$ as a spectator. Write $\gamma$ for their combined multiset, $r=\ell(\gamma)$, $W_\gamma$ for its product of symmetric site groups. These are ordinary symmetric sites since $q$ is even. There is no duplicate charge from forgetting the first cutoff. The profile $\gamma$ determines $\alpha$ by retaining the degrees above $c$, and the remaining low profile determines $j,z$ by its singleton count and the total site count. All the elements of $\gamma$ are below $V_0$, and $r\le k$.

At fixed $\gamma$, write $\rho$ for a label on the remaining source sites contributing to type $\sigma$ with these spectators. Thus $\rho\subseteq\sigma$ and $|\rho|=|\sigma|-|\gamma|$. The following identity preserves multiplicities when the spectators are restored.
$$
 [W_\gamma \mathbf S_\rho]_\sigma
       =[W_\gamma \mathbf S_\tau]_\theta,\qquad
                        \tau=(q^g,\rho).                             \tag{3}
$$
This follows from the Littlewood–Richardson rule. The diagrams $\theta/\tau$ and $\sigma/\rho$ are identical up to translation. Distinct $\rho$ give distinct $\tau$.

In the adjacent case put $\rho=(q-t,\nu)$, with $t\ge0$, and write $|\rho|=a-r+N'$. The singleton factor is $S^j$ and all other low degrees are at most $C$. Thus
$$
      0\le t\le k+2,\qquad |\nu|\le kC,\qquad
      0\le N'\le kC,\qquad |\gamma|=N+r-N' .
$$
At gap two put $\nu=\rho$, $t=0$, $N'=|\rho|$. Then
$$
           N'\le j+kC,\qquad |\gamma|=N-N' .
$$
In either case $\tau=(q,q-t,\nu)$ and its excess above two at the $b-r$ remaining target sites is
$$
             D=|\tau|-2(b-r)=N'+gr .
$$
Here $N'$ is fixed by the total at this profile, and $D$ now denotes the residual excess instead of the cut count. The estimates above give
$$
     t+3D+|\nu|<q,\qquad rV_0\ge|\gamma|>a/7,\qquad r\ge74.          \tag{4}
$$
For the first use the estimates of Section 8, $r\le20c$ and $j<30c$ at gap two. In fact $r>512/7$ implies the last inequality. The many unchanged high sites are the source of the spare excess.

## 4. Low source upper bounds

Use $X$ for an ordinary alphabet, $Y$ for a two-letter ordinary alphabet, $h_i$ for complete functions and $\mathcal S$ for the full symmetric algebra. Here $z$ is a formal variable measuring excess, replacing the earlier notation for the empty-site count.

At gap one an upper bound on the low multiplicity at $\rho$ is
$$
 [s_\nu(X)z^{N'}]\ \mathcal S\left[
       \sum_{i=1}^{C-1} z^i\sum_{\ell=0}^{i+1}h_\ell(X)
                         \right].                                   \tag{5}
$$
Indeed fix a profile of the remaining nonsingletons. Let $R$ be the product of their symmetric site groups, of size at most $kC$. Multiplication by the singleton factor $h_j$ gives multiplicity at $(q-t,\nu)$ equal to $[s_\nu(X)]R(1+X)$. Horizontal Pieri gives interlacing labels, and the first-part upper bound $q-t$ is automatic since $q-t\ge j\ge a-20c>kC$. Branching off one letter gives exactly the same interlacing. The number $j$ is determined by this nonsingleton profile and the low site count. Its excess $N'$ is the sum of $i$ over nonsingletons of degrees $i+1$. Summing and allowing all profiles in the displayed series gives (5).

At gap two the corresponding bound is
$$
       [s_\nu(X)z^{N'}]\ \mathcal S\left[
                       \sum_{\ell=1}^C z^\ell h_\ell(X)
                                   \right].                          \tag{6}
$$
Here one merely ignores the limit on the number of nonempty sites, since the empty multiplicity is a scalar determined by that number.

## 5. Low target extraction

At cutoff $C$ the low target multiplicity at $\tau$ equals
$$
         [s_\nu(X) z^D]\left(h_t(Y)\,\mathcal S[\mathcal B]\right)^{\mathrm O_2},
                                                                          \tag{7}
$$
where $V_h$ is the span of the two pure isotropic powers of degree $h>0$ in $Y$ and
$$
 \mathcal B=h_2(X)+z\left(V_3+V_2X+Y h_2(X)+h_3(X)\right)
       +\sum_{i=2}^{C-2} z^i \sum_{\ell=0}^{i+2}
                        h_{i+2-\ell}(Y)h_\ell(X).
$$
The argument is the binary extraction [Two-excess, Section 3](../dual-count/Two-excess.md) with a cap and the new indices. We include its justification to specify the range.

The full positive-cohomology vanishing of P §2 applies on these low factors at type $\tau$ whenever (3) is nonzero. Thus the kernel multiplicity is given by the alternating cochain character. With $\mathcal E(X)=\prod_{x\in X}(1-x)$ this is extraction at $\tau,z^D$ in
$$
 \mathcal E(z(X+Y))\,
       \mathcal S\left[\sum_{i=0}^{C-2} z^i h_{i+2}(X+Y)\right].
$$
The site count is automatic since total letter degree minus the exponent of $z$ is twice that count. Split the first two rows using the Weyl cross factor $\mathcal E(XY^*)$ and extract $(q,q-t)$ on $Y$, $\nu$ on $X$. Equivalently after multiplying by $h_t(Y)$ extract $\det(Y)^q$ on $Y$ and $\nu$ on $X$. Remove $\mathcal S[h_2(Y)]$ temporarily. Its terms are all two-part labels of even parts, each once, allowing zeros. This follows also by expanding the two-variable product for the symmetric square.

Thus the determinant extraction sums the multiplicities of all rational binary labels with both parts even and first part at most $q$ in the remaining expression, since $q$ is even. This last bound is automatic by (4). The positive binary degree after removing the pure binary quadratics is at most $3D+|\nu|+t$, because the positive-excess terms use at most three letters per unit of excess, each mixed quadratic uses one $X$ letter, and the cross terms add only inverse binary letters. After removing the pure binary quadratic factor, all coefficient extractions are finite at the specified $z$ and $X$ degrees.

The sum of the even-part multiplicities is the dimension of $\mathrm O_2$ invariants, as in [Two-excess, Section 3](../dual-count/Two-excess.md). In isotropic coordinates the torus weights are $1,-1$ and reflection exchanges the coordinates. In $\det^w\operatorname{Sym}^{u-w}Y$ a fixed line exists just when $u,w$ are both even, also for rational labels. After restriction the mixed quadratic factor cancels $\mathcal E(XY^*)$. The factor $\mathcal E(z(X+Y))$ cancels the copies $Y$ and $X$ in the cubic alphabet by $h_3(Y)=V_3+Y$, $h_2(Y)=V_2+1$. This proves (7) without extending the cap.

## 6. Encoding all low source generators

For each source summand choose a distinct target summand in $\mathcal B$ with the same $X$ factor, allowing the latter to be tensored with $1$ or an indicated $V_h$ on $Y$. Different irreducible summands in the binary factor are separate summands in the symmetric algebra. The chosen excess cost never exceeds that of the source.

At gap one take indices $(i,\ell)$ from (5). Ordinarily put the output at degree $i+1$, costing $i-1$, with binary factor $1$ for $i+1-\ell$ even and $V_1$ for $i+1-\ell$ odd. Both choices occur by the isotropic decomposition of the corresponding binary symmetric power. For $\ell=0,1$ and $i=1,2,3$ use the following table instead. Each entry includes its $X$ factor.
$$
\begin{array}{c|cc}
 i &\ell=0&\ell=1\\ \hline
 1 & zV_3 & zV_2 X\\
 2 & z^2\,1 & z^2 V_1 X\\
 3 & z^2 V_2 & z^2 V_3 X
\end{array}
$$
For clarity the ordinary choices at $(1,2),(2,2),(2,3)$ are $h_2(X),zYh_2(X),z h_3(X)$. The two quartic rows use different summands, and no higher $i$ uses those slots. The largest ordinary choice has degree $C$. This checks every endpoint of the cap.

At gap two take $\ell=1$ to $z V_2X$, $\ell=2$ to $h_2(X)$, and $\ell\ge3$ to $z^{\ell-2}h_\ell(X)$. These are again distinct permitted summands.

At any fixed source multidegree, a generator type used $m$ times with chosen binary factor $U$ and ordinary factor $F$ supplies
$$
                 \operatorname{Sym}^m U\otimes\operatorname{Sym}^m F
                    \subseteq \operatorname{Sym}^m(U\otimes F)
$$
by the one-row Cauchy summand. Thus the full required $X$ representation is retained with the product of those binary factors. Distinct source multidegrees remain distinct by the assigned target summands.

## 7. Filling the spare excess

At either gap put $R$ equal to $D$ minus the excess spent on the chosen generators. Then $R\ge gr\ge74$. The pure binary colors $V_4$ in degree four (cost two), $V_3$ in degree five (cost three) and $V_2$ in degree six (cost four) have not been used. In the adjacent allocation the pure choices at these degrees were only $1,V_2$ in degree four, $V_1$ in degree five and $1$ in degree six.

In each occupied $\operatorname{Sym}^m V_h$ choose a monomial of torus weight zero for even $m$, or either weight $\pm h$ for odd $m$. In $h_t(Y)$ choose weight zero or either weight $\pm1$ according to the parity of $t$. Since every $h\le3$ among the chosen factors, successive choices of sign give total weight $w$ with $|w|\le3$. We have $w\equiv R\bmod2$. Indeed the parity of the chosen binary weight is $t$ plus the spent excess minus the $X$ degree $|\nu|$, and $|\tau|=2q-t+|\nu|=2(b-r)+D$.

Use the unused pure colors $V_3,V_2$ to correct the weight by $-w$. This costs zero for $|w|=0$, three for $|w|=3$, four for $|w|=2$, and seven for $|w|=1$ by combining weights of opposite signs. The residual excess is even and greater than $64$. Add opposite-weight pairs in $V_4$ and $V_3$. The equation $4u+6v=R_{\rm rem}$ has at least four nonnegative solutions, by choosing $0\le v\le7$ in the required parity. These choices give distinct multidegrees in the unused colors. After including the chosen correcting factors, every resulting weight-zero monomial has nonzero reflection average. Indeed each harmonic pair can be based on pure isotropic powers times equal powers of the invariant quadratic, so reflection interchanges monomials without a minus sign.

Therefore at least four orthogonal invariants tensored with the entire $X$ representation are supplied at each source multidegree. The filling cannot identify distinct source multidegrees because it uses only unused target colors. Comparing (5) or (6) with (7), and multiplying by the matching spectator multiplicities of (3), gives the fourth bound of Section 1.

## 8. Numerical margins and conclusion

The following bounds suffice throughout the proof.
$$
     6<C<c,\qquad \frac{512c}a<10^{-6},\qquad
             (20C+100)c<a/200.                                     \tag{8}
$$
Indeed $L\ge80$ and
$$
        n\le1.001(1002aL)^{1/3},\qquad C\le1100L+1.
$$
For $C<c$ one can use $c\ge(1002aL)^{2/3}$ and monotonicity of $a^2/L$. For the other two inequalities, the resulting upper bounds after division by $a$ decrease with $a$, since $L^5/a$ decreases. At $a=2^{120}$ substitute $L\le121\cdot.694$ in the upper bounds. This gives $512c/a<9\cdot10^{-7}$ and $(20C+100)c/a<.0033$. In particular $A+q<1003aL$ and $(a-20c)C>1003aL$ as needed for the second cutoff.

In (4) we have $t\le20c+2$ and $N',|\nu|\le(20C+30)c$, $D\le(20C+70)c$. Hence $t+3D+|\nu|<q$ by (8). The same estimates show $|\gamma|\ge N-N'>a/7$.

For the ratios in Section 2 we need, for $g=1,2$,
$$
       2(8\cdot512\cdot1003 L)^{g+2}\,(21c)(31c)^{g-1}
                  (64\cdot512/a)^{g+1}<1/4 .                      \tag{9}
$$
Using the upper bound on $n$ gives a constant times $L^{g+2+2g/3}/a^{1+g/3}$, decreasing in this range. At the same endpoint the upper bounds are below $10^{-8}$ and $.004$, respectively. These estimates are checked with rational arithmetic after cubing in [the numerical verification](even.py).

The four comparisons of Section 1 now give the desired ordinary inequality at both gaps. The fixed-tail reduction gives it for all larger gaps. $\square$
