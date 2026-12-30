# A coefficient comparison for every positive gap

Research draft of 30 December 2026. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Results

Let $b=a+g$, $g\ge1$, and $\lambda\vdash ab$ have exactly $a$ parts. Suppose
$$
 q=\lambda_2=b+h,\qquad h\ge1,\qquad H=q-a-1,\quad s=H+1,\quad e=\lambda_1-q.
$$
The counts in the following statement use the same reference width $a+1$ for all gaps. Put
$$
      S=\sum_{i=2}^a(\lambda_i-a-1)_+,\qquad
      T=\#\{2\le i\le a:\lambda_i<a+1\},\qquad
      L_*=(H+S-T)_+ .
$$
In particular $S\ge H=h+g-1$.

**Proposed theorem.** Suppose $T>S$. The ordinary comparison
$$
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
holds if
$$
             e\ge ag+L_* .                                            \tag{1}
$$
Here $h_i$ denotes a complete homogeneous symmetric function. We also obtain the following consequences.

* We may replace (1) by $a\ge2B_g+2L_*$, where $B_1=22$, $B_2=218$ and $B_g=50(g+1)$ for $g\ge3$. For adjacent powers $a\ge22+2L_*$ suffices.
* At $T>S+H$ the first-row condition is automatic when $\lambda_a=1$.
* For $g=1$, the range $T\ge S+H$ holds without extra conditions. This includes equality in the criterion of [Many short rows](../many-short-rows/Proof.md), abbreviated MS.

## 2. Only one new site is needed

Assume (1). Use [One excess box, Sections A–D](../one-over/Proof.md#a-centering-and-complementing-the-tail), abbreviated OE. Complement at width $q$ and use the odd alphabet $E$ of dimension $q$ as in MS Section 2. Let $\epsilon=\operatorname{sgn}^q$ denote the ordinary site character. Put $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and $\delta=(1^q)$. We have $|\rho|=ah+e$. The ordinary complementary labels $\rho$ and $(q^g,\rho)$ have lengths strictly less than their respective site counts $a$ and $b$. After transposition a site of size $i$ gives a symbol of parity $i+q$ in the free supercommutative algebra. The source at threshold $h$ has weight $\rho'$ and the target at threshold $s$ has weight $\rho'+g\delta$. The size of the latter label is $bs+e$. Since the length is full, $\rho'_q=0$. Write $u$ for the last letter and $H_0$ for the span of the first $q-1$ letters.

Use an intermediate joint kernel at threshold $s$ on just $a+1$ sites with type $\rho'+\delta$. Every vector at this type lifts from unrestricted sites by [OE, Section B](../one-over/Proof.md#b-the-derivative-complex) since $\ell(q,\rho)<a+1$ and its degree is at least $(a+1)s$. Indeed its surplus is $e-ag+a$. Thus the argument of [OE, Section D](../one-over/Proof.md#d-the-top-site-derivative-and-a-pair-of-coupled-terms) gives surjectivity of $\partial_Z^{g-1}$ from the final target to the intermediate space, with the determinant twists. One simply integrates the unrestricted-contraction preimage $g-1$ times in the full-site symbol $Z$. It suffices to compare the source with the intermediate space.

Filter the source first by the least number $j$ of low sites, those of degree between $h$ and $H$, and then by the greatest total degree on those sites at that count. Derivatives crossing from active to low increase the count, and derivatives within the low sites decrease their degree or vanish. For each $j$ the leading coefficient therefore belongs, before transposition, to
$$
      B_j\otimes H^0(A_{k,s}),\qquad
      B_j=P_j^\epsilon\left(\bigoplus_{d=h}^H \operatorname{Sym}^d V\right),
                \qquad k=a-j .
$$
Here $P_j^\epsilon$ means symmetric or exterior power as required by the character. The zero-marker piece is supplied in the image of $\partial_Z$ on the intermediate joint kernel, by the same full-site argument since $|\rho|-as=e-ag\ge0$ and $\ell(\rho)<a$.

Suppose $j>0$ and a marker multidegree $(d_1,\ldots,d_j)$ has
$$
      D=\sum_i(H-d_i),\quad r_i=s-d_i,\qquad R=\sum_i r_i=j+D.
$$
Its total size is $jH-D$, and the active surplus over $ks$ is $e-ag+j+D>L_*$. Thus $k\ge2$ and the active length before transposition is at most $k-1$.

For a contributing marker label $\gamma$ the inequalities $\gamma'_i\ge\rho'_i-(k-1)$ of MS hold. Since $\sum_{i\le H}\rho'_i=H(a-1)-S$ and $\rho'_{H+1}=T$, the number of marker boxes past column $H$ is at most $S-D$. Set $r=\gamma'_{H+1}$, $E_0=\gamma_1-H$ and
$$
                     l=q-R=k+H+1-D .
$$
We have $k\ge T-r+1$ and $D\le S$. If $E_0>0$, then $E_0+r-1\le S-D$ by counting the marker boxes in its first row and the other rows extending beyond $H$. Otherwise $r=0$. Consequently
$$
    l>s,\qquad N=l-\gamma_1-1=k-D-E_0\ge T-S
                       \ge1.                                 \tag{2}
$$
Here $l>s$ also follows from $k-D\ge T-S+1$ since $r\le S-D$. In fact $l-s=k-D\ge2$.

## 3. A joint coefficient map

Fix $j,D,\gamma$ as above. Include all marker multidegrees of that total degree at once and denote this homogeneous summand of $B_j$ by $B_{j,D}$. We will realize a prescribed map
$$
             \mathbf S_{\gamma'} L\longrightarrow B_{j,D}^{\rm odd}(L)
                                                                         \tag{3}
$$
on the multiplicity space, where $E=L\oplus W$ with $\dim W=R$, $\dim L=l$, $u\in L$ and $W\subseteq H_0$. Here odd evaluation is as in OE Section C. The length of $\gamma'$ is less than $l$ by (2), so the same multiplicity spaces occur on $L\cap H_0$.

Use ordinary insertions of type $(q,\gamma)$ on $j+1$ sites with character $\epsilon$. As in MS let $x$ be the first row, $y_i$ the column of the next $j$ rows at site $i$, $Y=(y_1,\ldots,y_j)$. Split the vector coordinates into their mean and their centered parts. Keep all highest insertions whose centered Schur types have first part $q$. In more detail, decompose by the degree in the mean and then into centered Schur isotypic spaces. Keep the summands just specified, with the desired total type and site character. This allows derivatives in the insertion, which Section 5 will cancel.

On the transposed map restrict the marker to $L$. Read the distinguished site of size $l$ as the volume on $L$. Require each other site to have size $s$, with $r_i$ letters from $W$ and $d_i$ from $L$ for the given unordered pattern $(d_i)$. Take the determinant in the $R$ letters from $W$ and remove both volume factors. The $W$ part of the input has character $\det W$, so this determinant component is forced. The pattern separates the old degree groups. Within a group of common $r_i$ the sign of permuting the $W$ blocks is the site sign to exponent $r_i$, changing the parity $q+s$ to $q+d_i$ at the other sites. This gives (3) when all patterns are taken together.

**Coefficient claim.** These tests of the allowed insertions give the whole equivariant Hom space in (3).

For the proof use the adjoint with the invariant Hermitian pairings of MS Section 4. An ordinary highest marker $f$ is a sum of components $f_{\mathbf b}(Y)$ on labelled sites of degrees $d_i=H-b_i$, where $b_i=r_i-1$ and $\sum b_i=D$. We have $0\le b_i\le g-1$. Include the permuted assignments with their prescribed character. Before projecting to the allowed insertions, the adjoint image consists of
$$
        x_0^l\sum_{\mathbf b}\left(\prod_{i=1}^j x_i^{1+b_i}\right)
               f_{\mathbf b}\big((y_i-x_i y_0/x_0)_{i=1}^j\big).        \tag{4}
$$
Nonzero scalar choices on unordered patterns have been absorbed in the $f_{\mathbf b}$.

To verify this, first separate the alphabets. The $L$ part selects the ordinary type $(l,\gamma)$ in $\operatorname{Sym}^l V\otimes B_{j,D}$, by adjoining $\det L$ before transposition. The highest polynomials in that summand are obtained by extending from the slice $y_0=0$, giving the shift of each $y_i$ in (4). Its rank-one degree is at most $\gamma_1<l$, so denominators clear. The volume of $W$ divided among exterior blocks of sizes $r_i$ transposes to the top symmetric type $(R)$ in $\bigotimes_i\operatorname{Sym}^{r_i} V$, with highest vector $\prod z_i^{r_i}$ in a separate row. Both are multiplicity-one inclusions by Pieri. Merging the alphabets and taking type $(q,\gamma)$ selects the highest-weight sum of $(l,\gamma)$ and $(R)$, obtained by setting $z=x$. In tensor positions the adjoint first uses exterior multiplication within each site, transposing to symmetric multiplication with fixed nonzero factorials. The shuffle of positions depends only on the degree pattern. This proves (4) by the argument of [MS, Section 4](../many-short-rows/Proof.md#4-the-adjoint-of-the-test). Site permutations of the old positions already have the required character.

## 4. Setting only the first-row mean to zero

The mean and centered decomposition is orthogonal for the factorial monomial pairing. It commutes with projection onto the required character. We must show that the symmetrization of (4) has nonzero projection onto the permitted centered labels for every nonzero input.

A centered label $\eta$ occurring here has $\eta_1\le q$, by Pieri with the symmetric power in the mean. If $\eta_1<q$, every polynomial of total $x$-weight $q$ in that summand has a positive power of the $x$-mean in each term. Indeed at most $\eta_1$ letters $x$ fit in the centered factor. Thus it suffices to show nonvanishing after imposing
$$
                     x_0=-\sum_{i=1}^j x_i,\qquad y_0=0 .
$$
In particular the columns $y_1,\ldots,y_j$ can still vary independently. Use coset representatives the identity and $(0,m)$, $1\le m\le j$, in the character sum.

Choose any ordered pattern $\mathbf d=(d_1,\ldots,d_j)$ for which the prescribed polynomial $f_{\mathbf b}$ is nonzero, with $b_i=H-d_i$. Extract this multidegree in the independent columns $y_i$. The identity term gives
$$
       x_0^s\left(\prod_{i=1}^j x_i^{s-d_i}\right)
                               x_0^{l-s} f_{\mathbf b}(Y).
$$
In the term for $(0,m)$ there can be contributions from a different ordered pattern $\mathbf d'$. Its shifted columns are $y_i-x_i y_m/x_m$ for $i\ne m$, with $-x_0 y_m/x_m$ in position $m$. Thus $d'_i\ge d_i$ is necessary for $i\ne m$. Exactly $d'_i-d_i$ letters there supply a factor $x_i/x_m$, and position $m$ supplies $(x_0/x_m)^{d'_m}$ up to sign.

Together with the prefactors in (4), and using $\sum d'_i=\sum d_i$, this gives exactly
$$
                  x_0^s\left(\prod_{i=1}^j x_i^{s-d_i}\right)x_m^{l-s}
$$
times a polynomial independent of all the $x$ variables. These expansions can first be made with the $x_i$ nonzero.

For $j\ge2$ the power $x_0^{l-s}$ is independent of $x_1^{l-s},\ldots,x_j^{l-s}$ on this hyperplane because $l-s\ge2$ and there are mixed terms. Thus the identity contribution cannot cancel. For $j=1$ the single marker has degree $d_1$, and the term (4) is a scalar multiple of
$$
            x_0^{l-d_1} x_1^{s-d_1}(x_0y_1-x_1y_0)^{d_1}.
$$
At $x_1=-x_0$ its partner under the transposition has the same value after multiplying by the character $(-1)^q$, since $l+s-d_1=q$. The sum is nonzero. This proves injectivity of the adjoint and hence the coefficient claim.

## 5. Canceling all derivative terms

For each marker copy choose an allowed insertion with the specified inclusion in (3), imposing the requirements simultaneously on every pattern. The same choices work for every splitting by equivariance.

In ordinary letters take the entire Schur copy generated by this insertion. For $r\ge0$ take the span of all $r$th simultaneous derivatives of its vectors, before threshold projection. Equivalently, at stable rank take the smallest second factor containing the image of the collected derivative in $\operatorname{Sym}^r V$ tensored with the full site polynomials. These spaces are equivariant, given by the corresponding subspaces of multiplicity spaces, and only finitely many are nonzero. Every Schur label in them still has first part exactly $q$. Indeed these derivatives differentiate only the mean coordinates, leaving every centered type unchanged. Consequently every label has first part at least $q$ by Pieri. The opposite bound follows by successive removal of boxes, since we began with first part $q$.

Apply odd evaluation to these spaces of natural polynomial functors. Equivalently use the corresponding subspaces of symmetric-group multiplicity spaces and twist the tensor positions by sign as in OE Section C. Each resulting label has length $q$, so the spaces have the form $\det E\otimes M_r$ with $M_r$ polynomial, and $M_0=\mathbf S_{\gamma'}E$. Denote their maps to the threshold-$s$ site algebra by $T_r$, with the common determinant suppressed. Contraction induces maps $\delta_{r,i}$ from $M_r$ to $M_{r+1}$ satisfying
$$
        D_i T_r=T_{r+1}\delta_{r,i},\qquad
        \delta_{r+1,i}\delta_{r,m}+\delta_{r+1,m}\delta_{r,i}=0 .
$$
Indeed these identities hold in the full derivative spaces before threshold projection, by the contraction rules. They are preserved on projecting the insertion. Using the actual derivative spaces accommodates overlaps between images and does not require any individual projected derivative to be injective.

Let $v_0$ be a highest input of type $\rho'$ on $M_0$ tensored with the transposed active joint kernel. Choose successively
$$
                      D_i v_{r+1}=\delta_{r,i} v_r
$$
with $D_i$ acting only on the active coefficients. The first cochain on the right is closed by active invariance. Each subsequent cochain is closed by the anticommutation just proved, since the maps on the two tensor factors act separately. Their active degrees including the cochain marker are at least $ks+e-ag+R+1>ks+1$. Thus the first cohomology vanishes by OE Section B and one may choose linear highest solutions by complete reducibility. None uses $u$.

Apply each insertion to its marker and multiply by the active factors on the right. Use the finite sum
$$
             \sum_r a_r T_r[v_r],\quad
                    a_0=1,\qquad a_{r+1}=-(-1)^{|T_{r+1}|}a_r ,
$$
where $|T_r|$ is the site-algebra parity, fixed by total degree and site count. The signed product rule gives joint invariance. The output has type $\rho'+\delta$ on $a+1$ sites. Exactly one site contains $u$. It belongs to the insertion and has size at most
$$
                  q+jH-D-r-js=l-r .
$$
In particular the output belongs to $\ker\partial_Z$, and at size $l$ only $T_0$ contributes. Its other sites then all have size $s$.

## 6. Independence of the insertions

In a relation among these outputs choose the smallest $R$ having a nonzero input, and the largest $j$ at that $R$. Read the site containing $u$ at size $l=q-R$. Only the top terms for this $R$ can contribute. Separate every monomial of active symbols of sizes greater than $s$. At the chosen $j$ this leaves a coefficient tensor $F$ in $B_{j,D}^{\rm odd}(H_0)$ tensored with the space of $p$ active symbols of size $s$ on $H_0$, where the fixed larger sites number $k-p$. These tensors are taken before multiplying the insertion with the active factors.

Split $H_0=U\oplus W$ with $\dim W=R$, so $\dim U=l-1=k+H-D$, and put $L=U\oplus\mathbb C u$. Read the distinguished site as the volume of $L$. Among all $j+p$ symbols of size $s$, require exactly $j$ with positive $W$ degrees $(r_i)$ for a given unordered pattern, the remaining $p$ symbols wholly in $U$. Take the determinant in the $W$ letters. We have specified exactly $R$ such letters, all supplied already by the determinant twist of the insertion. Thus only the projection of the residual input tensor to $U$ can contribute. This applies also to the smaller $j'$ at the same $R$. The larger symbols were separated as independent monomials and play no role in the letter count.

The active symbols left over are therefore wholly in $U$, so only insertion symbols can provide the $j$ positive $W$ degrees. This excludes $j'<j$. At the chosen $j$, multiplication separates the two types of symbols as their tensor product by freeness of the site algebra. The coefficient is exactly the test of Section 3 on the marker tensored with the identity on the active factor, with a nonzero normalization. Vary the pattern. By the simultaneous choice of copies the projected tensor $F_U$ vanishes for every quotient of $H_0$ of dimension $l-1$.

Only constituents of length at least $l$ remain. Indeed the common kernel is a submodule, and a highest vector of any shorter length survives projection to the first $l-1$ letters. The residual size is $jH-D+(H+1)p$. Each such constituent has at least $l-(H+1)=k-D$ boxes beyond the first $H+1$ rows. By weight dominance, adding back the larger symbols gives at most
$$
        jH-D+(H+1)p-(k-D)+(H+1)(k-p)=aH
$$
occurrences of the first $H+1$ letters. The required number is $H(a-1)-S+T$. When $T>S+H$ this already contradicts a nonzero relation. We handle the other cases next.

## 7. Missing letters in the larger sites

Now assume $S<T\le S+H$. Put $H_0=A\oplus B$ with $A$ spanned by the first $s=H+1$ letters and $B$ by the rest. The input in Section 6 uses exactly $Ha-L_*$ letters of $A$, where $0\le L_*<H$. Combine the leading inputs in the marker space times the active algebra, before applying the insertion. This tensor is killed by every active contraction.

Call a size-$s$ active symbol small and every larger active symbol large. A large symbol is missing as many letters of $A$ as the cardinality of its complement in $A$. Write $d$ for the sum of these numbers over the large symbols of a monomial. Fix its large part, with $w$ symbols, and put $p=k-w$.

The coefficient on the marker and the $p$ small symbols has only Schur constituents on $H_0$ of length at least $l=k+H+1-D$, by the quotient test. Its degree in $B$ is
$$
            Hj-D+sp-\big(Ha-L_*-sw+d\big)=k-D+L_*-d .
$$
Every $B$-label in this coefficient has length at least $k-D$, since the $A$-label has length at most $H+1$ and the lengths add as an upper bound in Littlewood–Richardson. In particular
$$
                      d\le L_*,\qquad \beta_1\le L_*-d+1                  \tag{5}
$$
for every such $B$-label $\beta$. The estimate survives fixing any further $A$-profiles, since this commutes with $GL(B)$.

In a nonzero input choose the largest $d$ occurring. Each monomial there has at least $H+1-d>0$ indices of $A$ common to all its large symbols. If one large symbol has size $\ge H+3$, apply $D_i$ for any such common index. Its derivative leaves a unique large symbol missing $i$ and hence specifies the original monomial. The resulting large part has deficiency $d+1$, so a derivative that leaves a small symbol cannot produce this output. Repeated copies of an even donor add with the same sign and odd donors cannot repeat. This contradicts the active kernel condition.

All large symbols at maximal $d$ thus have size $H+2$, and their number is $w=e-ag+R>L_*$. At least one contains all of $A$. Denote these symbols by $X_v=u_{A\cup\{v\}}$ with $v$ in the basis of $B$.

### The two parities

A small symbol has parity $q+s\equiv a\pmod 2$, and a site of size $s+1$ has the opposite parity.

For even $a$, differentiate in a tail letter $v\in B$ and retain outputs with deficiency $d$. A donor remaining large would preserve the deficiency but require size at least $H+3$ in a maximal term. A disappearing donor missing any letter of $A$ would require deficiency greater than $d$. Thus the retained derivative is, up to sign, $u_A\partial_{X_v}$ on the maximal terms. Since $u_A$ is polynomial, this rules out the $X_v$'s.

Suppose $a$ is odd. Fix a monomial of the deficient large symbols in the maximal part and let $I\subseteq A$ denote the basis indices present in all of them. This includes the case of no deficient factors, with $I=A$. Then $|I|\ge H+1-d$. The $X_v$ commute. Polarize one of them into a distinguished $B$ position $x$, keeping the rest as spectators. This map is injective since their total number is positive.

For each $i\in I$ retain in $D_i$ only the large factors just fixed and the remaining $X$'s. A donor remaining large would leave a large symbol missing $i$, and a disappearing deficient donor would require a higher deficiency. The only surviving operation replaces $X_v$ by the odd small symbol
$$
                      Y_{i,v}=u_{(A\setminus\{i\})\cup\{v\}}
$$
up to a fixed sign independent of $v$. Separate the marker and the small symbols by their subsets in $A$. For each fixed $i$ distinct profiles stay separate because the change is exactly one additional symbol of this prescribed kind.

Lift the small factors and marker to ordered tensor positions with their normalized symmetrizers. Let $Q_i$ be the positions in $B$ occupied by the symbols $Y_{i,v}$. They alternate because the symbols are odd. In this realization replacing one polarized $X_v$ by $Y_{i,v}$ is antisymmetrization on $\{x\}\cup Q_i$ up to a nonzero scalar. This is simply exterior multiplication by the distinguished letter. Write $v$ for the polarized coefficient, using the same ordering for every $i$. Since $D_i=0$ and $v$ already alternates in $Q_i$, the coset expansion of the antisymmetrizer gives
$$
                     \sum_{r\in Q_i}(x\,r)v=v .
$$
The sets $Q_i$ are disjoint. With $Q=\bigcup_{i\in I}Q_i$ the sum $\sum_{r\in Q}(x\,r)$ consequently acts on $v$ by $|I|$.

On the other hand every Schur label $\eta$ on the positions $Q$ has $\eta_1\le L_*-d+1$. Indeed each such $\eta$ sits inside a label $\beta$ of (5) by branching from all the marker and small $B$ positions. The distinguished position belongs to the large sites and is outside this restriction. On $B\otimes\mathbf S_\eta B$ the permutation sum has eigenvalues the contents of the addable boxes of $\eta$, all at most $\eta_1$. To see this directly, the sum is $\sum_{u,v}E_{uv}^{(x)}E_{vu}^{(Q)}$, half the difference of the total and separate quadratic Casimirs. The Casimir $\sum E_{uv}E_{vu}$ acts on a highest weight $\nu$ by $\sum_r\nu_r(\nu_r+\dim B+1-2r)$, obtained by commuting the raising operators to the right. Subtraction on each one-box Pieri summand gives the claimed content.

Now $|I|\ge H+1-d>L_*-d+1$ since $L_*<H$, so $v=0$. This contradicts the choice of a nonzero maximal component and proves independence in the remaining cases. Together with the zero-marker contribution and the lift from the intermediate target, this proves the theorem under (1). $\square$

## 8. Other first-row sizes

Let $\mathcal D=\sum_{i=2}^a(a+1-\lambda_i)_+$. Subtracting the tail sum from $(a-1)(a+1)$ gives
$$
               \mathcal D=e+H+S-a(g-1).
$$
Since $T>S\ge H\ge1$, each of the two smallest parts is short and contributes its full deficit. If (1) fails,
$$
       2a-2\lambda_{a-1}+T\ \le\ \mathcal D
                    \ <\ a+H+S+L_*.
$$
Here the first inequality uses a contribution at least one from each of the other $T-2$ short rows. Thus $2\lambda_{a-1}>a-2L_*$. When $a\ge2B_g+2L_*$ apply the penultimate-row bounds in [the adjacent comparison](../capelli-transfer/Proof.md#1-results), [the two-receiver comparison](../two-color-transfer/Proof.md), or [the linear bound for larger gaps](../linear-penultimate/Proof.md#1-statement-and-outline), respectively.

If $\lambda_a=1$ then $\mathcal D\ge a+T-1$. At $T>S+H$ this implies (1). If (1) fails, the sharper inequality
$$
                2a-\lambda_{a-1}+T-1\le\mathcal D
$$
gives $\lambda_{a-1}>a-1-2L_*$. At $g=1$ the [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) permits assuming $\lambda_a=1$, so $a\ge22+2L_*$ suffices there.

At $g=1$ and $T=S+H$ the estimate with $\lambda_a=1$ gives $e\ge a-1$. The sole remaining case is $e=a-1$. Its proof, including the finite comparisons, is in [the boundary argument](Boundary.md). This proves the remaining assertions. $\square$
