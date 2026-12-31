# Comparing increments by complementing the tail

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This proves the quantitative part of [the fixed-tail comparison](Proof.md) using the finite arguments in [growing excess](../growing-excess/Proof.md) (GE), [pair insertion](../growing-excess/Insertion.md) (I), [the weight lemma](../growing-excess/Weights.md) (W), [marker reduction](../fixed-excess-ties/Promotion.md) (MR), [lifting](../all-fixed-excess/Lifting.md) (L) and [reassignment](../all-fixed-excess/Reassignment.md) (RA). All results here are proposed. Independent review and formal verification are pending.

## 1. Statement and scales

Let $\lambda\vdash ab$ have at most $a$ rows and use zero padding. Write $q=\lambda_2=a+s$, $g=b-a$, $N=\lambda_1-q$ and
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Let $S^-,T^-$ use $b-1$ and the label with first row shortened by $a$, with both values zero for $N<a$. Write $\Delta S=S-S^-$ and $\Delta T=T-T^-$.

**Proposition.** Suppose $N>0$ and
$$
 X=\min(N,a^2/N)\ge 2^{50000},\qquad
 Y=\min(N,a),\qquad 1\le g\le s,\qquad sg\le H=X^{.04}.
$$
Put $D=N/a^2$. Then
$$
     \Delta S\le \left((1+X^{-.33})(g+1)!\,D^g+
                       10Y\,Y^{-30H}\right)\Delta T .                \tag{1}
$$
In particular $\Delta T\ge X^{.7}\Delta S$ since $D\le1/X$ and $g\le X^{.02}$. For $N<a$, GE (2) already improves the $X^{.7}$ conclusion.
The case $N<a$ compares the full multiplicities at the first legal order.

There are two sizes in this argument. The number of labels to be separated is governed by $X$, while the degrees and counts we must record can be as large as $Y$. We will use $X\le Y\le N\le Y^2/X$ and $X^{.0005}\ge2^{25}$. Decimal exponents are exact. Set
$$
 \begin{gathered}
 t=s-g,\qquad \sigma=(q-\lambda_a,\ldots,q-\lambda_2),
 \qquad \theta=(q^g,\sigma),\qquad A=|\theta|=sb+N,\\
 C=\lceil\sqrt N\,X^{-.11}\rceil,\quad d=\lfloor C/3\rfloor,
 \qquad P=\lceil10000H\rceil,\quad M=P+sg,\quad Z=50M,\quad
 L_0=\lceil Y^{.38}\rceil .
 \end{gathered}
$$
In particular
$$
 \begin{gathered}
 Y^{.39}\le C\le 2\sqrt N\,X^{-.11}\le 2Y X^{-.61},\qquad
 N/C\le Y X^{-.39},\qquad A/C\le 3aX^{-.35},\\
 M\le10002H,\qquad 4Z\le X^{.0405}.
 \end{gathered}                                                       \tag{2}
$$

Use $V_i=\operatorname{Sym}^i V$ in sufficiently many letters, $F^u$ for symmetric power at even $q$ and exterior power at odd $q$, and $F_*^u$ for the other power. Products indicate tensor products, $[U]_\nu$ the Schur multiplicity at $\nu$. For a degree multiset $\alpha$, $W_\alpha$ means the product of $F^{n_i}V_i$ over degrees of multiplicity $n_i$. Denote its site count by $\ell(\alpha)$ and its degree by $|\alpha|$.

## 2. Removing the part with no markers

Write $L_{v,t,c}$ for the simultaneous derivative kernel on $v$ sites of degrees $t$ through $c$ in convention $F$, with derivatives out of degree $t$ set to zero. Let $J_{v,t,c}$ be the image of the floor-zero kernel under projection discarding terms with any site below $t$, and $Q_{v,t,c}=L_{v,t,c}/J_{v,t,c}$.

The complemented description in GE §2 gives
$$
 S=[L_{a,t,\infty}]_\sigma,\qquad
 S^-=[L_{a,t+1,\infty}]_\sigma,\qquad
                 \Delta T=[L_{b,s,q-1}]_\theta .                     \tag{3}
$$
For the second identity $q$ and $\sigma$ are unchanged and the excess becomes $N-a$. If negative, the kernel is zero in that degree. At $t=0$ the description uses the ordinary floor-zero kernel. The last identity is exactly GE's integration argument, which requires no size bound on $N$.

The projection from the first source kernel to the second intertwines the projected derivatives. Thus $\Delta S$ is bounded above by the multiplicity of type $\sigma$ in the kernel of this projection. All terms there have at least one site of degree $t$. Use the high-degree and then marker-count filtrations of MR §2 on this subspace. In the resulting upper bound retain **only** lists with $n_t\ge1$:
$$
 \Delta S\le \sum
   \left[\left(\bigotimes_{i=t}^{s-1}F^{n_i}V_i\right)
                        W_\alpha L_{K-\ell(\alpha),s,C}\right]_\sigma,
 \quad j=\sum_i n_i\ge1,\qquad K=a-j .
                                                                    \tag{4}
$$
Here $\ell(\alpha)\le K$ and $C<\alpha_i\le q$. A derivative cannot remove the last minimum site. The leading components therefore satisfy the same condition. The proof also works at $s=g=1$, as in GE.

For the other side we use, separately at $c=C,C-1$,
$$
 B_\beta(c)=[W_\beta J_{b-\ell(\beta),s,c}]_\theta,\qquad
       \sum_{\ell(\beta)\le b,\ c<\beta_i<q} B_\beta(c)\le\Delta T .     \tag{5}
$$
Indeed $\ell(\beta)\le A/c\le6aX^{-.35}$ on contributing terms, so $(b-\ell(\beta))c>A+q$. This is L §1 as used in GE (4) with the cap $q-1$.

## 3. The external sites

Take only positive terms of (4). As in GE §3,
$$
 n_t\ge a-N,\quad K\le Y,\quad |\alpha|\le 2N,\quad
                 \ell(\alpha)\le 2Y X^{-.39}.
$$
These follow by counting the excess $N$ above the floor $t$ and using $C\ge2t$. Write $z$ for the number of degrees $q$ in $\alpha$. Put $m=\min(j,M)$. By MR §3 the term is bounded by
$$
      [U W_\alpha L_{a-m-\ell(\alpha),s,C}]_\theta,\qquad
 U=\bigotimes_{i=1}^m V_{t_i}\otimes\bigotimes_{r=1}^g V_{D_r}.       \tag{6}
$$
The counts determine the labelled $t\le t_i<s$ and $s+K\le D_r\le q$. Indeed $M\ge\sum_{i=t}^{s-1} i$. For $j\le M$ all $D_r=q$. Let $w$ be the maximum among $D_r$ and $\alpha$. Then
$$
   K\le w\le 2Y,\qquad w^2\ge|\alpha|\ge N-(g+C)w,\qquad
                         w\ge \sqrt N/2 .                            \tag{7}
$$
For the upper bound use GE §3 when $N<a$. Each old degree is at most $t+N$, and each determinant remainder at most $s+N+M$ by the insertion counts. The first remainder satisfies $D_1\ge q-n_t$, so at most $w$ markers have degree larger than $t$ and at most $K$ sites are low nonmarkers. This gives the lower bound on $|\alpha|$ by counting the excess in (4). The upper bound follows from $\ell(\alpha)\le K$. As $g+C<\sqrt N/2$, this proves (7).

If $j>M$, $z\le Z$ and $\ell(\alpha)\ge L_0$, polarize a largest old site and impose second row at least $L_0$ on its pair with $D_1$ in (6). By I §1 this still gives an upper bound. Indeed the old degree exceeds $C\ge L_0$, and the first insertion meets at most $a-\ell(\alpha)\le q-L_0$ sites. As in I §3, all subsequent stages preserve the restriction, including when the first stage already involves the low kernel. For $j\le M$ **postpone** this step. After splitting into $J$ and $Q$, only on $Q$ and under the same conditions on $z,\ell(\alpha)$, polarize a largest old site and impose the same restriction. Here $D_1=q$, so every pair type contributing at $\theta$ already has second row equal to the old degree by Pieri and the width bound. This retains the original grouping of all old sites on the $J$ branch.

If $z>Z$ set $f=2$, otherwise $f=0$. Polarize $f$ low sites and filter by their total degree as in GE §3, keeping the ordered degrees $s\le z_i\le C$. This upper bounds (6) by the sum with $f$ more external factors $V_{z_i}$ and low kernel $L_{v,s,C}$, where
$$
                    v=a-m-\ell(\alpha)-f\ge a-3Y X^{-.39}.
$$
The separation precedes the decomposition into $J$ and $Q$.

## 4. The quotient and the full sites

Use the two parts $J$ and $Q$ of the kernel at the end of §3. The $J$ part needs no correction. For $Q$ follow GE §4. We spell out the uniform estimates and the choice of donor.

* L §2 bounds the quotient at each low label $\eta$ by a sum from the resolution in positive indices $\ell$, putting $u=v-\ell$. The degree and short row calculations there give $Cu\le2A$ and $e\le(s-1)\ell/(\ell+1-u)$ for the length $e$ of the row removed at position $\ell+1$. Indeed $u\le6aX^{-.35}$, $\ell\ge a-9aX^{-.35}$, so $su<\ell$ and $e<s$. Also $(C-s)u=|\eta|-sv+e\le N+ms+s$, since only the $m$ retained markers can have negative excess above $s$. Hence $u\le4Y X^{-.39}$.
* With $k=\ell-P$ use RA §1. Row deletion and the two minors leave a core of type $\xi=\rho+(1^k)$ weighted by $[F_*^k V_{s-1}]_\rho$, $P$ labelled small factors of degrees $1$ through $s$, and $u$ degree-$C$ sites with at most $e$ sites lowered and separated, alongside the external factors already present. Here $P\ge e$.
* When $z>Z$, reserve $Z$ of the old degree-$q$ sites as labelled factors and choose a further old one as donor. When a pair was projected choose another old site outside it as donor, possible since $\ell(\alpha)\ge L_0$. In all other cases choose a maximum $w$ among the old degrees and determinant remainders. In each case the donor has degree $>C$. These choices use a fixed order throughout. The reservation of $Z$ sites for $z>Z$ applies also in the $J$ part, which needs no donor.
* Eliminate one of the $P$ new small factors by column substitution (RA §2), using $\ell(\theta)<b$. This increases external degrees and assigns a horizontal strip of size $r\le s$ to the core, the total number of boxes distributed being at most $s$. The pair restriction survives by I §3. If the donor now has degree $w'$, replace that strip by one of size $d$ and lower the donor by $d-r$. RA §3 applies since $\xi_k\le s$, $r\le s\le d$ and $w'\ge d+s$. Sum out the core labels by L §3 to use $J_{k+1,s,C-1}$ on the core and freed site. Indeed $k\ge\max(3,s+1)$ and $2s+1\le d\le C-s-1$ by (2). The intermediate Schur labels need no records, by RA (4)–(6).

Use $c=C$ for $J$ and $c=C-1$ for $Q$. The low kernel is now $J$ at that cap with $v$ or $k+1$ sites. Polarize the following external sites separately, counting overlaps once:

1. the factors of $U$, the $f$ extra factors and one site of original degree $w$,
2. both members of the projected pair if used, and the $Z$ reserved sites if present,
3. for $Q$, the donor, the $P-1$ remaining small factors and every lowered or incremented site outside the core.

For $z>Z$ use one of the reserved factors for the maximum. When $j\le M$ and $z\le Z$, use $D_1=q$ for the maximum. For $z\le Z$ we will sometimes label all old full sites as well. All old degree-$q$ sites still at $q$ may be split by polarization leaving their residual group intact. A term in which an external degree exceeds $q$ contributes zero by Pieri.

### Changing a group of full sites into sites of degree $q-1$

For nonnegative integers $r,l,z$ with $l+r+z\le q$, the following comparison holds at every total label of first part at most $q$, and after tensoring both sides by any additional polynomial factors:
$$
   F^r V_q\, F^l V_{q-1}\, V_z
             \ \longrightarrow\ F^{l+r}V_{q-1}\,V_{z+r}.             \tag{8}
$$
The arrow denotes a multiplicity bound from left to right at those labels. It suffices by transposition to use the purely odd alphabet $B$ of dimension $q$. Sites of degree $q$ are polynomial determinant variables, and sites of degree $q-1$ have odd symbol parity and therefore alternate. Using $\Lambda^{q-1}B=\det B\otimes B^*$ and canceling $\det^{l+r} B$ gives
$$
       \Lambda^l B^*\otimes\Lambda^z B\ \longrightarrow\
                    \Lambda^{l+r} B^*\otimes\Lambda^{z+r} B .
$$
On the exterior algebra of $B^*\oplus B$ this is multiplication by the $r$th power of $\sum_i e_i^*\wedge e_i$. This is injective in total degree $l+z\le q-r$. Indeed its raising operator and the adjoint contraction have the standard two-letter strings. On each basis pair $e_i^*,e_i$ the empty and doubly occupied monomials form the two-dimensional standard module and the two singletons are trivial. The diagonal Cartan operator in total degree $j$ has eigenvalue $j-q$, proving the assertion by decomposition into irreducible strings. The raising operator is $\operatorname{GL}(B)$-invariant, and it raises both degrees equally. Thus (8) follows. No injectivity in ordinary letters at widths above $q$ is required.

Apply (8) to all unlabelled degree-$q$ sites and all unlabelled degree-$(q-1)$ sites, unless there are no unlabelled full sites. The receiving site will always be a designated short or separated labelled site outside any projected pair. Indeed its degree is at most $C+s$ and $l+r\le\ell(\alpha)\le2Y X^{-.39}$, so even $C+s+l+r\le .01q$. This operation preserves any projected pair by tensoring. The changed small site may cease to be small, at a cost of just one such site. The local variable $z$ in (8) is unrelated to the full count.

### The common expression

Each comparison is now to a term
$$
 P_I=\left[J_{b-\ell(\delta)-h,s,c}\, W_\delta
                              \bigotimes_{i=1}^h V_{y_i}\right]_\theta,     \tag{9}
$$
possibly restricted on the pair. Here $I$ records the discrete choices, $y$ is the labelled list, $\delta$ the remaining external profile with $c<\delta_i<q$. All unlabelled equal degrees are grouped with convention $F$. Write
$$
 m_0=m+\begin{cases}0 & (J),\\ P-1 & (Q).\end{cases}
$$
Before (8) at least $m_0$ labelled factors are at most $2s$. The degrees $z_i$ of §3 are at most $C+s$ after substitution. In every case
$$
 h\le Z+M+g+2+P+2s+4\le X^{.042},\qquad
               .99w\le w-d\le\max_i y_i\le w+s .                   \tag{10}
$$
For the last inequality a use of (8) requires $w=q$. The old maximum can lose at most $d$ and every other increment before (8) is at most $s$.

At fixed class below, $c,h,\delta$, the number of records $I$ is at most
$$
                           Y^{12s+35}.                               \tag{11}
$$
Here and below all choices within a group use a fixed order. To verify (11) use at most $12Y\le Y^{1.001}$ possibilities per field:

* Keep the $g$ marker counts, writing $a-n_t$ in place of $n_t$, and the at most two ordered separated degrees. The number of sites above floor $t$ in (4) is at most $Y$.
* For $Q$ keep $a-\ell,u,e$ and the losses and allocations in at most $2s$ fields beyond these three. Use lists of recipient indices, with repetition, padding and one index for the core. The eliminated small site is fixed. We have $a-\ell=m+\ell(\alpha)+f+u\le7Y X^{-.39}$ and only $P+u+m+g+\ell(\alpha)+f$ possible external positions.
* Keep the original full count, identities of donor, maximum and paired old site, and the number $r$ moved in (8) and its recipient. To recover any other removed old degrees keep the index and old degree, including a null code, for each of the donor, maximum, paired site and at most $s$ recipients. All old degrees are at most $2Y$.

Undo (8) by taking $r$ copies of $q-1$ out of $\delta$ and restoring $r$ full sites. The portion above $C$ and the recorded removed sites, restoring the known full count exactly once, give $\alpha$. Untouched sites at $C$ in $\delta$ come only from the cap group of $Q$. The field count $g+2+3+2s+6+2(s+3)$ suffices. Neither the identities nor the number of individual reserved slots incur additional choices beyond the original full count.

## 5. Many full sites

Suppose $z>Z$. Use (8) with the first separated site. At least $Z$ entries of $y$ equal $q$, since any increase on those reserved sites would force a zero term. Both separated entries are at most $.01q$ even after (8), by (2). Thus
$$
                  Z+2\le h\le1.05Z,\qquad q=w\le2Y.
$$
Here the upper bound uses (10). We apply W to the **complementary** degrees $q-y_i$. At least $Z$ of them are zero and the maximum $v_*$ is at least $.99q$.

Apply W §5 with base $Y$, $m=Z$, $s_*=0$. Indeed $4Z\le Y^{.0405}$, $v_*\ge Y^{.49}/2$, and $\ell(\delta)\le\ell(\alpha)+u\le6Y X^{-.39}$ (take $u=0$ for $J$). This is below $1.05v_*$. The lemma chooses at most three distinct values for the $h$ new complementary degrees in
$$
             [v_* /(10h),(1-1/(10h))v_*].
$$
Undo the complement, obtaining a list $x$ with $C<x_i<q$ since $v_* /(10h)>C$ by (2), (10). Adjoin all old positions of $\delta$ at the new actual degrees to the block, leaving their values fixed. Its enlarged size $n$ is at most $4Z$. The complementary lists satisfy the margin of W (1).

For any contributing Schur label $\omega$ on this enlarged block, $\omega_1\le q$ by containment in $\theta$. Its last two parts total at most $.02q$ by dominance for the ordered input weight, since two slots have that combined upper bound. In particular
$$
               \omega^\vee=(q-\omega_n,\ldots,q-\omega_1)
                   \quad\text{has}\quad \omega^\vee_2\ge .98q .
$$
By matrix Cauchy the ordered multiplicities are weight multiplicities at rank $n$. Duality and twisting by $\det^q$ change the weight to the complementary list and the label to $\omega^\vee$. A linear character on the stabilizer changes by duality and a factor $\operatorname{sgn}^q$. W (1) holds for any such character. Forget all input symmetry on the enlarged block and impose all required output characters there. The other factors remain untouched. We have proved
$$
                   P_I\le Y^{-Z/200}B_{\delta\sqcup x}(c).          \tag{12}
$$
To reverse, record the three new values and counts, with padding, in at most $(3Y+1)^3(h+1)^3\le Y^7$ ways. Removing these occurrences recovers $\delta$, including when degrees coincide with old ones. Using (5), (11), the cost at fixed $c,h$ is at most
$$
                  Y^{12s+42-Z/200}\Delta T\le Y^{-30H}\Delta T .
$$

## 6. Few full sites and a short marker list in the image

Suppose $z\le Z$, $j\le M$ and the branch is $J$. Keep all $z$ full sites labelled, with no use of (8). Here $f=0$, $m=j$, $h=j+g+z\ge2$ and the list $y$ consists of the $j$ markers and $g+z$ copies of $q$. In particular $w=q\le2Y$. Every remaining old site of $\alpha$ is in $\delta$ with its original grouping.

Set $p=g+z$. The $h=p+j$ input entries are $p$ copies of $q$ and the $j$ markers of degrees at most $s-1$. Here $g\le X^{.02}$ follows from $g^2\le sg$. Fix $h,j$ and the marker list. There are at most $g^{j-1}$ such lists because $n_t\ge1$. Then $p,z$ and the total
$$
                    p q+\sum_{i=t}^{s-1} i n_i
$$
are known. Use assignments to **unordered sets** of $h$ distinct degrees $C<x_i<q$ of that total, avoiding all degrees of $\delta$. Every assignment is dominated by the input, using the $p$ full sites for prefixes of length at most $p$ and comparing the complementary tails for longer prefixes. Thus by two-coordinate transfers as in GE §5, for each such choice
$$
                     P_I\le B_{\delta\sqcup x}(C).                    \tag{13}
$$
The new degrees require no grouping.

### Weighted counting

Give the assignment weight
$$
          \Phi(x)=e_{h-1}(x_1-s,\ldots,x_h-s)
                 =\sum_k\prod_{i\ne k}(x_i-s),
$$
where $e_{h-1}$ is elementary symmetric. On a given output $\beta$, each set of $h-1$ selected positions determines the missing degree by the fixed total. Removing the recovered set gives $\delta$ and then $\alpha$ by restoring $z$ full sites. This recovers the whole input because the branch is $J$ and $f=0$. Thus the sum of incoming weights at this output is at most
$$
 e_{h-1}\big((\beta_i-s)_i\big)
        \le\frac{\big(\sum_i(\beta_i-s)\big)^{h-1}}{(h-1)!}
        \le\frac{N^{h-1}}{(h-1)!}                                 \tag{14}
$$
by (5). There is no ambiguity from repeated unselected degrees, and the selected degrees have no old copies on an admissible assignment. We multiply (13) by $\Phi(x)$ and sum, dividing by a lower bound on outgoing weight. By (5) the ratio of (14) to that lower bound is a cost in multiples of $\Delta T$.

### The shortest list

For $h=g+1$ one has $j=1,z=0$ and the marker has degree $s-g$. The positive deficits $u_i=q-x_i$ total $a+g$. Before exclusions there are $\binom{a+g-1}{g}\ge a^g/g!$ ordered choices. Each $u_i\le a$, so $x_i\ge s$. A specified forbidden value at one position, or equality in one pair, costs at most $\binom{a+g-2}{g-1}$ choices. For equality merge the two parts and note that their common value is recovered by halving. Hence the discarded fraction is at most
$$
        \left(h(C+\ell(\alpha))+\binom h2\right)
                         \frac{g}{a+g-1}\le X^{-.349}
$$
by (2), (4) and $h=g+1\le2X^{.02}$. Each assignment has
$$
  \frac{\Phi(x)}{a^g}
   =\sum_k\prod_{i\ne k}(1-u_i/a)
   \ge \sum_k\left(1-\sum_{i\ne k}u_i/a\right)
   =1-g^2/a .
$$
Divide the ordered count by $h!$ to pass to sets. Thus (14) gives a cost at most
$$
      \frac{(g+1)!\,D^g}{(1-X^{-.349})(1-g^2/a)}.                    \tag{15}
$$

### Longer lists

For $h>g+1$, first choose $j-1$ distinct degrees avoiding $\delta$ with excesses $x_i-s$ in $[a/(20h),a/(10h)]$. These are above the cutoff and have at least $a/(25h)$ choices per position in order after exclusions, by (2), (10) and $\ell(\alpha)\le 2Y X^{-.39}$. On the $p+1$ remaining positions the positive deficits must have sum
$$
 R=a+\sum_{i=t}^{s-1}(s-i)n_i+\sum_{\text{first }j-1}(x_i-s),
                  \qquad a+1\le R\le1.1a .
$$
Indeed $jg\le h^2\le a/(10h)$. Require $u_i\le .75a$ here, so these degrees are disjoint from the first group.

There are at least $.2a^p/p!$ ordered choices for this second group, avoiding repetitions and $\delta$. In detail, $\binom{R-1}p\ge .99a^p/p!$ since $p^2/a<.01$. Exceeding the upper limit at some position costs at most $(p+1)(.351a)^p/p!\le .702a^p/p!$, by subtracting $\lfloor .75a\rfloor$ from one part. By the same deletion and merging bounds as above, the fraction of the original choices lost to the remaining exclusions is at most
$$
        \left((p+1)\ell(\alpha)+\binom{p+1}2\right)
                       \frac p{R-1}\le .01 .
$$
This fraction is applied to the original binomial count, so the lower estimate is $(.99^2-.702)a^p/p!$ or better.

For every such assignment, omit one of the last $p+1$ entries in one term of $\Phi$. On that group $\prod(1-u_i/a)\ge\exp(-4R/a)>.01$ by $\log(1-x)\ge-4x$ on $[0,.75]$. Consequently
$$
                 \Phi(x)\ge(a/(20h))^{j-1} a^p/100 .
$$
Divide the ordered count by $(j-1)!(p+1)!$. By (14) the cost for a given marker list is at most
$$
             500(500h^2)^{j-1}(p+1)!\,
                        D^{h-1}/\binom{h-1}{j-1}.
$$
Including the marker lists and using $(p+1)!\le(g+1)!\,h^z$, the cost relative to $(g+1)!\,D^g$ at fixed $h,j$ is at most
$$
                      500(500h^3 D)^{h-g-1}.
$$
This sums to at most $X^{-.78}$, since $D\le1/X$, $h\le X^{.042}$, and there are at most $X^{.084}$ pairs $h,j$. Combining with (15) gives at most $(1+X^{-.33})(g+1)!\,D^g$ altogether.

## 7. The remaining terms

Suppose $z\le Z$ and either $j>M$ or we are on the $Q$ branch. Now $m_0\ge P$ since $j\ge1$. There are two possibilities.

### At least $L_0$ old high sites

Use the projected pair of §3. Apply (8) if needed with one of the $m_0$ labelled short sites. The pair consists of a determinant remainder and an old degree, so it is disjoint from these short sites. We have
$$
 m_0+2\le h\le m_0+3s+3\le1.05(m_0-1),\qquad 4(m_0-1)\le Y^{.0405}.
$$
Indeed apart from the $m_0$ sites there are $g$ remainders, the maximum, the paired old site, the donor, and at most $2s$ changed sites. Let $v_*=\max y_i\ge.99w\ge Y^{.49}/2$. At least $m_0-1$ entries are at most $2s$. Use W §5 with base $Y$, $m=m_0-1$, $s_*=2s$. Its interval $[v_* /(10h),(1-1/(10h))v_*]$ lies strictly between $C$ and $q$ by (2), (7), (10) and Pieri. Thus only old high sites can collide, at most $K\le w\le1.05v_*$ in number, including any changed by (8).

Choose the list $x$ and enlarge the block by all collisions. Every contributing type $\omega$ on the enlarged block contains a projected pair type, hence $\omega_2\ge L_0$. Discard the projection and input character conditions on this block **after** restricting to such labels. By W (1), exactly as in GE §6, the comparison with all output characters imposed gives
$$
             P_I\le Y^{-(m_0-1)/200}B_{\delta\sqcup x}(c).
$$
Again at most three values and counts recover $\delta$ at cost $Y^7$ by (7), (10). Since $m_0\ge P$, (5), (11) give a bound at fixed $c,h$ of $Y^{12s+42-(P-1)/200}\Delta T\le Y^{-30H}\Delta T$.

### Fewer than $L_0$ old high sites

Keep all full sites labelled without (8). Put $v_*=\max y_i$. At least one short site has degree at most $2s$. We have $v_*\ge .99\sqrt N/2$, so $v_* /(2h)>C$ by (2) and (10). Choose ordered distinct integers of the same total avoiding $\delta$, the first $h-1$ within $v_* /(40h^2)$ of the mean, then determine the last by subtraction. Every entry lies within $v_* /(10h)$ of the mean, hence between $v_* /(2h)$ and $(1-1/(2h))v_*<q$. As in GE §5, the input dominates the replacement list by the surplus bound there, using the short site and the maximum. This gives (13) with $c$ in place of $C$. The number of forbidden old entries above $C$ is at most $\ell(\alpha)<Y^{.38}$. Even on reversal there are at most $Y^{.38}+h\le Y^{.381}$ positions above $C$ on any output reached this way, since extra untouched cap sites have degree exactly $C$. Each free choice has at least
$$
            v_* /(20h^2)-1-2(Y^{.381}+h)-1\ge Y^{.415}
$$
possibilities, since at the last free choice one excludes the forbidden or previously used values for either remaining entry, plus equality of the two. Record all $h$ new positions in order. Sum over ordered assignments with unit weights and divide by the lower bound on their number. With (11) and (5) this gives at fixed $c,h$
$$
              Y^{12s+35+.415-.034h}\Delta T\le Y^{-30H}\Delta T
$$
by $h\ge P$.

### Summing the costs

The two cases here and §5 have fewer than $10Y$ choices of case, $c,h$ in all. The conclusions are inequalities of multiplicities and require no positive denominator. Adding their cost to that of §6 gives (1). $\square$

## 8. Averaging over compositions

The leading factor $(g+1)!$ of (1) can be replaced by $g!/m_g$, where
$$
 m_g=\sum_{r=0}^g(-1)^r\binom gr\frac{g!}{(g+r)!}\ge \frac13 .
$$
Here $m_1=1/2$, $m_2=5/12$ and $m_g\to e^{-1}$ by dominated convergence. The first four terms give the stated lower bound by the alternating series estimate. More precisely their sum minus $1/3$ is $(3g^2-3g+24)/(6(g+1)(g+2)(g+3))$.

Only the case $h=g+1$ changes. Write $u_i=q-x_i$ for the ordered positive deficits of the replacement degrees in §6, summing to $b=a+g$. Each $u_i\le a$ automatically. Put $\Phi=e_g(x_i-s)=e_g(a-u_i)$. Its normalized average over all $\binom{a+g-1}g$ ordered compositions is
$$
 \mathbb E\frac{\Phi}{(g+1)a^g}
   =\sum_{r=0}^g(-1)^r\binom gr\frac{g!}{(g+r)!}
                  \prod_{i=1}^r(1+(g+i-1)/a).
$$
Indeed by symmetry one can omit the final coordinate and expand the product of the first $g$ normalized excesses. For each fixed $r$-subset $I$ the sum of $\prod_{i\in I}u_i$ over the compositions equals $[z^{a+g}]z^{g+1}(1-z)^{-g-1-r}=\binom{a+g+r-1}{g+r}$. The product correction in the display lies between one and $\exp(2g^2/a)\le1+4g^2/a$ and $\binom gr g!/(g+r)!\le 1/r!$. Thus the normalized average differs from $m_g$ by at most $12g^2/a$.

The bad fraction is at most $X^{-.349}$ by the unweighted argument, and every normalized weight belongs to $[0,1]$. Dividing by $(g+1)!$ to pass to unordered assignments leaves total outgoing weight at least
$$
 \frac{a^{2g}}{(g!)^2}(m_g-12g^2/a-X^{-.349}).
$$
The incoming weight bound $N^g/g!$ therefore gives cost at most $(1+X^{-.34})g!(N/a^2)^g/m_g$.

The longer lists in §6 cost at most $X^{-.78}(g+1)!\,D^g$. Since $m_g\le1$ and $g+1\le X^{.021}$, this is absorbed on replacing $X^{-.34}$ by $X^{-.33}$. The other terms of (1) are unchanged.
