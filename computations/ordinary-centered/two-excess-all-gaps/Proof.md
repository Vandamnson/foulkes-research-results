# Two fresh high degrees in the complementary model

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

**Main conclusion (proposed).** For every odd $a\ge2^{85}$, every $b>a$ and every $\lambda\vdash ab$ with $\lambda_2=a+2$,
$$
         [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
For even $a\ge2^{85}$ the same conclusion holds if at least $10n^2+1$ of the $a-1$ parts $\lambda_2,\ldots,\lambda_a$, padded with zeros, are strictly below $a+2$, where $n=\lceil(1002a\log(2a))^{1/3}\rceil$. At the adjacent gap $b=a+1$ only $4n^2+1$ such parts are required. The [two-letter argument](Two-letters.md) proves the proposed comparison for **all even** $a\ge2^{120}$ without a restriction on the number of ties. The numerical onsets are very large. Sections 1 and 7 give separate finite criteria. The unrestricted comparison remains open here.

The argument passes to complementary diagrams. Sites of degree above a cutoff can be used separately because the translation equations on the lower degrees have zero positive cohomology at the required types. In that decomposition we can split one determinant into two new high degrees. At gap two a choice of two pairs also records the numbers of empty and singleton sites up to bounded ambiguity.

We use [the complemented site description](../one-over/Proof.md) (OE), [the low-degree Laplacian bound](../singleton-angles/Proof.md) (FA), [the exterior doubleton lemma](../tied-tail/Even.md) (TT), [degree shifts](../degree-shift/Comparison.md) (DS) and [the all-height bound](../all-height-excess/Proof.md) (AH).

## 1. A criterion at the adjacent gap

Let $a\ge2$, $b=a+1$, $\lambda\vdash ab$, $q=\lambda_2=a+2$, and $\ell(\lambda)\le a$. Put
$$
 \sigma=(q-\lambda_a,\ldots,q-\lambda_2),\quad
 \theta=(q,\sigma),\quad E=\#\{i\ge2:\lambda_i=q\},
 \quad A=|\theta|,\quad H=\ell(\sigma)=a-1-E.
$$
In particular $|\sigma|=a+\lambda_1-q$ and $\ell(\theta)=a-E$. Choose $2\le c<q$, and let
$$
 P=\left\lfloor\frac{|\sigma|}{c+1}\right\rfloor,\qquad
 D=c-P,\qquad
 K=\begin{cases}E+1,&q\ {\rm odd},\\ H-1,&q\ {\rm even}.\end{cases}
$$

**Proposed criterion.** The ordinary comparison holds if
$$
 (E+2)c\ge A+q,\qquad D>P,\qquad
 (D-P)(K+2-2c-2P)\ge D(P+1)(P+2).                    \tag{1}
$$
More generally the argument supplies all inputs in §3 with $j=0$ or $k\ge K'$ if $K'$ replaces $K$ in (1). Only profiles containing the full symbol are used for $j=0$. Only profiles with at least two high sites and no full symbol are used for $j>0$.

## 2. Exact splitting at the target

Here $g=1$ or $2$, $b=a+g$, and $\theta=(q^g,\sigma)$, so $\ell(\theta)=b-1-E$. Write $A=|\theta|$. By OE §§A–C the target multiplicity of $\lambda$ equals that of $\theta$ in the joint kernel on $b$ sites of minimum degree two, with derivatives projected to discard results at degrees below two. Site character is $\epsilon=\operatorname{sgn}^q$. The source has $\sigma$, $a$ sites, minimum degree $2-g$ and the same site character. The case of minimum zero uses the full derivative. Ordinary letters are used until the transposition in §4.

Write $M=\bigoplus_{i=0}^c S^i V$, $U=S^0 V\oplus S^1 V$, and use $F^v$ for $\operatorname{Sym}^v$ or $\Lambda^v$ according as $\epsilon$ is trivial or sign. Let $F_*^v$ have the opposite choice. For a high profile $\beta$ of degrees greater than $c$, set
$$
 W_\beta=\bigotimes_i F^{n_i(\beta)}(S^i V),\qquad
 L_v=H^0(F^v(M/U)).
$$
Here $n_i(\beta)$ counts occurrences, $H^\bullet$ uses the simultaneous derivative complex with exterior cochain letters, and $H^0$ means the joint kernel. Degrees $>q$ can be discarded on the target type by Pieri. Filtering by greatest sum of high degrees leaves the high factors inert in the associated graded. We claim the target multiplicity is exactly
$$
           \sum_{\beta} [W_\beta L_{b-\ell(\beta)}]_\theta          \tag{2}
$$
when $(E+2)c\ge A+q$. In particular the high profiles can be used independently.

Put $v=b-\ell(\beta)$ and consider a type $\eta$ needed on the low sites, including cochain letters. Then $\eta\subseteq\theta$ and $|\eta|=A-|\beta|$. For $p>0$ we show $H^p(F^v(M/U))_\eta=0$. The resolution of this quotient has terms at homological index $l=0,\ldots,v$
$$
              F_*^l U\otimes F^{v-l}M .
$$
The differential removes one factor from the first group and multiplies into the second. This is the ordinary Koszul resolution for symmetric powers and its exterior counterpart for exterior powers. To see exactness split $M=U\oplus U'$ as vector spaces. Each positive total $U$ degree has a contracting homotopy given by the reverse transfer divided by the total $U$ degree (the two transfers anticommute up to that degree). The degree-zero part is $F^v U'$. The maps commute with simultaneous derivatives because $U$ is derivative stable. The choice of splitting is immaterial.

It suffices by long exact sequences to kill $H^{p+l}$ on each term in type $\eta$. For $p+l>\ell(\theta)$ this follows from the exterior cochain letters by vertical Pieri. Otherwise
$$
 (v-l)c\ge(E+2-\ell(\beta))c
        \ge A+q-|\beta|=|\eta|+q .
$$
Filter the first tensor factor by its letter degree. Derivatives on that factor strictly decrease this degree, so for the associated graded it suffices to use full capped sites $F^{v-l}M$. The needed types $\xi$ on them satisfy $\xi\subseteq\eta$. The Laplacian estimate in FA §2.1 applies equally to either site character. Indeed the homogenized tensor product of $v-l$ copies of $S^c(\mathbb C\oplus V)$ has both character spaces as orthogonal summands commuting with all diagonal letter operators and adjoints. In cochain degree $i=p+l$ the stated lower bound is at least
$$
 i((v-l)c-|\xi|+i)-i(\xi_1-1)>0
$$
since $\xi_1\le q$. Equivalently one may take the usual Casimir bound on the entire tensor product before selecting the site character. The finite filtrations give the required vanishing. The same vanishing on every high profile in type $\theta$ gives (2) by successive long exact sequences. All complexes can be restricted to fixed total letter degree including cochains, so all filtrations are finite.

## 3. Source at gap one

Filter the source first by greatest sum of high degrees, then by least number $j$ of singletons in the low positions. The surviving derivative acts just on the other low degrees $2,\ldots,c$. Indeed forming a singleton strictly increases their count, and an existing singleton has zero projected derivative. The resulting upper bound is
$$
             \sum_{j,\alpha} [F^j V\, W_\alpha L_{k-\ell(\alpha)}]_\sigma,
              \qquad k=a-j,\quad \ell(\alpha)\le k .                \tag{3}
$$
A nonzero input has $\ell(\alpha)\le P$ and all degrees at most $q$. If $q$ is odd, the singleton factor is $\Lambda^j V$, so $j\le H$ by vertical Pieri and $k\ge E+1$. If $q$ is even, it is $S^j V$, so $H\le k+1$ by the $k$ other one-row factors. Thus $k\ge K$ in both cases.

## 4. Multiplication by doubletons

Use OE §C to evaluate on odd letters $B$ of dimension $q$. The prescribed labels become $\sigma'$ and $\theta'=\sigma'+(1^q)$. A site of degree $i$ is an exterior power $\Lambda^i B$, with symbol parity $i+q$. Multiplication in the symbols is supercommutative. In particular the full symbol $Z$ of size $q$ is polynomial, of weight $\det B$. A doubleton is annihilated by all projected low derivatives, which are signed derivations on the symbol algebra.

For $j=0$ multiply by $Z$ on the high profile, injectively since $Z$ is a polynomial variable. The resulting profile $\alpha\sqcup\{q\}$ determines $\alpha$.

For $j\ge1$ write $r=j-1$. Split off one marker letter by the coproduct into $B$ and the marker of degree $r$, an injection since multiplication back scales by $j$. On the remaining markers and the old doubletons use the following maps in doubleton degree $p$.
* At odd $q$ the marker is $S^r B$, and doubletons are exterior symbols. TT §1 gives the map
$$
 S^r B\otimes\Lambda^p(\Lambda^2 B)\longrightarrow
 \Lambda^r B^*\otimes\Lambda^{p+r}(\Lambda^2 B).
$$
This is injective since $p+r\le k+j-1=a-1\le q-1$.
* At even $q$ the marker is $\Lambda^r B$, and doubletons are polynomial symbols. Use
$$
 \Lambda^r B\otimes S^p(\Lambda^2 B)\longrightarrow
 \Lambda^r B^*\otimes S^{p+r}(\Lambda^2 B)
$$
given by the exterior power of the generic skew map $B\to B^*$ with its entries in $S(\Lambda^2 B)$. This skew map is invertible over the fraction field, since a nondegenerate skew form exists in even dimension. The original map is therefore injective.

In either case these are equivariant insertions of $r$ doubletons with coefficients in $\Lambda^r B^*$. They act by multiplication on the old doubleton algebra, with the other old sites as spectators. Injectivity can be checked after separating each old coefficient of the other symbols and each $p$. Intertwining with contractions, up to the common parity of the inserted product, holds on the whole low tensor without separating its coefficients. Thus they send the old low joint kernel into the new one. Tensor $\Lambda^r B^*$ with the determinant being added to get $\Lambda^{q-r}B$.

The remaining marker letter and this factor admit an equivariant inclusion
$$
             B\otimes\Lambda^{q-r}B
                 \ \hookrightarrow\ \Lambda^xB\otimes\Lambda^y B,
 \qquad x+y=q-r+1=k+4,\quad 1\le x,y\le q.                          \tag{4}
$$
By Pieri the possible constituents on the left are the one-column shape and $(2,1^{q-r-1})$, each once, and the right side contains each of them when nonzero. The one-column term vanishes at rank $q$ if $r=0$.

## 5. Separating high profiles

At fixed $(j,\alpha)$ with $j>0$ choose $1\le t\le D$ and put $u=q-t$. Exclude $u+1\in\alpha$. Lower every old high degree above $u$ by one, giving $\alpha'$, and write $\Delta$ for the number lowered. Choose $x,y>c$ as in (4). Put $X=x+\Delta$. Both $X$ and $y$ are at most $u$, since $x+y\le q+1$, $x,y>c$ and $\Delta+t\le P+D=c$. Require $X,y$ distinct and absent from $\alpha'$.

Use the separate factor of degree $x$ as receiver for one letter from each old symbol above $u$. These transfers are jointly injective, as in DS §4. In labelled exterior powers the two-slot operators are the matrix units on the site indices in the exterior algebra on $B$ tensored with the site space. Their $\mathfrak{sl}_2$ strings are injective from a larger to a smaller degree for one step. Each donor ends above $u$ and the receiver never exceeds $u$. The transfers commute and respect the equal-degree groups with their site character and exterior interchange signs. Equivalently perform the ordinary labelled symmetric transfers before transposition, where this follows directly by relabelling, then apply the exact operation of OE §C. Lowered and unchanged degrees do not merge by the exclusion at $u+1$.

Thus every permitted choice embeds the full input multiplicity into the target summand at
$$
               \beta=\alpha'\sqcup\{X,y\}.
$$
It has no full symbol, so these summands are disjoint from $j=0$. The low site count is correct since $k-\ell(\alpha)+r=a-1-\ell(\alpha)=b-\ell(\beta)$.

Each input has at least $D-P$ choices of cut. At each cut there are $k+3-2c$ positive choices for $x,y>c$ with the specified sum, losing at most $2P+1$ to collisions. Hence it has at least $(D-P)(k+2-2c-2P)$ edges. Each output has at most $D(P+1)(P+2)$ incoming edges. Indeed choosing $t$ and the ordered distinct values $X,y$ in $\beta$ recovers $\alpha'$ and $\Delta$ by the cut, then $\alpha,x$ and $k=x+y-4$. Also $\ell(\beta)\le P+2$.

Sum the multiplicity inequalities over all edges. Condition (1) gives the comparison of the two sums, without requiring independence between different inputs at one output. Adding the reserved profiles for $j=0$ proves the criterion. $\square$

## 6. Consequence of the centered bounds

Under AH at $s=2$, a remaining adjacent failure has
$$
              E>a/48500,\qquad |\sigma|<1002a\log(2a).
$$
Thus $(E+2)c\ge A+q$ holds for $c$ of order $(a\log(2a))^{2/3}$ for all sufficiently large $a$. For example let $n=\lceil(1002a\log(2a))^{1/3}\rceil$ and take $c=n^2$. Then $P\le n$, $D>P$ and the final inequality of (1) holds at $K\ge4n^2$ for $n\ge10$, since
$$
         (n^2-2n)(2n^2+2-2n)\ge n^2(n+1)(n+2).
$$
In particular all sufficiently large odd $a$ satisfy the adjacent comparison under the cited drafts. For even $a$ it remains here only to handle $H<4n^2+1$, i.e. at most $4n^2$ shorter rows than $q$ among the padded tail entries. The earlier tests on the original tail do not give this comparison just by applying them to $\sigma$, since the two complementary labels differ and the site symmetry and degree floors change.

## 7. Gap two

Now $b=a+2=q$ and $\lambda\vdash ab$ with $\lambda_2=q$. Keep $\ell(\lambda)\le a$ as in Section 1, since the source is zero otherwise by Pieri. Use §2 with $g=2$, $A=|\theta|=|\sigma|+2q$ and $\theta=(q,q,\sigma)$. Keep $P,D,c$ of §1 and the assumption $(E+2)c\ge A+q$. In the source at threshold zero, after filtering by high sum as in §3, first keep the greatest number of low sites of degree at least two, then the greatest number of singletons. The first choice discards the crossing $2\to1$ and the second discards $1\to0$, leaving precisely the low differential on degrees $2,\ldots,c$.

Thus the upper bound is
$$
 \sum_{j,z,\alpha}
       [F^z\mathbb C\,F^j V\, W_\alpha L_{k-\ell(\alpha)}]_\sigma,
       \qquad k=a-j-z.                                               \tag{5}
$$
Here $j$ counts singletons and $z$ counts empty sites. If $q$ is odd then $z\le1$ and $j\le H$, giving $k\ge E$. If $q$ is even then $H\le k+1$. Define
$$
 K=\begin{cases} E,&q\text{ odd},\\ H-1,&q\text{ even},\end{cases}
 \qquad F_0=\lfloor 7K/8\rfloor-2c-2P-6.
$$

**Proposed criterion.** Besides the cap hypothesis suppose $D>P$, $F_0\ge1$ and
$$
 \begin{aligned}
 (D-P)F_0&\ge D(P+1)(P+2),\\
 (D-P)F_0^2&\ge30D(P+1)(P+2)(P+3)(P+4).
 \end{aligned}                                                       \tag{6}
$$
Then the ordinary comparison holds. As before any lower bound $K$ works for the inputs with $k\ge K$.

### 7.1. Zero or one low marker

Use the odd alphabet $B$ of dimension $q$. The required shift is $(\det B)^2$. When $j+z=0$ multiply by $Z^2$, reserving profiles with at least two full symbols. For $j+z=1$ use one untouched $Z$ and split the other determinant and the marker as a high pair. The pair sum is $q+j$ with $j=0$ or $1$. The inclusion is the exterior coproduct when $j=0$ and (4) when $j=1$. Shift all old high degrees above the cut $u$ down one into the first of the new positions, as in §5. This gives exactly one full symbol in the output. The pair sum before shifting recovers $j$, hence $z$. The number of choices of distinct collision-free degrees is at least $q-2c-1-2P-1\ge F_0$ at every permitted cut. The first inequality of (6) gives the comparison for this group.

### 7.2. More low markers

Let $j+z\ge2$. Remove two markers, giving priority to empty sites. Write
$$
 l=(2-z)_+,\quad r=j-l,\quad z'=z-2+l,\quad r+z'=a-k-2 .
$$
The removed markers include $l$ singleton letters. Set $l_1,l_2\in\{0,1\}$ with $l_1+l_2=l$, $l_1\ge l_2$. Split the remaining markers by setting
$$
 \begin{aligned}
 d&=\min(\lfloor k/8\rfloor,\lfloor r/2\rfloor),\\
 r_1&=\lfloor r/2\rfloor+d,\qquad r_2=r-r_1,\\
 z_1&=\lfloor z'/2\rfloor,\qquad z_2=z'-z_1.
 \end{aligned}
$$
The coproduct into these groups and the $l$ separate letters of $B$ is injective by multiplication back. Empty factors are scalar. For $i=1,2$ we have
$$
             r_i+z_i\le q/2,\qquad
 T_i=q-r_i-2z_i+l_i\in[7k/8,\ q+1].                                 \tag{7}
$$
Indeed $r_1+z_1\le(r+z')/2+k/8$, $r_2+z_2\le(r+z')/2+1$, and $q=k+r+z'+4$. The same identity gives $T_1\ge7k/8+4$ and $T_2\ge k+5/2$.

Apply the doubleton operations of §4 successively on the two groups of $r_i$ singletons. At odd $q$, $z'=0$, and the injectivity criterion of TT holds throughout because $p+r\le k+r=a-2$ at old doubleton degree $p$. At even $q$ use the generic skew form $X$ of §4. After the map on group $i$ wedge the output in $\Lambda^{r_i}B^*$ with $X^{\wedge z_i}$ on that factor. This adds $z_i$ more doubletons, and is injective over the fraction field by $r_i+z_i\le q/2$. For completeness, put $X$ in symplectic coordinates. Wedge with $X$ is a sum of creation of the coordinate pairs, with the reverse contraction removing the pairs. In each pair the empty and full monomials form the two-dimensional $\mathfrak{sl}_2$ module and each single letter is trivial. Summing the pair actions gives weight $q/2-r_i$ in degree $r_i$ before wedging, in the convention where wedging lowers weight. The stated powers are injective by the strings. This implies polynomial injectivity as in §4.

Both operations are multiplication by doubleton symbols. Consequently the low kernel goes into the low kernel with $r+z'=j+z-2$ additional sites. For each $i$ convert
$$
      \det B\otimes\Lambda^{r_i+2z_i}B^*
                      \simeq\Lambda^{q-r_i-2z_i}B .
$$
With $l_i=0$ split this exterior power by the coproduct, and with $l_i=1$ use (4) with the additional single letter. We obtain two pairs of high positions at sizes $x_i,y_i>c$, $x_i+y_i=T_i$. The new low site count is $k-\ell(\alpha)+j+z-2=b-\ell(\alpha)-4$.

### 7.3. Separating and counting

Use the cut of §5 and shift all the old degrees above $u$ down one into $x_1$ only. Write $X_1=x_1+\Delta$. Require the four sizes $X_1,y_1,x_2,y_2$ distinct, absent from $\alpha'$. They are all at most $u$ by (7) and $D+P=c$. This time the output contains no full symbol.

Each pair initially has $T_i-2c-1$ choices. Avoiding the old degrees and equality within the pair costs at most $2P+1$. For the second pair avoid in addition the two degrees of the first, costing at most four further choices. Thus each left vertex has at least $(D-P)F_0^2$ edges.

On reversing an edge fix $t$ and the four ordered sizes in the high multiset, recovering $\alpha,\Delta,T_1,T_2$. There are at most $30$ possibilities for $(j,z)$, since
$$
 T_1+T_2=2k+j+8,\quad
 T_2-T_1=2d-(r\bmod2)-2(z'\bmod2)+l_2-l_1 .
$$
Hence $2d$ is confined to an interval of length four and $d$ has at most three values. For each, either $\lfloor k/8\rfloor=d$, at most eight values of $k$, or $\lfloor r/2\rfloor=d$, giving $2d\le j\le2d+3$, at most two values of $j$ since the sum fixes its parity. Either $k$ or $j$ gives the other and $z$. Thus the right degree is at most $30D(P+1)(P+2)(P+3)(P+4)$. This proves (6), completing the comparison. $\square$

## 8. Common numerical range

Write $L=\log(2a)$, $n=\lceil(1002aL)^{1/3}\rceil$, $c=n^2$. Under AH, any remaining gap-two failure has $E>a/1201$ and $|\sigma|<1002aL$, because $|\sigma|=\lambda_1-q<(a+1)1001L$. For $n\ge100$, $K\ge10n^2$ suffices for (6). Indeed $P\le n$, $D-P\ge.98n^2$, $F_0\ge6.7n^2$, and $.98(6.7)^2>30(1.04)^4$. The first inequality follows from $.98(6.7)>(1.02)^2$.

For both gaps an explicit onset for these checks is $a\ge2^{85}$. Indeed $n\le1.001(1002aL)^{1/3}$, and
$$
         4\cdot48500\,n^2<a,\qquad
         10\cdot1201\,n^2<a,\qquad c>48500\cdot1003 L.
$$
To check these, the first ratio to $a$ is below $.88$ at $2^{85}$ using $L\le86\cdot.694$ in the bound on $n$. The second is smaller. The upper bounds decrease by monotonicity of $L^2/a$. For the third use the lower bound on $n$ and monotonicity of $a^2/L$. Now $(E+2)c>A+q$ in both cases. Thus the odd $a$ comparisons follow at every gap for $a\ge2^{85}$, using fixed-tail stability past $q$. At even $a$ it suffices that $H\ge10n^2+1$ for both gaps or $H\ge4n^2+1$ for the adjacent gap alone. The [two-letter argument](Two-letters.md) treats the remaining even cases from a larger threshold.

## 9. An estimate for a subset of the inputs

Here is a version leaving most of the multiplicity in the profiles without $Z$ available for other inputs. Keep $n,c$ of Section 8, $n\ge100$, $P\le n$, $30c\le a$ and the cap hypothesis of Section 2. Consider the following inputs in (3) or (5).

* At gap one take $j>0$ with $k\ge20c$.
* At gap two take $j+z\ge2$ with $k\ge20c$ or $j\ge30c$.

The sum of the corresponding upper bounds in the relevant gap is at most **one quarter** of the sum in (2) over profiles without $Z$.

Indeed at gap one the number of choices at each permitted cut is at least $12c$. At gap two both $T_i$ are at least $7k/8+j/2+1$ by the formulas in Section 7.2. To see this use $q=k+r+z'+4$, $r\ge j-2$, $d\le k/8$ and $2z_i\le z'+1$. In the second pair the ceiling of $r/2$ costs at most $1/2$. Thus each pair still has at least $12c$ choices, the second after the first is fixed. The reverse bounds are unchanged. Since $D-P\ge.98c$, $D\le c$ and $c=n^2$, the claims follow from
$$
             .98\cdot12>4(1.02)^2,\qquad
             .98\cdot12^2>4\cdot30(1.04)^4.
$$
The inputs reserved for profiles with $Z$ continue to use those profiles exclusively.
