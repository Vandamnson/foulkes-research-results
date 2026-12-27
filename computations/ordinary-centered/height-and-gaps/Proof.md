# A quadratic tail bound with growing height defect and gap

Research draft, 27 December 2026. Byline left blank for review. Work in characteristic zero, extending scalars to $\mathbb C$. This argument and the results used from the earlier drafts await independent mathematical review. There is no formal verification.

## 1. Statements

For $b\ge a\ge2$ and $\lambda\vdash ab$ put
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
 h=\ell(\lambda),\qquad
 \mu=(\lambda_2,\lambda_3,\ldots),\quad m=\lambda_2,\quad d=|\mu|.
 \end{gathered}
$$
Missing parts are zero. We can assume $b>a$, $h\le a$ and $m>a$. The diagonal gives equality, $h>a$ gives zero source by Pieri, and we recall the argument for $m\le a$ in Section 2. Define
$$
             G=\min(b,m)-a,\qquad J=a-h,\qquad Z=G+J .
$$

**Theorem 1.** Put $c=\lfloor a/4\rfloor$ and
$$
 P=\max\{k\ge0:k(c+1)\le\mu_1+\cdots+\mu_k\}.
$$
The ordinary Foulkes comparison $S\le T$ holds under the following two conditions.
$$
                  \boxed{\qquad 64P\le a,\qquad 144 Z^2\le a .\qquad}       \tag{1}
$$
In particular it suffices that
$$
                  \boxed{\qquad 256d\le a^2,\qquad 144Z^2\le a .\qquad}      \tag{2}
$$
Indeed $P\le d/(c+1)$. In (1) and (2) we obtain a factor of at least $6/5$ in the comparison of increments below.

**Theorem 2.** A second sufficient condition is
$$
   64P\le a,\qquad
   1440(Z+2)\big(G+\lceil\log_2(J+1)\rceil\big)\le a .                       \tag{3}
$$
For bounded $G$ this allows a height defect of order $a/\log a$. There is no limit argument in either bound.

For example, at
$$
              a=2304n^2,\qquad b=a+2n,\qquad h=a-2n
$$
we obtain $T>S>0$ in a family with a quadratic second row. A source vector has $4n^2$ sites simultaneously at the cap. See Section 8.

The [equal-degree transfer](../degree-shift/Comparison.md) has the area condition $16\max(J+1,G)d\le h^2$. The [trace test](../pair-trace/Comparison.md) controls many possible pairs together using a sum of squares of row lengths. In (2) a fixed positive fraction of the area is allowed below the first row even when $G$ and $J$ both grow like $\sqrt a$, with no further condition on the distribution of that area. These statements concern ordinary multiplicities. The unrestricted conjecture remains open.

### Idea

Call one vector argument a site. In the cap increment, one site of degree $i>a$ is distinguished. Leave every other large degree in place except for compressing the range of possible levels by deleting $i-a$ empty levels. Equal degrees move together. The letters freed by these changes can fill several new sites.

There can be too many ways of undoing the deletions. Part of the distinguished site's degree is therefore used to insert translation invariants on pairs of low sites. Their leading degrees can be chosen in many ways. These degrees may already occur. The [Veronese transfer decomposition](../veronese-transfer/Comparison.md) identifies which old factors can be confused with the inserted factors. Each such old factor can be included in the distinguished symmetric power before the transfer, reducing the possible number of rows by one. This gives a bound by the height defect even when a large number of low sites have the same degree.

## 2. Two increments and their grades

Keep $\mu$ fixed and use
$$
 \begin{aligned}
 f(n,t)&=[s_{(nt-d,\mu)}]h_n[h_t],\\
 K_i&=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
 \end{aligned}
$$
Use zero for an invalid label. We have $T-S=\sum_{a<i\le b}(K_i-C_i)$.

Write $V_r=\operatorname{Sym}^r V$ on a space of letters $V$ of dimension at least $\ell(\mu)$, and $[U]_\nu$ for the multiplicity of type $\nu$ in $U$. A multiset $\alpha$ of degrees has length $\ell(\alpha)$, sum $|\alpha|$ and multiplicities $n_t(\alpha)$. Put
$$
 W_\alpha=\bigotimes_t\operatorname{Sym}^{n_t(\alpha)} V_t .
$$
Juxtaposition of modules means tensor product. A factor $W_\alpha$ can always be included in the ordered product. Thus by Pieri the sum of any $k$ selected degrees in a contribution to $\mu$ is at most $\sum_{l\le k}\mu_l$, by multiplying these factors first.

Use one generator $[f]$, linear in the one-site polynomial $f$, in a symmetric algebra. Put
$$
 P_{n,t}=\operatorname{Sym}^n\Big(\bigoplus_{r=0}^t V_r\Big),\qquad
 Q_{n,t}=\operatorname{Sym}^n\Big(\bigoplus_{r=1}^t V_r\Big).
$$
The operators $D_j$ differentiate inside brackets in the $j$th letter, by the product rule. In $Q$ put $[1]=0$. Write $H^0$ for the joint kernel and $L_{n,t}=H^0(Q_{n,t})$.

We use the [first-letter and lifting formulas, Sections 3 and 3.1](../degree-shift/Comparison.md#3-what-the-increments-count). We recall their content to specify precisely which multiplicities are used. Homogenizing each site to degree $t$ with an initial letter identifies $f(n,t)$ with $[H^0(P_{n,t})]_\mu$, since the raisings into the initial letter become the $D_j$. Both increments are nonnegative by multiplication by $[1]$ and inclusion at the higher cap. Pieri excludes degrees above $m$, giving $C_i=0$ for $i>m$ and the comparison for $m\le a$.

If $d+m\le ac$ and $a<i\le\min(b,m)$, the formulas are
$$
 \begin{aligned}
 C_i&\le\sum_{q,\alpha}[V_i W_\alpha L_{q,c}]_\mu ,
       & 1+q+\ell(\alpha)\le a,\qquad &c<v\le i\quad(v\in\alpha),\\
 K_i&=\sum_\beta[W_\beta L_{i-\ell(\beta),c}]_\mu ,
       & \ell(\beta)\le i,\qquad &c<v\le a\quad(v\in\beta).
 \end{aligned}                                                               \tag{4}
$$
For the upper bound take the coefficient of degree $i$ in the last site. Its kernel is the previous cap space by symmetry, and the coefficients are invariant under translating the other sites. Filter the other sites first by the number occupied and then by the sum of the degrees above $c$, using increasing bounds. In the associated grades the only remaining derivatives are on the low positive sites.

For the equality, initial-letter Weyl alternation uses $\prod_j(1-X_j)$ on the letter character of $Q_{i,a}$. Split this character by the multiset $\beta$ above $c$. At $n=i-\ell(\beta)$ every residual type $\eta$ needed after alternation satisfies
$$
                 |\eta|+\eta_1\le d+m-|\beta|\le(n-1)c .
$$
Here $|\beta|\le d$ forces $n\ge1$. In this range alternation on $Q_{n,c}$ gives $L_{n,c}$ by the cited lifting formula. Equivalently it is the difference of the two invariant spaces for $P_{n,c}$ and $P_{n-1,c}$, since invariants lift across the quotient by $[1]$. We also use $\ell(\eta)\le q-1$ in $L_{q,c}$ for $q\ge2$, by including into a sufficiently large cap and applying the same formula and Pieri.

**Low degrees.** Order the multisets of $q$ low positive degrees lexicographically by counts from $c$ down to one. Use the induced filtration on $L_{q,c}$, with grade $L_{q,c}(\omega)\subset W_\omega$ given by the leading coefficient at $\omega$. The order is preserved by adding the same multiset to two different lists. Formula (4) can be summed over these grades on both sides. We may lift each input grade equivariantly to the filtered space by complete reducibility.

For a positive input grade put
$$
 r=\ell(\alpha),\qquad j=1+r+q,\qquad z=i-j,\qquad k=n_1(\omega).
$$
For now take $a\ge400$, $h\ge63a/64$, $P\le a/64$. These hypotheses imply $d+m\le ac$. Indeed $P\ge1$, and the first failed prefix gives
$$
 d+m\le 2m+(a-2)\left(c+1-\frac{m-c-1}{P}\right)\le ac
$$
by bounding the average after the first row of $\mu$ by the average of its next $P$ rows. For the last inequality use $(a-2)/P\ge 8$ and $m\ge a+1$. In particular
$$
        r+1\le P,\qquad h\le j\le a,\qquad k\le j-h+2 .                   \tag{5}
$$
First $j\ge h-1$ by the number of factors, so $q\ge h-1-P\ge2$. The length bound on $L_{q,c}$ gives $j\ge h$. Finally all $k$ linear brackets form a single $V_k$ in $W_\omega$, so $h-1\le j-k+1$. On the output side every positive grade has $\ell(\beta)\le P$.

## 3. Inserting low degrees

We record the transfer fact that will distinguish insertions inside a *single* output grade. Use a separate donor in letters $u$. For $t\ge1$ let
$$
 A_t=\sum_{|\alpha|=t}\frac{t!}{\alpha!}[X^\alpha]\partial_u^\alpha,
             \qquad Z_t=A_t/t .
$$
These commute and are equivariant. The operator $Z_t$ spends $t$ donor letters to insert one bracket of degree $t$, symmetrizing with the existing ones.

**Transfer decomposition.** Fix a set of allowed degrees, including degree one, and a total degree $D$ for the donor and those brackets. Put $E_\theta=V_{D-|\theta|}W_\theta$. Take an integer $p_0$ and use donor degrees at least $p_0$ throughout. There are modules $B_\gamma$ of length at most $1+\ell(\gamma)$ and choices of embeddings $s_\gamma:B_\gamma\to E_\gamma$ such that
$$
        Z^{\theta-\gamma}s_\gamma(B_\gamma),\qquad
        \gamma\subseteq\theta,\quad\ell(\gamma)\le p_0                          \tag{6}
$$
are independent in $E_\theta$. Each displayed map is injective. The sum exhausts $E_\theta$ if $\ell(\theta)\le p_0$. Here the exponent on $Z$ means the product indexed by a multiset difference. Inserting another multiset carries each summand identically to the corresponding labeled summand.

This is [the Veronese decomposition, Sections 2 and 3](../veronese-transfer/Comparison.md#2-a-scalar-matrix-controls-the-vector-maps), in the form used in its proof. For clarity, in the dual on projective space the evaluation of forms of degree $t$ has kernel bundle $M_t$. Filter a product by the number of factors in these kernels. At $\gamma$ the bundle of the graded piece is
$$
      \left(\bigotimes_t \operatorname{Sym}^{n_t(\gamma)} M_t\right)
                         (D-|\gamma|).
$$
Its sections dualize to $B_\gamma$. Sections of this piece lift when the donor degree is at least $\ell(\gamma)$, by generation in twist $\ell(\gamma)$ proved in the cited argument. At the profile $\gamma$ itself choose a right inverse of the dual quotient equivariantly. The $Z_t$ transpose to removing one factor by evaluation, up to nonzero constants. Thus (6) pairs with exactly the indicated component at its filtration level and kills all deeper levels. This proves independence and the stated exhaustiveness. Commutation gives compatibility. The length estimate follows by inclusion in $E_\gamma$ and Pieri. We only use (6) in the ambient bracket spaces. No choice of splitting is assumed to commute with translations.

For odd $v\ge3$ put
$$
 F_v=\sum_{l=0}^{v-1}(-1)^l\binom{v-1}{l} Z_{v-l} Z_{l+1}.
$$
Its leading profile is $(v,1)$ with coefficient two. Indeed it is the image of $(y_1-y_2)^{v-1}$ by replacing $y_1^s y_2^t$ by $Z_{s+1}Z_{t+1}$. The multi-index formula gives
$$
 [D_j,Z_t]=(t-1)Z_{t-1}\partial_{u_j}\quad(t>1),\qquad [D_j,Z_1]=0 .
$$
Consequently $F_v$ preserves the translation equations by simultaneous differentiation in the two $y$ variables. Products of the $F_v$ and $Z_1$ do so as well.

Fix an integer $s\ge0$ and a nonnegative integer $e$. For $s>0$ divide the odd integers from $3$ through $\lfloor a/(16s)\rfloor$ into five disjoint groups whose sizes differ by at most one, in their natural order. Let $N_s$ be the minimum group size and require $N_s\ge1$. All levels are at most $c$. Choose the first group $\mathcal B$ with at most $q/5$ occurrences in $\omega$. For $s=0$ use one empty group. The active degrees are $\mathcal B\cup\{1\}$. If $\theta$ is the active part of $\omega$, (5) gives
$$
                   p=\ell(\theta)\le q/5+j-h+2\le\lfloor a/4\rfloor .
$$
For every multiset $\tau$ of $s$ elements of $\mathcal B$, let
$$
       B=\sum_{v\in\tau}(v-1)\le a/16,\qquad
       \mathcal A= Z_1^e\prod_{v\in\tau}F_v .
$$
The letter cost is $B+2s+e$ and the site gain is $2s+e$. With $x>a/4$ the map
$$
     V_{x+B+2s+e} L_{q,c}(\omega)
       \longrightarrow
     V_x L_{q+2s+e,c}(\omega'),\qquad
          \omega'=\omega\cup\tau\cup(1^{s+e}),                                \tag{7}
$$
obtained by lifting, applying $\mathcal A$ and reading the indicated highest profile, is injective. In fact the leading operator is $2^s Z_1^{s+e}\prod_{v\in\tau}Z_v$. Apply (6) with $p_0=\lfloor a/4\rfloor$ on the active degrees and donor, leaving the others alone. The input decomposes fully there and every summand injects. Terms from any smaller input profile, or from a nonleading term of an $F_v$, give strictly smaller profiles. This proves (7) even when the leading coefficients of the kernel are a proper subspace of $W_\omega$.

### 3.1. How many choices can meet?

We will polarize the distinguished $V_i$ of (4) into the donor of (7) and **one** additional symmetric power. The latter factor and $W_\alpha$ will be changed independently of the donor and the low brackets. For type $\mu$, a label $\gamma$ in (6) supporting this input must satisfy
$$
 h-1\le 1+\ell(\gamma)+(q-p)+1+r,\qquad
                   p-\ell(\gamma)\le j-h+2 .                                 \tag{8}
$$
Indeed the factor outside the low brackets and their donor has length at most $1+r$ before the independent changes. Equivariant projection onto a label commutes with those changes. This is the only place we need to bound the length *before* splitting that factor further.

Fix $x$, the output low profile, $j,e,s$ and the group. In the active part $\theta'$ of $\omega'$ the difference $\theta'-\gamma$ for an image contains $\tau$ and $s+e$ added ones. Removing the latter leaves at most $s+j-h+2$ entries by (8). Thus any one label can be used by at most
$$
                        \binom{s+j-h+2}{s}                                   \tag{9}
$$
choices of $\tau$. The input low profile then follows by subtraction. The estimate counts submultisets by choosing positions, so repetitions present no problem.

We will apply this estimate even though the direct sum (6) is an ambient decomposition. If subspaces $U_l\subset U\subset\bigoplus_\gamma E_\gamma$ each use a set of coordinates and each coordinate is used at most $D$ times, then $\sum_l\dim U_l\le D\dim U$. Complete the ambient direct sum if necessary and take coordinate bases. Choose $\dim U$ scalar coordinates that give an injection on $U$. Count how many of those can be used by each $U_l$. This proves the assertion on highest spaces without requiring $U$ to be a sum of whole coordinates.

## 4. Compressing the upper levels

For fixed $i$ put
$$
 g=i-a,\quad T_0=\lfloor4a/5\rfloor,\quad H=i-T_0,\quad
 U=\max\left\{u\ge0:i+u(T_0+1)\le\sum_{k=1}^{u+1}\mu_k\right\}.
$$
There are at most $U\le P-1$ entries of $\alpha$ above $T_0$, by Pieri. Choose any $g$ levels in $(T_0,i]$ absent from $\alpha$. Delete these levels in increasing order, numbering the remaining levels consecutively starting at $T_0+1$. Equivalently an entry $v>T_0$ decreases by the number of deletions below it. This maps $\alpha$ to $\alpha'$ with upper bound $a$, without joining any distinct degrees. Put
$$
 \Delta=|\alpha|-|\alpha'|\le gU,\qquad
 l=1+\left\lfloor\frac{5\Delta}{2a}+\frac12\right\rfloor,\qquad
 l_* = 1+\left\lfloor\frac{5gU}{2a}+\frac12\right\rfloor .                      \tag{10}
$$
Assume $l_*\le a/64$. We have $l\le g$ since $U\le a/64$ and the case $g=1$ gives $l=1$. For each $j,l$ choose any $s$ allowed in Section 3 with $2s+l\le z=i-j$, and put
$$
                       e=z-l-2s .
$$
Here $s=0$ is always an option. Make the choice before seeing $\omega$, the group or $\tau$.

For each $\tau$ in (7), choose ordered integers $x,y_1,\ldots,y_l$, all distinct, absent from $\alpha'$ and in $(a/4,3a/4]$, with
$$
                      x+\sum_{k=1}^l y_k=j+l-B+\Delta .                       \tag{11}
$$
Use the output $\beta=\alpha'\cup\{x,y_1,\ldots,y_l\}$. Its low count $i-\ell(\beta)=q+2s+e$ agrees with (7).

**Number of choices.** Write $D_1=a/4$ and $D_l=a/16$ for $l>1$. There are at least $D_l^l$ choices of the ordered list. For $l=1$ its sum lies between $(63/64-1/16)a+1$ and $6a/5+1$. Thus at least $3a/10-2$ ordered choices fit the interval before forbidding the entries of $\alpha'$ and equality. Subtract at most $2P+1$ and use $a\ge400$.

In general let $A$ be the mean in (11). We have
$$
                     7a/20\le A\le 31a/50 .
$$
Indeed $|\Delta-2a(l-1)/5|\le a/5$, $63a/64\le j\le a$, $B\le a/16$, and $l\le a/64$. Choose the first $l$ entries successively so each partial sum differs from the corresponding multiple of $A$ by at most $a/20$. Each step allows a real interval of length $a/10$ within the required range. Fix the final entry by the sum. At the penultimate choice forbid entries that spoil distinctness or avoidance for either of the last two entries, including their equality. There are at most $2(r+l)+1$ exclusions at a step.

First use $r+l\le a/32$ in this count. This leaves at least $\lfloor a/10\rfloor-2(r+l)-1>0$ choices at every step. The injection in Section 4.1 for one such list proves that its output has positive multiplicity. Hence $r+l+1\le P$ by Pieri. This depends only on the counts. Repeating the count gives at least $\lfloor a/10\rfloor-2P-1\ge a/16$ choices at each step, as claimed.

### 4.1. The actual injection

Polarize $V_i$ into $V_{x+B+2s+e}$ and $V_R$, with
$$
                 R=j+l-B-x=\sum_k y_k-\Delta>0 .
$$
The positivity uses $j\ge63a/64$, $B\le a/16$ and $x\le3a/4$. Apply (7) to the first factor and low grades. It remains to embed
$$
                        V_R W_\alpha\ \longrightarrow\
                   V_{y_1}\cdots V_{y_l}W_{\alpha'}.                            \tag{12}
$$

Each unit decrease in a degree of multiplicity $b'$ is handled as a block of $b'$ letters, one from each of those equal sites, going into a common receiver. The blocks total $\Delta$ and have size at most $U$. Form a list of these blocks preceded by $R$ single letters from the separate symmetric power. In order, fill receivers to capacity $T_0$, starting a new one if the next block does not fit. Every closed receiver has more than $T_0-U$ letters, hence at least $3a/4$. The process needs at most $l$ receivers since the total is $\sum y_k$ and every $y_k\le3a/4$. Append empty receivers if necessary.

First polarize the initial $V_R$ according to this allocation, an injection by multiplication back. Then operate on ordered slots. The transfer of one letter from degree $p$ to a receiver of degree $q$ is injective for $p>q$, by the weight strings for the two-position $\mathfrak{sl}_2$. Each affected donor ends strictly above $T_0$, while the receiving degrees never exceed $T_0$. Within a block the operators commute and their product is unchanged by permuting its donors. Thus the maps restrict to the required symmetric powers, and the shifted groups retain distinct degrees. This explains why a block was kept intact.

The receiving degrees dominate the list of $y_k$ after sorting. Until the last nonempty receiver each filled position has at least $3a/4$, and the remaining prefix sums then equal the total. Transfer between receivers to reach the prescribed degrees, using the same injectivity. Indeed a dominating integer list can be balanced to the other by moving single units from larger to smaller entries, choosing a first excess and a subsequent deficit and resorting. This proves (12). All $x,y_k$ are distinct and separate from the shifted groups. The maps on the two groups of factors commute, since after polarization their variables are separate. This gives an injection from the input multiplicity space to the output grade of (4) at $\beta,\omega'$.

## 5. A finite test

Continue to assume $a\ge400$, $h\ge63a/64$, $P\le a/64$ and $l_*\le a/64$. For the chosen $s=s(j,l)$ define
$$
 R_{j,l}=
 \begin{cases}
 1,&s=0,\\
 \displaystyle 5\,\frac{\binom{s+j-h+2}{s}}{\binom{N_s+s-1}{s}},&s>0.
 \end{cases}
$$
We claim the following bound, in which the parameters $U,H,g,l_*$ depend on $i$.
$$
 \boxed{\quad C_i\le
 \frac{\binom H g}{\binom{H-U}g}
       \max_{1\le l\le l_*}
        \left[\left(\frac P{D_l}\right)^l
                     \sum_{j=h}^a R_{j,l}\right] K_i .\quad}                     \tag{13}
$$

To prove it, sum the dimensions sent along all choices of deletions, $\tau$ and ordered labels. At a fixed input there are at least $\binom{H-U}g$ deletions. For each deletion and its $l$, divide each outgoing dimension by $D_l^l$ and by $\binom{N_s+s-1}s$ for positive $s$ (use one at $s=0$). At least the whole input dimension is sent for each deletion. The left side of (4) therefore costs at most the resulting sum divided by $\binom{H-U}g$.

Conversely fix an output grade and a deletion set. All entries above $T_0$ in $\beta$ came from the compression, so they recover the old entries there, with their multiplicities. Thus $\Delta$ and $l$ are known *before* choosing any new labels. Fix $j$, and hence $s,e$. For $x,y_1,\ldots,y_{l-1}$ there are at most $P^l$ choices from the output. In particular $x$ is now a known, separate factor. At fixed group the active part of the output low profile is also known. Use (6) with this donor and these brackets, taking all other factors as spectators. For each of its coordinates, (9) bounds the possible multisets $\tau$.

For each such $\tau$, (11) gives $y_l$ uniquely. Removing the labels recovers $\alpha'$, hence $\alpha$ and $q$. Subtract the inserted low degrees to recover $\omega$. We use one fixed rule for every polarization and the packing of blocks. There is no further choice of an input or of an ordered list. By the subspace count following (9), the sum of the image dimensions at this group is bounded by (9) times the actual output dimension. Allow five groups for $s>0$ and just one otherwise. Multiplying by the preceding normalization gives exactly $(P/D_l)^l R_{j,l}$ times the output dimension at this $j$. Sum in $j$. There are at most $\binom H g$ deletion sets, each with just one value of $l$. This proves (13).

## 6. Square-root range

Suppose (1). Then $a\ge144$. For $144\le a<400$ we have $Z=1$, $h=a$, $G=1$. Here (4) and (5) hold by the same argument. We can use (13) directly with $g=l=z=1$, $s=e=0$. In detail $\Delta\le U\le a/64$, so $x+y_1=a+1+\Delta$. At least $a/2-2-\Delta-2P-1\ge a/4$ choices are available, by the interval of (11). The injection, with one receiver, and the inverse count in Section 5 still apply. The ratio in (13) is at most $(64/59)/16<5/6$.

Let now $a\ge400$. We have $Z\le\sqrt a/12\le a/64$, so $h\ge63a/64$ and $l_*\le g\le a/64$. The two elementary estimates are
$$
 \frac{\binom H g}{\binom{H-U}g}\le(64/59)^g,\qquad
                      (P/D_l)^l\le 1/16 .                                     \tag{14}
$$
For the first, each numerator factor exceeds $a/5$ and loses at most $a/64$ in the denominator. The second follows from the stated $D_l$, using $l\ge2$ when $D_l=a/16$.

Choose $s=\lfloor(z-1)/3\rfloor$. This leaves room for $l$ since $l\le 3/2+5g/128\le(z+2)/3$ when $z\ge3$, and $l=1$ otherwise. If $s>0$ then $Z\ge4$ and
$$
 \frac as\ge 432 Z\ge1728,\qquad
 N_s=\left\lfloor\frac{\lfloor(\lfloor a/(16s)\rfloor-1)/2\rfloor}{5}
         \right\rfloor\ge\frac{a}{180s}.                                      \tag{15}
$$
Indeed $N_s=\lfloor(a/(16s)-1)/10\rfloor\ge a/(160s)-11/10$. Also
$$
              s(s+j-h+2)\le s(Z+1-2s)\le (Z+1)^2/8\le Z^2/5 .
$$
The quotient of binomials in $R_{j,l}$ is at most $((s+j-h+2)/N_s)^s$, hence at most $(36 Z^2/a)^s\le4^{-s}$.

For each $s$ there are at most three $j$'s, and $g\le z\le3s+3$. With $Q=(64/59)^3$ the coefficient of $K_i$ in (13) is at most
$$
              \frac{3Q}{16}\left(1+5\sum_{s\ge1}(Q/4)^s\right)
                    =\frac{3Q}{16}\left(1+\frac{5Q}{4-Q}\right)<\frac56 .      \tag{16}
$$
This proves $K_i\ge(6/5) C_i$ throughout, including the zero costs for $i>m$. In particular
$$
                         T-S\ge\frac15\big(S-f(a,a)\big)\ge0.                  \tag{17}
$$

## 7. A larger height defect

Under (3) let $M=G+\lceil\log_2(J+1)\rceil$. We have $a\ge400$, $Z\le a/1440$, and all the hypotheses of Section 5. Use
$$
                 s=\min\{\lfloor(z-1)/3\rfloor,M\}.
$$
Decreasing $s$ only increases $e$. At positive $s$, (15) holds since $a/s\ge1440(Z+2)$, and
$$
                       \frac{s+j-h+2}{N_s}
                  \le\frac{180M(Z+2)}a\le1/8 .
$$
Here $s+j\le i$. For $s<M$ the sum in (16) with $Q/8$ in place of $Q/4$ bounds the contribution, retaining the prefactor $3Q/16$. For $s=M$ the remaining contribution is at most
$$
       \frac5{16}(J+1)(64/59)^G8^{-M}
             \le\frac5{16}(8/59)^G .
$$
The sum of the two bounds is less than $5/6$. This proves (17) here as well. $\square$

## 8. Simultaneous attainment of the cap

Let $n\ge1$, $a=2304n^2$, $b=a+2n$, $h=a-2n$, $v=4n^2$ and
$$
                   m=v+v(b-v),\qquad \mu=(m,v^{h-2}) .
$$
Then $Z=4n$, $144 Z^2=a$, and $d=v(2a-1-v)\le a^2/256$. The first row is legal and $m>b$.

In $a$ vector arguments $z_j$ let $\Delta$ be the determinant on the first $h$ sites with rows given by the constant one and the first $h-1$ letters. Write $X$ for the first of those letters. Average the polynomial
$$
                   \Delta^{\,v}
        \prod_{l=1}^{v}\big(X(z_{2l-1})-X(z_{2l})\big)^{\,b-v}
$$
over the sites. The $2v$ selected sites fit inside the first $h$. This polynomial is translation invariant and highest of type $\mu$, by the determinant and the first letter. Its cap is at most $b$. Both powers are even, so the average is positive on generic real inputs.

Select one end of each pair, the sites $1,3,\ldots,2v-1$, and scale their vectors by separate parameters. The coefficient at degree $b$ in these $v$ parameters is positive on generic real inputs. In the determinant take the coefficient linear in every selected site, nonzero because at least one site is unselected. In each difference take the term from the selected site. Every averaged summand contributes nonnegatively to this coefficient, since it is the simultaneous top coefficient of a square with half the individual cap. Thus the average attains the cap on at least $v$ sites at once. It gives $C_b>0$, so (17) yields $T>S>0$.
