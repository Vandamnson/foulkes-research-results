# Ordinary multiplicities with boxes beyond a moving column

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. All asymptotic statements are uniform in the displayed parameters. No numerical onset is asserted.

## 1. Main consequences

For $\lambda\vdash ab$ with $b>a$, put
$$
  S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
  s=\lambda_2-a,\qquad
  B_t=\sum_{i\ge2}(\lambda_i-a-t)_+,\qquad
  J_t=\#\{i\ge2:\lambda_i\ge a+t\}.
$$
Thus $B_{t-1}=J_t+B_t$. The first row does not enter these counts.

**Theorem (proposed).** For all sufficiently large $a$, the inequality $S\le T$ holds under the following conditions.
$$
 3\le s\le 2^{-36}a,\qquad B_2\le a/200000,\qquad
                  a\ \text{odd}\ \text{or}\ b-a\ge3.            \tag{1}
$$
If $a$ is even and $b-a\in\{1,2\}$, the same conclusion holds with the extra hypothesis
$$
                       B_1\le a-a/200000 .                        \tag{2}
$$

For example, when $a$ is odd or $b-a\ge3$, the **single bound $B_2\le a/2^{37}$** suffices for sufficiently large $a$. Indeed for $s\ge3$ it gives $s\le B_2+2\le 2^{-36}a$ eventually. Use [the two-excess comparison](../two-excess-all-gaps/Two-letters.md) for $s=2$ and [Liu, Theorem A](https://hexagonmath.org/pdf/2612.05491v1#page=1) for $s\le1$.

A more general consequence allows both the column and the gap to move.

**Moving-column theorem (proposed).** Take $2\le s\le2^{-36}a$, let $g=\min(b-a,s)$, and choose any integer $1\le t\le\min(s,a^{1/20})$. Assume $B_t\le a/2$. Put
$$
                     D=100000s+a^{.94}.
$$
Then $S\le T$ for all sufficiently large $a$ in each of the following cases.

* $g>t$.
* $g=t$ and either $a+g$ is odd or $B_{t-1}\le a-2-D$.
* $g=t-1$, $a+g$ odd and $B_{t-1}\le a-2-D$.
* $g=t-1$, $a+g$ even and $J_t-B_t\ge D$.

Section 8 explains the deduction of (1) and (2). The argument uses the [all-height estimates](../all-height-excess/Proof.md) (AH), and the [insertion theorem](../exterior-promotion/Proof.md) with its [partition criterion](../exterior-promotion/Types.md) (IT). A key point is that the number of unpromoted positions can be controlled by $t$ even when $s$ is linear in $a$. We also obtain a comparison for individual classes of source profiles beyond the cases listed above. The unrestricted conjecture remains open.

## 2. Size estimates

By Pieri assume $\ell(\lambda)\le a$ and pad with zeros. We may reduce the original outer degree on the target to $n=a+g$, keeping the tail fixed. If the gap changes, the new $n$ is $q=\lambda_2=a+s$, and the new first part is at least $q$ by the height condition. The source is constant as the old inner degree varies above or at $q$, because the centered upper cap is then automatic by Pieri. The target is nondecreasing under the reverse operation by multiplication by a pure first-letter generator. See [the fixed-tail argument, §1](../singleton-angles/Proof.md). In the rest of the proof use the reduced data, writing $\lambda$ also for the reduced label, $S,T$ for its multiplicities, and put
$$
 N=\lambda_1-q,\qquad
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\qquad
 \theta=(q^g,\sigma).
$$
Thus $|\sigma|=(s-g)a+N$ and $|\theta|=sn+N$.

We claim that a failure with $B_t\le a/2$ in the stated parameter range has
$$
                              N\le a^{1.51}.                      \tag{3}
$$
Use AH §§2–5 at the reduced parameters. Write $R=n-1$, $h=\ell(\lambda)-1$, $c_j=\#\{i\ge2:\lambda_i\ge j\}$ and $G=(\lambda_1-a)/R$. On a failure $h>.999a$, $a\le R\le1.001a$, and AH (7) gives
$$
               h\le s+\sum_{j>a}c_j\le s+t c_{a+1}+B_t .
$$
Thus $c_j\ge .49a/t$ for $1\le j\le a+1$. If the first test of AH (3) holds, AH §3 gives $G<33\log(2a)+6\sqrt{s\log(2a)}$. Otherwise the sum of the largest $R$ values of $\min(c_j,R-c_j)$ is less than $1000R\log n$. The sum of these minima over the first $a+1$ columns is at most $1+1/a$ times that sum. On these columns
$$
                 R-c_j\le 3t\min(c_j,R-c_j).
$$
By AH (8), $G\le R^{-1}\sum_{j\le a+1}(R-c_j)=O(t\log(2a))$. Both estimates imply (3) since $N=RG-s$ and $t\le a^{1/20}$. In Sections 3–7 we use (3) directly, independently of AH.

## 3. A comparison for profiles

We give the models explicitly, following [the centered description, §A](../one-over/Proof.md). Let $V$ be an ordinary letter space of sufficiently large dimension. For $l$ sites, let $W_l$ be the sum-zero hyperplane of the permutation representation and put $v_i=e_i-\mathbf 1/l$. Let $\mu$ denote the tail, padded to $l-1$ rows. For an inner degree $c$ the original multiplicity at $(lc-|\mu|,\mu)$ is the multiplicity of type $\mu$ on translation-invariant polynomials in $l$ vector sites of degree at most $c$ individually and invariant under their permutations. In fact setting the first letter equal to one in each site takes raising operators to the first letter to the simultaneous derivatives in the other letters. Homogenizing each site back to degree $c$ inverts this process. Subtracting the mean and applying Cauchy's identity gives the tail multiplicity space $\mathbf S_\mu W_l$ before the degree and permutation conditions.

In the orthogonal splitting along $v_i$, the upper cap means membership in the sum of weight spaces of degrees at most $c$ on this line. Indeed its perpendicular has zero coordinate at $i$, and $v_i$ has nonzero coordinate there. Complementation in the $q$ by $(l-1)$ rectangle gives the representation
$$
       \mathbf S_{(q-\mu_{l-1},\ldots,q-\mu_1)}W_l
             \simeq (\det W_l)^q\otimes (\mathbf S_\mu W_l)^* .
$$
Use the bilinear form from the real orthogonal site space to identify the original module with its dual. The line dilations are self-adjoint, so the twist and dual take a weight $w$ to $q-w$ simultaneously for every line test. The permutation character becomes $\epsilon=\operatorname{sgn}^q$. A lower bound on the weight along a line is independent of its complement. In tensor powers it requires membership in the span of tensors with at least that many factors from the line. Applying the Schur projector gives the same description on a Schur module.

Consequently the following two bounds suffice.

* For the source take $a-1$ independent sites of character $\epsilon$ and type $\sigma$, with minimum degree $s-g$. This is an upper bound. Choose $v_1,\ldots,v_{a-1}$ as basis of $W_a$, keep just their permutations, and keep just the line bounds on these basis vectors.
* For the target use $n$ independent sites of character $\epsilon$, type $\theta=(q^g,\sigma)$ and minimum degree $s$. Every collection of copies remaining independent on the sum-zero locus is a lower bound, since restriction sends each site line into $\mathbb C v_i$, preserving the lower bound. Here $|\theta|=|\sigma|+gq$.

At a degree multiset, or profile, the site module is the tensor product over degrees $u$ of $F^{m_u}(S^u V)$ where $m_u$ is its multiplicity and $F^m$ is the symmetric or exterior power according to $\epsilon$. This follows by choosing an ordered multidegree and imposing the character on its stabilizer.

We will also use the transposed model on a space $E$ of dimension $q$. A site of degree $u$ becomes $\Lambda^u E$. A group of equal-sized sites uses the symmetric power for $u+q$ even and the exterior power for $u+q$ odd. In fact, in the polarized tensor model twist the letter permutations by sign. This transposes every Specht label and contributes the sign $(-1)^u$ when interchanging two blocks of size $u$. Evaluation on $E$ discards labels of original width larger than $q$. The two required labels survive, becoming $\sigma'$ and $\theta'=\sigma'+g(1^q)$. Throughout, tensoring a highest input with $(\det E)^g$ therefore gives the required output label. No equivariance under a chosen splitting of $E$ will be needed for the actual maps.

Denote the independent source multiplicity at profile $\alpha$ by $M_\alpha$. We can discard profiles with $M_\alpha=0$. Every entry of a remaining profile is at most $q$ by Pieri. Put
$$
       k(\alpha)=\#\{u\in\alpha:u>s-g\}
$$
counting with multiplicity. Call a profile large when $k(\alpha)\ge D$ or its largest degree is at least $D$.

**Profile estimate.** Under (3), $2\le s\le2^{-36}a$, $1\le t\le\min(s,a^{1/20})$ and $B_t\le a/2$,
$$
           \sum_{\alpha\ {\rm large}} M_\alpha
                   \le a^{-.04 a^{.12}}\, T                         \tag{4}
$$
for all sufficiently large $a$. This statement applies to either parity and any reduced gap $1\le g\le s$.

## 4. Insertion with a bound on omitted letters

Fix a profile $\alpha$ with $M_\alpha>0$. Let $f=s-t$. At the start and after $l$ determinant insertions, the desired highest weight in transposed letters is $\sigma'+(l^q)$ on $a-1+l$ positions. Counting the first $f$ letters gives
$$
 \sum_{i=1}^f(a-1+l-\sigma'_i-l)
          =\sum_{i=1}^f(a-1-\sigma'_i)=B_t.                        \tag{5}
$$
Each exterior position uses each letter at most once. Thus the total number of omissions of these letters is fixed, even after the insertions.

Proceed in increasing order $d=s-g,\ldots,s-1$. At step $d$ suppose there are $j$ positions of degree $d$ in the current group and $p$ in the group of degree $d+1$. These counts include earlier promotions into the groups. All previously separated factors are spectators, including any separated factors of the same degree. Put $w=j+p\le a-1$ and
$$
                 m=\max(0,d+1-f).
$$
We claim that we can leave $\min(j,m)$ positions of degree $d$ separate and promote the rest to the group of degree $d+1$, with a separate exterior power of degree $q-(j-m)_+$ coming from one determinant. Both this extra power and the retained positions are set aside. If $j\le m$ we just set aside the entire determinant as well as the markers.

For $j>m$ use IT with threshold $d+1$ and $r=j-m$. The two group parities are opposite. When $d=0$, the basic form of IT already gives full insertion. Otherwise decompose the two groups together into irreducibles of type $\beta$. If such a type is relevant before this step, then
$$
          \sum_{i=1}^f\beta_i\ge f w-B_t.
$$
Indeed there are $a-1+l-w$ spectator positions, each a factor of an exterior power after polarization. Their contribution to these letters is at most $f(a-1+l-w)$, and the highest weight $\beta$ maximizes the sum of the first $f$ coordinates in its module. Since $|\beta|=(d+1)w-j$, we have
$$
                 \sum_{i>f}\beta_i\le mw+B_t .
$$

A kernel on this type would require $\beta_{q+1-v+m}=v$ for some $m+1\le v\le w$, by the IT partition criterion. The index exceeds $f$ as $q-f=a+t$ and $w\le a-1$. Hence
$$
                  v(a+t+1-v+m)\le mw+B_t .                         \tag{6}
$$
At $v=m+1$ the left side minus $mw$ is $(m+1)(a+t)-mw\ge a$. At $v=w$ it is $w(a+t+1-w)\ge a$ since $1\le w\le a-1$. By concavity (6) is impossible. This proves the claimed injection on the entire needed multiplicity space, with all spectators included.

We have used $g$ determinants and obtained type $\theta'$ on $n-1$ positions. The following accounting will be used throughout.

1. There are at most $1+\cdots+t=t(t+1)/2$ retained positions below $s$. They have degrees at least $f$ and can be labelled by polarization. Their total deficit below $s$ is $O(t^3)$.
2. There are $g$ separated factors from the determinants, each of degree at least $q-(a-1)=s+1$. For $d<f$ the group awaiting promotion has size at most $B_t$ by (5), as each such position misses a letter. Hence at least $(g-t)_+$ determinant factors have degree at least $q-B_t\ge a/2$.
3. All other positions are grouped with the requisite site symmetry at degrees at least $s$. Nothing above $s$ in the original profile has changed. Even if separated factors happen to have the same degree as one another or as a group, we still have a tensor product at this stage.

Now take a large profile. At the first step $j=a-1-k(\alpha)$, so the first determinant factor has degree at least $s+1+k(\alpha)$. If the largest old degree reaches $D$, it is above $s$ and has not changed. Thus in either case there is a position of degree at least $D$.

## 5. Redistributing the degrees

Set
$$
 V_0=\lfloor D/1000\rfloor,\qquad c=\lceil a^{.80}\rceil,\qquad
 R_0=\lceil a^{.12}\rceil .
$$
In particular $V_0\gg a^{.94}$ (meaning bounded below by a fixed positive multiple), $s\le .02V_0$, $R_0 c=o(V_0)$ and $1000V_0\le D$ for large $a$.

The sum of degrees on our $n-1$ positions is $sn+N$. Consequently the sum $W$ of positive excesses above $s$ is bounded by
$$
                    W\le N+s+O(t^3)\le 2 a^{1.51}.                 \tag{7}
$$
Separate and label every position of size at least $10V_0$ as a donor. Denote their number by $H$, their sizes in decreasing order by $v_1,\ldots,v_H$, and put $P=H R_0$. All ordering conventions for ties can be fixed in advance. We have
$$
    v_1\ge D,\quad 1\le H=O(a^{.57}),\qquad g\le H+t,\qquad
                  P=O(a^{.69}).
$$
Indeed (7) bounds $H$ and $q-B_t\ge a/2>10V_0$ bounds the number of determinant factors that are not donors by $t$. The generator count $n=a+g$ is therefore $a+o(a)$.

Reserve the largest two donors for the final centering step. If $H=1$, reserve the sole donor and one additional position from a small group as specified below. For each of the other donors $i=3,\ldots,H$ put
$$
            r_i=\left\lceil\frac{v_i-4V_0}{2V_0}\right\rceil,
                 \qquad R_*=\sum_{i=3}^H r_i .
$$
Thus $3\le r_i=O(a^{.06})$ since $v_i\le q$, and $R_*=o(P)$ uniformly.

**Selecting receivers.** There are $P$ labelled positions for small increments and a further $R_*$ for larger increments. In the first $P$ include all retained positions and all non-donor determinant factors. These use $O(t^2)=o(R_0)$ positions by §4. Fill the rest, the $R_*$ positions and the additional reserved position when $H=1$ from grouped degrees in
$$
                        [s,s+a^{.54}] .
$$
Use only groups of multiplicity at least $a^{.40}$. The excluded grouped positions above this interval number $O(a^{.97})$ by (7), and within it the groups of smaller multiplicity account for $O(a^{.94})$ positions. There are $a-o(a)$ grouped positions before these exclusions, so enough remain. Take groups in order of increasing degree, exhausting each selected group before using another. The number of groups touched is at most
$$
                     1+(P+R_*+1)a^{-.40}=o(P).                     \tag{8}
$$
Here an exhaustion refers to removal for labelling. Separating a specified number from any symmetric or exterior power is injective by multiplication back.

**Small increments.** Divide the $P$ receivers in fixed order into $H$ lists of length $R_0$. For $i\ge3$ donor $i$ pays its own list. For the remaining one or two lists use $v_1$ if $H=1$ or $v_2<v_1/2$, and otherwise use $v_2$. Give each receiver an integer increment in $[c,2c]$. These moves cost $O(R_0 c)=o(V_0)$ per paying donor. For $i\ge3$, use only receivers selected from the grouped degrees. This is possible by putting the $o(R_0)$ mandatory separated factors first in the list paid by a reserved donor.

We use the ordinary two-position injection on labelled exterior powers throughout. Moving $u$ letters from a factor of degree $x$ to a factor of degree $y$ is injective for $0\le u\le x-y$. These spaces are the weights of $\Lambda(E\otimes\mathbb C^2)$ and the corresponding lowering operator to power $u$ is injective by the $\mathfrak{sl}_2$ strings. All small moves meet this condition. The grouped receivers finish well below $V_0$, and a mandatory receiver starts below $10V_0$ and finishes below $11V_0$ with a paying donor of original size at least $500V_0$. Every receiver finishes at least $s+c/2$ since its initial size is at least $s-t$.

**Larger increments.** For each $i\ge3$ give the next $r_i$ of the $R_*$ additional receivers integer increments in
$$
       \left[\frac{v_i-4V_0}{r_i}-\frac{V_0}{4r_i},
             \frac{v_i-4V_0}{r_i}+\frac{V_0}{4r_i}\right].
$$
These are based on the original $v_i$. The midpoint is between $1.5V_0$ and $2V_0$. The chosen receivers have initial size at most $s+a^{.54}\le .03V_0$ eventually. Each finishes in $[V_0,3V_0]$, while the donor, including its earlier small payments, finishes in $[3.5V_0,4.25V_0]$. The two-position injections apply at each step.

**Avoiding coincidences.** Require the new receiver sizes and the residual donor sizes for $i\ge3$ to be distinct and absent from the untouched groups. Each is at least $s+c/2$. The transfers have made no new deficits below $s$ and the total degree is unchanged. So at any stage the number of occupied sizes in this range is at most $4a^{1.51}/c\le a^{.72}$ eventually. For each choice avoid the already occupied final sizes. On the last larger increment for a donor, also avoid them for the residual size. Each collision forbids at most one integer, and this last receiver and its donor lie in disjoint intervals. Every larger interval has length $\gg a^{.88}$. Hence at least $c/2$ choices remain at each step. There are at least
$$
                           (c/2)^P                                 \tag{9}
$$
assignments per input. Parallel assignments are retained.

All but two positions now form an ordinary lower profile of length $n-3$ with site symmetry and degrees in $[s,11V_0)$. The two reserved factors have residual sizes $x,y$ with
$$
              M=x+y\ge 900V_0,\qquad |x-y|\ge c,\qquad M\le 2q.    \tag{10}
$$
Indeed if the two original sizes are separated by at least half the larger, their gap remains at least $v_1/3$ eventually. Otherwise the smaller paid at least one increment and the gap increased by at least $c$. This includes ties, with a fixed choice of the paying position.

## 6. Three largest sites and centering

In ordinary letters the remaining factors are $h_x h_y$. They contain once each the two-row labels $(M-h,h)$ for $0\le h\le\min(x,y)$ by Pieri. We supply those copies on three sites of degrees
$$
 A_1=\lfloor M/3\rfloor-5,\qquad A_2=\lfloor M/3\rfloor,\qquad
 A_3=M-A_1-A_2 .
$$
All are above $11V_0$ and at most $q$ eventually. The gaps are at least five.

For a particular $h$ choose nonnegative integers $m_{12},m_{23},m_{31}$ summing to $h$ and differing by at most one. Subtract the two incident exponents from each $A_i$ to obtain $u_i$. Then $u_i\ge (M-2h)/3-8\ge0$ eventually by (10), and $u_{i+1}-u_i\ge4$. If $X_i,Y_i$ are the first two letter coordinates on site $i$ and $[ij]=X_iY_j-X_jY_i$, take the character average over these three sites of
$$
      \prod_i X_i^{u_i}\ [12]^{m_{12}}[23]^{m_{23}}[31]^{m_{31}}.    \tag{11}
$$
This is a highest vector of the required label if nonzero. On a centered triple the three cyclic brackets coincide, and their common value changes by sign under permutations. Factoring out its $h$-th power leaves an average of the three monomial exponents with character $\operatorname{sgn}^{q+h}$. Put $X_1=z,X_2=1,X_3=-1-z$ and take the second coordinates $1,0,-1$, so the common bracket is nonzero. In the unnormalized sum, at power $z^{u_1}$ the coefficient is
$$
                     (-1)^{u_3}+(-1)^{q+h}(-1)^{u_2}.
$$
If it is zero, the next coefficient is $(-1)^{u_3}(u_3-u_2)\ne0$. Terms placing a different exponent on site 1 cannot affect these two coefficients. Thus each indicated copy survives centering on the triple alone. Their direct sum does too, by equivariance and the distinct labels.

For each profile of the $n-3$ lower degrees let the lower module be the full site-character module at that profile. The total $|\theta|$ fixes the remaining sum $M$, so it fixes the same three degrees for every assignment giving this lower profile. On this triple keep one copy (11) for each $h$ needed by **any** assignment to this profile, using the same balanced choice at fixed $h$. In particular (10) guarantees the same bounds for every retained $h$. Tensor with the lower module and project to the character on all $n$ sites by summing over placements. Before centering this is injective, as one can read the placement with the three largest degrees on the last three positions. The separation of degree ranges is uniform across profiles.

These subspaces for all lower profiles remain jointly independent on the centered locus. Suppose a nonzero linear combination vanished there. Among its nonzero components choose the lexicographically least sorted list $\gamma$ of the $n-3$ smaller degrees, using weak increase and allowing repetitions. Permutation symmetry or antisymmetry ensures a nonzero component in that order on the first $n-3$ sites. Every ordered prefix appearing has lexicographic order at least $\gamma$, since sorting the full list and retaining the smallest entries minimizes the prefix. Equality forces all the smaller degrees to occupy the prefix, as every top triple has all degrees above $11V_0$. It also fixes the lower profile and the top sum.

Scale the first $n-3$ sites by independent scalars $t_i$, start the last three on an arbitrary centered triple, and adjust the last site by minus the sum of the scaled earlier sites. At the coefficient of $t^\gamma$ only this ordered prefix contributes, without any use of the adjustment. Indeed the adjustment adds nonnegative exponents and any strictly smaller contributing prefix would contradict minimality. Thus the component for that prefix vanishes on every centered triple with arbitrary earlier sites. This is impossible. Reading a specified ordered multidegree of the lower sites is injective on its character module, and on the triple restriction was proved injective above. The tensor product of these two injections is injective as well.

It follows that the sum over lower profiles of the type-$\theta$ multiplicities in these subspaces is at most the required target. For any one assignment, its source multiplicity is bounded by the corresponding lower-profile multiplicity. Indeed Sections 4 and 5 give injections at type $\theta'$ after tensoring with the determinants. Transposition preserves the multiplicity of this type, and (11) retains the whole character $h_x h_y$ required by that assignment.

## 7. Reversal and multiplicities

Group the assignments by $H$. For a fixed lower profile specify the following data to recover an assignment.

* Give the original counts in degrees $s-g,\ldots,s$. This takes $a^{O(g+1)}$ choices and determines all promotions, the origins and sizes of the retained and determinant factors, and the number in the final degree-$s$ group.
* Specify which donor indices are determinant factors and their identities. For each old donor give its original size, and give the list lengths $r_i$. Record which reserved position paid the increments. This costs $a^{O(H+1)}$ choices. We can afford to specify whole donor sizes since $H=o(P)$.
* Specify in order the initially selected small groups, their original degrees and the counts selected, including the extra reserved position at $H=1$. By (8) this costs $a^{o(P)}$. Together with the mandatory separated factors this determines the initial receiver sizes and the fixed ordering.
* Specify from the lower profile the final degrees of the $P+R_*$ receivers in order and the residual degrees of the nonreserved donors in order. All are at least $s+c/2$. By (7) and the lower threshold on these sizes there are at most $a^{.72}$ choices per entry, and there are $P+o(P)$ entries.

Indeed, delete the indicated outputs from the lower profile. The remaining degrees are the untouched groups. Add the selected grouped positions and old donors back. Remove the ground group at $s$ and use the recorded original counts in degrees through $s$ instead. This recovers the entire original profile. Receiver differences give all increments, and all other conventions, including labellings of identical factors, are fixed. This reversal allows redundant data but determines every parallel assignment.

Since $g\le H+t=o(P)$, the incoming count at any lower profile for a fixed $H$ is at most $a^{(.72+o(1))P}$. By (9) every such input has at least $a^{(.80-o(1))P}$ outgoing assignments. Write $L_\gamma$ for the target contribution of lower profile $\gamma$ in §6. On every edge $M_\alpha\le L_\gamma$. Summing this inequality, first at fixed $H$, gives
$$
       \sum_{\alpha\ {\rm large\ with\ given}\ H} M_\alpha
                        \le a^{-.06P}\sum_\gamma L_\gamma
                        \le a^{-.06P} T
$$
for large $a$. The estimates are uniform. There are at most $n$ positive values of $H$ and $P\ge a^{.12}$. This proves (4).

## 8. Which profiles must be large?

Work with a nonzero highest vector of type $\sigma'$ in an initial profile $\alpha$. Use the splitting of $E$ into the first $f=s-t$ letters and a space $U$ on the remaining letters. Call a site regular if it contains all the first $f$ letters. At most $B_t$ sites in any monomial are not regular by (5). The weight of the first letter of $U$ is
$$
                 \sigma'_{f+1}=a-1-J_t.                            \tag{12}
$$
The minimum degree in the initial profile is bounded below by $s-g$. Let $j_0$ count sites of degree exactly $s-g$, so $k(\alpha)=a-1-j_0$. Their parity in the transposed site algebra is $q+s-g\equiv a+g\bmod2$.

* If $g>t$, these sites all miss a letter. Hence $j_0\le B_t\le a/2$.
* If $g=t$, a regular minimum site is just the full wedge on the first $f$ letters. If $a+g$ is odd this symbol is exterior, so $j_0\le B_t+1$. For either parity a regular minimum site contributes nothing to (12), hence $a-1-J_t\le k(\alpha)+B_t$.
* If $g=t-1$, a regular minimum site has one letter from $U$. At odd $a+g$, the regular minimum group is exterior, so it contributes at most one to (12). Thus $a-1-J_t\le 1+k(\alpha)+B_t$. At even $a+g$ the regular minimum group is symmetric. Project to any nonzero component with a fixed number $j$ of regular minimum sites. This is a projection to a direct summand for $\mathrm{GL}(U)$, and the vector remains highest for that group. There is a factor $\operatorname{Sym}^j U$, so horizontal Pieri forces $j\le a-1-J_t$. Hence $k(\alpha)\ge J_t-B_t$.

These inequalities imply $k(\alpha)\ge D$ in each case of the moving-column theorem, since $D<a/3$ eventually. If the comparison failed we would have (3), hence (4) would give
$$
             S\le\sum_{\alpha} M_\alpha\le a^{-.04a^{.12}}T\le T .
$$
This contradiction proves that theorem.

For (1) and (2) take $t=2$. For all sufficiently large $a$ we have $D+2\le a/200000$ by $s\le 2^{-36}a$. When $g\ge3$ the first case applies. When $g=2$ and $a$ is odd the second case applies. When $g=1$ and $a$ is odd, a failure would give $B_1>a/48500$ by AH §1. Then
$$
       J_2-B_2=B_1-2B_2>a/48500-2a/200000>D,
$$
so the last case applies. At even $a$ and gaps one or two use (2) and the other bounds above. This proves both conclusions. $\square$

## 9. Remaining range

Under the general hypotheses of (4), any failure with (3) requires a nonzero independent source profile having fewer than $D$ positions above $s-g$ and every position below $D$. A large share of the remaining positions can then start at exactly the minimum. The available determinant factors need not have large excess above $s$. The redistribution in §5 depends on one such large position.
