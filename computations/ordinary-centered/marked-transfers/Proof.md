# Marked transfers at adjacent powers

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## Result

Suppose $b=a+1$ and $\lambda\vdash ab$ has exactly $a$ positive parts. Write
$$
   q=\lambda_2=a+s,\qquad e=\lambda_1-q,\qquad B=e-a+1,\qquad
   P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+ .
$$
Let $T$ count the tail parts at most $a$ and $C_0$ those greater than $a+1$.

**Theorem (proposed).** For $s\ge3$ and $P_{\rm ex}=a$ the ordinary comparison
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
holds if
$$
                         e\ge a+s-2.                                 \tag{A}
$$
When $a$ is odd it also holds under the alternative
$$
            T>2s+3+C_0,\qquad B>0,\qquad B(B+1)>s.                     \tag{B}
$$
There is no restriction on the penultimate part.

**Corollary.** At $P_{\rm ex}=a$ no first-row condition is needed for $a\ge2s+20$, or for even $a$ with $a\ge2s+15$. Indeed apply the corollary of [Adjacent powers at a tail excess of a](../adjacent-tail-a/Proof.md), abbreviated AT, when $\lambda_{a-1}\ge2$. For $\lambda_{a-1}=1$ we have $e+s\ge2(a-1)$, so $a\ge2s$ already implies (A).

The [earlier single-letter primitive](../adjacent-tail-a/Proof.md#7-integrating-inside-the-equations) leaves a difficulty when the last two parts are one. Its preimage can already contain the odd symbol $Y$, which squares to zero. This proof uses several ways of adding letters to the marked site. It separates a remaining quotient by the number of small sites, so that taking adjoints on the larger sites preserves the equations on the small ones. Section 8 gives a criterion for the one-marker contribution at general tail excess. The unrestricted conjecture remains open here.

## 1. Parameters and separation

Assume (A) or (B), $s\ge3$ and $P_{\rm ex}=a$. We may suppose $\lambda_a=1$ by the [two-column theorem](../four-slot-transfer/Four.md#1-statements). Use AT, Sections 1–7. In particular, on the odd alphabet $E=H\oplus\mathbb C u$ of dimension $q$, a subset $I$ gives a site symbol $u_I$ of parity $q+|I|$. These generate the free supercommutative algebra. The odd derivation $D_i$ contracts at the letter $i$, discarding results below threshold. Unless specified otherwise the threshold is $s$. A site is small if it has size $s$ and large otherwise.

Set $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and $\xi=\rho'$ on $H$ with the trailing zero omitted. By AT, Section 1, the target is the joint kernel on $a+1$ sites at highest $H$-type $\xi+(1^{q-1})$ with one $u$, killed by all replacements $E_{v,u}$ from $u$ to $v\in H$. The source is filtered by the number of low sites, of size $s-1$ at the source threshold. AT supplies the zero-marker contribution, the regular part of the one-marker contribution, and all higher levels without imposing a condition on $\lambda_{a-1}$. It suffices to treat the exceptional one-marker equations in AT, Section 5.

Put
$$
 \begin{aligned}
 B&=e-a+1,\qquad d=q-1,\qquad t=\#\{i\ge2:\lambda_i=1\},\\
 D&=\sum_{i\ge2}(a-\lambda_i)_+,\qquad
 m=\left\lceil\frac{e+s-1}{a}\right\rceil .
 \end{aligned}
$$
Here $D=e+s$, $B\ge2$ and $B(B+1)>s$. Also $s\le a$ and $a\ge4$. We have $1\le m\le a-2$ since $D\le(a-2)(a-1)$. The inequality $m\le B$ follows from $(B-1)(a-1)\ge s-1$. Finally $t\le m$, since
$$
                  t(a-1)\le D\le ma+1,\qquad t\le a-2.
$$
Indeed $t\ge m+1$ would force $m\ge a-2$.

Every regular positive level of AT, Sections 1–5, has a leading $u$ site of size $s+k$ with active ordinary label of size $k(s-1)+e$ fitting a $(k-1)$ by $(q-1)$ rectangle. Consequently $k\ge1+\lceil(e+s-1)/a\rceil=m+1$. Thus all outputs below with $u$ confined to sizes $s,\ldots,s+m$ can be separated from regular levels by their previous tests.

In the notation of AT, $H=H_0$. Write $Y=u_H$, $\mathcal T=D_H$, $Z_I=D_IY$ where $D_I=D_{i_r}\cdots D_{i_1}$ for $I=\{i_1<\cdots<i_r\}$ and $X_i=D_iY$. Thus $Y$ is odd and $X_i$ even. In particular $\xi_d=t$.

## 2. The required number of inputs

Write $K_N$ for the module on $N$ sites with exactly one $u$ confined to a small site and killed by all replacements $E_{v,u}$ for $v\in H$. Its submodule omitting $Y$ is $K_N^0$. Both are stable under the $H$-contractions, as $D_u$ kills every vector here. The marked obstruction of AT, Section 5, belongs to $K_a$, is joint invariant and has highest $H$-type $\xi$. Its size including $u$ is $as+B$. The primitive of AT, Section 7, with $b_0=1$ gives inclusion in $\mathcal T K_a$ at this type.

Since $Y$ is odd, $K_a=K_a^0\oplus Y K_{a-1}^0$. For $\mathcal T K_a^0$ use $\mathcal T(YG_0)$, which is joint invariant and killed by all $E_{v,u}$. Its $Y$ derivative recovers $\pm\mathcal T G_0$, by absence of the full $E$ symbol and $Y$-freeness of $G_0$. The marker stays at size $s$. These maps preserve the required highest types with determinant shifts understood.

The remaining quotient $\mathcal T K_a/\mathcal T K_a^0$ is covered by
$$
                K_{a-1}^0\big/\sum_i D_i K_{a-1}^0
                        \quad\text{at highest type }\xi .           \tag{P1}
$$
Indeed the map sends $G$ to $\mathcal T(YG)$, and $\mathcal T(YD_iG)=\mathcal T(X_iG)\in\mathcal T K_a^0$. The determinants of $Y$ and $\mathcal T$ cancel. A surjection suffices here.

## 3. Choosing representatives on large sites

Split $K_{a-1}^0$ by the number $p$ of unmarked small sites. A component is the tensor product of the marked small equations on $p+1$ sites with the free super site power on $w=a-2-p$ sites of sizes $s+1$ through $d-1$ in $H$. This decomposition is valid since replacing $u$ only changes the small part and no such replacement creates $Y$. For a nonzero component $p\ge1$, since a single marker could not satisfy every replacement equation.

On the large factor use contractions $D_i^0$ at threshold $s+1$, so they preserve $p$. The actual contractions differ by a term increasing $p$ by one. Up to the usual graded sign $D_i^0$ acts on the large factor alone. Give the one-site wedge basis the orthonormal inner product and use the super symmetric tensor inner product with monomial factorial norms squared. Then the adjoints $(D_i^0)^*$ on the large algebra are the derivations wedging $e_i$ with upper truncation at $d-1$.

Let $\mathcal U$ be the space of highest vectors of type $\xi$ in $K_{a-1}^0$ satisfying
$$
                  (D_i^0)^*G_p=0\quad\text{for all }p,i             \tag{P2}
$$
on their large factors. This space covers (P1). Indeed reduce the least $p$ modulo $\sum_i D_i^0$ to its orthogonal complement. Subtract the actual incoming contractions from the same preimages, so changes elsewhere only occur at larger $p$. Continue in increasing order. The marked equations are preserved throughout. The elimination can be performed before taking highest spaces, since both the orthogonal complements and the boundary spaces are unitary invariant, hence $GL(H)$-invariant, and finite-dimensional representations at the degrees in question are semisimple.

## 4. The outputs

For every $r=1,\ldots,m$ construct an output from the whole of $\mathcal U$. Introduce exterior scalars $\theta_i$ supercommuting with all symbols. On one symbol set $W u_J=\sum_i\theta_i u_{i\wedge J}$, extending linearly over exterior scalars. This is even. Let $\Psi_\theta$ be the algebra substitution replacing each minimum symbol by $\sum_{k\ge0} W^k u_J$ and fixing larger symbols. It commutes with $E_{v,u}$ for $v\in H$, and on the subalgebra with $u$ confined to small sites satisfies
$$
                 D_u\Psi_\theta=\Psi_\theta\sum_i\theta_i E_{i,u}.
$$
On a small symbol the first wedge followed by $D_u$ is the indicated replacement including its sign. Subsequent wedges commute with $D_u$ since their inputs are above threshold. This proves the formula on generators and then on products.

Put $\Psi_I=[\theta_I]\Psi_\theta$ and
$$
                 A_r(G)=\mathcal T\left(Y\sum_{|I|=r} Z_I\Psi_I G\right).
$$
For a basis $e_1,\ldots,e_d$ take $\theta_i$ to be the dual exterior scalars paired with $e_i$. The collected coefficients use $\bigwedge^r H^*$, and contracting with the dual basis of $\bigwedge^r H$ via $D_IY$ adds $\det H$. The factors $Y$ and $\mathcal T$ cancel their determinant weights. Thus $A_r$ has type $\xi+(1^d)$ on $H$ and one $u$ on $a+1$ sites. It is killed by all simultaneous contractions and all $E_{v,u}$, the latter because the commutators with $\mathcal T$ contain $D_u$. There is no full symbol. The unique $u$ site has size at most $s+r$.

Write $G=\sum_K u_{u\wedge K}G_K$ as a $\Lambda^{s-1}H$-valued tensor on the unmarked sites. The leading $u$ size $s+r$ in $A_r(G)$ has coefficient, up to the nonzero signed factor $r!$,
$$
       L_r(G)=\mathcal T(Y E_rG),\qquad
       E_rG=\sum_{|I|=r,K} (e_I\wedge e_K)\otimes Z_I G_K .           \tag{P3}
$$
All tags must go to that one site, and no contraction can strike that site. Both the exterior scalars and the inserted letters alternate, so every order contributes with the same sign. We read this coefficient on the full $A_r(G)$, before any $Y$ derivative. Thus $\mathcal T$ acts only on unmarked factors in (P3).

## 5. Recovering uncontracted equations

Suppose $G\in\mathcal U$ is nonzero but every $L_r(G)=0$. Take its least nonzero $p$. The operators in (P3) never decrease $p$, since $Z_I$ has size $d-r\ge s+1$. At this $p$, after separating the marked and small factors as spectators, the equation is
$$
                \mathcal T^{(s+1)}(Y E_rG_p)=0\qquad(1\le r\le m),    \tag{P4}
$$
with the full $H$ alphabet and threshold $s+1$ on the large sites. The new large-site count is $w+2=a-p$. The old $w$ sites have total size $ws+s+B$. Adding $Y,Z_I$ and subtracting $d$ for the determinant contraction leaves surplus over the new minimum
$$
        ws+s+B+d-r-(w+2)(s+1)=B+p-r-1\ge0 .                          \tag{P5}
$$
Here we used $p\ge1$ and $r\le m\le B$. Therefore the completed degree $-1$ cohomology vanishes by [AT, Section 6](../adjacent-tail-a/Proof.md#6-the-completed-derivative-complex), applied at threshold $s+1$ to the full large algebra allowing $Y$. The weight in (P5) includes the dual determinant of the negative term. Equation (P4) implies that $Y E_rG_p$ belongs to the sum of the incoming contractions there. Reading the coefficient of $Y$ gives
$$
                    E_rG_p\in\sum_i D_i^0 R_{\mathrm{large}}^0       \tag{P6}
$$
with spectators retained, since $E_rG_p$ is $Y$-free and a contraction can never create $Y$. Here $R_{\mathrm{large}}^0$ omits $Y$ and uses the same threshold $s+1$.

For $r=1$, (P2) and the upper cutoff on the $X_i$ imply that $(D_j^0)^* E_1G_p=0$ for all $j$. By (P6), $E_1G_p=0$. Inductively $(D_j^0)^* E_rG_p$ is, up to a common sign, $e_j\wedge E_{r-1}G_p$ for $r\ge2$. Indeed acting on $Z_I$ gives zero unless $j\in I$, in which case it gives $Z_{I\setminus\{j\}}$ with a sign differing from that of separating $e_j$ from $e_I$ by $(-1)^{r-1}$. At position $b$ of $I$ the signs are $(-1)^{r-b}$ and $(-1)^{b-1}$ respectively. The action on the old large sites vanishes by (P2). Thus (P6) gives $E_rG_p=0$ at every step.

## 6. A joint support lemma

Write $F=G_p$. It is $\Lambda^{s-1}H$-valued on $n=a-2$ unmarked sites, with weight $\xi$ and equations
$$
                      \sum_K u_{v\wedge K} F_K=0\quad(v\in H).       \tag{P7}
$$
Suppose $F\ne0$ and $E_r F=0$ for every $1\le r\le m$. Take a nonzero monomial with marker subset $K$ of size $s-1$. Record each site by its omitted set $I$ of basis letters in $H$. There are $a$ letters outside $K$. Call a size-$r$ omitted set, $1\le r\le m$, contained if $I\subset K$. All tested sites are larger than the threshold.

For each $1\le r\le m$ at least one size-$r$ omitted set occurs. Otherwise insert any $r$-set $J$ outside $K$ via $E_r$. The inserted factor is unique at its size and the old marker is recovered by removing $J$, giving a nonzero coefficient. Therefore each such size occurs at most $n-(m-1)=a-m-1$ times.

For every $r$ one occurrence at that size must be contained. Otherwise choose one letter outside $K$ from every size-$r$ omitted set and choose $J$ of size $r$ outside $K$ avoiding all these letters. There are at least $m+1$ available letters. In $E_rF$, the inserted site $Z_J$ is new and none of the other size-$r$ omitted sets lies in the new marker $K\cup J$. The coefficient cannot cancel.

Choose a nonzero monomial minimizing the total number of contained occurrences across all tested sizes. For a given $r$, choose one letter outside $K$ from every noncontained occurrence across all tested sizes and take $J$ of size $r$ outside $K$ avoiding them all. At most $n-m$ letters are forbidden. In the coefficient of the augmented monomial with marker $K\cup J$ a cancellation must come from a contained size-$r$ omitted set $I$, with alternative original marker $(K\setminus I)\cup J$ and $Z_I$ replaced by $Z_J$. The factor $Z_J$ is new, so the original coefficient occurs exactly once up to the fixed ordering signs. No previously noncontained set becomes contained, and the replaced occurrence remains contained. Minimality therefore forces $I$ disjoint from every other contained occurrence. Choosing such an $I_r$ for each $r$ gives $m$ pairwise disjoint subsets of $K$.

For any fixed large-site monomial its small-site and marker coefficient uses every letter of $H$ at least once. Indeed if a letter is absent, apply (P7) with that letter. The resulting small site is the unique one carrying it, so the coefficient is zero. Separating larger sites is valid since (P7) only inserts a minimum-size site. One may also separate the residual weights before applying the equation.

The selected $m$ sites give at least $m-1$ occurrences of each letter, and the small sites together with the marker supply at least one more. Thus $t=\xi_d\ge m$. Since $t\le m$, the final letter lies in exactly one $I_{r_0}$ and in the marker, and no other site besides the selected $m$ contains this letter. In particular every omitted set of size $r_0$ contains the final letter.

Holding all larger sites fixed, every nonzero monomial must now have the final letter in its marker, by the containment condition at size $r_0$. No small site in the selected monomial contains that letter. Applying (P7) with any $v$ outside its marker gives an output with exactly one small site containing the final letter. A cancellation would have to use this same site for the marker replacement, hence can only come from the original monomial. This contradiction proves the lemma and the joint injectivity of the $L_r$ on $\mathcal U$.

## 7. Rank and separation

It follows that $\sum_{r=1}^m\operatorname{rank}L_r\ge\dim\mathcal U$. Choose independent leading outputs at each $r$ separately, allowing different domain choices. They are independent by the greatest occurring $u$ size, and independent of the earlier outputs for $\mathcal T K_a^0$, which have $u$ only at size $s$.

First eliminate the zero-marker contribution by the full-symbol derivative, then regular levels by their previous leading tests, all unaffected by the new outputs. This supplies the entire remaining marked obstruction and removes the penultimate-row restriction under (A) or (B). $\square$

## 8. How far the same argument extends

For an arbitrary tail excess $P_{\rm ex}$ at gap one the identities are
$$
     D=e+s+P_{\rm ex}-a,\qquad
     m=\left\lceil\frac{e+s-1}{a}\right\rceil,\qquad
     B=e-a+1 .
$$
In particular $D$ must not replace $e+s$ in the definition of $m$. Assume $a\ge4$, $s\ge2$, $\lambda_a=1$, $B>0$ and that the single-letter primitive is available. The numerical test in AT, Section 7, still gives this primitive when $D<a-1+B(B+2)$, equivalently $s+P_{\rm ex}-a<B(B+1)$.

For the insertion alone, let $h$ be any integer with
$$
          t\le h\le \min\{a-2,\ B+\lceil a/s\rceil-1\}.
$$
Use $1\le r\le h$ in place of $1\le r\le m$. This suffices because the letter-coverage argument in Section 6 gives $ps+s-1\ge d$, thus $p\ge\lceil a/s\rceil$. It follows that (P5) is nonnegative for every tested size. The support proof uses only $t\le h$. In particular $h=t$ suffices when $t\le B+\lceil a/s\rceil-1$.

Separation from levels having the earlier active rectangle is automatic for $h\le m$. Thus
$$
        t\le \min\{m,\ B+\lceil a/s\rceil-1\}
$$
suffices for this insertion and that separation, independently of other parts of any proposed extension. The inequality $t\le m$ is equivalent to $e+s\ge (t-1)a+2$. It follows, for example, from $P_{\rm ex}\le2a-t-2$ and $D\ge t(a-1)$.

There is an additional separation observation for any regular levels whose marker labels already satisfy $\gamma_1\le l=s+k$. At $j\ge2$ this gives $\gamma'_d=0$, whereas any active odd label $\nu$ has $\nu_1\le k-1$. The tensor-product inequality $\xi_d\le \gamma'_d+\nu_1$ then gives $k\ge t+1$. To see it directly, embed $\mathbf S_\nu H$ in the tensor product of its $\nu_1$ exterior columns and apply vertical Pieri successively to $\gamma'$. At $j=1$ we have $k=a-1\ge t+1$ as well. Thus $h=t$ separates from all such levels even when $t>m$.

Finally, if one uses fewer than $t$ readings, Section 6 still forces $h(h+1)/2\le s-1$ and $h\le a-2-\lceil a/s\rceil$. The selected sites require surplus at least $h(a-1)-h(h+1)/2$, whereas the available surplus on the $w$ large sites over threshold $s$ is only $s+B=e+s-a+1$. Violating any one of those three necessary conditions also proves joint detection, with no bound on $t$.

These statements address the exceptional one-marker inputs. They do not prove the regular higher-marker comparison at arbitrary excess.

**Simplification when using the numerical primitive criterion.** In fact $t\le B$ follows automatically from $D<a-1+B(B+2)$. This is immediate if $B\ge a-2$. Otherwise
$$
                (t-1)(a-1)\le D-(a-1)<B(B+2)\le B(a-1).
$$
Thus whenever that primitive criterion applies we can always take $h=t$ for the insertion. This separates it from all regular levels satisfying $\gamma_1\le s+k$, by the Pieri observation above.
