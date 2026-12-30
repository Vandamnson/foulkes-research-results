# A linear bound on the excess of the second row

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b>a$, $\lambda\vdash ab$ and
$$
 \mu=(\lambda_2,\lambda_3,\ldots),\quad h=\ell(\mu),\quad M=\mu_1>a,
 \quad D_0=M-a,\quad d=|\mu| .
$$
The height parameter $h$ counts positive rows below the first. Use
$$
          c=\lceil640d/a\rceil,\qquad B=D_0+\max(D_0,c),
          \qquad L=\lfloor a/32\rfloor .
$$

**Theorem (proposed).** Suppose
$$
                  h\le 2D_0,\qquad a\ge 2^{24} B .               \tag{1}
$$
Then the ordinary comparison holds,
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

**Corollary.** A sufficient condition at all gaps is
$$
               1\le h\le a/50000,\qquad
                  0< D_0\le 2^{-36} a.                         \tag{2}
$$
Indeed if $h>2D_0$, use the [fixed-tail comparison](../singleton-angles/Proof.md), equation (2). Otherwise $d\le 2D_0(a+D_0)\le4aD_0$ gives $B\le2561D_0$. Thus the height and the excess of the second row can grow linearly in $a$, with no restriction on the gap or on individual smaller rows. The constants are small. The unrestricted conjecture remains open here.

### Keeping the zero-degree sites

We use the notation of [the fixed-tail comparison](../singleton-angles/Proof.md) (F), the estimates of [the area bound](../area-transfers/Proof.md) (A), Section 1, and the leading coefficient constructions in [marked positions](../marked-slots/Proof.md) (MP), Sections 2–4. We use those lemmas under their local size conditions. In particular, we will not need the logarithmic hypothesis on the main theorem of MP.

The change is to retain the full translation equation, including the constant site, for an entire range of occupancies. There the coefficients with no linear site already determine the input. Each remaining positive degree can then receive one letter. The resulting profiles have no quadratic site and stay under an explicit degree bound. At the boundary we create a larger degree. When the number of nonlinear sites is particularly small, we reserve a quadratic site instead. We have to check both constructions against all the other placements of a new degree.

## 2. Two orders for taking coefficients

Write $f(n,i)=[s_{(ni-d,\mu)}]h_n[h_i]$, and use the path
$$
                 (n,i)=(a+j_0,a+G-j_0),\qquad
              G=\min(b,M)-a,\quad 0\le j_0<G .
$$
At a step put $N=n+1$, $\delta=i-N$, $H=M-i$. Compare the increases
$$
         C_{n,i}=f(n,i)-f(n,i-1),\qquad
         K_{n,i}=f(N,i-1)-f(n,i-1).
$$
By telescoping and F, Section 1, it suffices to prove $\sum C_{n,i}\le\sum K_{n,i}$. We have
$$
 H,|\delta|<D_0\le B/2,\quad L\ge2^{19}B,\quad
 640\le c\le L/4,\quad P=\lfloor d/(c+1)\rfloor\le L/20,
$$
the last by $P<a/640<(L+1)/20$. Thus all the estimates for F, Sections 2 and 5–6, specified in A, Section 1, apply, with this $c$ and with $\lfloor L/4\rfloor$ shift thresholds independent of $c$.

Recall the notation. Put $V_x=\operatorname{Sym}^x V$ on a letter space of dimension $h$, and $W_\alpha=\bigotimes_x\operatorname{Sym}^{n_x(\alpha)}V_x$ for a multiset with $n_x(\alpha)$ occurrences of $x$. Juxtaposition denotes tensor product. A site of degree above $c$ is high. Write $L_q$ for the joint translation kernel on $q$ symmetric positive sites of degrees $1,\ldots,c$, with derivatives dropping results of degree zero. In F, equation (5), we have
$$
 \begin{aligned}
 C_{n,i}&\le\sum_{\alpha,q} [V_i W_\alpha L_q]_\mu,
    & j=1+\ell(\alpha)+q\le n,\qquad &c<x\le i\ (x\in\alpha),\\
 K_{n,i}&=\sum_\beta[W_\beta L_{N-\ell(\beta)}]_\mu,
    &\ell(\beta)\le N,\qquad &c<x\le i-1\ (x\in\beta).
 \end{aligned}
$$
Here $\ell(\alpha)$ is the number of positions of the profile. Brackets with subscript $\mu$ denote multiplicity. We work on this type throughout.

### 2.1. A sharper upper bound

Fix
$$
           U=16B,\qquad V_*=1024U,\qquad J=V_*+D_0+3.
$$
In particular $L\ge2^{19}B$, $J+1<L/30$, and $c\le B$. For an empty high profile take its maximum to be zero.

For $C_{n,i}$ start as in F by extracting the coefficient of degree $i$ at one site. This is the donor $V_i$. Symmetry makes the kernel exactly the part with cap $i-1$. The top coefficient is invariant under translations on the remaining $n-1$ sites. Filter these sites by the sum of the high degrees, taking the largest sum first. The differential on any high factor decreases that sum strictly. Thus at fixed leading high profile $\alpha$ the low factors are in the actual joint kernel of
$$
         P_{s,c}=\operatorname{Sym}^s
               \Big(\bigoplus_{l=0}^{c} V_l\Big),
                 \qquad s=n-1-\ell(\alpha).
$$
When high profiles tie, enlarge the upper bound to the direct sum of their separate low kernels before cutting by occupancy. In particular the differential on a linear bracket $[X_j]$ has a constant bracket $[1]$ as its $j$-th derivative. This distinguishes this kernel from $L_q$.

When $\max\alpha\le V_*$, take first the subspace supported on terms with occupancy $j\le J$, counting the donor and all positive positions. On this subspace project onto the terms with **no linear brackets**. The projection is injective. Indeed if a nonzero element of the kernel had minimum linear count $k>0$, the translation equations at count $k-1$ would say
$$
                 [1]\,\partial_{[X_l]}F_k=0\quad\text{for all }l
$$
on the part $F_k$ of count $k$. These are the only terms that can lower the linear count. Multiplication by $[1]$ is injective and the characteristic is zero, a contradiction.

Consequently this part of the upper bound can be replaced by one copy per profile of
$$
        V_i W_\omega,\qquad
        \ell(\omega)\le J-1,\qquad 2\le x\le V_*\ \ (x\in\omega).       \tag{3}
$$
The old high profile is the sublist above $c$, and the zeros are determined by the number of sites. It is important that we have not first split this part by occupancy.

For the rest take the largest occupancy at fixed $\alpha$. Derivatives on a linear bracket now decrease the occupancy strictly. We therefore have the usual bound $V_i W_\alpha L_q$, restricted to
$$
                 j>J\quad\text{or}\quad\max\alpha>V_* .                 \tag{4}
$$
Indeed when $\max\alpha\le V_*$ the occupancy subspace through $J$ was taken in its entirety. All higher occupancy grades are unchanged in the quotient. We may now use the full $L_q$ on each allowed grade.

### 2.2. The nonlinear positions

On the inputs (4) use the split of F, Section 2.3. For $j<4L$ and $\max\alpha<i$ first reserve the subspace supported on terms with fewer than $L$ nonlinear positions, including the donor. The remaining parts of (4) use cases A, B, C of F, Sections 5–6, with the estimates of A, Section 1. These apply to any subset and use only the target grades with more than $L$ nonlinear positions.

Inside the reserved subspace take the least nonlinear count of a nonzero term, as in MP, Section 2. At this count write $\ell=j-k$ where $k$ is the number of linear positions. The projection to the list $\omega$ of all old nonlinear degrees, excluding the donor, has upper bound
$$
       V_i V_k W_\omega,\qquad
       \ell(\omega)=\ell-1,\qquad 2\le x\le i-1\ \ (x\in\omega).       \tag{5}
$$
We use this bound on specified profile projections only. We will retain the actual grade whenever applying an operation on $L_q$.

On the part of the gain supported on at most $L$ nonlinear positions use the same least-count filtration. We need a supply of coefficients at counts $\ell'\le J+1$. Let $t$ be the number of linear positions and $\beta$ the high profile in a proposed output. Let $\tau$ be the low nonlinear degrees other than twos. The following full coefficient spaces are available separately at each such profile.
$$
 \begin{array}{c|c}
      \text{number of twos}&\text{coefficient space}\\\hline
      0&W_\beta V_t W_\tau\\
      1&W_\beta T_{t,1}W_\tau,\qquad T_{t,1}=S_{(t,2)}V .
 \end{array}                                                           \tag{6}
$$
Here $T_{t,1}$ is the kernel of the raising from the quadratic slot to the $t$-slot, equivalently the quotient by the image of the transfer in the reverse direction. We refer to this as the harmonic quotient. The assertion follows from the block tests in MP, Sections 2.1 and 4.3. For clarity, the local size conditions for those tests hold throughout this larger range. With $l$ low nonlinear positions we have
$$
        \ell(\beta)+3l\le3(J+1)<L,\qquad
           t-2l\ge a-3(J+1)>c+4 .
$$
Thus all low blocks fit in the support, the quadratic determinant needs just two singleton letters, and the transfers toward the aggregate are surjective by MP, Section 4.2. In particular the lifts give the prescribed coefficient with zero on every other profile at this count. Higher-count terms stay in the reserved target region. The one-quadratic projection of any actual leading term is necessarily harmonic by MP, Section 4.1.

## 3. The two immediate assignments

### 3.1. The opposite step

Send every space (3) to the gain $K_{i-1,N}$. This step exists, with index $G-1-j_0$. Its target has $i$ sites and cap $n$. Transfer one letter from $V_i$ to each of the $\ell(\omega)$ old nonlinear slots. The remaining distinguished factor $V_{i-\ell(\omega)}$ represents the linear sites. The transfers commute and are individually injective by the two-position strings in F since the donor ends at degree at least $a-J>V_*$. All equal old levels move together. Distinct levels stay distinct.

The resulting profiles have
$$
            \ell'\le J-1,\qquad
            \text{all nonlinear degrees in } [3,V_*+1].              \tag{7}
$$
They fit the cap. Subtracting one from every nonlinear degree recovers the list $\omega$, so (6) supplies the whole sum of these inputs. The opposite assignment is a permutation of steps. At any particular gain it remains to avoid (7) when using the same step for (4).

### 3.2. The ordinary transfer

For $\ell>U$ in (5), provisionally use the same-step operation of A, Section 2. On the actual low kernel create $N-j$ singleton brackets from the donor via $Z_1^{N-j}$ and merge the residual degree $x=j+\delta$ among the high slots. The operation commutes with translations and preserves the nonlinear count term by term, including on the least-count grade. Here
$$
                 t=N-\ell,\qquad r=i-t=\ell+\delta>H,
                  \qquad  c<r\le x=k+r<5L .
$$
The maps are jointly injective by F, equation (7), exactly as in A. The leading image, after labelling the positions, lies in the sum of transfer images of order $r$ from slot zero to candidates of degrees at least $r$. Here slot zero is the linear aggregate. This uses the equality of the two Pieri images in F, Section 3.

If $j>J$, then $x>V_*+1$. If $\max\alpha>V_*+1$, an old level exceeds the range in (7). By (4), the only remaining potential overlap has
$$
            j\le J,\qquad\max\alpha=V_*+1,\qquad
            \omega\text{ has no quadratic position}.                 \tag{8}
$$
When the first two conditions hold, project the actual grade to its profiles without quadratic positions. Use the ordinary transfer only on the kernel of this projection. Its output still has a quadratic position in every term at the leading count. Bound the image of the projection by the sum of the spaces (5) for (8), to be placed in Section 5. Thus all ordinary images used here avoid (7) at leading count. We have made no assumption that the input grade splits over the separate profiles.

## 4. An independence test with a quadratic slot

We need a variant of the [Koszul test](../singleton-angles/Koszul.md). As in F let $E_{j0}=y_j\cdot\partial_{y_0}$ on labelled symmetric powers. At a common output on type $\mu$ put $t$ letters in slot zero. Use $m$ candidate slots, each of degree at most $5L$, and optionally one extra quadratic slot, taking its harmonic quotient with slot zero. All other polynomial factors are spectators. Test the incoming maps of common power $q$ to the candidates, so the distinguished input degree is $t+q$. Omit any positions of degree below $q$.

**Lemma.** These maps are jointly injective, also in the harmonic quotient, provided
$$
        R=M-t\le L/16,\qquad m+1\le L/16,\qquad
                q\ge8,\qquad q\le R,\qquad R/(q-1)\le 3/2 .           \tag{9}
$$

**Proof.** In the case of a quadratic slot $A$, realize the quotient as the orthogonal kernel of $E_{0A}$ on $V_t V_2$ in the factorial metric. Its projector is of the form
$$
          P_t=I+c_1 E_{A0}E_{0A}
                         +c_2 E_{A0}^2 E_{0A}^2 .
$$
Indeed the product has two-row types with second part $s=0,1,2$ when present. The first correction acts nontrivially at $0,1$, the second at $0$ alone, and both kill the harmonic summand $s=2$. The two coefficients can therefore be chosen to annihilate the first two summands, by the two-position strings. Explicitly $c_1=-1/t$ and $c_2=1/(2t(t+1))$, with ordinary powers. The first correction operator has eigenvalues $2(t+1),t,0$ in this order and the second has eigenvalues $2(t+1)(t+2),0,0$. Without the quadratic slot take $P_t=I$.

For every candidate $j$,
$$
            P_t\,\operatorname{im}(E_{j0}^{q})
                          \subseteq \operatorname{im}(E_{j0}^{q-2}).   \tag{10}
$$
In fact $[E_{0A},E_{j0}]=-E_{jA}$ commutes with both operands. Commuting the at most two $E_{0A}$'s across the power of $E_{j0}$ leaves at least $q-2$ copies on the left, and $E_{A0}$ commutes with $E_{j0}$. The inclusion is in the full labelled product, with the quadratic position now a spectator. All operators preserve the letter type.

Apply F, equation (7), at power $q-2$. The first-row allowance there is $R-(q-2)<q-2$, and $(R-1)/(q-3)\le2$ by (9). Its numerical test holds since $3(L/16+L/16)+4\cdot5L<32L\le M$. The right sides in (10) for different candidates are therefore independent on type $\mu$.

Finally, the individual maps are injective. For the quotient, apply MP, Section 4.2, one letter at a time, using $t=M-R>5L+4$. Composition is legitimate since $E_{j0}$ commutes with the incoming operator $E_{A0}$ defining the quotient. Without a quadratic slot use the ordinary strings. This proves the lemma. $\square$

In using this lemma we always test labelled placements before averaging with equal old positions. At a fixed new degree, equal old factors are already symmetric. Averaging adds the placements of the new position with equal nonzero weights. Thus independence over the labels also proves injectivity after averaging, even if the degree was present already.

## 5. The boundary at the largest allowed degree

Take the inputs (8) with $\ell>U$ and no quadratic position, bounded by (5). Separate one occurrence of $V_*+1$ by polarization and raise it to $V_*+2$ using one donor letter. This is injective by the strings, and it leaves a level above (7). The remaining donor degree is $i-1$.

We use two new high positions. Put
$$
 \ell'=\ell+1,\quad t=N-\ell',\quad r=i-t,\quad
       r_1=\lfloor(r-1)/4\rfloor,\qquad r_2=r-1-r_1.
$$
Choose $\epsilon=0$ unless $k+r_1=r_2$, in which case choose $\epsilon=1$. Then $\epsilon\le k$ since $r_2>r_1$. Take
$$
                 x=k+r_1-\epsilon,\qquad y=r_2+\epsilon.
$$
These are distinct, $c<x,y<5L$ and $y<r$. Indeed $r>U-D_0$, $k\le J$ and $r\le J+1+D_0$. Polarize $V_k$ into $V_{k-\epsilon}V_\epsilon$ and use
$$
 V_{i-1} V_{k-\epsilon}\longrightarrow V_{i-1-r_1} V_x,\qquad
 V_{i-1-r_1} V_\epsilon\longrightarrow V_t V_y.
$$
Apply the transfers with powers $r_1,r_2$, then average the new positions with any equal old ones. The output is available by (6), with no quadratic and $\ell'\le J+1$.

At a fixed output profile, including the number $t$ of linear sites, both powers are fixed. Test first the second transfer at every possible $y$, together with the projections of the ordinary images from Section 3.2 to this profile. The ordinary images lie in the spaces for power $r_2$ at positions of degree at least $r$, since $E_{j0}^{r}=E_{j0}^{r_2} E_{j0}^{r-r_2}$. These labels are disjoint from the new $y$ labels. The lemma applies with $R=H+r$ and $q=r_2$. After undoing the second transfer at a specified $y$, the factor of degree $\epsilon=y-r_2$ is common. Test the first transfer across $x$ with $R=H+1+r_1$ and $q=r_1$.

For both tests $R\le J+1+2D_0<L/16$, the count of candidates is at most $P\le L/20$, and the powers exceed eight. Since $H\le B/2$, $r>15B$ and $r_2\ge3(r-1)/4$, both ratios in (9) are at most $3/2$.

The degrees $x,y$ recover $k=x+y-r+1$. Remove one occurrence of each. There is then a unique $V_*+2$ to lower by one. This recovers the old list and all the input data, even if a new position coincided with that particular degree. Thus the assignments of this section are jointly injective modulo the projected ordinary images and avoid (7).

## 6. Reserving one quadratic position

It remains to treat (5) with $\ell\le U$. By (4) either $k\ge512U$ or a largest old level $v$ exceeds $V_*$. In fact if $k<512U$ then $j=k+\ell\le513U<J$. We give a version of the cubic insertion of MP, Section 3, which always has one quadratic slot in its output.

### 6.1. Creating the position

Use $v=k$ in the first case ($k\ge512U$). In the second case separate a largest old level $v$ by polarization. In both cases $v<i$, with $v>H+2$. On type $\mu$ we have an equivariant injection
$$
                   V_i V_v \longrightarrow T_{i,1} V_{v-2}             \tag{11}
$$
with all other factors unchanged. Indeed every two-row constituent $(i+v-s,s)$ of this pair that can occur has $s\ge v-H$ by containment in $\mu$, so $s\ge2$. Also $s\le v<i$. Therefore it interlaces $(i,2)$ and occurs with multiplicity one in $S_{(i,2)}V_{v-2}$ by horizontal Pieri. This proves (11) using the multiplicity-free decomposition of the original pair. This step uses the first-row allowance only on the common type. No assertion about the whole product in (11) is needed.

Let $\widetilde\omega$ be $\omega$ in the first case, and $\omega$ with the chosen $v$ removed in the second. Choose
$$
                  i-4U\le u\le i-2U,\qquad
                             u\notin\widetilde\omega .
$$
Increase by one every level of $\widetilde\omega$ below $u$ using the distinguished factor of degree $i$. Write $b_0$ for their number and $\omega'$ for the resulting list. The projected transfers are injective by MP, Section 4.2, since $b_0\le U$ and each receiver starts below $i-2U$. They commute, move equal levels together and keep different levels distinct. The old positions now have degrees in $[3,i-1]$, and the distinguished degree is $i-b_0$.

Choose an integer $64U\le p\le96U$. Insert $p$ cubic positions from $V_{v-2}$ by [Veronese transfers](../veronese-transfer/Comparison.md), Theorem 1. These cubics join the ones in $\omega'$. This is injective, since the remaining degree $v-2-3p$ is at least $224U-2$, exceeding the number of old cubic positions. Then proceed as follows.

* In the first case use $k'=k-2-3p$.
* In the second case transfer $\sigma=\lfloor p/8\rfloor$ more letters from the remaining factor into $V_k$, obtaining $k'=k+\sigma$. Keep $y=v-2-3p-\sigma$ separate. Since $y\ge724U-1>k$, the strings give injectivity. Exclude the at most $U$ choices of $p$ with $y$ already in $\omega'$, using strict decrease of $y$.

In both cases $k'\ge0.12p$. The quadratic in (11) is kept throughout. All transfers from slot zero act in its harmonic quotient.

### 6.2. Completing the assignment

Set
$$
 \ell'=\ell+p+2,\quad t=N-\ell',\quad r=i-t,\quad
 r'=r-b_0,\quad r_1=\lfloor r'/4\rfloor,\quad r_2=r'-r_1 .
$$
The extra two in $\ell'$ account for a net gain of one when replacing the donor by two high positions, and for the quadratic. The separated old position in the second case is restored at $y$. Here $\ell'\le98U<J$, and
$$
            p-B/2<r'\le p+U+2+B/2,\qquad 0.99p\le r'\le1.03p .
$$
Choose an integer $0.80r'\le z'\le0.83r'$ and put $x=r'+k'-z'$, excluding $x=z'$. Then
$$
          c<r_1\le x<5L,\qquad c<r_2\le z'<r .
$$
Indeed $x\ge0.17r'+0.12p>r'/4$ and $x\le0.2r'+k'$ with $k'<4L$. Both degrees lie below $u$.

Polarize $V_{k'}$ into $V_{x-r_1}V_{z'-r_2}$, then use the following two projected transfers and average each new slot with any equal old ones.
$$
 \begin{aligned}
      T_{i-b_0,1} V_{x-r_1}&\longrightarrow T_{i-b_0-r_1,1} V_x,\\
      T_{i-b_0-r_1,1} V_{z'-r_2}&\longrightarrow T_{t,1} V_{z'}.
 \end{aligned}
$$
The total letters transferred are $r_1+r_2=r'$, as required. There is exactly one quadratic, so the resulting full profile space is available in (6) and is disjoint from (7) and Section 5.

### 6.3. Independence and counting

Fix an output profile, $u,p$, and the first case or the second with $y$ specified. Then $b_0$ is known. Remove $y$ in the second case and the quadratic in both. The number of remaining nonlinear positions of degree at most $u$, minus $p+2$, is $b_0$. Thus both orders $r_1,r_2$ are common in the group.

As in Section 5, undo the second transfer first. Apply the lemma with $R=H+r$ and $q=r_2$ across the possible $z'$ and the ordinary candidates at this output profile. For the latter take the projection to this one-quadratic profile. The derivative equation makes each projected ordinary vector harmonic. In the full labelled product it is a sum of images of transfers of power $r$ to levels at least $r$. Only the sum needs to be harmonic. We can take its class in the quotient term by term. On passing to the quotient, these still factor through power $r_2$, since transfer in a different direction commutes with the operator defining the quotient. These levels are separate from every $z'<r$. With $z'$ fixed undo the first transfer across the choices of $x$, now with $R=H+b_0+r_1$ and $q=r_1$. The factor of degree $z'-r_2$ is common.

In both tests $R\le100U<L/16$, $m\le P\le L/20$, $q\ge8$. We have $R/(q-1)\le3/2$ since $H+b_0\le2U$, $r'>63U$ and $r_2\ge3r'/4$. Thus (9) applies. Once $x,z'$ are known, $k'=x+z'-r'$ gives $k$ in either case. Remove the two new levels, the quadratic, $y$ if present, and $p$ cubic positions. Reduce all levels through $u$ by one. In the second case restore $v=y+2+3p+\sigma$. This gives the entire initial profile. Hence all the maps within this group are jointly injective modulo the projected ordinary images.

There are at least $U$ choices of $u$, at least $31U$ choices of $p$ for each, and at least $0.03r'-2\ge1.8U$ choices of $z'$. In reverse there are at most $2U+1$ choices of $u$, at most $U$ choices of $p$ since $1\le\ell\le U$ and $\ell'=\ell+p+2$, and at most $U+2$ choices of the case with any required $y$. Indeed the output has at most $U+1$ high levels with multiplicity. Thus
$$
                   31\cdot 1.8 U^3>(2U+1)U(U+2).
$$
Sum the source dimensions over all assignments and bound each group by the corresponding profile dimension modulo the ordinary projection. The inequality gives the required capacity, even with arbitrary overlap across groups.

## 7. Summing the comparison

For clarity, in a fixed grade consider the image of all ordinary maps of Section 3.2. At every profile used in Sections 5–6 choose a complement of its projection in the full available space (6). The direct sum of these complements meets the ordinary image trivially by projection onto each profile. Thus their dimensions can be added even when an ordinary vector has several profile components. At the same grade the profiles (7) are separate from this sum and from the ordinary images. The leading-coefficient lifts can have corrections at higher counts, which do not change this calculation on the grades.

Consequently the same-step costs in Sections 3.2, 5 and 6 together with the opposite-step cost in Section 3.1 fit in each gain's region of at most $L$ nonlinear positions. The opposite steps are paired by $j_0\mapsto G-1-j_0$, so each such allocation is used only once over the path. The larger-count region covered the other inputs in Section 2.2. This proves
$$
          \sum C_{n,i}\le\sum K_{n,i},\qquad
          f(a,b)=f(a,a+G)\le f(a+G,a)\le f(b,a).
$$
The endpoints are the multiplicities of the specified partition, proving the result. $\square$
