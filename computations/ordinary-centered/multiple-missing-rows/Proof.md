# Ordinary multiplicities with several missing rows

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

Fix $m\ge1$ and a tail $\mu$ with $a-m-1\ge1$ positive parts, padded with zeros to $a-1$ parts. Write $\lambda(L)=(L-|\mu|,\mu)$, omitting zeros. Put
$$
 q=\mu_1=a+s,\quad s\ge2,\quad H=s-1,\quad
 B=H+\sum_i(\mu_i-a-1)_+,\quad v=m+1 .
$$
In particular $B\ge2H\ge2$. Define
$$
 N=B+2,\qquad J_*=N+2m+H+2,\qquad
 D_{\min}=2(J_*+B+1),\qquad D_{\max}=D_{\min}+2(m+3).
$$

**Theorem (proposed).** If
$$
               q\ge8vD_{\max}=8(m+1)(4B+6m+2H+16),                 \tag{1}
$$
then for every $b=a+g$ with $g\ge v$,
$$
 \begin{aligned}
 [s_{\lambda(ab)}]h_a[h_b]
 &\ \le\ [s_{\lambda(aq)}]h_a[h_q]\\
 &\ \le\ [s_{\lambda(a(a+v))}]h_{a+v}[h_a]\\
 &\ \le\ [s_{\lambda(ab)}]h_b[h_a].
 \end{aligned}
$$
Thus $m+1$ extra sites suffice to cover the stabilized source under (1). At fixed $s$ and $\mu_2\le a+1$, this allows the number of missing rows to grow on the order of $\sqrt a$ with a sufficiently small constant. When there is only one tail part, set $\mu_2=0$ in that example. The unrestricted conjecture remains open here.

There is no additional first-row condition. Indeed
$$
        a(a+i)-|\mu|-q=a(i-1)-B+\sum_{\ell=1}^{a-1}(a+1-\mu_\ell)_+
$$
is positive for $i\ge2$ by (1). For the full-height case $m=0$ there is a [separate bound](../sparse-markers/Proof.md).

The obstacle at missing rows is that the letter $u$ identifying a newly inserted site at full height now occurs $m$ times on the old sites. We use two matchings of multisets to distinguish new occurrences from old ones. This treats two or more markers. A different argument at one marker uses the number of nearly full sites and a cancellation formula for derivatives.

We use [One excess box](../one-over/Proof.md), abbreviated OE, and the symbol signs of [Direct blocks](../ordered-blocks/Direct-blocks.md), abbreviated DB.

## 2. Leading inputs

Write $\lambda=\lambda(ab)$ padded to $a$ parts, $e=\lambda_1-q$, $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and $\delta=(1^q)$, with prime for transposition. Use the odd alphabet $E=A_0\oplus V\oplus\mathbb C u$ of dimension $q$, where $A_0$ consists of the first $H$ letters, $V$ has dimension $a$ and $u$ is last. The symbol $u_I$ for a set of letters has parity $q+|I|$. The full symbol $Z=u_{[q]}$ commutes. Use the joint kernels of the contractions of OE §§B–C. At threshold $s$ write $\mathcal J_i$ for the highest space on $a+i$ sites of weight $\rho'+i\delta$. The target is $\mathcal J_g$. The full-symbol derivative maps $\mathcal J_{i+1}$ onto $\mathcal J_i$ by OE §D. If the degree reaches the threshold minimum use $\ell(q^i,\rho)<a+i$ and the unrestricted lift of OE §B, and otherwise the latter space is zero.

The source has $a$ sites at weight $\rho'$ and threshold $h=\max(0,s-g)$. Enlarge it to the unrestricted kernel at the same weight. This projects onto the source since $|\rho|=as+e-ag\ge ah$ and $\ell(\rho)<a$. The unrestricted kernel is exactly the complemented source at $\lambda(aq)$ for $h_a[h_q]$, since then the threshold is zero. Similarly $\mathcal J_v$ is the target at $\lambda(a(a+v))$ for $h_{a+v}[h_a]$. This is the [fixed-tail comparison](../full-height-all-gaps/Proof.md#2-reducing-to-a-single-comparison-of-vector-spaces) with $m$ padded zeros. A marker has size below $s$, an active site has size at least $s$, and a small site has size exactly $s$. Filter the unrestricted kernel by its least marker count $j$. At that count the leading tensor is killed by the tensor sum of the full marker contractions down to zero and the threshold-$s$ active contractions. Indeed only crossing from active to marker changes the count, and that increases it. Keep every marker degree together. At $j=0$ the bound is supplied by $\mathcal J_0$. We handle $j=1$ in Section 6.

For $j\ge2$ write $F$ for this leading tensor, retaining all powers of the full symbol $Z$. Its weight is $\rho'$, so the last letter $u$ occurs $m$ times. The total number of omissions of $A_0$ across its $a$ sites is exactly $B$, since the degree there is $(a-1)H-(B-H)$. Thus at most $B$ markers have size below $H$. We supply all these $F$ independently in $\mathcal J_v$. No inserted symbol is full, so powers of $Z$ in each output are bounded by $m<v$.

On each $j\ge2$ filter by the largest multiset $P$ of sizes of **active** sites containing $u$ and of size strictly greater than $s$. Multisets throughout are read in decreasing order padded by zeros and compared lexicographically. Take linear sections on the spaces of highest inputs for these filtrations, retaining the whole joint tensor $F$ on applying the insertions. In particular $|P|\le m$. Nothing here assumes a fixed monomial coefficient of a joint tensor is itself invariant.

## 3. Two matchings

Write $T=q-D_{\max}$ and $P_{\ge T}$ for the submultiset with entries at least $T$. We use two families.

**Bounded family**, $2\le j\le J_*$. Use all $n=j$ markers on a bounded insertion with $w=v$ new sites. Put $Q=P_{\ge T}$.

**Split family**, $j>J_*$. Use $n$ markers on a bounded insertion with $w=v-1=m$ new sites and $p=j-n$ on a separate insertion with one new site. Choose $n$ among $N,\ldots,N+2m$. Thus $p\ge H+3$ and $a-p\ge n\ge B+2$.

Match the split-family keys injectively by
$$
                     (j,P)\longmapsto (n,P^+),\qquad
                          P^+=P\sqcup\{q-p\},                       \tag{2}
$$
requiring $q-p$ absent from $P$. Each key has at least $2m+1-|P|\ge m+1$ choices. At any right vertex there are at most $|P^+|\le m+1$ predecessors since the appended size determines $p$, then $j$ and $P$. Counting edges proves Hall's condition. For this family put
$$
                                Q=(P^+)_{\ge T}.                    \tag{3}
$$
Thus when $q-p\ge T$ the site still to be supplied by the separate insertion counts within the **old** multiset used by the next matching.

In the bounded family $|Q|\le m$ and $w=m+1$. In the split family $|Q|\le m+1$ and $w=m$. Use the $m+4$ even numbers $D$ from $D_{\min}$ to $D_{\max}$, a common list for both families. Match
$$
      (\text{family}, Q)\longmapsto Q^+=Q\sqcup\{(q-D)^w\},          \tag{4}
$$
requiring $q-D$ absent from $Q$. Every input has at least $m+4-(m+1)=3$ choices. Every right vertex has size at most $2m+1$, and at most $\lfloor(2m+1)/m\rfloor\le3$ distinct sizes can occur there with multiplicity at least $m$. An appended size determines the family by its full multiplicity ($m$ or $m+1$), then deletion of all occurrences determines $Q$. Thus the right degrees are at most three, so counting edges proves Hall's condition here too. Use this same matching for all other parameters.

## 4. The two insertions

In the split family first take the coproduct of the entire marker tensor into $p$ and $n$ positions. It commutes with the tensor-sum contractions because the symbols are primitive in the supercommutative algebra coproduct. There is no projection to a particular list of marker sizes. Both insertions below multiply a translation-invariant odd prefix on the left of labelled markers, project the sites onto character $\operatorname{sgn}^q$ and threshold $s$, and pass to symbols. For an insertion adding $l$ sites, the prefix sign $(-1)^{lq}$ in contraction cancels the change in the symbol conversion sign as in DB §4. Both maps intertwine contractions and preserve symbol parity after the determinant twist. Thus multiplying their outputs with the active coefficients gives the desired joint invariant in $\mathcal J_v$. Each site of these insertions has size strictly below $q-H-2$ by the bounds below. Hence only unchanged active sites can supply an occurrence of $u$ at or above that size, and there are at most $m$ occurrences on all such sites.

### 4.1. The separate insertion on $p$ markers

Use the scalar prefix
$$
        \underset{\pi\in S_p}{\operatorname{avg}}
                    \prod_{i=1}^p (z_0-z_i)^{b_{\pi(i)}},
                    \qquad\sum_i b_i=q,
$$
with the $b_i$ as equal as possible. Its odd evaluation contributes one determinant. Every marker must receive at least one letter. Hence the new site $0$ has size at most $q-p$, and each other insertion site has size at most
$$
                H+\lceil q/p\rceil<\min(q-p,T)
$$
by $p(a-p)\ge2(a-2)\ge q$ and (1). At size $q-p$ all $p$ old markers must have size $H$ and each receives one letter, becoming small. The coefficient of $z_0^{q-p}\prod_i z_i$ is $(-1)^p\prod_i b_i\ne0$. Reading the new site with $u$ and omitted set of $p$ letters of $V$ therefore gives the literal alternating coproduct of these letters, wedging one into each marker. This follows by polarizing the scalar-power rule $(\sum_i a_i z_i)^q\mapsto\prod_x(\sum_i a_i e_{x,i})$.

After this insertion, keeping the $n$ other markers as spectators and multiplying by the active symbols, the multiset of $u$ sizes strictly above $s$ is at most $P^+$. If the original active multiset was $P'$ then it was at most $P$. The insertion can append at most one occurrence of $q-p$, with no other new sizes above $s$ in that case. If that maximum is missed, every appended size is strictly smaller than $q-p$ even if there are several smaller occurrences because the markers themselves contained $u$. Thus equality requires $P'=P$ and precisely the literal reading at the new site. Restricting to entries at least $T$ gives the upper bound $Q$, where equality need not impose the literal reading if $q-p<T$.

The literal reading at $P^+$ is injective. Indeed the new site is determined by its size and $u$ because of (2). The projection of the coproduct onto $p$ size-$H$ markers is injective. Every monomial has at least $j-B\ge p$ such markers, and with $m_0$ of them multiplication back after projection multiplies by $\binom{m_0}{p}$.

Fix the spectator marker tensor coordinates and the old active monomial on all sites larger than $s$. They are unchanged. Take a supporting monomial in the remaining $p$ markers and old small variables. Their total number of letters outside $A_0$ is at most
$$
                   B+(a-j)\le a-p
$$
by $n\ge B$. Choose $p$ different letters of $V$ avoiding all of them. After literal wedging the resulting small variables with a tag are distinct from one another and all old small variables. All must be inserted in any contribution, since each of the $p$ tags must be supplied and each inserted site takes exactly one. Removing the tags recovers the markers. The labelled assignments reinforce since the alternating tag character changes the marker site character to the small-site character under exterior multiplication. Equivalently the scalar prefix already has the required symmetry on these positions. This proves injectivity for the chosen data, with no condition on the number of large active sites.

### 4.2. Bounded insertion on $n$ markers

Use a $w$-row prefix with all core omissions $D$, total $L=wD$, and direction $(n-1,-1,\ldots,-1)$, summed over its permutations. More explicitly in columns $x_c$ on the $w$ new sites and $y_i$ at the $n$ markers, set
$$
 \bar y=n^{-1}\sum_i y_i,\quad
 \Delta_i=\det(x_1-y_i,\ldots,x_w-y_i),\quad v_t=ny_t-\sum_i y_i ,
$$
and let $\Theta_{c,t}$ replace column $c$ of $\det(x_1-\bar y,\ldots,x_w-\bar y)$ by $v_t$. Take
$$
     \left(\underset{\pi\in S_n}{\operatorname{avg}}
                    \prod_i\Delta_i^{b_{\pi(i)}}\right)
             \sum_{t=1}^n\prod_{c=1}^w\Theta_{c,t}^{D},\qquad
      \sum_i b_i=q-wD
$$
with balanced $b_i$. This has type $(q^w)$ and is translation invariant, with the required character on the cores and symmetry on the marker positions. Each core has cap $q-D$, while every other insertion position has size at most
$$
               \lceil(q-wD)/n\rceil+wD+H < T
$$
by (1). The multiset of $u$ sizes at least $T$ on the whole output is therefore at most $Q^+$. Equality requires the incoming multiset $Q$ on the old factors and $u$ at all $w$ core maxima.

At those maxima read disjoint omitted sets of size $D$ from $V$ on the cores, with union $U$. They are distinguished from the incoming variables by freshness in (4). After removing these sites the effect is
$$
          \sum_{t=1}^n\left(\prod_{x\in U}
                           \sum_{i=1}^n(n\mathbf1_{i=t}-1)e_{x,i}\right)G,       \tag{5}
$$
followed by threshold, symbol conversion and multiplication by the old factors. Indeed at the maxima only the top core part with directions $x_1,\ldots,x_w,v_t$ survives. In this $(w+1)$-dimensional direction space $L_0$ one has $\operatorname{Sym}^q(\Lambda^w L_0)=\mathbf S_{(q^w)}L_0$, so ordinary symmetric polarization of the minors gives the odd evaluation. At each omitted letter the corresponding replacement is forced, with all other letters occupying every core. This is ordinary polarization on a dimension where all exterior $w$-vectors are decomposable, as in the Cartan description of DB §5.1. The ordering signs and nonzero normalizations are independent of $t$.

## 5. Recovery in a relation

Choose the greatest matched $Q^+$ among nonzero inputs. Equality determines the family and $Q$ by (4). In the split family let $G_n$ denote the resulting tensor just before the bounded insertion. Perform the separate insertion with the active product as in §4.1, retain incoming multiset $Q$, and sum those coefficients at fixed $n$. For bounded-family inputs this simply means retaining $Q$ on active sites. The total number of omissions of $A_0$ on these tensors, including the $n$ markers, is still $B$, since a determinant adds exactly $H$ letters in $A_0$ and one site. Old factors besides the $n$ markers number at most $a$.

We first show every $G_n$ zero. If not choose the greatest $n$ supporting one, and a nonzero labelled tuple $I_1,\ldots,I_n$ on the markers at any old monomial $L_1$. Choose even $b_i\ge\max(2,s-|I_i|)$ with sum $wD$. This is possible since the least such sizes have sum at most $2n+B\le D_{\min}$ by the omission bound. Choose disjoint words $C_i$ in $V$ of these sizes avoiding all $I_i$ and put $U=\bigsqcup_i C_i$.

Require that every old factor used instead as an inserted position can receive at most one word letter. For a factor missing $h_b$ letters of $A_0$, forbid $h_b$ of its letters outside $A_0$, and choose one edge between two remaining letters if possible. Ignore any edge with an unavailable endpoint. The forbidden individual letters and old marker data cost at most $B$ letters of $V$. The graph remaining on $V$ has at most $a$ edges and an independent set of size at least
$$
                   (a-B)^2/(3a-B) > wD
$$
by (1), using the expected number of vertices earlier than every neighbor in a random order. Take all words within the set. A reassigned old factor would have to supply all its letters outside the words from the true marker. Only $h_b$ such letters outside $A_0$ are permitted, so any missed edge endpoint beyond the forbidden letters rules this out. Otherwise the site meets the words in at most one letter.

Read the nonzero monomial
$$
                          L_1\prod_i u_{I_i\cup C_i}.
$$
Its prescribed symbols are distinct and absent from $L_1$. Missing $z$ of them as inserted positions requires at least $2z$ reassigned old factors, impossible since at most $n$ positions are inserted. Thus each word goes entirely to its own position. The labelled assignments reinforce by the site character in (5), giving the chosen coefficient up to a nonzero normalization and the positive scalar
$$
                      \sum_{t=1}^n\prod_i(n\mathbf1_{i=t}-1)^{b_i}.
$$
The extraction sign from the ordered words is common to all $t$. This contradiction proves the assertion on all $G_n$.

For bounded inputs $n=j$ and the retained $Q$ is exactly the high part of the leading multiset $P$. Summing tensors with this $Q$ cannot lose the largest $P$ among them. Hence they were zero. In the split family choose at fixed $n$ the largest $P^+$ in (2) among the inputs contributing to $G_n$. It was retained by (3). Its equality forces the separate literal reading by §4.1 and recovers $(j,P)$ by (2). The injectivity proved there contradicts $G_n=0$. This proves all the required independence at $j\ge2$.

## 6. A single marker and several full-site derivatives

Let $F$ now be a joint leading tensor at one marker as in Section 2. It may use the full active symbol $Z$. Use the normalized generators $Q_l$ of DB, Section 3, acting on one marker with $l$ new sites. We write $Q_l[F]$ for the image multiplied by the active coefficients. We recall the properties needed here.

* The generator intertwines contractions and adds $l$ determinant factors. On the marker alone $\partial_Z Q_l=Q_{l-1}$ with $Q_0=0$. On a product there is also differentiation of the active factors.
* On a marker $I$ the $l+1$ output sites have pairwise disjoint omission sets with union $[q]\setminus I$. Every such pattern meeting threshold has nonzero coefficient. This follows from the alternating omission tensor on each letter and the mean on marker letters in DB (3). A letter in $I$ is present at every site. The site permutations reinforce in the required character. A repeated site can occur only at zero omissions, and $Z$ is even.

Use the map
$$
        \Phi(F)=\sum_{i=0}^{m}(-1)^i\binom{v+i-1}{i}
                      Q_{v+i}\big[\partial_Z^i F\big].               \tag{6}
$$
All terms are invariant in $\mathcal J_v$. Here each derivative on the input removes a full site and a determinant. The derivative $\partial_Z^v$ kills (6). Indeed the coefficient of $Q_j[\partial_Z^j F]$ after the product rule is the coefficient of $x^j$ in $(1+x)^v(1+x)^{-v}$ for $0\le j\le m$. The $j=0$ term vanishes by $Q_0=0$ and any derivative of order above $m$ kills the input.

The normalization in DB works through $l=2m+1$ here. For each $l\ge1$ and $|I|\le H$, one may place the omissions at two sites, with both complement sizes at least $s$, filling any further sites completely. This uses $q\ge2s$. At $l\ge2$, distinguishing a full site gives a nonzero scalar times the map with one fewer site. Commutation with the marker contractions makes the scalar independent of $|I|$, as the maps at every smaller degree are nonzero.

### The leading count

Put $R=H+2$. Count sites containing $u$ of size at least $q-R$ and call them high in this section. They include the full symbol. Choose a nonzero $F$, take the greatest such count $k$ among its active monomials, and then the greatest power $r$ of $Z$ at this count. We have $0\le r\le k\le m$. In the selected component take a nonzero coefficient
$$
                               I\otimes Z^r L                        \tag{7}
$$
with $u\notin I$. Replacements $u\mapsto x$ with earlier $x$ cannot increase the high count or the power of $Z$. If every marker here contained $u$, choose a marker and an earlier letter $x$ absent from it. In the highest equation its replacement at the same $(k,r)$ with $u$ absent from the marker cannot cancel. For this fixed replacement and active data its preimage is unique, while an active replacement would require an initial marker without $u$ there.

In term $i$ of (6) a surviving derivative removes $i$ high sites. At most $v+i$ of the $v+i+1$ inserted sites can be high, since their total size is at most $(v+i)q+H$ and $q>2vR+H$. The largest possible count is therefore $v+k$. At equality only inputs with count $k$ can contribute, $i\le r$, and the insertion has exactly $v+i$ high sites. Its one other site, the companion, has size at most
$$
                      H+(v+i)R<2vR<q-R .
$$

### Choosing the omissions

Choose $v+r$ disjoint subsets $C_c$ of $V$ of size $R$ avoiding $I$ and the omission sets of all high factors in $L$. Require also that no $C_c$ be contained in any factor of $L$ of size at most $2vR$.

To see that this is possible, note that $D_{\max}\ge6(v+R)+2$ by $B\ge2H$, so $a=q-H-1\ge48v(v+R)$. Choose the sets successively. Even after the exclusions and the earlier choices at least $a/2$ letters remain, since fewer than $4vR$ are excluded. The fraction of available $R$-sets lying in any one specified factor of size at most $2vR$ is at most $(4vR/a)^R$. There are fewer than $a$ such factors. The total forbidden fraction is bounded by
$$
 a(4vR/a)^R
 \ \le\ 48v(v+R)\left(\frac{R}{12(v+R)}\right)^R
 \ \le\ \frac{48R^2}{12^R}<1,\qquad R\ge3 .
$$

### A forced companion

Use (7) in the summand $i=r$ of (6). Read the monomial given by $L$, the $v+r$ high sites $K_c=[q]\setminus C_c$, and the companion $I\cup\bigcup_c C_c$. This meets threshold. The $K_c$ are distinct, contain $u$, and are absent from $L$ by the exclusions. The companion is below the high cutoff and is also absent from $L$. Thus there is no exterior collision. The read coefficient from (7) is nonzero by the omission formula, the factor $r!$ from differentiation and the nonzero coefficient in (6).

Any competitor at this monomial must reach the same count $v+k$. It must use at least one $K_c$ among its inserted high sites. Indeed its old factors have at most $m$ occurrences of $u$ and $v+r>m$. All its other inserted sites must contain $C_c$ because the omission sets are disjoint. Its companion has size at most $2vR$, so the choice of $C_c$ forces this to be the prescribed companion.

If some $K_d$ is displaced from the inserted sites, then every inserted high site contains all of $C_d$. Indeed such a site is either a different $K_c$ or a high site from $L$ whose omissions avoid $C_d$. The prescribed companion also contains $C_d$. Consequently the competing original marker would contain the whole $C_d$, impossible since $R>H$. Thus all $v+r$ prescribed high sites are inserted. This forces $i=r$ since $i\le r$, recovers $I$ as the intersection of the inserted sites, and recovers the old monomial including its $r$ full factors. The coefficient cannot cancel.

## 7. Conclusion

Every nonzero single-marker input has a nonzero reading at $v+k>m$ high sites. Every monomial of the outputs in Sections 3–5 has at most $m$ such sites. Thus these contributions are independent. All are in the kernel of $\partial_Z^v$ on $\mathcal J_v$, while the zero-marker bound is supplied by its image $\mathcal J_0$. The source filtration and the subsequent surjections onto $\mathcal J_v$ from $\mathcal J_g$ prove the claim. $\square$
