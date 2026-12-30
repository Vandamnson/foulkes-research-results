# Two low sites at adjacent powers

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## Result

Suppose $\lambda\vdash a(a+1)$ has $a$ positive parts. Put
$$
   q=\lambda_2=a+s,\qquad e=\lambda_1-q,\qquad
   P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+ .
$$
**Theorem (proposed).** If
$$
       s\ge3,\qquad P_{\rm ex}=a+1,\qquad
       \lambda_{a-1}\ge2,\qquad e\ge a+s-2,                         \tag{1}
$$
then the ordinary Foulkes comparison holds,
$$
                   [s_\lambda]h_a[h_{a+1}]\le [s_\lambda]h_{a+1}[h_a].
$$
**Corollary.** In (1) the hypothesis on $e$ may be omitted when $a\ge2s+21$, or for even $a$ when $a\ge2s+16$.

For the corollary assume $\lambda_a=1$ by the [two-column theorem](../four-slot-transfer/Four.md#1-statements). We may take $\lambda_{a-1}\le21$ by the [adjacent transfer](../capelli-transfer/Proof.md#1-results), or at most $16$ for even $a$ by the [odd-width result](../odd-adjacent/Proof.md). Then
$$
           e+s+1=\sum_{i=2}^a(a-\lambda_i)_+
                          \ge 2a-1-\lambda_{a-1}
$$
gives the first-row hypothesis.

The [previous argument at $P_{\rm ex}=a$](../marked-transfers/Proof.md) needed a separate construction at one low site. The next value of the excess permits an obstruction at two low sites as well. We prove that replacing just one of them still detects the entire obstruction. We then integrate on one fewer letter while keeping all occurrences of the last letter at minimum size. A squared norm proves that projection to highest weight preserves injectivity. The condition on $\lambda_{a-1}$ enters in Section 5. We give the remaining reduction at two bottom ones in Section 8. The unrestricted conjecture remains open here.

## 1. The setup and a choice of leading map

Use [Adjacent powers at a tail excess of a](../adjacent-tail-a/Proof.md), abbreviated AT, and [Extending the comparison to a tail excess of $a-1$](../tail-excess/Proof.md), abbreviated TE. Put
$$
        B=e-a+1\ge s-1,\qquad
        D=\sum_{i=2}^a(a-\lambda_i)_+=a+B+s .
$$
We assume $\lambda_a=1$. Thus $D\le(a-2)(a-1)$ and $a\ge5$. We have $B(B+1)>s+1$ and
$$
                    D<a-1+B(B+2).
$$
Set $d=q-1$, $E=H\oplus\mathbb C u$ with $\dim H=d$, $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and $\xi=\rho'$ on $H$, where a prime denotes transposition. In the odd evaluation of [One excess box, Sections A–D](../one-over/Proof.md) use site symbols $u_I$ of parity $q+|I|$ indexed by exterior basis subsets. Products are free supercommutative. The odd derivation $D_i$ contracts at the letter $i$, discarding a result below threshold. By a joint invariant we mean an element killed by all these derivations.

The source is the joint kernel of highest type $\xi$ on $a$ sites in $H$ at threshold $s-1$. The target is the joint kernel at threshold $s$ on $a+1$ sites with highest $H$-type $\xi+(1^d)$, one $u$, and all replacements $E_{v,u}$ of $u$ by $v\in H$ acting by zero. Use the count $j$ of low sites of size $s-1$ as in AT, Section 1, taking the least count present. The resulting upper bounds on the source are products of $j$ low sites, called markers, with joint invariants at threshold $s$ on $k=a-j$ active sites. Call size $s$ small and larger sizes large.

Positive active surplus holds at every $j\ge1$ since $e-a+j=B+j-1$. At $j=0$ the integration of AT applies, using the derivative in the full symbol $Z=u_E$ since $|\rho|=as+e-a\ge as$. At every $j>0$ the active ordinary label on $k=a-j$ sites has size $k(s-1)+e$ and fits a $(k-1)\times(q-1)$ rectangle. Thus
$$
                  k\ge1+\left\lceil(e+s-1)/a\right\rceil\ge3.
$$
All regular leading maps have their unique $u$ at size $s+k\ge s+3$.

At a positive level use the leading maps of AT, Section 2. On the site containing $u$ of size $l=q-j=s+k$ we read the coefficient dual to $\Lambda^j H$ via $\det H$. Thus the test on the other factors takes an exterior $j$-vector, distributes its letters by exterior coproduct and wedges one into each marker. The small symbols so obtained multiply the active coefficient. We call the inputs in a complement of the kernel of this test regular. To apply the construction now, the marker label $\gamma$ in ordinary notation may have $\gamma_1>l$.

**Choice of insertion.** For $j\ge2$ take any such marker label with $\gamma_1\le q$. Any equivariant leading map on the marker with output a distinguished site of size $l$ and $j$ other sites of size $s$ with their required site character can be prescribed by an allowed insertion. This assertion only concerns the lift of a given map, which may itself have a kernel.

Indeed take the adjoint on ordinary highest polynomials. Start with **any** polynomial $W$ of highest type $(q,\gamma)$ at site multidegrees $(l,s,\ldots,s)$ with the required character on the last $j$ sites. Its restriction to $y_0=0$ is nonzero if $W$ is nonzero, by row operations adding multiples of the first row to the lower ones on the open set $x_0\ne0$. Project to the character on all $j+1$ sites and to the allowed centered summands of first part $q$. As in [Centered coefficients, Section 4](../centered-coefficients/Proof.md#4-setting-only-the-first-row-mean-to-zero), the discarded summands vanish on $\sum x_i=0$. Evaluate $y_0=0$, $y_i=x_i z_i$, $x_0=-\sum_{i=1}^j x_i$, and divide by $\prod x_i^s$. By multihomogeneity alone the identity and swap cosets give
$$
              \left(-\sum_{i=1}^j x_i\right)^k F(z)
                                 +\sum_{i=1}^j x_i^k F_i(z),
$$
where $F$ is nonzero by the restriction argument and all $z_i$ are independent. Mixed monomials show the result is nonzero. Thus the adjoint is injective, proving the assertion. Transposition identifies highest multiplicities, as usual. In particular the natural coproduct $\det E\to\Lambda^l E\otimes E^{\otimes j}$ followed by wedging each of the $j$ letters into a separate marker has an allowed lift even if $\gamma_1>l$.

Use AT directly when $j=1$. The derivative correction of [Centered coefficients, Section 5](../centered-coefficients/Proof.md#5-canceling-all-derivative-terms) uses only the centered first part $q$ and positive active surplus. It gives joint invariants with $u$ sites of size at most $l$, strictly below $l$ in every correction. In particular all these outputs lie in the kernel of $\partial_Z$.

After separating the $w$ large active sites at a level $j\ge2$, a failure of the leading test means that the polynomial of AT, Section 3, on $N=a-w$ residual sites with $x$-degree $j$ and at most one $x$ per site has full labels of first part at least $q$. Indeed this polynomial, obtained by multiplying the marker slots by $x$ and taking the site character, is nonzero for a nonzero input because the positions carrying $x$ identify the markers. Under transposition all first parts at most $d$ survive in rank $d$. The residual label $\mu$ before transposition is considered separately on each isotypic component by equivariance.

## 2. Consequences of a failed leading map

Split $H=A\oplus V$ with $\dim A=s$, $\dim V=a-1$. Let $f$ be the total omissions of $A$ on all large sites. Write $\mu_1=l+r$ with $0\le r\le j-1$, using the first part bound $\mu_1\le d$ and horizontal Pieri. We have weight $s(a-1)-(a+1)$ on $A$. After fixing the large monomial the marker-plus-small part has $V$-degree $k+s+1-f$. Thus each $V$-label $\beta$ satisfies
$$
 \ell(\beta)\ge k+r,\qquad f\le s+1-r,\qquad
 \beta_1\le s+2-f-r,\qquad \mu_2\le s+\beta'_2\le2s+1-f-r.          \tag{2}
$$
These follow by the same Littlewood–Richardson bounds as in AT Section 4. In particular the number of boxes of $\beta$ outside its first column is at most $s+1-f-r$.

Suppose a residual polynomial $F$ from Section 1 on $N$ sites is squarefree in the individual $x$ slots, highest on the old letters of type $\mu$, and supported only on full labels $\eta$ with $\eta_1\ge q$. This is the ordinary image in a failed leading multiplication test. Let $Q$ be the **minimum** first part of its surviving full labels. Then for every occurring $\eta$ with $\eta_1=Q$ and $Q-\mu_1\ge2$ one has
$$
                              Q-\eta_2\le N .                       \tag{*}
$$

Polarize in the $sN$ positions. Extract $x$ at two prescribed positions $I$, retaining the other positions as a full alphabet including $x$. Project those other positions to $\tau=\eta-2e_1$. No other full label occurring in $F$ can contribute. Indeed it must be obtained from $\tau$ by adding two boxes and have first part at least $Q$, forcing both boxes back in the first row.

On the distinguished old-highest line of type $\mu$ in $\mathbf S_\eta$, the resulting extraction detects exactly the $\tau$ restriction component of the Specht vector. There is only one restriction path since the removed boxes are a row. To verify nonvanishing, the inclusion on the letter factors is the adjoint of the Cartan projection in a stable ordinary alphabet $U$, namely $\mathrm{Sym}^2 U\otimes \mathbf S_\tau U\to\mathbf S_\eta U$. By $Q-\mu_1\ge2$, $\tau/\mu$ is horizontal of size $j-2$. Multiply its distinguished old-highest vector by $x^2$ under this Cartan projection. The result has old-highest type $\mu$ and is nonzero, since Cartan multiplication of nonzero vectors is nonzero. For the latter fact, realize the two irreducibles as matrix-coefficient functions on the general linear group using highest dual covectors. Their product uses the tensor product of the two highest dual covectors, hence the Cartan projection, and the coordinate ring is a domain. This proves the required detection, with nonzero normalizations on the unique Specht path.

When both positions of $I$ are on one site, the extraction vanishes by squarefreeness. As in AT Section 3, put $\theta=(\eta_2,\eta_2,\eta_3,\ldots)$. The restriction from $\eta$ to $\theta$ deletes $Q-\eta_2$ first-row boxes and must pass through $\tau$ on any two chosen deletions. Some such restriction of a nonzero Specht vector is nonzero by conjugacy and irreducibility. Its first-row positions can contain no repeated site, proving (*).

If $\mu_1\le d-1$, then $Q-\mu_1\ge2$. Write $z=\mu_1+j-Q\le r$. By horizontal Pieri $\eta_2\le\mu_2+z$. Thus $Q-z-\mu_2\le N$ and
$$
                   \mu_2\ge s+w-z,\qquad w\le s+1-f.                \tag{3}
$$

## 3. All levels with at least three markers

Suppose $j\ge3$. If $f\ge s$, then $r\le1$ by (2), so $\mu_1\le d-1$ and (3) applies. Hence $f=s$ and $w=1$ are forced, since $w>0$. This sole large site has size $s+B+j-1>s+1$ and omits all of $A$. Contract any of its letters in $V$. A donor that stays large uniquely determines the original term, since $w=1$. A donor disappearing into small sites would have required at least the same deficiency and $w=2$, already impossible. Thus $f\le s-1$ everywhere.

At maximum $f$ in a nonzero input all large sites have size $s+1$ by the common-letter argument of AT, Section 4. A letter in $A$ common to all large factors can be removed from a factor of size greater than $s+1$, leaving a unique large factor missing it. A donor disappearing into the small factors would require higher $f$. Therefore
$$
                       w=B+j-1\ge s>f.
$$
In particular a full large site occurs. Every residual label here satisfies $\beta_1\le s-f$. For $r\ge2$ use (2) directly. If $r\le1$, (3) gives $\beta'_2\ge w-z\ge1$, so
$$
               \beta_1\le 2+(s+1-f-r)-(w-z)\le s-f
$$
since $w\ge s\ge3$. Here and below a full large site at size $s+1$ contains all of $A$. For even $a$, contraction of its remaining letter acts at maximum $f$ by the product of $u_A$ with the corresponding full-site derivative. The symbol $u_A$ is polynomial. For odd $a$ use the content argument of [TE, Section 3](../tail-excess/Proof.md#odd-a), which requires only a full large site, the common-letter equations and the bound $\beta_1\le s-f$. In the odd argument, the equality case uses $\ell(\beta)\ge k>k-w$ from (2). Thus there is no failure at any level $j\ge3$.

## 4. An injective partial replacement at two markers

Now let $j=2$ and write the failed leading input using ordered marker slots as
$$
            F=\sum_{I,J} (e_I\otimes e_J)\otimes F_{IJ},
            \qquad |I|=|J|=s-1 .
$$
The marker symmetry is that of the low sites. The $F_{IJ}$ are joint invariants on the active sites. For each basis letter $e_i$ of $H$ form
$$
                 P_i=\sum_{I,J}u_{u\wedge I}\,u_{e_i\wedge J}F_{IJ}.  \tag{4}
$$
The $P_i$ have one $u$ on a small site, are joint invariant, and are killed by all $E_{v,u}$ since the two-letter replacement is the failed leading map. Indeed the two-tag expression alternates in the two tag letters by the reversal of site parity, so the exterior coproduct is a nonzero scalar multiple of it.

We prove that $F\mapsto(P_i)_i$ is injective on the failed inputs. Suppose it vanishes. For each fixed large part, both original markers individually satisfy the replacement equations. The assertion remains true on each residual type by equivariance. Adjoin two fresh letters $u,v$ to the markers separately, multiplying the resulting small sites together with the other small sites. No information is lost because the sites with $u,v$ are distinct and can be read separately. The result transforms by the determinant on $u,v$, since the original marker symmetry and new site symmetry have opposite signs. It is killed by every replacement from that pair to $H$.

For a highest vector of type $\mu'$ the extended vector is therefore highest with the two final weights one. Its last $q+1-\mu_2$ weights are all one, so these letters also transform by the determinant. No two of them can occur on a common site because this holds for $u,v$ and permutations carry that property to every pair. Thus
$$
                     q+1-\mu_2\le N,\qquad
                     \mu_2\ge s+1+w.                               \tag{5}
$$
The extended highest weight also forces $\mu'_d\ge1$, so $\mu_1=d$ and $r=1$. Equations (2) and (5) give $f\le s-w-1<s$. At maximal $f$ the common-letter argument of Section 3 gives $w=B+1\ge s$, a contradiction. This proves injectivity.

## 5. The final letter avoids large sites

Now impose $\lambda_{a-1}\ge2$, so the last letter $c$ of $H$ has weight $\xi_d=1$ in $F$. Let $C$ be the span of the first $d-1$ letters. Apply the following argument to a failed highest input $F$ at $j=2$.

Consider the terms with $c$ in a large site. After fixing the larger-site monomial, its residual type $\mu'$ cannot have length $d$, since the coefficient uses no $c$. Thus $\mu_1=d-1$, $r=0$, and (3) gives $w\le s+1-f$.

If $f\ge s$, then $w=1$, $f=s$ and the only large site omits all of $A$. It has size $s+B+1>s+1$. Contract one of its letters other than $c$. Any other contribution to this term must still have $c$ on a large site, so the same unique-donor argument as in Section 3 excludes this.

Take the maximal $f\le s-1$ among the terms with $c$ large. The common-letter contraction uses a letter in $A$ and keeps the donor large when of size at least $s+2$. Its output still has $c$ large, so no other terms interfere. Thus $w=B+1\ge s\ge3$. Then (3) gives $f\le1$, so $w-f\ge2$. We always have $\beta_1\le s-f$ by (2), (3) and $w\ge3$ as in Section 3.

At least one full large site $u_{A\wedge v}$ with $v\ne c$ exists. For even $a$ contract at that $v$, retaining the terms with $c$ still large, and use injectivity of multiplication by $u_A$ as in TE, Section 3.

For odd $a$ keep the site carrying $c$ fixed even if it is full, and use the symmetric positions of all other full sites. At a letter in $A$ common to every deficient factor, retain outputs with the original large site carrying $c$. Only the full positions on the smaller tail alphabet $V\setminus\{c\}$ can contribute. Indeed a disappearing donor carrying $c$ would not retain that site, and no large site missing the common letter is present in the required output. The bounds $\ell(\beta)\ge k$, $\beta_1\le s-f$ are unchanged on the residual tensor since $c$ is absent from it. The content and equality argument of TE applies to these positions. This proves that $c$ does not occur on large sites.

Thus $P_c$ has all occurrences of $c,u$ on small sites, with $c$ occurring twice and $u$ once. It is $C$-highest of type $\xi|_C$, and all replacements from $u$ to $H$ kill it. As $F$ is highest,
$$
                           E_{i,c}P_c=P_i\qquad(i<c).
$$
Consequently $P_c$ alone detects the failed highest inputs.

## 6. Integrating while keeping both occurrences small

Let $K_n$ be the module on $n$ sites of threshold $s$ with one $u$, on a small site, killed by all replacements $E_{v,u}$ with $v\in H$. It is stable under the $H$ contractions, since $D_u$ is zero on it. Write $K_n[t]$ for its subspace of $c$-weight $t$, and $K_n^{\rm sm}[t]$ for the part where all occurrences of $c$ are on small sites. These are stable under the $C$ contractions. We use the completed complex $T_C^\bullet$ of [AT, Section 6](../adjacent-tail-a/Proof.md#6-the-completed-derivative-complex), including its determinant twist at negative degrees. In particular $H^0T_C$ measures the joint kernel modulo the image of $D_C$, the ordered product of the contractions on $C$.

We claim that
$$
             P_c=D_CG,\qquad G\in K_a^{\rm sm}[2].                    \tag{6}
$$

**An unrestricted primitive.** Recall the obstruction test of [AT, Section 7](../adjacent-tail-a/Proof.md#7-integrating-inside-the-equations) for one distinguished letter. At $n$ sites and size $ns+b_0$ including $u$, with $b_0>0$, a nonzero $H^0T_H(K_n)$ of $H$-type $\eta$ requires some $i\ge0$ with
$$
                b_0+2+i\le n-1,\qquad \eta_{d-i}\ge b_0+1.           \tag{7}
$$
Here $b_0$ denotes the surplus. In AT the isolated alphabet has rank one for this test. The two free terms in the small-site resolution give a shift by two to the last cokernel. At sheaf degree $i$ the surviving line count is between $b_0+2+i$ and $n-1$. Sorting its power minus one gives the entry at $d-i$ in (7). These steps use the site count only through $n$ and the surplus.

The tuple (4) is obtained by an equivariant map on an input of $H$-type $\xi$ tensored with a single independent $H$ vector. Thus all $H$-types $\eta$ of $P_c$ are obtained from $\xi$ by adding one box. It has $a$ sites and size $as+B+1$. In (7) with $b_0=B+1$ we would need $\xi_{d-i}\ge b_0$, hence at least $b_0$ tail parts at most $1+i\le a-b_0-2$. One of these parts is one. This forces
$$
             D\ge a-1+(b_0-1)(b_0+2)=a-1+B(B+3),
$$
which is impossible. Thus $P_c=D_H W$ in $K_a$. Applying $D_c$ first to $W$ gives a $C$ primitive in $K_a[2]$. We can select the required weights and $C$-type by complete reducibility.

**Removing the large occurrence.** Every small-site coefficient in $K_n$ uses $c$ at least once. To see this, fix the large monomial and take the component whose small sites omit $c$. Replacing $u$ by $c$ then marks a unique small site, so this component must vanish. In particular $K_n[1]=K_n^{\rm sm}[1]$ and $D_c$ vanishes there.

The quotient $K_a[2]/K_a^{\rm sm}[2]$ consequently has exactly one large site containing $c$. Extract it. As a $C$ contraction module the quotient is, up to the parity of this factor,
$$
               K_{a-1}[1]\otimes(c\wedge\Lambda^{\ge s} C).          \tag{8}
$$
The large site becomes zero in the quotient on crossing to small size. Every other large site omits $c$, so extracting the distinguished factor has an inverse by multiplication, with the fixed graded order. All replacement equations are on the small part.

The cohomology long exact sequence shows that (6) follows if $H^{-1}T_C$ of (8) vanishes at type $\xi|_C$. Indeed the class of $P_c$ at degree zero vanishes in the unrestricted module by the first step. Tensoring with the full exterior algebra on $C$ makes the completed complex acyclic by AT, Section 6. The exact sequence from $\Lambda^{<s} C$ to the full algebra to $\Lambda^{\ge s} C$ therefore identifies the obstruction in degree $-1$ with degree zero on
$$
               K_{a-1}[1]\otimes(c\wedge\Lambda^{<s} C).
$$
Filter the last factor by degree. At degree $l<s$ the remaining group is $H^0 T_C(K_{a-1}[1])$ tensored with $c\wedge\Lambda^l C$. Thus a contribution needs a polynomial $C$-label $\alpha\subseteq\xi|_C$ and size $as+B-l$ on the remaining sites, counting $c,u$. The surplus there is
$$
                 b_0=B+s-l\ge B+1.
$$
A $C$-highest representative of type $\alpha$ in this joint kernel is already $H$-highest of type $(\alpha,1)$, since raising out of $c$ would have $c$-weight zero in $K_{a-1}$. It is killed by $D_c$ as well. If (7) holds with $n=a-1$, then $i\ge1$ since the last part is one. Hence $\xi_{d-i}\ge\alpha_{d-i}\ge b_0+1$. This requires at least $b_0+1$ tail parts at most $1+i\le a-b_0-3$ and therefore
$$
                        D\ge a-1+b_0(b_0+3),
$$
again impossible. So every such representative has a full $H$ primitive. Applying $D_c$ first gives a $C$ primitive in $K_{a-1}[1]$. This proves the required vanishing, hence (6). Take a linear choice of the preimages there.

## 7. A single-coordinate lift and highest projection

Write $Y=u_H$ and $X_i=D_iY$. Since $c$ is the last letter of $H$, $X_c$ is up to sign the top symbol on $C$. It is even. Let $N_c=X_c\partial_{X_c}$. Put
$$
                   A_c(F)=D_C\bigl(X_c(1+N_c)^{-1}G\bigr) .          \tag{9}
$$
This adds the determinant of $C$ to $P_c$, giving the desired $H$ weight $\xi+(1^d)$. All $c,u$ occurrences remain on small sites, so $D_c,D_u$ kill the result. All replacements $E_{v,u}$ kill it as well, since the commutators with $D_C$ contain $D_u$ and $N_c$ only counts a large symbol, while $u$ occurs only on small sites. The vector has no $Y$. As $\partial_{X_c}$ commutes with $D_C$ in this algebra,
$$
               \partial_{X_c}A_c(F)=P_c,\qquad
               \partial_{X_i}A_c(F)=0\quad(i\ne c).                  \tag{10}
$$
Here every $X_i$ other than $X_c$ would contain $c$ on a large site.

Use the entire derivative tuple $\nabla_X A=\sum_i X_i\otimes\partial_{X_i}A$, with its first factor the abstract site space isomorphic to $\det H\otimes H^*$. It intertwines $GL(H)$. The tensor $\mathcal P(F)=\sum_i X_i\otimes P_i$ is already highest of type $\xi+(1^d)$ since the partial replacement uses one independent $H$ vector and $F$ is highest. With unitary invariant Hermitian forms and the $X_i$ orthonormal, let $\Pi$ denote orthogonal projection to that highest space, in either module. Then
$$
                \langle\nabla_X\Pi A_c(F),\mathcal P(F)\rangle
                 = \langle\nabla_X A_c(F),\mathcal P(F)\rangle
                 =\|P_c\|^2 .
$$
An intertwiner commutes with these highest projections by the unitary isotypic decomposition. Thus the projected output is nonzero for every nonzero $F$, by Section 5. The projection preserves all required equations, $Y$-freeness and the condition that $u$ occurs only at a small site.

**Separation.** Use the zero-marker inputs first via $\partial_Z$ and all regular inputs in order of increasing $j$, using their leading $u$ sizes $s+k\ge s+3$. For the failed one-marker inputs AT, Sections 5–8, gives outputs detected by $\partial_Y$ with $u$ confined to sizes at most $s+1$. Indeed the same obstruction estimate there requires only $D<a-1+B(B+2)$, $B>0$ and the last $H$ weight one. The new outputs have $u$ confined to size $s$ and have no $Y$. Thus the zero-marker and regular tests eliminate those contributions in any relation, and $\partial_Y$ then eliminates the exceptional one-marker contribution. The remaining two-marker outputs are independent by the projection argument. This proves the theorem. $\square$

## 8. The reduction at two bottom ones

Without the penultimate hypothesis, Sections 1–4 still give all regular contributions and the injective tuple (4) on the remaining two-marker kernel. The one-marker result of [Marked transfers, Section 8](../marked-transfers/Proof.md#8-how-far-the-same-argument-extends) applies separately. Indeed $t=\xi_d$ satisfies $t\le B$ by the numerical primitive criterion there, and with $m=\lceil(e+s-1)/a\rceil$ one has
$$
                    t(a-1)\le D=e+s+1\le ma+2 .
$$
Thus $t\le m$ unless $t\ge a-2$. For $t\le m$ the one-marker outputs have $u$ at size at most $s+t$, strictly below every regular leading size.

At $t=a-2$ all tail parts except $\lambda_2$ are one, so $P_{\rm ex}=s=a+1$ and $e=a(a-4)$. Here $m=a-3$ and $k\ge m+1=a-2$, so only $j\le2$ occurs. At $j=2$ the active ordinary area fills the entire $(a-3)\times(2a)$ rectangle. Since $\rho=((2a)^{a-2})$, a contributing marker must have type $(2a)$ by rectangular duality. But $q=2a+1$ is odd and $\Lambda^2(\operatorname{Sym}^a)$ lacks that constituent, since the Cartan product is symmetric. Thus $j=2$ is absent. The leading site for $j=1$ has size $s+a-1>s+t$, so the one-marker construction suffices and proves the comparison also in this extreme case.

For $2\le t<a-2$, a remaining task is to supply the two-marker kernel with the rank of (4), independently of the one-marker construction. In Section 5 we used that a large site containing $c$ leaves no occurrence of $c$ in the residual tensor. That step does not apply to repeated bottom ones.

## 9. An actual loss in the leading test

For every $a\ge7$ the original two-marker test misses a nonzero leading class of the source for
$$
                 \lambda=(a^2-4a+6,\ 2a,\ a+1,\ 2^{a-4},\ 1).
$$
Here $q=2a$, $s=a$, $P_{\rm ex}=a+1$, $e=a^2-6a+6\ge2a-2$ and $\lambda_{a-1}=2$. Put $w=a-3$, $J=[a-1]$ and take $C,c$ as in Section 5. Then $\xi=((w+1)^{a-1},w^{a-1},1)$.

First, any joint leading input at $j=2$ of this type lifts to the actual source. On the threshold-$s-1$ algebra decompose each contraction into the part preserving the marker count and the part raising it by one, writing $D_i+\delta_i$. The former acts on the active sites with threshold $s$. If $v_m$ is the component with $m$ markers, solve successively
$$
                          D_i v_{m+1}=-\delta_i v_m .
$$
The right hand side is a closed one-cochain by anticommutation in the separate marker counts and the preceding equations. The active degree including the cochain letter is
$$
               as+B-1-(m+1)(s-1)=(a-m-1)s+B+m.
$$
The surplus is greater than one. The first cohomology vanishes by [One excess box, Section B](../one-over/Proof.md#b-the-derivative-complex), also at zero active sites, and highest lifts exist by complete reducibility. The finite recursion starts at $D_i v_2=0$ and ends since the count cannot exceed $a$.

Let
$$
   K=\sum_{\substack{I\subseteq [d]\\ |I|=a-1}}
            \epsilon_I\,u_{u\wedge I}\,u_{H\setminus I},
   \qquad
   L=D_C(X_c^w).
$$
The signs $\epsilon_I$ order $(u,I,H\setminus I)$ relative to a fixed volume. Thus $K$ is the exterior coproduct of the full volume followed by the two-site product, up to scalar. The two orders reinforce because $q$ is even, and all replacements from $u$ kill $K$. In $L$ the threshold is $s$. It is joint invariant, contains no $c$, and is highest on $H$ of weight $((w-1)^{d-1},0)$. It is nonzero. Partition the $2a-2$ letters of $C$ into cuts of sizes $a-2,a-2,2$ on three of the $w$ factors, leaving the others untouched. Each resulting site still has size at least $a$. These omitted sets identify the allocation of contractions up to site permutations. Those contributions reinforce since $X_c$ is even and simultaneous contraction commutes with the graded permutation action.

Strip $u$ from $K$ to obtain one low marker and one small active site, of combined $H$-type $\det H$. Multiply by the second low marker $e_J$ and by the $w$ active sites of $L$, using low-site symmetry. The resulting leading input has type $\xi$ and is killed by the active contractions. The two-tag leading test vanishes since replacing the stripped $u$ by any letter of $H$ gives zero. In (4) the part replacing that stripped $u$ by $c$ also vanishes, leaving, up to nonzero scalar and sign,
$$
                         P_c=u_{c\wedge J}\,K\,L .
$$ Choose an $I\subset C$ of size $a-1$ such that $H\setminus I\ne\{c\}\cup J$. Its $u$ site singles out the summand of $K$. The two other indicated sites contain $c$, are distinct and cannot coincide with a factor of $L$. Hence $P_c\ne0$. This proves that the leading input is nonzero and that the partial replacement detects it. In this example one may obtain (6) simply by using $X_c^w$ in place of $L$, up to the product sign.

At $a=7$ this gives $\lambda=(27,14,8,2,2,2,1)$. The [direct calculation](ordinary.txt) gives source multiplicity $453$ and target multiplicity $3800$. The obstruction concerns the leading test in Section 1. The proof above recovers the missing class and compares the ordinary multiplicities.
