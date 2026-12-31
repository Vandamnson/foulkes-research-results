# A mixed contraction comparison at every gap

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. No explicit onset is asserted for the asymptotic estimates.

## 1. Statement

Let $a<b$, $\lambda\vdash ab$, $L=\log(2a)$ and
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
          \qquad B_j=\sum_{i\ge2}(\lambda_i-a-j)_+.
$$

**Theorem (proposed).** For all sufficiently large $a$, at every height and gap, $S\le T$ whenever
$$
                  \lambda_2\le a+\frac{\sqrt a}{L^3},
                  \qquad B_2\le \frac{a}{200000}.                \tag{1}
$$
In particular the single condition $B_2\le \sqrt a/(2L^3)$ suffices for large $a$. The number of rows of length $a+2$ is unrestricted.

The [moving-column theorem](../past-column-two/Proof.md) (MC) already allows a linear bound on $\lambda_2-a$ for odd $a$ or gaps at least three with the same bound on $B_2$. Here we address even $a$ at gaps one and two. Besides its comparison of large profiles, the proof uses three facts.

* The smaller exceptional rows above $a+2$ can be recorded in a second alphabet. On the source an upper bound suffices and follows by restricting a highest vector to two blocks of letters.
* On the target, [a weighted Laplacian](Cutoff.md) proves positivity after separating all sites above a cutoff. The two longest rows on the remaining sites admit an exact orthogonal-group calculation.
* Reducing a high degree in the second alphabet frees one or two units. Their sum pays for a long symmetric power, which both fills the excess and implements the highest-weight condition in that alphabet.

The unrestricted conjecture remains open. In particular (1) does not allow arbitrary area to the right of $a+2$.

## 2. Parameters

By Pieri suppose $\ell(\lambda)\le a$ and pad with zeros. MC §1, including the references there for $\lambda_2\le a+2$, reduces a possible failure of (1) to
$$
    g=b-a\in\{1,2\},\quad a\ {\rm even},\quad s=\lambda_2-a\ge3,
                   \qquad B_1>a-a/200000 .
$$
Indeed $\sqrt a/L^3\le2^{-36}a$ eventually. Write
$$
 \begin{gathered}
  c=a+2,\quad q=a+s,\quad f=s-2,\quad d=2-g,\quad
  \mu=(\lambda_2,\ldots,\lambda_a),\\
  \kappa=(c-\lambda_a,\ldots,c-\lambda_2)_+,\qquad
  \tau=(\lambda_2-c,\ldots,\lambda_a-c)_+ ,\\
  N=\lambda_1-c,\quad \delta=(N,\tau),\quad
  B=|\tau|=B_2,\quad v=N+B,\quad H=\ell(\kappa).
 \end{gathered}
$$
Here positive parts are taken entrywise and zeros omitted. We have
$$
  \tau_1=f,\qquad |\kappa|=da+v,\qquad
  H=a-1-(B_1-B_2)<a/100000,\qquad \ell(\delta)\le B+1 .          \tag{2}
$$
Indeed $B_1-B_2$ counts the parts of $\mu$ at least $c$. As $B_0\le2(a-1)+B$, [Profiles §1](Profiles.md) gives $\lambda_1=O(aL)$ on a failure.

## 3. Mixed extraction and the two-row calculation

Write $\mathcal E(XY)=\prod_{x\in X,y\in Y}(1-xy)$ and $\mathcal S$ for the symmetric algebra. Use ordinary alphabets $X,Y$, with $\dim X=H+g$ and $\dim Y=\ell(\delta)$. For partitions $\alpha,\beta$ write $[\alpha,\beta]_{X,Y}$ for extraction of $s_\alpha(X)s_\beta(Y)$. The [rational Cauchy identity](../mixed-center/Mixed.md) gives
$$
 \begin{aligned}
   S&=[\kappa,\delta]_{X,Y}\ \mathcal E(XY)
                  h_a\left[\sum_{i\ge d} h_i(X)h_{i-d}(Y)\right],\\
   T&=[(c^g,\kappa),\delta]_{X,Y}\ \mathcal E(XY)
                  h_b\left[\sum_{i\ge2} h_i(X)h_{i-2}(Y)\right].      \tag{3}
 \end{aligned}
$$
Indeed on $n$ sites with inner degree $e$ take the contragredient of the original polynomial representation of type $\lambda$, twisted by $\det^c$. The required balanced weight becomes $(c-e)^n$, and the permutation character is unchanged since $c$ is even. The positive and negative labels are the deficits and excesses from $c$, with $g$ additional deficits $c$ on the target. The mixed Cauchy product gives (3) by imposing that weight and taking permutation invariants. The two alphabet dimensions sum to at most $a$ by (2) for large $a$. This use of the product also follows by interchanging the alphabets and negating the balanced weight in the proof of the cited identity.

We give the two-row calculation once for later use. Take $l$ target sites with $2\le i\le C$ and desired $X$ type
$$
                  (c,c-t,\nu),\qquad U=2c-t+|\nu|-2l ,
$$
where $t\ge0$ and $\nu$ has length at most $\dim X-2$. The $Y$ degree is then $U$. Assume $C\ge3$, $U\ge0$ and
$$
                     t+3U+|\nu|\le c .                             \tag{4}
$$
Write $X=P+Z$ with $P$ binary. Use isotropic coordinates for $\mathrm O_2$ on $P$, with torus weights $1,-1$ and a reflection exchanging the coordinates. Write $V_j$ for the span of their two pure $j$th powers for $j>0$, and $V_0$ for the trivial line. Define the following alphabet of $\mathrm O_2\times\mathrm{GL}(Z)\times\mathrm{GL}(Y)$ modules.
$$
 \begin{aligned}
 \mathcal A_C={}&h_2(Z)
  +\left(V_3+V_2 Z+P h_2(Z)+h_3(Z)\right)Y\\
  &+\sum_{i=4}^C\sum_{u=0}^i
              h_{i-u}(P)h_u(Z)h_{i-2}(Y).
 \end{aligned}                                                     \tag{5}
$$
The $X$ coefficient at the indicated type in the low expression from (3) is the $Y$ character
$$
       [s_\nu(Z)]\left(h_t(P)\,\mathcal S[\mathcal A_C]\right)^{\mathrm O_2}
                      \big|_{\deg Y=U}.                           \tag{6}
$$
The calculation is valid also without an upper cutoff, by taking $C\ge U+2$.

Here is the verification, extending the calculation in [Two letters, §5](../two-excess-all-gaps/Two-letters.md). The difference of the two alphabet degrees counts twice the number of sites, since every term of $\mathcal E(XY)$ has equal degrees in the two alphabets. Thus the full symmetric algebra may be used at the indicated degrees. Split the Weyl alternant between $P$ and $Z$. This inserts $\mathcal E(ZP^*)$, where $P^*$ has the inverse binary letters. Extracting $\nu$ in $Z$ and $(c,c-t)$ in $P$ after this multiplication gives the required coefficient. Equivalently multiply also by $h_t(P)$ and extract $\det(P)^c$, since its product with $h_t(P)^*$ is the desired binary character.

Remove temporarily the factor $\mathcal S[h_2(P)]$. It contains all two-part labels with both parts even and nonnegative, each once, by expanding the binary symmetric square product. The determinant extraction therefore sums the multiplicities of rational binary labels with even parts and first part at most $c$ in the remainder. Every positive binary letter occurs in $h_t(P)$, in a term also using $Z$, or in a positive $Y$ degree. Mixed quadratics use one $Z$ per binary letter, the Weyl cross terms use inverse binary letters, and terms of positive $Y$ degree, including the contraction factor, use at most three binary letters per unit of that degree. This proves the upper bound on the first part by (4). All remaining terms are finite at the specified $Y,Z$ degrees.

For a rational binary irreducible $\det(P)^w S^{u-w}P$, a torus fixed line occurs exactly when $u-w$ is even. Reflection acts there by $(-1)^w$. Thus this even-part sum is exactly the $\mathrm O_2$ invariant dimension. Restrict before taking invariants. The mixed quadratics cancel $\mathcal E(ZP^*)$ because $P^*\simeq P$. In the degree-three alphabet the summands $PY$ and $ZY$ cancel $\mathcal E((P+Z)Y)$ since $h_3(P)=V_3+P$ and $h_2(P)=V_2+1$. The remaining alphabet is (5). This proves (6) with its whole $Y$ character.

## 4. Small total excess

Suppose $v\le a/20$. At $g=1$, positive source multiplicity in (3) requires $\kappa_1\ge a-v$. Indeed each term with $Y$ degree $v$ has at least $a-v$ sites of degree one in $X$, giving a symmetric power and the assertion by Pieri. Hence $|\kappa|-\kappa_1\le2v$. We have
$$
                   \sum_{i<a}(b-\lambda_i)_+\le2v .
$$
The [odd-width comparison](../staged-lift/Proof.md), Theorem 1, applies since $b=a+1$ is odd and $10v+17\le b$ eventually.

At $g=2$ we have $d=0$. The degree-zero sites in the first expression of (3) only fill the site count, as every other site uses some $Y$ and $a\ge v$. The degree-one alphabet $XY$ cancels $\mathcal E(XY)$, leaving
$$
                 [\kappa,\delta]_{X,Y}\,
                    \mathcal S\left[\sum_{i\ge2}h_i(X)h_i(Y)\right].
$$
For the target use (6) with $t=0,\nu=\kappa,U=v$ and $l=b$, since $4v\le c$. The alphabet (5) contains $h_i(Z)h_i(Y)$ with trivial binary character for every $i\ge2$, using the invariant line in $h_2(P)$ in degree $i+2$. These summands alone supply the source coefficient, since $\dim Z=H$ suffices for $\kappa$. This settles the case of small $v$.

## 5. An upper bound on the remaining profiles

Now $v>a/20$. We have $N>a/21$ by (1). Set
$$
            D=\sqrt a\,L^{5/2},\qquad C=\lceil\sqrt a/L^{11/4}\rceil .
$$
In particular $C D=o(a)$, $D=o(a)$ and $f+10<C$ for large $a$. By MC §3 and [Profiles §2](Profiles.md) the large independent source profiles together contribute at most $o(1)T$ to the upper bound on $S$. It suffices to bound the sum for the remaining profiles by $T/2$.

A remaining profile $\alpha$ has $a-1$ positions of degrees $s-g+j$, where $0\le j<D$, with fewer than $D$ positive $j$'s. Work first in the transposed model of MC §3 on $E=F\oplus W$ with dimensions $f,c$. For clarity, the required label on $E$ is $\sigma'$ with
$$
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\qquad
 \sigma'=\left(a-1-\tau'_f,\ldots,a-1-\tau'_1,\ \kappa'\right).
$$
Thus every highest vector is highest for the two ordered blocks with those weights. This bounds its multiplicity by the corresponding multiplicity for the product group.

Twist by $\det(F)^{-(a-1)}$. A position of degree $s-g+j=f+d+j$ splits as the direct sum over $m$ of
$$
                    \Lambda^{d+j+m}W\otimes\Lambda^m F^*.
$$
Indeed this uses $f-m$ of the first $f$ letters. After twisting, the $F$ weight corresponds to the dual module of label $\tau'$, and we may count polynomial labels on $F^*$ instead. Transpose in each alphabet separately as in MC §3. For fixed $(j,m)$ the old site symmetry exponent was $q+s-g+j$, and this second transposition adds $d+j+2m$, giving even parity since $a$ is even. Taking powers of the direct sum before this transposition gives separate groups for every $(j,m)$ without any binomial factor. Transposition preserves the multiplicities at these labels, as both fit the stated dimensions.

In ordinary letters put $Y=\mathbf 1+Y_*$ with a distinguished first letter, written as the scalar $1$ for branching. An upper bound on the remaining sum is therefore obtained by taking types $\kappa,\tau$ on $X,Y_*$, respectively, in products of symmetric groups of the following factors on $a-1$ sites.
$$
              h_i(X)h_m(Y_*),\qquad i=d+j+m,\quad 0\le m\le f.    \tag{7}
$$
A group of size $e$ contributes $h_e[h_i(X)h_m(Y_*)]$. Use the restrictions on the $j$'s above. Each multiset of pairs $(i,m)$ determines the original profile, so the bound introduces no repetition. At these labels
$$
              \sum m=B,\qquad \sum j=N+d.
$$
The factor with $j=m=0$ is $X$ at $g=1$ and a scalar at $g=2$. We call these the ground positions.

## 6. Separating the higher degrees

In (7) let $\gamma$ be the multiset of degrees $i>C$, ignoring $m$. Write $r=\ell(\gamma)$ and $|\gamma|$ for its sum. Each such site has $j>0$ since $C>f+1$. Every $j$ is below $D$, and the sum of $j$ on the lower positions is at most $CD$. Consequently
$$
            \frac{a}{22D}< r<D,\qquad f=o(r).                      \tag{8}
$$
For the first inequality use $N>a/21$ and $CD=o(a)$. This lower bound supplies much more than a bounded number of higher positions even when only a small share of sites is used.

Expand the target in (3) by the multiset of its $X$ degrees above $C$. Each summand has nonnegative joint Schur coefficients at the required total $X$ degree $2b+v$. To check this, use [Cutoff §4](Cutoff.md) with minimum two. For **every** possible high profile there are $l=b-O(aL/C)=a-o(a)$ lower sites, since the total degree is $O(aL)$. Its lower $X$ degree $A$ satisfies $0\le A=O(aL)$. Use $K=L^2$ in the estimate there. Its left side is $(1/2-o(1))a$, the two cutoff errors are $o(a)$, and the dimension sum is at most $a/100000+B+3$ by (2). Thus we may use just the target profiles $\gamma$ needed for (7).

Fix such a $\gamma$. The high part of its target summand is
$$
         W_\gamma(X,Y)=\prod_{i>C}
                       h_{n_i(\gamma)}[h_i(X)h_{i-2}(Y)]            \tag{9}
$$
with $n_i$ denoting multiplicities. After substituting $Y=1+Y_*$ this contains **all** the high products of (7) with this $\gamma$ as separate summands. Indeed $h_{i-2}(1+Y_*)$ contains every $h_m(Y_*)$ with $0\le m\le f$ since $i>C$. We will perform this substitution only after imposing the binary invariants on the low part.

Fix an $X$ label $\rho$ on the low source positions, with $\rho\subseteq\kappa$ and $|\rho|=|\kappa|-|\gamma|$. On the low target use $(c^g,\rho)$. For any common high $X$ label $\xi$ the Littlewood–Richardson coefficients agree,
$$
          c^\kappa_{\rho,\xi}
                   =c^{(c^g,\kappa)}_{(c^g,\rho),\xi},              \tag{10}
$$
because the skew diagrams are translates. This applies to (9) with all its $Y$ multiplicities, and different $\rho$ give different low labels.

Set
$$
       U_0=\sum_{i\ {\rm low}}(i-d)=v+d-|\gamma|+dr,\qquad
       U= v-|\gamma|+2r=U_0+gr-d .
$$
The first sum runs over positions with repetition. We have $U_0\le B+CD$ by (7), and $U$ is the $Y$ degree needed on the low target. At $g=1$ write $\rho=(c-t,\nu)$, and at $g=2$ take $t=0,\nu=\rho$. In both cases $(c^g,\rho)=(c,c-t,\nu)$. We next check (4) and express the low source using $Z$.

* If $g=1$, the nonground positions among the lower sites are at most $U_0$ in number and have total $X$ degree at most $2U_0$. The ground factor $h_e(X)$ with $e\ge a-1-r-U_0$ forces $c-t\ge e$, so $t\le3+r+U_0$ and $|\nu|\le2U_0$. For the other factors, with product character $R(X,Y_*)$, Pieri gives
$$
              [s_\rho(X)]\,h_e(X)R(X,Y_*)
                           =[s_\nu(Z)]R(1+Z,Y_*).
$$
Indeed the interlacing rule for branching off one letter agrees with horizontal Pieri. The extra upper bound $c-t$ on the first part of a label in $R$ is automatic because $c-t\ge e>2U_0$. The retained $Z$ dimension is enough for $\nu$, and $1+Z$ has $H$ letters, enough for any label contained in $\rho$. This argument is used only at nonzero source contributions.
* If $g=2$, the ground factor is trivial and $|\nu|=U_0$. We can use $Z$ directly since $\dim Z=H$.

These bounds give $t+3U+|\nu|\le6B+o(a)<c$ uniformly by (2) and (8). Thus (6) applies. After the indicated branching, the nonground low factors on the source have the form
$$
          h_u(Z) h_m(Y_*),\qquad d+1\le i\le C,\quad
                 0\le m\le\min(f,i-d),                            \tag{11}
$$
with $0\le u\le i$ for $g=1$ and $u=i$ for $g=2$. The index $i$ is retained. Every equal triple $(i,u,m)$ uses the corresponding symmetric power of this tensor product. These are the direct summands of the branched symmetric groups. The ground count is determined by $a-1-r$ and the number of nonground factors.

## 7. Encoding the low factors

Write $p$ for the degree on a target site in (5). At $p\ge4$ the binary factor $h_{p-u}(P)$ contains $V_h$ once for all $0\le h\le p-u$ with $h\equiv p-u\bmod 2$. This follows from the two isotropic coordinates and their product. At $p=3$ the factors are as displayed in (5). We assign to each pair $(i,u)$ in (11) a distinct summand
$$
                 V_h\, h_u(Z) h_{p-2}(Y),\qquad
                 m\le p-2\le i-d,\qquad h\le3 .                    \tag{12}
$$
The assignment is independent of $m$. The upper inequality saves degree and the lower one will permit branching in $Y$.

At $g=2$, take $p=i+2$ for $i\le C-2$ and $p=i$ otherwise. Use $V_2$ at $i=1$ and $V_0$ for all larger $i$. This works since $u=i$ and $C>f+10$.

At $g=1$, let $F=f+7$. Use the following rules.
1. Take $p=i+1$ for $2\le i<F$, and also for $(i,u)=(F,F-1)$. Use $p=i$ in all other cases.
2. At $p=3$, use $h=3-u$ for $0\le u\le2$. At $p\ge4$ use the smallest $h$ of the correct parity. If the same $(p,u)$ is obtained twice, keep this choice for the smaller $i$ and increase $h$ by two for the larger $i$.

For unshifted $p=i$, $p-2\ge f$ since $i\ge F$. The only repetitions occur at $p=F$ with $u\le F-2$ and at $p=F+1$ with $u=F-1$. In each case $p-u\ge2$, so the larger $h$ is available. This proves (12). In either allocation the pure binary choices
$$
    (p,u,h)=(4,0,4),\qquad(5,0,3),\qquad(6,0,2)                   \tag{13}
$$
are unused.

Fix the counts $e_{i,u}$ in (11) before recording $m$, taking only counts that can contribute to $s_\nu(Z)$. At these counts take the one-row Cauchy summands in the symmetric powers of (12). They contain
$$
         \left(\bigotimes_{i,u} S^{e_{i,u}} V_h\right)
                         \otimes R_*(Z,Y),\qquad
       R_*(Z,Y)=\prod_{i,u} h_{e_{i,u}}
                                [h_u(Z)h_{p-2}(Y)] .               \tag{14}
$$
Here $h,p$ depend on $(i,u)$. Crucially, the two nonbinary factors are kept **together** inside the symmetric power. After $Y=1+Y_*$ the full product $R_*$ supplies all corresponding symmetric groups in (11), separately for every choice of their $m$ counts. Let
$$
                R=U-\sum_{i,u}e_{i,u}(p-2)\ge gr-d.
$$
By (8) we have $R\ge f$ and $R\to\infty$ uniformly.

## 8. Orthogonal invariants and the last branching

Use the three unused summands (13) to supply a further factor $S^R Y$. With multiplicities $a_h$ of those summands satisfying $2a_4+3a_3+4a_2=R$, take $S^{a_h}V_h$ times $S^{a_h(p-2)}Y$ by the one-row Cauchy summand and the top symmetric power in $S^{a_h}(S^{p-2}Y)$. The latter is present because ordinary multiplication is onto the symmetric power. Then combine the $Y$ factors by the same multiplication rule. We check that at least two different triples of counts work with the binary invariants.

In each $S^{e_{i,u}}V_h$ choose a monomial of torus weight zero if the exponent is even or $h=0$, and of either weight $\pm h$ otherwise. In $h_t(P)$ do the same with $h=1$. Since $h\le3$, choosing the signs successively to decrease the absolute value gives total weight $w$ with $|w|\le3$. We have $w\equiv R\bmod2$ by $h\equiv p-u\bmod2$, $\sum e_{i,u}u=|\nu|$, and $2c-t+|\nu|=2(b-r)+U$.

Correct by $-w$ using the $V_3,V_2$ of (13). The cost is zero for $w=0$, three for $|w|=3$, four for $|w|=2$ and seven for $|w|=1$ by using opposite signs. The remaining cost is even and eventually at least $24$. Use opposite-weight pairs in $V_4,V_3$ at costs four and six. There are at least two solutions to $4x+6y=R_{\rm rem}$, by taking $0\le y\le3$ of the appropriate parity. These give different counts in (13). Reflection exchanges the two isotropic monomials in each $V_h$ without a minus sign, and fixes $V_0$. Thus each resulting weight-zero monomial has nonzero reflection average. This proves that the orthogonal invariants contain at least two copies of
$$
                        R_*(Z,Y)\,h_R(Y).
$$
The distinct counts in (13) distinguish the copies. Different lists of $e_{i,u}$ are distinguished by the separate summands in (12), regardless of how they are filled. Symmetric powers of a direct sum retain this distinction, and taking binary invariants preserves the direct sums.

The following identity completes the comparison in the second alphabet. For any homogeneous degree $v-R$ polynomial character $D_*(Y)$, with arbitrary other letters as coefficients, we have
$$
      [s_{(N,\tau)}(Y)]\, h_R(Y)D_*(Y)
                 =[s_\tau(Y_*)]\, D_*(1+Y_*) \qquad(R\ge\tau_1).   \tag{15}
$$
To see this, split off the first letter in the Weyl alternant and set it to one, using homogeneity. This inserts the cross factor $\mathcal E(Y_*)$ on the right before removing $h_R(1+Y_*)$. Its product with $h_R(1+Y_*)=\sum_{m=0}^R h_m(Y_*)$ is one minus $\mathcal E(Y_*)\sum_{m>R} h_m(Y_*)$. Every term of the latter sum has first part at least $R+1$ after multiplication by any polynomial character, by Pieri and containment. It cannot affect the desired coefficient. This proves (15) under just a first-part bound, even if $|\tau|$ is much larger than $R$.

Apply (15) to (14) together with (9), taking the indicated $Z$ and $X$ coefficients. Its hypotheses hold by (8) and the total $Y$ degree $U+|\gamma|-2r=v$. On the right, (9) supplies every high group of (7), and (14) supplies all groups of (11), each with its full symmetric-power multiplicities. The restrictions on $j$ may simply discard unwanted summands. The common high factors carry their $X$ and $Y_*$ characters together, and (10) matches the $X$ multiplicities after they are put back.

For fixed $\gamma,\rho$ we have thus supplied two copies of the required upper bound. For different $\rho$ the low labels in (10) are different. For different $\gamma$ the positive splitting of §6 is a sum. This proves the desired bound of $T/2$ on the remaining profiles. Including the large profiles gives $S\le(1/2+o(1))T$ on a supposed failure, a contradiction. This proves (1). $\square$
