# Repeated bottom ones and the two low sites

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## Result

For $\lambda\vdash a(a+1)$ with $a$ positive parts put
$$
 q=\lambda_2=a+s,\qquad e=\lambda_1-q,\qquad
 P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+,\qquad
 t=\#\{i\ge2:\lambda_i=1\}.
$$
**Theorem (proposed).** Suppose that $s\ge3$, $P_{\rm ex}=a+1$ and $e\ge a+s-2$. Then
$$
           [s_\lambda]h_a[h_{a+1}]\le[s_\lambda]h_{a+1}[h_a]        \tag{1}
$$
without a restriction on the penultimate part.

**Corollary.** At this excess, $s\ge3$, the comparison holds with no first-row or bottom-row condition for $a\ge2s+21$, or for even $a$ with $a\ge2s+16$.

Indeed for $t<2$ use [Two low sites at adjacent powers](../adjacent-tail-plus-one/Proof.md), abbreviated TP. For $t\ge2$ the identity $e+s+1=\sum_{i\ge2}(a-\lambda_i)_+\ge 2(a-1)$ supplies $e\ge a+s-2$ whenever $a\ge2s+1$.

This note treats a failure of the leading two-site test even when the last letter can occur on several large sites. At positive surplus on the large sites we find that the first $s$ letters occupy the maximum possible number of positions. This allows two distinct recovery arguments. One reads a derivative at the next-to-largest site size. The other separates the two-site data from the earlier one-site construction using marked sites of sizes $s+1$ and $s+2$. At zero surplus we first work modulo the image of the large-site contraction. A bound for simultaneous exterior multiplication gives the required representatives on this quotient. The unrestricted conjecture remains open here.

## 1. Where to recover rank

Assume $2\le t<a-2$, since TP gives the other cases, including the extreme in its Section 8. In particular $a\ge5$. Put
$$
 d=q-1,\qquad B=e-a+1\ge s-1,\qquad D=e+s+1=a+B+s.
$$
Use $H=A\oplus V$, where the first $s$ letters span $A$ and the other $a-1$ span $V$. Let $E=H\oplus\mathbb Cu$ and $\xi=(q-\lambda_a,\ldots,q-\lambda_2)'$, with prime denoting transposition. We use the odd evaluation and the filtration of TP, Section 1. The site symbol $u_I$ associated with a wedge of letters has parity $q+|I|$. The product is supercommutative and each $D_i$ is an odd derivation contracting the letter $i$ and dropping results below the threshold. At threshold $s$, call sites of size $s$ small and the others large. Write
$$
       Y=u_H,\qquad Z_I=D_I Y,\qquad X_i=D_iY,\qquad
       \mathcal T=D_H.
$$
For a list $I$ we apply its contractions in list order. Thus $Y$ is odd, $X_i$ is even and $Z_{iI}$ is alternating with zero for repeated indices. Write $T$ for the same determinant contraction as $\mathcal T$ at threshold $s+1$ on the large sites only.

The target consists of joint invariants on $a+1$ sites at threshold $s$, of highest $H$-type $\xi+(1^d)$, with one $u$, killed by all replacements $E_{v,u}$ for $v\in H$. For $n$ sites let $K_n$ denote the space where the single $u$ is on a small site and the replacement equations hold, without requiring the contraction equations. Write $K_n^0$ for its part omitting $Y$. In $K_n$ every small-site coefficient at a fixed large monomial uses **every** letter of $H$. Otherwise replacing $u$ by an absent letter gives just one possible donor. This also holds with other fixed spectator factors.

By TP, Sections 1–4 and 8, we have the zero-marker and regular contributions to the comparison. Each regular leading size of the $u$ site is at least $s+t+1$. The two remaining contributions are as follows.

1. For one marker we may use [Marked transfers at adjacent powers](../marked-transfers/Proof.md), abbreviated MT, Sections 2–8, with readings $1\le r\le t$. Indeed $B(B+1)>s+1$ and $t\le\min(B,\lceil(e+s-1)/a\rceil)$ by TP, Section 8. There is a part detected by $\partial_Y$ with $u$ confined to a small site. The remaining quotient is covered by a space $\mathcal U$ of highest vectors $G$ of type $\xi$ in $K_{a-1}^0$. Upon fixing $p$ unmarked small sites, the large factor of $G_p$ is harmonic in the following sense. It is killed by the adjoints of all large contractions at threshold $s+1$ with upper cutoff $d-1$. The inner product uses orthonormal one-site wedges and squared monomial norms given by factorials of the exponents of even symbols.
2. For two markers we need the highest space of failed leading inputs $F$ of type $\xi$. These have two low markers of size $s-1$ and $a-2$ active sites at threshold $s$, killed by all active contractions. At fixed large factors they fail the two-letter multiplication test in TP. By TP, Section 4, partial replacement gives an injective tuple
$$
               P_i(F)=\sum_{I,J}u_{u\wedge I}u_{e_i\wedge J}F_{IJ}
                      \ \in K_a.                                   \tag{2}
$$
Here $F_{IJ}$ are the coefficients with the two low markers ordered, with their given symmetry. The replacement equations in (2) require only failure of the leading test. In particular they hold separately at each large count.

We filter $F$ by its **greatest** number $w$ of large sites. At fixed $w$ put $N=a-w$, so there are $N$ residual sites including the two markers. It suffices to supply the ranks of the successive leading spaces, provided the target outputs used for their ranks are independent. No extension of an operation on a leading space to the original filtered source is required for the ordinary inequality.

## 2. Saturation on the large sites

At the greatest $w$ the large factors are joint invariants at threshold $s+1$. Their total size is $ws+B+1$, so
$$
                    1\le w\le B+1,\qquad b_L=B+1-w
$$
where $b_L$ denotes their surplus over this threshold. At positive surplus the large factors are in the image of $T$ by [One excess box, Section B](../one-over/Proof.md#b-the-derivative-complex) and the completed degree-zero calculation of [Adjacent powers at a tail excess of a, Section 6](../adjacent-tail-a/Proof.md#6-the-completed-derivative-complex), abbreviated AT. Thus $w\ge2$ and every letter occurs at most $w-1$ times there. Indeed a preimage needs one more occurrence of each letter.

Let $f$ count all omissions of $A$ on the large factors. At positive surplus $f\ge s$. Use the ordinary residual label $\mu$ and the odd $V$-label $\beta$ from TP, (2)–(3), on the $N$ residual sites. If $\mu_1=d-1$, TP (3) gives $w\le s+1-f\le1$. Hence $\mu_1=d$. Now TP (2) gives $f\le s$ and $\ell(\beta)\ge a-1$ with exactly $a-1$ boxes at equality $f=s$. In particular

* each letter of $A$ occurs $w-1$ times on the large factors,
* the residual coefficient is of $V$-type $\det V$ and $\mu_2\le s$,
* every large preimage of the prescribed weight under $T$ has all letters of $A$ on every site.

The residual coefficient is killed on the residual sites by every $E_{h,i}$ with $h\in A$, $i\in V$, since the odd label $\mu'$ has length $d$ and so every weight must use every letter at least once. These statements hold after fixing the large monomial. Moreover the tuple (2) detects this greatest component alone. Indeed vanishing would force $\mu_2\ge s+1+w$ by TP, (5).

At positive large surplus the large joint kernel is a unitary submodule. On it $T^*$ is injective, and we write
$$
                       C=\pi_{Y\text{-free}}T^* .
$$
Here and below the determinant twists of the contraction and its adjoint are understood. The projection keeps the terms containing no $Y$. Both $T^*$ and $C$ act only on the large factors and intertwine the letter action with their twists. Filter each positive-surplus leading space by the kernel of $C$ on those factors. Its quotient is handled in Section 3 and its kernel in Sections 4–7.

## 3. The $Y$-free component

Choose a complement to the kernel and use the output
$$
                  \mathcal T\left(\sum_i X_i C P_i(F_w)\right).       \tag{3}
$$
Here $F_w$ is the greatest component. Keep the order small sites followed by large sites for operators acting on the latter. The expression is equivariant with one determinant shift, since $X_i$ pairs the inserted $e_i$ against its determinant complement and $C,\mathcal T$ have opposite shifts. It has $a+1$ sites with one $u$ on a small site and no $Y$. It satisfies all target equations. The contractions anticommute, and replacements commute past $\mathcal T$ up to terms containing $D_u$, which acts by zero on its input.

Retain $w+1$ large factors. This replaces $\mathcal T$ by $T$ in (3). Suppose this leading output is zero. For $i\in V$ the small factors of $P_i$ have $V$-weight $(1^{a-1})+e_i$, so the $i$ term separates from all others. In the $Y$-free algebra $\partial_{X_i}$ commutes with $T$. Differentiating the isolated term and pairing with $P_i=P_i(F_w)$ gives
$$
       0=\langle T(1+X_i\partial_{X_i})CP_i,P_i\rangle
         =\|CP_i\|^2+\|\partial_{X_i}CP_i\|^2 .
$$
The last equality uses the factorial pairing. For $i\in A$ no $X_i$ occurs in any $CP_j$, since these factors contain all of $A$ on each large site. Thus differentiation isolates $TCP_i$ without a number operator, again giving $CP_i=0$. Applying the injectivity at the end of Section 2 with $C$ as an operation on spectator factors gives $CF_w=0$. Outputs of this kind separate from one another by greatest large count.

## 4. When the preimage always contains a top factor

Write $F_w$ for the leading component in the kernel of $C$.

Apply $T^*$ to $F_w$ only on its large factors and remove the resulting $Y$, writing $F^\circ$ for the tensor with the same markers, the same $N-2$ small factors, and $w-1$ remaining large factors. These last factors are $Y$-free and contain the entire $A$ alphabet on each site. The tensor still satisfies the failed leading multiplication test since the operations here only concern the large factors. Its total $H$ weight is unchanged. Form
$$
 J_i=\sum_{I,J}u_{u\wedge I}u_{e_i\wedge J}F^\circ_{IJ}
$$
where $I,J$ index the two markers. These values have $u$ on a minimum site and satisfy the equations $E_{v,u}J_i=0$ for every $v\in H$. Their $Y$ multiples lie in the image of $T^*$ acting on large factors, so $J_i\mapsto T(YJ_i)$ is injective there. In particular this injectivity persists on extracting any tensor coefficients on the small factors.

Use also the one-marker representatives $G$ of MT, Section 3, at the matching number $p=N-1$ of unmarked small sites. They have $w-1$ large factors, are $Y$-free and are killed by the adjoints of all large derivatives at threshold $s+1$ in the $Y$-free algebra. There is at most one omission of $A$ across their large factors. Indeed if $c$ is that number, the $A$-degree on the small factors is $sN-a-1+c$, using the prescribed total weight on $A$. Thus the $V$-degree there is $a-c$ after suppressing $u$. Every $V$ letter occurs on the small factors by the marked equations, giving $c\le1$. At $c=1$ all occur exactly once.

### Two families of outputs

Use $r=1,2$ and the MT exterior-scalar substitution $\Psi_I$. Take the one-marker outputs of MT and, on the two-marker quotient here, the outputs
$$
             \mathcal T\left(Y\sum_{i,\, |I|=r} Z_{iI}\Psi_I J_i\right).
$$
Here $Z_{iI}$ uses the alternating convention and is zero if $i\in I$. These have the desired weight since the tag $i$ is paired against its dual determinant complement. The factor $Y$ and the contraction $\mathcal T$ have opposite shifts. The same commutator calculation as in MT gives all the joint contractions and replacements. For highest inputs the entire tensor is highest by equivariance, before any coordinate tests. For the part starting at $p$ unmarked small sites, the leading coefficient with $u$-size $s+r$ and still exactly $p$ unmarked small sites is, up to nonzero fixed factors,
$$
                   T\big(Y(E_rG+R_rJ)\big),\qquad
 E_rG=\sum_{|I|=r}Z_I e_I\wedge G,\qquad
 R_r J=\sum_{i,\, |I|=r} Z_{iI}e_I\wedge J_i .
$$
Read the marked site as its exterior factor after removing $u$. At these leading sizes no contraction hits the marker. The sizes of $Z_I,Z_{iI}$ are at least $s+1$ since $a\ge5$. At the minimal small count in a relation crossing the threshold $s+1$ cannot contribute, as in MT. If there is no two-marker input at the least $p$, MT, Sections 5–6, already rule out any nonzero $G_p$ there.

For clarity, the two families are combined into a common domain of pairs $(G,J)$ at each $r$. Any additional readings with $3\le r\le t$ may be set equal to the MT readings on $G$ and zero on $J$. To prove joint detection suppose that all $t$ leading maps (the coefficients at $u$ size $s+r$) vanish, and take the least $p$ present in either input. The argument below uses the first two such maps at this $p$, writing $G$ for $G_p$. Only the vanishing matters, so separate nonzero normalization constants on the summands cause no change.

### Separating omissions

Let $L=T(YU)$ on $w$ sites, where $YU$ has all $A$ letters on each site. The result has exactly one omission of each $A$ letter and transforms by $\det(A)^{w-1}$. For distinct $k,l\in A$ the projection of $L$ to terms where the omissions of $k,l$ are on different sites determines $L$ injectively.

Indeed if that projection is zero, permuting $A$ makes every pair of omissions lie on the same site. Thus every monomial has one site wholly on $V$ and every other site contains all of $A$. All replacements $E_{h,v}$ for $h\in A,v\in V$ kill $L$ because they kill $YU$ and commute with the determinant contraction. But replacing a $v$ in the wholly-$V$ site by $h$ gives a unique donor, as every other site contains $h$ already and the new site contains only one $A$ letter. This forces vanishing. The argument includes zero post-contraction surplus.

## 5. The first reading

Keep the large $A$-weight corresponding before contraction to precisely two $A$ omissions, at distinct indices $i,k$. This commutes with the leading test up to its determinant shift. In $R_1$ the entire contribution is
$$
                       Z_{ik}(e_k\wedge J_i-e_i\wedge J_k)
$$
up to a common sign. In $E_1$ no single site can have two $A$ omissions, by the bound on $G$ in Section 4. Thus the two raw parts are orthogonal.

The $E_1$ part is harmonic in the top-free large algebra, since the adjoint of any large contraction kills $X_j$ there. Vanishing of the combined leading test puts the sum of the two raw parts in the incoming large derivatives in the same top-free algebra, as in MT, Section 5. Indeed the post-contraction surplus over $s+1$ is $B+p-2\ge0$, so completed degree $-1$ vanishes in the full large algebra, after which one takes the coefficient of $Y$. Pairing with the harmonic $E_1$ part shows that part is zero. Thus the $R_1$ part has vanishing leading test separately.

Write $U=e_k\wedge J_i-e_i\wedge J_k$. In $T(Y Z_{ik}U)$ differentiate with respect to $Z_{ik}$. Only the inserted site and the top site can yield that symbol, as all sites of $U$ are $Y$-free and have no $A$ omission. This gives
$$
                 \pm T(YU)\ \pm T_{H\setminus\{i,k\}}(Z_{ik}U).
$$
The second summand has a site missing both $i,k$, so projecting to distinct omissions kills it. Section 4 then forces $T(YU)=0$, and the injectivity in Section 4 gives $U=0$ for all $i,k$ in $A$.

In fact $J_i=0$ for every $i\in A$. On any component where the marked site contains a $V$ letter, the $A$-degree of its marker is at most $s-2$. From $e_k\wedge J_i=e_i\wedge J_k$, wedging with a third $A$ letter and using cyclic permutations gives $e_l\wedge e_k\wedge J_i=0$ for distinct $i,k,l$. The same statement for a pair containing $i$ follows by wedging the given identity with $e_i$. Hence that marker component vanishes. If the marker were wholly on $A$, the small $V$-degree is exactly $a-1$ and every $V$ letter occurs once by the determinant condition. For a $V$ letter $v$ on an unmarked site with at least two $V$ letters, replacing $u$ by $v$ gives the unique site with just $v$ as its $V$-part among the sites carrying $v$. It cannot cancel. Thus every $V$ letter would have to lie on a distinct unmarked small site, requiring $N-1\ge a-1$, impossible since $w\ge2$.

## 6. The second reading

Project the marked and small factors together to a $V$ weight in which a chosen $i\in V$ occurs twice and all other $V$ letters once. Require $i$ to be absent from the marked site itself. In $R_2$ only $J_i$ with both wedge tags in $A$ can contribute, since the earlier $J_j$ for $j\in A$ vanished and every $J_j$ for $j\in V$ already has $V$-degree $a$ on these factors. For $E_2$ an input with one $A$ omission has each $V$ letter exactly once on these factors. Its necessary extra $V$ tag would put $i$ in the marked site. Therefore only $G$ with no $A$ omission and with both tags in $A$ can contribute. Restricting the large $A$-weight now singles out a fixed pair $k,l\in A$.

Write $U$ for the selected small-factor coefficient of $e_k\wedge e_l\wedge J_i$, and $W$ for the corresponding coefficient of $e_k\wedge e_l\wedge G$. Thus all their large sites contain every $A$ letter. The equation is
$$
                     T(Y Z_{ikl}U)\ \pm T(Y Z_{kl}W)=0.
$$
Differentiate with respect to $Z_{ikl}$ and retain the terms with $k,l$ missing on distinct sites. If the derivative reads any site except the inserted one, that inserted site still misses $k,l$, so the term is discarded. The resulting equation is exactly the projection of
$$
                         T(YU)\ \pm T_{H\setminus i}(YW)=0.
$$
Applying $D_i$ commutes with the distinct projection since $i\in V$. It kills the first summand and gives the distinct projection of $T(YW)$ from the second. Section 4 shows $T(YW)=0$. This time the post-contraction surplus is $B-w\ge0$ on $w$ large sites, so completed degree $-1$ and the top coefficient put $W$ in the incoming derivatives of the top-free algebra. Since $W$ is harmonic there, $W=0$. The two injectivity statements of Section 4 now give $U=0$.

## 7. Recovering the two markers

Fix $i\in V$ and put $W_i=(V\setminus i)\oplus\mathbb C u$, using the span of the other basis letters of $V$. At fixed large factors the small sites of $J_i$ transform by the determinant of $W_i$. Each of its letters has weight one, the action on $V\setminus i$ is by the determinant, and all replacements from $u$ vanish. With $u$ last these are the highest equations of that determinant.

By Section 6, if the marked site omits $i$ it contains at most one $W_i$ letter. Otherwise after stripping $u$ it has a $V$ letter and two missing $A$ letters could be wedged onto it with a nonzero coefficient. Permuting $W_i$ shows that every site omitting $i$ has at most one $W_i$ letter.

The small-site action of $E_{h,i}$ for $h\in A$ sends $J_i$ to $J_h=0$. Indeed the residual coefficient before partial replacement is killed by this operator by Section 2. If a site containing $i$ has at least two $W_i$ letters, replace $i$ there by any missing $h\in A$. The result has exactly one site omitting $i$ with at least two $W_i$ letters, so the donor is unique. Thus every small site has at most one $W_i$ letter. There are $a-1$ such letters and only $N=a-w<a-1$ sites. This proves $J_i=0$ for $i\in V$, and Section 4 gives vanishing of the two-marker data at this count.

The remaining readings on $G_p$ give $G_p=0$ by MT, Sections 5–6. This contradicts the choice of least $p$ and proves joint detection on the direct sum. The sum of the individual leading ranks is at least its dimension. Independent leading outputs chosen separately for each $r$ are independent by their greatest $u$ size $s+r$. This supplies the kernel of $C$ at positive large surplus together with the required one-marker quotient.

## 8. A wedge lemma on labelled sites

Set $v=a-1$. In Sections 8–10 write $D_0$ for the degree on a specified set of $V$ factors, reserving $D$ for the row deficit. Let $n\ge3$, let $\epsilon_j\in\{0,1\}$ with $c=\sum\epsilon_j\le1$, and take the labelled exterior tensor with $V$ degrees in the intervals
$$
                    [1+\epsilon_j,\ v-2+\epsilon_j].
$$
Use simultaneous wedge by each letter of $V$ with upper truncation at the displayed maxima. When all $\epsilon_j=0$ we also allow upper bounds $v-1$ throughout. Write $b_j$ for the chosen upper bound plus one. If a nonzero joint kernel vector $F$ has total $V$ degree $D_0\le2v-4$, then
$$
                            D_0\ge v+n-1+c.                        \tag{4}
$$

For a proof let $C_i$ be simultaneous wedge with no truncations. In the positive Koszul complex for $\sum z_i C_i$, the unrestricted derivative of $F$ decomposes into errors on the separate sites $j$ with degree at least $b_j\ge v-1+\epsilon_j$ at that site. Each error is closed separately. Indeed two violating sites in degree $D_0+2\le2v-2$ leave no degree for any other site, impossible because all sites of $F$ have positive degree, preserved under wedging. On the submodule with site $j$ in degree at least $b_j\ge v-1+\epsilon_j$ and the other sites unrestricted, the diagonal wedge complex has zero positive cohomology. Use one other site as the diagonal coordinate, leaving site $j$ as an independent coordinate. The resulting complex has a full exterior factor with the usual Koszul wedge. Thus each error has a primitive in this submodule, homogeneous of degree $D_0$. Subtract the primitives to obtain an unrestricted joint kernel vector $F^*$ of degree $D_0$ which agrees with $F$ in the prescribed intervals.

The following observation controls low degrees introduced in this procedure. An unrestricted simultaneous-wedge kernel vector on at least two sites, of degree at most $2v-4$, supported on monomials with at least one site of degree $\ge v-1$, must vanish. If a site of degree $v-1$ occurs, fix that site and extract that degree. Terms of degree $v-2$ there were impossible, since the other sites could not together reach $v-1$. Hence the coefficient is killed by simultaneous wedge on the other sites, requiring total degree at least $v$ there, a contradiction. After excluding degree $v-1$ the same argument at degree $v$ finishes.

Setting any one site of $F^*$ to degree zero gives a joint kernel on the other $n-1$ sites supported as in the observation. It is zero. At the possibly deficient site $\epsilon_j=1$ the degree-one extraction now has the same property, since no degree-zero term can interfere. Thus $F^*$ has all the original lower bounds. Every unrestricted joint kernel is divisible by the diagonal $V$-volume, the product of the $v$ simultaneous coordinates. Choose an ordinary site with $\epsilon_j=0$ as the diagonal coordinate, retaining the other site directions. The coefficient of full $V$ degree at this site is precisely the residual tensor after removing the volume. It is nonzero and has degree at least $n-1+c$ on those other sites. This proves (4).

## 9. Removing heavy sites above the leading large count

Now consider the boundary $w=B+1$. All $w$ large sites in $F_w$ have size $s+1$, and $s\le w\le a-2$. Call a symbol heavy if it is $Y$ or one of the $X_i$. Use (2) on the entire failed input, including its components below $w$. The unrestricted primitive step of TP, Section 6, gives $P_i=\mathcal T W_i$ in $K_a$. It uses the types in $\xi\otimes H$, surplus $B+1$ and $D<a-1+B(B+3)$, independently of the number of ones. Only the subsequent restriction on occurrences of the final letter in TP required $t=1$.

Split $K_a$ by the number of large sites. Its summands are tensor products of the marked small equations and the unrestricted large factors, since the replacement equations involve only small symbols. Use the factorial Hermitian forms of MT. Each contraction preserves or decreases large count, and its count-preserving part is the large contraction with the small factors as spectators. Accordingly the adjoints preserve or increase large count, and the count-preserving part on the large factors is simultaneous wedge. These observations hold on the marked module with its restricted form.

Write $\pi_w$ for projection to exactly $w$ large sites. In this summand write $\mathcal R$ for the image of the large contraction $T$ with the small spectators retained. At the weights $\xi+e_i$ the image of $\pi_w\mathcal T$ modulo $\mathcal R$ is spanned by primitives with more than $w$ large sites, none of them heavy.

Use duality. Let $L$ be supported at large count $w$, orthogonal to $\mathcal R$, and annihilating those proposed primitives under $\pi_w\mathcal T$. We may take $L$ of weight $\xi+e_i$. Then $U=\mathcal T^* L$ has zero component at $w$ by orthogonality to $\mathcal R$, and is supported on heavy-containing monomials above $w$. It is killed by every $D_j^*$ in $K_a$. If $U\ne0$ take the least large count $w'>w$ present. At this count the large factors are jointly killed by ordinary simultaneous wedge, with the small factors as spectators.

Every small coefficient of $K_a$ uses all $q$ letters of $H$ and $u$, by the replacement equations. In particular $w'\le a-3$, since $s\le w\le a-1$ gives $2s<q$. Thus $s\le w\le a-4$. At weight $\xi+e_i+(1^d)$ the large sites omit at most one $A$ letter in total. In fact if $c$ is the number of omissions, the residual small $V$ degree is $a-c-\mathbf{1}_{i\in A}$ excluding $u$, so $c\le1$. The total $V$ degree of the large factors is
$$
                         v+s+w+c .
$$
Pass to labelled large positions and fix their $A$ subsets, writing $\epsilon_j$ for the number omitted at position $j$. Moving the fixed $A$ letters and the parity shifts past the $V$ positions leaves the ordinary simultaneous $V$ wedges up to a fixed sign per position. Absorb each such sign by scaling the corresponding copy of $V$. The allowed $V$ sizes are $[1+\epsilon_j,v]$.

At a fixed labelled position isolate exactly one $X$ symbol, with all other sites nonheavy. The joint wedge equations on the remaining $n=w'-1$ sites are the equations of Section 8. To see this, keep that same $X$ and no other heavy site in the equations. A donor at the frozen site could only have come from an input with no heavy site. Wedging a different heavy site cannot turn it nonheavy. Thus the remaining sites have the upper cutoffs $v-2+\epsilon_j$. If $c'$ is the omissions count on those sites, their total $V$ degree is
$$
          D_0=s+w+1+c'\le2v-4.
$$
Here the frozen $X$ uses $v-1+\epsilon_j$ letters of $V$. Since $n\ge w\ge3$ and $s\le a-4=v-3$, this degree is strictly below $v+n-1+c'$, contradicting (4). There is no term with exactly one $X$ and otherwise nonheavy sites. Apply the same argument with a single $Y$ frozen. The only possible donor creating $Y$ would be a just-excluded $X$ term. The remaining degree is $s+w+c'$, so the contradiction is stronger.

Finally two heavy sites require at least
$$
                     2(v-1)+(w'-2)+c
$$
letters of $V$. Comparison with $v+s+w+c$ gives $s=w=a-4$ and $w'=w+1$ as the sole equality case, with both heavy sites of type $X$ and every remaining site minimal. Indeed $s\le w\le a-4$ and $w'\ge w+1$. There are no terms with three heavy sites. Raise one of the remaining minimal sites by a missing $V$ letter. The result is still nonheavy, and it has a unique donor since a donor creating an $X$ would require exactly one heavy site originally. This proves $U=0$ and establishes the claimed image statement.

All maps and subspaces used to express the image statement are equivariant up to determinant twists. The tuple with abstract factors $\sum_i X_i\otimes \pi_wP_i$ is highest by equivariance of partial replacement. First lift it modulo the image with spectators, weight by weight. By complete reducibility we may project this lift to the same highest space. This works because the full subspace of restricted primitives and the image with spectators are stable for $GL(H)$. In particular for the given $P_i$ there exist $G_i$ with no heavy sites and
$$
                 \pi_w\mathcal T G_i=\pi_wP_i\pmod{\mathcal R}.
$$
The actual output $\mathcal T(\sum_i X_iG_i)$ has no $Y$ and the $u$ site remains small. It is killed by the contractions and replacement equations just as in TP. Its $X_i$ derivative is exactly $\mathcal T G_i$, since $Y$ is absent and none of the $G_j$ uses any $X$. This supplies the quotient modulo $\mathcal R$ independently of contributions detected only in $\mathcal R$ or at lower large count after differentiation.

## 10. The residual summand at $w=B+1$

Suppose $\pi_wP_i\in\mathcal R$ for all $i$. Then the corresponding two-marker tensor $F_w$ itself has its large factor in $\operatorname{im}T$. Indeed apply the partial-replacement test after quotienting the large tensor by that image. It is injective on the failed small coefficient at this fixed $w$, by the proof of TP, Section 4, up to (5) and the lower bound $\mu_1=d$ there. Those inequalities would require $f\le s-w-1$, impossible. One can take the large quotient separately on its $A,V$ weights since $\operatorname{im}T$ is equivariant.

Any weight in $\operatorname{im}T$ has at most $w-1$ copies of each letter because the primitive has only $w$ sites. Hence $f\ge s$. The case $\mu_1=d-1$ is excluded by TP (3), and $\mu_1=d$ forces $f=s$ by TP (2). This is exactly the saturated situation. In particular the large factors have each $A$ letter $w-1$ times, the small coefficient has $V$-type $\det V$, and all large primitives have every $A$ letter at every site.

Fix the large part and write $R$ for the tensor in the two low markers and $N-2$ small sites. It has $V$-type $\det V$, and every $H$-type $\gamma=\mu'$ has $\gamma_d=1$ by TP, (2)–(3). Introduce two extra letters $u,z$, adding one to each marker to convert the markers to small sites. Denote the result by $\widehat R$ on $H\oplus\mathbb Cu\oplus\mathbb Cz$. It has one $u$ and one $z$ on separate sites. It transforms by the determinant on their span since the low and small site characters have opposite signs. The operation is injective by reading off the two distinguished sites. The failed leading test says that every replacement $u\to x,z\to y$ with $x,y\in H$ vanishes. Hence every full label $\eta$ of $\widehat R$ has length at least $d+1$. Indeed the evaluations vanish for all linear maps to $H$ restricting to an invertible map on $H$ and then by density for all maps to $H$. The common kernel of these evaluations consists precisely of labels of length greater than $d$, as follows from the Schur decomposition and evaluation on a highest copy in rank $d$.

We show that
$$
          \widehat R=\tfrac12\bigl(W-(u\,z)W\bigr),
          \qquad E_{x,u}W=0\quad(x\in H),                            \tag{5}
$$
where $W$ has one $u$ and one $z$. Work first on a highest line of type $\gamma$ in a single full irreducible. By exterior Pieri, $\eta/\gamma$ adds two boxes in distinct rows, one in row $d+1$, and the indicated determinant multiplicity is one. Put $\delta=(\gamma,1)$ on $H\oplus\mathbb Cu$. Since $\eta/\delta$ adds one box, this full irreducible contains a highest vector of type $\delta$ on $H\oplus\mathbb Cu$ at weight one on $z$. Its alternating projection on $u,z$ is nonzero. Otherwise it would be symmetric under their swap, hence also killed by all replacements from $z$ into $H$. Its raising by $E_{u,z}$ is nonzero because the symmetric weight $(1,1)$ line in a degree-two $GL_2$ module belongs to the symmetric square. This gives an $H\oplus\mathbb Cu$ highest vector with last weight two, impossible since $\gamma_d=1$. This proves (5) on the line and hence by equivariance on the whole tensor.

On any monomial having $u,z$ at the same site their swap acts by minus one. Such terms would be retained unchanged in (5), so they are absent from $W$. Extract the unique $z$ site. At least one nonzero coefficient on the other $N-1$ sites has $u$ and satisfies all replacement equations. Hence it needs every letter of $H\oplus\mathbb Cu$, giving
$$
                       s(N-1)\ge q,\qquad N\ge4 .
$$
Indeed $s<a$. Thus $s\le w\le a-4$. Also $N\le s+1$ since $a+w+s-1=D\ge2(a-1)$. If $w=3$ we have $s=3$, and $s(N-1)\ge q=N+6$ requires $N\ge5$, a contradiction. Hence $w\ge4$.

On this summand at $w=B+1$ the map
$$
                 C=\pi_{Y\text{-free}} T^*
$$
on large factors is injective. If $T^* L=YJ$ with $L\in\operatorname{im}T$, then $YJ$ is killed by full large wedge and $J$ is killed by large wedge with the top omitted. Removing the common $A$ letters gives $n=w-1$ labelled $V$ sites of sizes $1,\ldots,v-1$, of total $V$ degree $D_0=s+w\le2v-6$. Here $n\ge3$ and Section 8 applies with upper cutoff $v-1$ everywhere. For a nonzero $J$ we would get $s+w\ge v+w-2$, impossible since $s\le a-4$. Since $T^*$ is injective on $\operatorname{im}T$, this proves the assertion about $C$. The output (3) of Section 3 now detects this entire residual summand. At count $w$ every derivative $\partial_{X_j}$ of (3) lies in $\mathcal R$, since it commutes with the contractions on the $Y$-free algebra.

## 11. Putting the ranks together

Use the full-symbol derivative first and then the regular leading tests from TP. They are unaffected by the remaining outputs, which omit the full symbol and have $u$ at size at most $s+t$. Next use the independent leading outputs of Sections 4–7 by greatest $u$ size. This leaves only outputs with $u$ at size $s$. The $Y$ derivative detects the first one-marker contribution of Section 1, since the remaining two-marker outputs are $Y$-free.

For the leading space at $w=B+1$, choose a complement to the kernel of the tuple $(\pi_w P_i\bmod\mathcal R)_i$. On this complement the output of Section 9 is detected by the same tuple of $X$ derivatives modulo $\mathcal R$. Section 10 contributes zero to that test, and every application of (3) at a smaller count $r$ leaves at most $r$ large sites after an $X$ derivative. Finish with (3) at $w$ for the residual summand of Section 10, and then at smaller counts in descending order as in Section 3. This supplies the two-marker rank still required in TP and proves (1). $\square$
