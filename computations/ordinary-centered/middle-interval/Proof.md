# A finite first-row test from a middle interval of site degrees

Research draft, 1 January 2027. Work in characteristic zero. The finite statement below has explicit constants. Its application to a necessary condition on all large failures also uses earlier project drafts. Independent mathematical review and formal verification are pending.

Let $b=a+g>a\ge4$, let $\lambda=(A,B,\nu)\vdash ab$ have at most $a$ rows and $B>a$, and write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
A failure means $S>T$. Pad $\nu$ to length $a-2$. Choose an integer $H>0$, set $z=a-H$, and put
$$
 \begin{aligned}
 L&=1+\frac{B-z+\sum_{i=1}^{a-2}|\nu_i-z|+(g+1)z}{a},\\
 F&=g+1+\#\{i:\nu_i<31a/32\}.
 \end{aligned}
$$

## 1. Statements

**Proposed finite theorem.** We have $S\le T$ if
$$
            \boxed{\quad 128L\le H\le a/32,\qquad
                                      a\ge4096F^2 .\quad}          \tag{1}
$$
In particular one can check this directly from the rows. No hypothesis bounds the third row separately. The constants are deliberately loose. In fact write
$$
               C=[s_{(A-ag,B,\nu)}]h_a[h_a],\qquad c=F^2/a .
$$
Under (1) the label for $C$ is legal and we obtain the stronger comparison
$$
                 0\le S-C\le \frac{2016c}{(1-60c)^2}(T-C).          \tag{1a}
$$
For example when $F$ stays bounded, the target gain over the square is at least a constant multiple of $a$ times the source gain.

**Proposed consequence.** Take $z$ to be the lower median of $\nu$, and write $M=a^{-1}\sum|\nu_i-z|$. On all failures as $a\to\infty$,
$$
     |a-z|=O(1+M+g+B/a),\qquad
                     A=O(B+a(1+M+g)).                              \tag{2}
$$
There is no growth assumption on $M$ or $B/a$ in (2). In particular, if $M+g=O(\log a)$, then every failure requires $A=O(a\log a)$, irrespective of $\lambda_3$ or the size of $B-a$. This removes the two extra hypotheses in the extension of the [source-layer argument](../source-layers/Proof.md#1-statements).

The proof compares the two multiplicities using a common interval of site degrees. Only the sites in that interval need the translation equations. All other degrees can be kept individually in a character sum with nonnegative terms. One site of degree above $a$ suffices to distinguish new degrees after transferring powers. Averaging over interval choices controls the cost of retaining the permutation symmetries.

## 2. Translation and the common interval

Put $\mu=(B,\nu)$. Let $V$ be a letter space of dimension $a$, $V_j=\operatorname{Sym}^j V$ and $P_c=\bigoplus_{v=0}^c V_v$. On products of sites use the simultaneous translation derivatives in the letters. Write $H^j$ for the cohomology whose cochains in degree $j$ are the given module tensored with $\bigwedge^j V$ and whose differential is the sum over the letters of differentiation followed by exterior multiplication by that letter. This is the translation complex. Include exterior letters when taking a type, and write $[W]_\mu$ for multiplicity. Then
$$
       S=[H^0(\operatorname{Sym}^a P_b)]_\mu,\qquad
       T=[H^0(\operatorname{Sym}^b P_a)]_\mu .                       \tag{3}
$$
Indeed homogenizing at each site with a new first letter identifies the common derivative kernel with the highest equations raising the other letters into that letter. The remaining type is $\mu$ and the first degree is $A$.

For a tensor product of sites $P_{c_i}$, with $N=\sum c_i$, we use the vanishing
$$
           N-|\rho|\ge\rho_1
             \quad\Longrightarrow\quad [H^j]_\rho=0\quad(j>0).       \tag{4}
$$
Here is the argument, following the [translation Laplacian](../polarized-quotient/Comparison.md#3-lifting-the-equations). Homogenize each site at its own cap and use the unitary metric. The derivatives are $E_{0k}$, with adjoints $E_{k0}$. Write $\epsilon_k,\iota_l$ for exterior multiplication and contraction. The anticommutators and the matrix-unit commutators give the Laplacian
$$
        \sum_k E_{k0}E_{0k}+ jE_{00}-\sum_{k,l}E_{lk}\epsilon_k\iota_l .
$$
The first term is nonnegative and $E_{00}=N-|\rho|+j$. By exterior Pieri and the mixed Casimir calculation in the cited proof, when $I$ indexes the $j$ rows augmented by the exterior factor, the last sum before its minus sign has eigenvalue
$$
                  \sum_{s\in I}(\rho_s-s)+\binom j2\le j(\rho_1-1).
$$
This proves positivity at every $j>0$ under (4), and hence vanishing. Taking permutation invariants for equal caps is exact. In (3), $N-|\mu|=A\ge B$, so both multiplicities equal the corresponding Euler characteristics at $\mu$.

Set
$$
       l=a-\lceil3H/2\rceil+1,\qquad u=a-\lfloor3H/4\rfloor,\qquad
                            P=P_u/P_{l-1}.
$$
A site of degree $v$ has deficit $D_i=a-v$. The middle degrees $l,\ldots,u$ have $\lfloor3H/4\rfloor\le D_i<3H/2$. In the character of either symmetric power in (3) specify a profile consisting of the counts $m_v$ at all degrees outside the middle. Let $t$ be the remaining number of sites and set
$$
                       W=\bigotimes_{v\ {\rm outside}}
                                         \operatorname{Sym}^{m_v} V_v .
$$

**Claim.** The corresponding multiplicity in (3) equals the sum over profiles of the nonnegative contributions
$$
                        [W\otimes H^0(\operatorname{Sym}^t P)]_\mu .  \tag{5}
$$
The original derivatives can mix profiles. We decompose the Euler characteristic, a sum of characters of cochain spaces, and use a different differential on each summand. Specifically, take zero derivatives on $W$ and the quotient derivatives on the middle sites, killing terms that drop below $l$. It suffices to prove that each of these new complexes has vanishing positive cohomology on type $\mu$.

First order the middle sites. Resolve each $P$ by $P_{l-1}\to P_u$. Consider any product of the resulting full sites with $s$ caps $l-1$ and $t-s$ caps $u$, retaining $W$ as a spectator. If a cochain carries $\mu$, some list of actual individual degrees $v_i$ on all sites and a type $\theta$ of these sites give $\mu$ by a vertical strip of length $j\le a$. The list is majorized by $\theta$ padded to the number of sites, by iterated Pieri. Consequently
$$
     \sum_i |D_i-H|=\sum_i|v_i-z|
              \le\sum_i|\theta_i-z|\le aL.                           \tag{6}
$$
Indeed $\mu$ has at most $g+1$ extra zeros beyond $B,\nu$ and removing $j$ boxes costs at most $a$ in absolute deviation. Outside sites are at least $H/4$ from $z$, and sites at cap $l-1$ or below in the resolution are at least $H/2$ away. Thus
$$
                  t\ge a-4aL/H,\qquad s\le 2aL/H.
$$
Any middle type $\rho$ contributing against $W$, including the exterior letters, has $\rho_1\le B$ by Littlewood–Richardson, and
$$
       |\rho|=|\mu|-\sum_{\rm outside}v_i
                    \le tz+aL+a .
$$
The sum $N$ of the middle caps satisfies $N\ge t(z+H/4)-2Hs$. Hence
$$
              N-|\rho|\ge aH/4-7aL\ge B ,
$$
using (1) and $B\le aL$. This proves vanishing by (4) for every product in the resolution. For a product with some quotient factors, apply the long exact cohomology sequence to one further quotient, inducting on the number of quotient factors. Taking middle permutation invariants now proves (5).

In particular every contributing source profile satisfies (6) for some actual list of degrees with $j=0,\ \theta=\mu$. For this list, convexity also gives the stronger bound far below the middle,
$$
                 \sum_i(D_i-a/32)_+
                     \le\sum_i(31a/32-\mu_i)_+\le aF ,              \tag{7}
$$
where $\mu$ is padded to $a$. The extra room in $F$ includes the $g$ new slots to be used below.

## 3. Moving only the outside degrees

Each contributing source profile with every degree at most $a$ is counted on the target side by appending $g$ zero-degree sites. This gives exactly the same contribution in (5), and these outputs have at least $g$ zeros. Their sum is $C$. Indeed the calculation of Section 2 works also at $a$ sites of cap $a$, since the bounds (6) and the middle margin are unchanged. Moreover
$$
              A-ag=a^2-|\mu|\ge aH-aL\ge B
$$
by the deviation estimate for $\mu$ padded to $a$. Thus (3) and the use of (4) at the square are valid. We will compare the remaining source profiles to target profiles with **no** zero-degree sites.

Fix a remaining profile. Choose a distinguished site of largest degree, so its deficit is $-d$ with $1\le d\le g$. The old zero-degree sites and $g$ appended zero-degree sites form the $k$ receivers. We have
$$
                           g\le k\le F.
$$
Indeed at most $a-\ell(\mu)$ actual source degrees can be zero by majorization. Give the receivers an arbitrary order. Fix the distinguished site and the receivers for now.

On ordered outside sites, one unit moved from $i$ to $j$ is the operator
$$
                          E_{j,i}=\sum_\alpha X_{\alpha j}
                                                   \partial_{X_{\alpha i}} .
$$
This commutes with the letter action. On a space of fixed individual degrees it is injective if the current donor degree exceeds the receiver degree, by two-coordinate $\mathfrak{sl}_2$ strings. The moves commute, since donors and receivers are disjoint. We will keep the donors above $a/2$ and receivers below $a/2$. Label sets with equal final degrees must respect the initial degrees and all prescribed transfers. Under this condition the product of moves carries the old equal-degree invariants injectively into the new ones, by equivariance for the final stabilizer. It leaves the middle factor in (5) alone. Each output profile so realized therefore contributes at least the input multiplicity. The choices below will allow us to sum this inequality over profiles.

### 3.1. A common set of interval lists

We first move all degrees above $a$ other than the distinguished site down to at most $a$. The underlying rule is the [interval shift](../median-deficit/Bands.md), now used on site degrees. We average over **all** lists of intervals to avoid paying for the number of lists.

Use the regions
$$
              [0,H/2),\quad[3H/2,2H),\quad[2H,4H),\quad[4H,8H),\ldots,[R,2R),
$$
where $R$ is the largest $2^j H,\ j\ge1$, with $2R\le a/4$. Thus $R>a/16$. In each region choose uniformly among all intervals of $g$ consecutive integers wholly inside it. Write $I_1,\ldots,I_s$ for these intervals in order, with left endpoints $l_j$. The choices are made independently from a set of lists common to all profiles. For the other outside sites, with the distinguished site and receivers omitted, use the following rule on deficits.

* Increase every value strictly below $l_1$ by $g$.
* Move the original occupants of $I_j$ to $I_{j+1}$ preserving offsets, for $j<s$.
* Fix every other value. Use the list only if $I_s$ was empty.

This rule is injective on occupied values for a fixed usable list. The first operation lands below $l_1+g$, with the old occupants of $I_1$ gone. The interval moves have distinct destinations, all freed by the rule. Every changed deficit ends between zero and $a/4$, excluding $a/4$. None enters the middle. The first region ends below $\lfloor3H/4\rfloor$, and the other regions begin at or above $3H/2$.

Here are uniform bounds for admissible lists. From (1) we have $H\ge124g$, since $L\ge(31/32)(g+1)$. In each of the first two regions a fixed integer belongs to its chosen interval with probability at most $2.05g/H$, since there are at least $H/2-g$ left endpoints and at most $g$ that cover it. In any dyadic region $[r,2r)$ the bound is $1.1g/r$. For a label in the first region, allow $g$ units below the interval and a jump of at most $2H$ if chosen. For the second region a jump costs at most $4H-3H/2$. Each further jump costs at most $3r$ from a region starting at $r$. Thus even allowing an occupied last interval and ignoring its occupants in the cost, the expected charge per potentially changed label is at most
$$
         g\max(1+2.05\cdot2,\ 2.05\cdot2.5,\ 1.1\cdot3)
                             \le 5.2g .
$$
This includes negative deficits, which cost just $g$. All such labels are at distance at least $H/2$ from $H$, so by (6) their count is at most $2aL/H$. Consequently
$$
       \Pr(\text{cost}>ag/7)\le72.8L/H\le 72.8/128 .
$$
By (7) at most $32F$ labels are in the last region. Hence
$$
           \Pr(I_s\text{ occupied})\le32F\cdot1.1g/R
                            \le 564 F^2/a .
$$
The sum of these two bounds is less than $3/4$. Keep all lists with empty last interval and cost at most $ag/7$. This retains at least a quarter of the common set for **each** input.

Split each increase as evenly as possible among the $k$ receivers, assigning any remainder in order from the first. Thus equal original deficits have identical moves. Each receiver has now received at most
$$
                         \frac{ag}{7k}+2aL/H<0.159a
$$
units, where the second term allows all rounding costs.

### 3.2. The distinguished site

Choose its final deficit $w$ in the integer interval $[a/4,a/3)$, avoiding the other final deficits. No earlier shift entered this interval. The initially occupied values there number at most $5F$ by (7), since $a/4-a/32=7a/32$. The transfer still to split among the receivers is $w+d$. Each receiver will finish at degree below $a/2$, since $0.159a+a/3+g<a/2$ by (1). Require their final degrees to be positive, pairwise distinct and different from the degrees of all other sites below $a/2$. There are at most $3F$ such other sites by (7), since they are unchanged and have deficit greater than $a/2$.

For $k=1$ that last avoidance condition excludes at most another $3F$ choices of $w$. In all cases there are at least $a/14$ choices of $w$, since $a/12-1-8F\ge a/14$. For $k\ge2$ and a fixed $w$, assign positive amounts successively to the first $k-2$ receivers, each at most $\lfloor(w+d)/(2k)\rfloor$, avoiding forbidden final degrees and those already attained. There are at least $a/(8k)-1-4F\ge a/(10k)$ possibilities at each step. For the last two, at least $(w+d)/2$ remains. Of the possible positive splits at most $8F+1$ are forbidden, including equality between the two final degrees. This leaves at least $a/8-2-8F\ge a/(10k)$ options. All numerical inequalities follow from $a\ge4096 F^2,\ F\ge k,\ F\ge2$.

Thus each retained list gives at least
$$
                         G_k=\frac a{14}
                                 \left(\frac a{10k}\right)^{k-1}    \tag{8}
$$
choices. Each moved source site ends above $a/2$, all receivers end below $a/2$, and all these sites stay outside the middle. The distinguished site and the receivers are fixed individually by the output stabilizer. Every other final degree determines the original degree under the interval rule, with identical transfers at equal degrees. This verifies all symmetry and injectivity requirements, including when the distinguished site was taken from a repeated class.

### 3.3. Counting and recovery

Fix a list and $k$. In addition to the output profile record the following information.

1. The original excess $d$ of the distinguished site, from $1,\ldots,g$.
2. The rank of $w$ among the distinct output deficits in $[a/4,a/3)$, at most $6F$.
3. The ranks of the $k$ receivers in order among distinct output degrees below $a/2$, each at most $6F$.

These ranges use the counts just proved, adding the new values. They are readable on the outside profile alone. The number of records is at most
$$
                            N_k=6gF(6F)^k .
$$
Given these data, delete the marked values and invert the interval rule on the others. Restore the original distinguished degree and the $k-g$ old zeros. This recovers the input profile. The initial split in Section 3.1 is determined in receiver order, so the final receiver degrees also recover every amount chosen in Section 3.2. Ties in selecting a representative of the original largest class were never counted as choices.

Let $Y$ be the sum of (5) over target profiles with no zeros and $X_k$ the sum over remaining source profiles with this receiver count. For any fixed list the total of the input contributions counted once per successful choice is at most $N_kY$, by the preceding recovery and the injection for each profile. Averaging this inequality over lists gives
$$
        G_k X_k/4\le N_k Y .
$$
In particular, with $c=F^2/a\le1/4096$,
$$
 \sum_{k=g}^F\frac{4N_k}{G_k}
 \le \sum_{k=g}^F 2016\,gc\left(\frac{60 kF}a\right)^{k-1}
 \le \frac{2016\,c}{(1-60c)^2}<1 .
$$
We used $g\le k\le F$. Since $S-C=\sum_k X_k$ and $Y\le T-C$, this proves (1a) and the finite theorem. $\square$

## 4. Consequences and a family

On failures the [polynomial-gap corollary](../corner-response/Proof.md#1-statements) gives $F=a^{o(1)}$ and $z\sim a$ for the lower median. The [earlier reduction](../logarithmic-window/Proof.md#3-proof) gives $B>a$. Therefore if $H=a-z>0$, (1) forces $H<128L=O(1+M+g+B/a)$ eventually. In both signs the identity
$$
                 A=(a-2)H+ag+2a-B+O(aM)
$$
and $A\ge B$ give (2). For $M+g=O(\log a)$, use the [low-variation bound on the second row](../logarithmic-window/Proof.md#1-statements) to conclude $A=O(a\log a)$. This last estimate still uses an asymptotic input.

For an explicit family take any integer $t\ge0$. Let $a$ be odd, $b=a+1,\ B=2a$, and let $q$ be the largest even integer at most $3a/2$. Choose an odd $H$ with
$$
              128t+577\le H\le a/32,\qquad a\ge4096(t+2)^2 .
$$
Put
$$
             z=a-H,\qquad \nu=(q,z^{a-3-t},0^t),\qquad
                       A=ab-B-|\nu| .
$$
Then $A=(a-3)H+2a-q+tz>B$, $F=t+2$, and $L=1+(B+q+tz)/a\le4.5+t$, so (1) applies. For $t=0,\ H=577$ this works at every odd $a\ge18465$. The family also allows $t$ to grow, for instance $t=\lfloor\log a\rfloor$ and $H=128t+577$ for sufficiently large odd $a$. All parts and $b$ are even. The source is positive by the [real-square construction](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family). Here $(q-a)/a\to1/2$, so the small-excess condition of the source-layer extension fails.

The finite theorem only applies with the stated separation of scales. It still permits failures near the square, as well as shapes where the first two rows are both large. The unrestricted ordinary conjecture remains open.
