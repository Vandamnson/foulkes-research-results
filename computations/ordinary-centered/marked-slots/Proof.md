# Marked positions in the ordinary Foulkes comparison

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b>a$, $\lambda\vdash ab$ and
$$
 \mu=(\lambda_2,\lambda_3,\ldots),\quad h=\ell(\mu),\quad M=\mu_1>a,
 \quad D_0=M-a,\quad d=|\mu|,\quad E=d-M,\quad
 z=\lceil\log_2(a+1)\rceil .
$$
Use the parameters
$$
          c=\lceil640d/a\rceil,\qquad B=D_0+\max(D_0,c),
          \qquad L=\lfloor a/32\rfloor .
$$

**Theorem (proposed).** Suppose
$$
                  h\le 2D_0,\qquad a\ge 2^{130} B z^2 .               \tag{1}
$$
Then the ordinary comparison holds,
$$
                    [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

**Corollary.** A sufficient condition at all gaps is
$$
               1\le h\le a/50000,\qquad
                  0< D_0\le a/(2^{142} z^2).
$$
Indeed if $h>2D_0$, use the [fixed-tail comparison](../singleton-angles/Proof.md), equation (2). Otherwise $d\le 2D_0(a+D_0)\le4aD_0$ gives $B\le2561D_0$. In particular each fixed $\varepsilon>0$ permits $D_0\le a^{1-\varepsilon}$ eventually, with arbitrary smaller parts subject to this height bound. The numerical constants are very large. The unrestricted conjecture remains open here.

### 1.1. What changes in the argument

We use [the fixed-tail comparison](../singleton-angles/Proof.md) (F), its [Koszul appendix](../singleton-angles/Koszul.md) and [the area bound](../area-transfers/Proof.md) (A). When $d\le2a+1$ use [pairs and triples](../sparse-increments/Blocks.md), equation (1). When $E\ge256B^2$ use A, equation (1). We may assume
$$
       d\ge2a+2,\qquad a/2<E<256 B^2,\qquad a<512 B^2.
$$
In particular $B\ge640$, $h\le B$, and $B>2^{121}z^2$ in this remaining range.

We count nonlinear positions, those of degree at least two. In the part with few such positions we retain the **least** count that occurs in a nonzero coefficient. This lets us use the actual equations forced by quadratic positions. We then exchange the linear positions with a large donor, leaving a marked position in a list that must eventually be symmetric.

When a short list of the largest positions suffices, ordinary single-letter transfers reduce the cost of erasing a mark to a comparison of partition numbers. If the intervening degrees are crowded, we use higher powers of the transfers. Two marks can then be moved into small classes of equal primitive degrees, and the many remaining distinct degrees allow us to recover their cost.

### 1.2. The increments

Write $f(n,i)=[s_{(ni-d,\mu)}]h_n[h_i]$, and use the path
$$
                 (n,i)=(a+j_0,a+G-j_0),\qquad
              G=\min(b,M)-a,\quad 0\le j_0<G .
$$
At a step put $N=n+1$, $\delta=i-N$, $H=M-i$. The desired sum compares the increases
$$
         C_{n,i}=f(n,i)-f(n,i-1),\qquad
         K_{n,i}=f(N,i-1)-f(n,i-1).
$$
By telescoping and F, Section 1, it suffices to prove $\sum C_{n,i}\le\sum K_{n,i}$. We have
$$
 H,|\delta|<D_0\le B/2,\quad L\ge5120B,\quad
 640\le c\le L/4,\quad P=\lfloor d/(c+1)\rfloor\le L/20,
$$
the last estimate by $P<a/640<(L+1)/20$. Thus all the estimates for F, Sections 2 and 5–6, specified in A, Section 1, apply, with this $c$ and with $\lfloor L/4\rfloor$ shift thresholds independent of $c$.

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

As in F, Section 2.3, take the subspace with fewer than $L$ nonlinear positions at each $j<4L$ with no $i$ in $\alpha$. Call these inputs small. Use the graded bounds of F for all remaining inputs. Cases A, B, C there, with the estimates of A, Section 1, cost less than half of the region of the gain with more than $L$ nonlinear positions. This leaves the subspace with at most $L$ nonlinear positions, called the first target region. It suffices to compare the **sum** of the small inputs against the sum of these regions.

Sections 2–3 use the gain at the same step. Later we use the opposite step $(i-1,N)$ with gain at $i$ sites and cap $n$. This is the step with index $G-1-j_0$. The two allocations are separated by their nonlinear counts.

## 2. The least number of nonlinear positions

For a small input $j=1+q+\ell(\alpha)<4L$, $\max\alpha<i$, take first the subspace with fewer than $L$ nonlinear positions, as in F, counting the donor as nonlinear. **Within** that subspace filter by the least nonlinear count $\ell$ of a term, so that the other terms have at least as many nonlinear sites. This is the opposite of the filtration used in the large cases, and is just a filtration of vector spaces on the kernels. At the leading count $k=j-\ell$ is the number of linear sites. Taking the indicated profile coefficient gives the upper bound
$$
             V_i V_k W_\omega,\qquad \ell(\omega)=\ell-1,\quad
                         2\le v\le i-1 \quad(v\in\omega).              \tag{2}
$$
The full list $\omega$ includes the old high list $\alpha$. Each such input profile occurs only once. Use the same least nonlinear count on the first target region throughout.

For $\ell>B$ use the ordinary transfer from Section 2 of A at the same step. Indeed $x=j+\delta>c$, and $Z_1^{N-j}$ followed by merging $V_x$ with the high list preserves the nonlinear count exactly. On the actual grade the leading operations are unchanged. Section 2 of A gives joint independence in this filtration as well. At fixed target count $\ell'$ and $t=N-\ell'$, every resulting ordinary candidate has degree at least $r=i-t=\ell'+\delta$. These ordinary grades occur only above the cutoff $B$.

For $\ell\le B$, Section 3 uses the whole upper bound (2). Sections 4–8 use a refinement at quadratic positions for the remaining inputs.

### 2.1. A lower bound at a leading profile

Fix a high target profile $\beta$, a low profile $\tau$ of $l$ nonlinear degrees in $[3,c]$ and $t$ linear sites. Assume
$$
          \ell(\beta)+3l\le L,\qquad t-2l\ge c.
$$
Then the full space $W_\beta V_t W_\tau$ on type $\mu$ occurs in the leading coefficient at $\tau$ for the least nonlinear filtration of the first target region. The lifts can have zero coefficients on every other low profile with $l$ nonlinear positions.

To verify this, suppress the high factors and take the dual of the low kernel $L_{t+l}$ at cap $c$. In the polynomial model with factorial pairing, this is the symmetric space of polynomials of degrees between one and $c$ at every site modulo the images of multiplication by the sums of coordinates, dropping terms of degree above $c$. Indeed differentiation is adjoint to this multiplication with the prescribed truncations. Use the tests of [pairs and triples](../sparse-increments/Blocks.md), Sections 2–3. In detail, substitute $v_i=z_i u_i$ and divide by $\prod z_i$. For a nonlinear degree $d$ of $\tau$ use one block of two or three positions according as $d-1$ is even or odd. Within the block put all $u_i$ equal, and put $z_i$ equal to a block parameter times $(1,-1)$ or $(1,1,-2)$ respectively. Set all other $z_i=0$, leaving their $u_i$ free. Extract degree $d-1$ in each corresponding block parameter. The test kills the multiplication relations because the sums of the scaled coordinates vanish. Terms dropped at cap $c$ cannot affect the coefficient since after division they carry exponent at least $c$ at some position.

Every active block needs at least one nonlinear position, and only the at most $3l$ block positions can be nonlinear. At exactly $l$ nonlinear positions the test sees only $\tau$, one position per block. On this profile the sum over assignments gives nonzero scalar multiples of the transfers of one or two letters from $V_t$ to each $V_d$. The block scalars are $2$ and $2-2^{d-1}$, nonzero for the indicated $d$. The product is injective by the strings since the final donor degree is at least $t-2l\ge c$. This also handles $l=0$. Consequently the duals of these tests lift arbitrary coefficients at the prescribed profile, supported between $l$ and $3l$ low nonlinear sites. Projection onto the required type is harmless, since these profile and support conditions are equivariant.

## 3. Exceptional inputs with one large donor

Take $\ell\le B$ in (2). Include here either $k\ge512B$ or $k<512B$ and $\max\omega=v\ge1024B$. We work at the same staircase step, creating a target nonlinear count strictly greater than $B$. All outputs will use Section 2.1.

If $k\ge512B$, retain all old slots, and put $\widetilde\omega=\omega$. Otherwise separate one $V_v$ by polarization and put $\widetilde\omega=\omega\setminus\{v\}$. Choose an integer $u\in[i-4B,i-2B]$ absent from $\widetilde\omega$. Transfer one letter from $V_i$ to each slot of $\widetilde\omega$ below $u$. Write $b_0$ for their number. This leaves donor degree $i-b_0$ and creates a shifted list $\omega'$ with all old entries in $[3,i-1]$. The transfers are injective since $b_0\le B$ and the receivers start below $i-2B$. Equal levels move together and different levels remain distinct.

Choose $64B\le p\le96B$ integral and create $p$ cubic sites by Veronese insertion $A_3^p$ on $\omega'$.
* In the first case use $V_k$, leaving $k'=k-3p\ge224B$.
* In the second use $V_v$, then move another $\sigma=\lfloor p/8\rfloor$ letters to the old linear aggregate, giving $k'=k+\sigma$. Retain the old degree $y=v-3p-\sigma\ge724B$ separately. This last transfer is injective since $k<512B$. Exclude $p$ for which $y\in\omega'$, at most $B$ choices.

Both insertions are injective by [Veronese transfers](../veronese-transfer/Comparison.md), Theorem 1, since the remaining donor has degree at least $B$, exceeding the number of old cubic sites. We work on actual profile coefficients and do not need a translation commutator for this operation.

Set
$$
       \ell'=\ell+p+1,\qquad t=N-\ell',\qquad
           r=i-t,\quad r'=r-b_0,\quad
             r_1=\lfloor r'/4\rfloor,\quad r_2=r'-r_1 .
$$
Then $p-B/2<r'\le p+1.5B+1$, so $0.99p\le r'\le1.03p$. In fact $r'=\ell+p+1+\delta-b_0$ with $b_0\le\ell-1$. Choose $0.80r'\le z'\le0.83r'$ integral and let $x=r'+k'-z'$, excluding $x=z'$. Then $z'<r$, $z'\ge r_2$, $x\ge r_1$ since $k'\ge0.12p$, and both degrees exceed $c$. Also $x<5L$ since in the first case $k'\le k<4L$ and in the second $k'\le524B$. Polarize $V_{k'}$ into $V_{x-r_1}V_{z'-r_2}$ and apply the transfers
$$
 V_{i-b_0}V_{x-r_1}\longrightarrow V_{i-b_0-r_1}V_x,
 \qquad
 V_{i-b_0-r_1}V_{z'-r_2}\longrightarrow V_t V_{z'} .
$$
Merge both new slots with equal old levels by averaging. These are the two successive labelled transfers of A. The final profile includes $p$ additional cubic sites, then $x,z'$ and the untouched or shifted old slots with $y$ restored when applicable. The nonlinear count $\ell'\le98B$ ensures the support condition of Section 2.1, since $3\ell'<L$ and $t-2\ell'\ge c$.

### 3.1. Separating the assignments

Fix the output profile, $u,p$, and either the first case or the second with $y$ specified. Then $b_0$ is known. Indeed $x,z'$ are below $u$, the additional cubics are below $u$, and the shifted entries originally below $u$ lie at most $u$, whereas the others are strictly above $u$. Remove $y$ first in the second case. Explicitly $b_0$ is the count of the resulting nonlinear degrees through $u$ after removing $y$ if applicable, minus $p+2$. Thus the two transfer lengths are common.

Apply the Koszul independence test (7) of F first to the second transfer and then to the first. In the second transfer the first-row allowance is $H+b_0+r_1<r_2$ since $H\le B/2$, $b_0\le B$ and $r'\ge63B$. The ordinary inputs at the same output factor through this same transfer order $r_2$, by $E_{A0}^{r}=E_{A0}^{r_2}E_{A0}^{r-r_2}$. Their candidate degrees are at least $r$, strictly above $z'$. After undoing the second transfer for each $z'$, the first transfer has allowance $H+b_0<r_1$. In both uses the quantity $R_0$ in (7) is at most $r+H<3L$, the number of candidate labels is at most $L/20$ by the high count and all their degrees are below $5L$. Hence $s_0\le2$ and $3(3L+L/20)+4\cdot5L<32L\le M$ suffice. As in A, the averaging at equal degrees gives independent labelled placements and the second split factor is a common spectator at the first transfer.

Given $x,z'$, the value $k'=x+z'-r'$ recovers $k$. Remove $x,z'$ and, when present, $y$, then remove $p$ cubic positions. Undo the shift by decreasing all levels through $u$ by one. In the second case restore $v=y+3p+\sigma$. This recovers the entire input. Thus each group is jointly injective modulo the ordinary images. More precisely, within the graded space of a fixed nonlinear count, project the ordinary images to the separate profiles used here. Their projections still factor through the stated labelled transfers, since these act only on the distinguished and high slots. The present images have zero intersection even with these projections. Section 2.1 supplies the entire profile subspaces in question separately in the grade. The sum of their dimensions after subtracting the projected ordinary dimensions therefore fits in the quotient by the actual ordinary images. Indeed the direct sum of complements within the separate profiles injects into that quotient.

Every input has at least $B$ choices of $u$, then $31B$ choices of $p$, then at least $0.03r'-2\ge1.8 B$ choices of $z'$. Each output has at most $2B+1$ choices of $u$ and at most $B$ choices of $p$ by $\ell'=p+\ell+1$. There are at most $B+2$ further possibilities because $y$ can be selected only among at most $B+1$ high positions. The resulting count is cheaper than the forward count. This handles all inputs in this section at nonlinear count greater than $B$.

## 4. Quadratic slots

### 4.1. The harmonic condition

Use one distinguished slot $0$ of degree $t$ and $\nu$ labelled slots $A$ of degree two. Write $E_{jk}=y_j\cdot\partial_{y_k}$ as in F and
$$
   T_{t,\nu}=\left[\ker(E_{0A}:1\le A\le \nu)
              \ \text{in } V_t\otimes (V_2)^{\otimes \nu}\right]^{\mathfrak S_\nu}.
$$
Equivalently take the quotient by the sum of the images of $E_{A0}$ at these degrees, followed by invariants. Indeed the orthogonal complement in the factorial metric realizes it, and all spaces are equivariant.

In (2), if $\omega$ includes $\nu$ quadratic positions, the actual leading coefficient belongs to the smaller module obtained by replacing $V_k\operatorname{Sym}^\nu V_2$ by $T_{k,\nu}$. To see this, take the derivative equation at one fewer nonlinear site. The only possible terms differentiate a quadratic site. The output profile determines the input uniquely, by replacing a linear bracket by a quadratic. In the polynomial model, differentiating the bracket in direction $j$ and merging the resulting singleton into $V_k$ gives the coefficient of $(y_A)_j$ in $E_{0A}F$ for the leading coefficient $F$. Indeed on a quadratic form this is evaluation of its gradient in direction $j$ at the singleton variable. Equal slots contribute identical expressions by symmetry. Hence all these coefficients vanish.

Write $\operatorname{Sym}^\nu V_2=\bigoplus_\eta S_\eta V\otimes U_\eta$. Then
$$
                  T_{t,\nu}=\bigoplus_{\eta_1\le t}
                            S_{(t,\eta)} V\otimes U_\eta .              \tag{3}
$$
Use zero for shapes outside the letter dimension. Include all multidegrees first and use Cauchy decomposition under the letter group and the slot group. In a slot irreducible of highest weight $\rho$, the simultaneous kernel of the raisings $E_{0A}$ is irreducible under the remaining slot group, with degree $\rho_1$ at zero and remaining highest weight $(\rho_2,\ldots)$. Indeed it is stable under the remaining slot group, and each of its highest vectors for that group is highest for the full slot group. Taking the weight of twos at the remaining slots and the symmetric invariants is exactly the multiplicity $U_\eta$. This proves (3).

In particular for $i\ge k$ we have an equivariant injection
$$
                         V_i T_{k,\nu}\ \hookrightarrow\ V_k T_{i,\nu}.       \tag{4}
$$
In horizontal Pieri, a type obtained from $(k,\eta)$ by adding $i$ boxes has first row at least $i$ and second row at most $k$. All remaining interlacings are unchanged when $k,i$ are interchanged. Thus it also occurs from $(i,\eta)$ by adding $k$ boxes, separately on each multiplicity space.

### 4.2. An elementary projected transfer

Keep the labelled quadratic slots and one more labelled slot $J$ of degree $w$. On the quotient by the images of the $E_{A0}$ at the quadratic slots, $E_{J0}$ is well-defined since these operators commute. The map
$$
                     T_{p,\nu} V_w\longrightarrow T_{p-1,\nu} V_{w+1}
$$
induced by $E_{J0}$ is injective if $p>2\nu+w+1$. The same holds for ordered quadratic slots. Indeed the Koszul complex for all $E_{A0}$ and $E_{J0}$ has zero first homology at the output multidegree. The ordinary Laplacian there has positive part plus $pI-\mathcal B$ on exterior degree one, by Section 3 of the Koszul appendix to F. The first row bound on the remaining slots is at most their total degree $2\nu+w$ on the one-chains, giving positivity. A relation on $J$ modulo the other images lifts to a relation among all the maps. Since every such relation is a sum of pairwise Koszul relations, its $J$-entry is in the other images. This proves injectivity after passage to the quotient, and then on symmetric invariants.

### 4.3. Bounded lifts with quadratic positions

Extend Section 2.1 to allow $\nu$ quadratic slots among the $l$ low nonlinear positions. It is enough here to assume $l\le B$, $t\ge a-B$. If $\tau$ is the multiset of the other low nonlinear degrees, the desired leading coefficient is now
$$
                             W_\beta T_{t,\nu} W_\tau .
$$
Use the same tests as before on the entries of $\tau$. On each quadratic position use a triple with directions $u,v,u+v$ and coefficients $1,1,-1$, extracting exponent one. The support argument in Section 2.1 remains valid. At the leading count the adjoint of this triple evaluation contributes
$$
 u_A^2 v_0(u_0+v_0)+v_A^2u_0(u_0+v_0)-(u_A+v_A)^2u_0v_0
                    =(v_0u_A-u_0v_A)^2 ,
$$
where the subscript denotes the slot receiving the indicated letter. A common scalar factor is irrelevant. The subscript $0$ denotes a factor in the aggregate of singleton slots after symmetrization.

First ignore the extra singleton letters that the blocks of $\tau$ transfer. For $p\ge2\nu$, products of the displayed squares, one for each labelled quadratic position, times arbitrary monomials in slot zero of degree $p-2\nu$, span the ordered harmonic space at degree $p$. Averaging gives $T_{p,\nu}$. To see the spanning statement, use the Cauchy argument of (3). Each ordered harmonic piece is spanned by projections of products of highest flag minors, under letter transformations and transformations on the remaining slots. Indeed the product of the initial minors for the columns of $(p,\eta)$ is a common highest vector, and these transformations generate the letter module and the slot parabolic kernel respectively. Each minor has the initial slot and initial letter. For a minor of size $k+1$, $k\ge1$, multiplying it by $y_{0,1}^{k-1}$ gives the determinant of the $k$ by $k$ matrix of two-by-two minors with common initial entry $y_{0,1}$. This follows by elimination in the first row. There are enough one-entry minors because $p\ge|\eta|=2\nu$. On expansion and projection onto the prescribed multidegrees, each labelled quadratic slot occurs in precisely two of the two-by-two minors, all with the common initial letter. Polarization of the displayed square in its second letter gives every such product at a slot. This proves spanning.

Now insert the blocks for $\tau$. For an entry $d\ge3$ let $e=1$ or $2$ be the extra singleton count on its block. The adjoint contribution from its common direction spans the polarization of $V_{d+e}$ into $V_d$ and $e$ more singleton letters. These last multiply slot zero, preserving its harmonic conditions. In sequence this is the transfer
$$
                   T_{p,\nu} V_{d+e}\longrightarrow T_{p+e,\nu}V_d
$$
in the direction toward slot zero. It is surjective by duality from Section 4.2 applied $e$ times, using $p\ge t-2l\gg 2\nu+c$. Performing all these transfers and averaging equal slots therefore gives every claimed coefficient at the prescribed leading profile. All the underlying tests vanish outside the support range of Section 2.1. This proves the extension.

## 5. Primitive coordinates

Consider the type $\mu$ in a labelled product with distinguished position $0$ of degree $t$, $\nu$ quadratic positions taken with it in the quotient model for $T_{t,\nu}$, and $m$ active positions of degrees $x_1,\ldots,x_m$. Allow any fixed spectator factors. Use powers
$$
            X_j=E_{j0}^{q_j},\qquad q_j\ge1,\qquad
            \Delta_j=q_j(\mathbf e_j-\mathbf e_0).
$$
These are ordinary powers and commute on the quotient. Use $\mathbf u=(t,x_1,\ldots,x_m)$ and let $F(\mathbf u)$ denote this space, with zero for any negative degree. Let $P(\mathbf u)$ be a complement to the sum of incoming images $\sum_j X_j F(\mathbf u-\Delta_j)$. Take such complements equivariantly, including for permutations relabelling positions with their powers. One can use orthogonal complements in the factorial metric on the quotient model.

**Lemma 1.** Suppose $M-t\le2B$, $\nu+m\le 2B$. Each of the following settings gives a direct sum
$$
 F(\mathbf u)=
   \bigoplus_{\alpha\in\mathbb N^m} X^\alpha
        P\left(\mathbf u-\sum_j\alpha_j\Delta_j\right),                 \tag{5}
$$
with each indicated map on the complement injective.

1. All powers are one and $2\nu+\sum x_j<a/4$.
2. The powers are a common $Q\ge2$ except at up to two active positions with power one. All $x_j\le X\le2^{23} B$ and $Q-1\ge 32BX/a$.

The decompositions hold as well at all predecessors obtained by undoing some of the indicated transfers. We call the initial position degrees in each summand the primitive degrees. Terms with distinguished degree above $M$ vanish by Pieri.

### 5.1. The relations

Include the quadratic positions as additional directions with power one, before their quotient and symmetry. We show that all relations among the incoming maps are generated by their pairwise commutations. This suffices for the same assertion on the harmonic quotient. In fact a relation there lifts to a relation including those extra directions. Each pair involving an extra direction dies on the active entries in the quotient. Taking invariants for permutations of the quadratic positions is exact.

For the first setting, the exterior-degree-one Koszul Laplacian at the output has lower bound $(t+1)I-\mathcal B$ as in Section 4.2. The largest eigenvalue of $\mathcal B$ is bounded by the total remaining nonspectator degree, below $a/4$. Since $t\ge a-2B$, there is no first homology.

For the second setting we give details of the modification to the [Koszul appendix](../singleton-angles/Koszul.md). The complex on the powers computes the same graded Tor as the complex on $Y_j=E_{j0}+\sigma Z_j$ with $Z_j$ multiplication by the truncated variable of exponent limit $q_j$, as there. In particular $Z_j=0$ on the power-one directions. This follows by exactly the change of variables over the truncated ring in Section 2 of that appendix. Take $\sigma^2=4B/(Q-1)$, and let $c_j$ be the truncated exponents and $C=\sum c_j$. Extend $x_j$ by degree two at each quadratic position.

At exterior degree one, on the block of these exponents, $E_{00}=t+C+1$. Drop the positive semidefinite part of the Laplacian. By the same commutator calculation the lower bound on the block is $T-W$ with
$$
 \begin{gathered}
   u=t+C+1+4B-M\ge C+2B,\qquad
   T=(M+u)I-\mathcal B,\qquad \mathcal B_{jk}=E_{kj},\\
   W=\operatorname{diag}(w_j),\qquad
   w_j=4B\ \ (q_j=1),\qquad w_j=8Bc_j/(Q-1)\ \ (q_j=Q).
 \end{gathered}
$$
We have $-2BI\le\mathcal B\le MI$ by the Casimir estimate there, and $0\le W\le8BI$. Also $\|\mathcal B_{jk}\|\le\sqrt{x_jx_k}$. Off the diagonal, on component $k$ we transfer one letter from degree at most $x_j$ to degree at most $x_k-1$ and use the two-position strings of F, Section 3.1. On the diagonal the bound is immediate. By Cauchy–Schwarz, applied to $(\sum_j\sqrt{w_j x_j}\|f_j\|)^2$,
$$
 \|W^{1/2}\mathcal B W^{1/2}\|
       \le\sum_j w_jx_j
       \le4B(2\nu+2X)+8BXC/(Q-1)
       \le 2^{27}B^2+aC/4 .
$$
Use the secant upper bound of the appendix for $(M+u-y)^{-1}$ on $[-2B,M]$. It gives
$$
 \|W^{1/2}T^{-1}W^{1/2}\|
 \le\frac{8B+(2^{28}B^2+aC/4)/u}{M+2B+u}
 \le\frac{8B+a/4}{M+2B+u}<1
$$
by (1). Consequently $T-W>0$, proving the desired vanishing of first homology. This establishes the relation statement in both settings. The hypotheses persist at every nonzero predecessor.

### 5.2. From relations to a direct sum

The formal sum in (5) maps onto $F(\mathbf u)$ by induction on $M-t$. For injectivity, in a formal relation the term at $\alpha=0$ vanishes by the choice of complement. Write the rest as $\sum X_j f_j$ by taking one formal variable out of each monomial. Their images give a tuple of coefficients in a relation. Express it as a sum of pairwise Koszul relations and lift their coefficients to formal sums using surjectivity at earlier degrees. Subtract those formal pairwise relations from the tuple $(f_j)$. The remaining entries all map to zero at strictly earlier degrees, hence are zero by induction. The original formal sum was unchanged by the subtraction, proving (5).

### 5.3. Changing two powers

Suppose two positions $A_1,A_2$ use power one and all others use $Q$ in setting 2. Use subscripts $\mathrm{mix}$ and $Q$ on complements for this choice and the uniform choice, respectively. From a mixed primitive degree $\mathbf v$, increase the two selected coordinates by $u_1,u_2$ with $0\le u_j<Q$, decreasing the distinguished degree by their sum, to give $\mathbf v'$. At points in the range of the lemma there is an injection
$$
       P_{\mathrm{mix}}(\mathbf v)\longrightarrow P_Q(\mathbf v')
$$
obtained by applying $E_{A_1,0}^{u_1}E_{A_2,0}^{u_2}$ and projecting modulo all the incoming uniform powers. Indeed in the mixed expansion (5) at $\mathbf v'$, the indicated summand has the two exponents below $Q$ and every other exponent zero. Each incoming uniform power has expansion supported on the other summands, by (5) at its predecessor. This proves the injection. It is equivariant for all simultaneous permutations respecting the two ordered positions, and natural under relabelling these positions. We will use it separately on individual summands, with the ordered marks and offsets still recorded.

## 6. Forgetting a mark on a short list

Let $\mathbf P_m$ be the permutation module on $m$ letters and $\mathcal A_m(n)=\operatorname{Sym}^n\mathbf P_m$, the permutation module on exponent vectors of sum $n$.

**Lemma 2.** Suppose $m\ge r\ge1$, $0\le v_0\le v_1\le2B$ and
$$
             v_1-v_0\ge 2^{14}z(\sqrt B+B/r).
$$
Then $\mathcal A_m(v_1)$ contains at least $a^{60}$ copies of
$\mathbf P_m^{\otimes f}\otimes\mathcal A_m(v_0)$, for $0\le f\le2$.

We first compare a single mark with half the stated gap, rounded down. Let $p_m(v)$ count partitions of $v$ into parts at most $m$, using zero for negative $v$. The multiplicity of the Specht module of shape $\lambda\vdash m$ in $\mathcal A_m(v)$ is
$$
        \sum_{T\in\mathrm{SYT}(\lambda)}
             p_m(v-\operatorname{comaj}(T)),\qquad
       \operatorname{comaj}(T)=\sum_{j\in\mathrm{Des}(T)}(m-j).
$$
Indeed grouping exponent vectors by the histogram of the exponents and applying Young's rule gives the semistandard tableaux of shape $\lambda$ with nonnegative entries of total sum $v$. Standardize ties from left to right. At a descent of the standard tableau the weakly increasing sequence of entries must increase strictly. Subtract the compulsory increases to get an ordinary partition with at most $m$ parts. This proves the formula.

Tensoring with $\mathbf P_m$ is restriction to $\mathfrak S_{m-1}$ and induction back, by the tensor identity. On restriction one polynomial variable is free. Thus for each corner removed from $\lambda$ and each standard tableau $T$ of the remainder, the contribution at the lower degree $v_0$ is
$$
             \sum_{j=0}^{v_0}p_{m-1}(v_0-j-\operatorname{comaj}(T)).
$$
Write $w=\operatorname{comaj}(T)$, ignoring $w>v_0$. Append $m$ in the removed corner. This is a bijection from the corner and tableau pairs to the full standard tableaux, and the comajor index increases by at most $2\sqrt{B}+1$. Indeed every old descent adds one to its contribution, there are at most $\sqrt{2w}$ old descents by distinctness of the positive summands, and there may be one new descent at $m-1$.

The following elementary estimate allows $m$ to be much smaller than $\sqrt B$. Put
$$
                  W=\left\lceil16(\sqrt B+B/m)\right\rceil .
$$
For $W\le n\le2B$, logarithmic differentiation of the generating function $\prod_{j=1}^m(1-x^j)^{-1}$ gives
$$
  n p_m(n)
     =\sum_{j=1}^m\sum_{l\ge1} j p_m(n-lj)
     \ge p_m(n-W)\sum_{j\le\min(m,\lfloor W/2\rfloor)}j\lfloor W/j\rfloor
     \ge 8B p_m(n-W).
$$
Indeed $p_m$ is nondecreasing by adding ones, each retained summand in the last sum is at least $W/2$, and both $mW/2$ and $\lfloor W/2\rfloor W/2$ are at least $8B$. Thus each increase by $W$ multiplies the count by at least four.

If the gap for one mark is at least $\lfloor2^{13}z(\sqrt B+B/r)\rfloor$, after the comajor increase it still allows $100z$ such steps. The count for the full tableau is therefore at least $4^{100z}p_m(v_0-w)$, while the contribution for the removed corner is at most $(2B+1)p_m(v_0-w)$. This gives the factor $a^{60}$. Apply twice with an intermediate integer degree for two marks. For zero marks use the trivial summand in $\mathbf P_m$. This proves Lemma 2. Restriction preserves all these embeddings.

### 6.1. Application to positions of large degree

Take $m$ active slots, $f\le2$ of them marked in order. Assume all starting degrees exceed a cut $w\ge2$. Let the distinguished degree be $t+U$, where $U$ letters are to be redistributed to active slots. Assume that Lemma 1, setting 1, holds at every proposed output. Let
$$
         m\ge r,\quad U\ge 2^{14}z(\sqrt B+B/r),\quad M-t\le2B .
$$
At fixed parameters and spectator factors, take the sum over the permitted starting profiles with the ordered marks recorded separately and all equal unmarked slots symmetrized. Then the unmarked profiles at $t$ with all active levels above $w$ give at least $a^{60}$ times the multiplicity of these inputs. Here each possible starting list with its ordered marks is counted at most once.

Indeed one can realize these symmetric products as invariants in the direct sum over all labellings. The stabilizer of a labelled datum permutes exactly its equal unmarked positions. Apply (5) with power one, grouping by the unordered primitive degrees on the active slots. Fix a representative $\mathbf v=(v_1,\ldots,v_m)$ with stabilizer $\Gamma\le\mathfrak S_m$. The distinguished primitive degree is fixed by total size, so the primitive coefficient module $P$ is common. The source summands are indexed by exponent vectors of a fixed sum $T$ with $T+U\le2B$, and by the ordered marks. The group acts on the coefficient and these indices diagonally. Invariants across the orbit of the primitive list are the $\Gamma$-invariants here.

Subtract $\max(0,w+1-v_j)$ from each exponent at both source and target. This is equivariant under $\Gamma$. The permitted source indices now give a subrepresentation of $\mathbf P_m^{\otimes f}\otimes\mathcal A_m(v_0)$ for $v_0=T-\sum_j\max(0,w+1-v_j)$. On the target we have the whole $\mathcal A_m(v_0+U)$. Use Lemma 2, tensor with $P$ and take $\Gamma$-invariants. Summing over primitive lists proves the claim.

## 7. Selecting the positions

We have left the inputs of (2) with
$$
             \ell\le B,\qquad k<512B,\qquad
             v=\max(\{k\}\cup\omega)<1024B .
$$
Let $\nu$ be the number of quadratic slots, and $\omega_+$ the remaining old degrees at least three. By Section 4.1 we can bound the leading coefficient by
$$
                   T_{i,\nu}\,V_k W_{\omega_+}.                       \tag{6}
$$
Here we have used the exchange (4). The position $V_k$ is marked and can start in degree zero. All the constructions in Sections 7–8 use the opposite step, with $i$ target sites and cap $n$. Their nonlinear count $\ell'$ will be at most $B$, and the final distinguished degree is $t=i-\ell'$. This leaves exactly $\ell'$ letters from $i$ to transfer. The final harmonic factors $T_{t,\nu}$ and all other leading profiles are available by Section 4.3. Indeed $t\ge a-B$, $3B<L$ and the final degrees other than the linear aggregate will all be at most $2^{23}B<n$. The aggregate itself stands for $t$ linear sites.

Set
$$
             r=\lfloor a/(2^{18}v)\rfloor,\qquad
             D=\left\lceil 2^{14} z (\sqrt B+B/r)\right\rceil.
$$
The number of entries of $\omega_+$ exceeds $2^{17}r$, since
$$
            |\omega_+|=d-i-k-2\nu>a/2 .
$$
In particular $\ell v>a/2$, $r<\ell/2^{17}$ and $r\ge a/(2^{19}v)\ge1$. We use
$$
             D\le 2^{15}z\sqrt B+2^{34} z Bv/a .                     \tag{7}
$$

In each of the next constructions we separate the $r$ largest degrees of a specified old list. Split a repeated group by polarization if needed. Let $w$ be the largest degree left in the list, so $w\ge3$. Increase every separated degree by one from the distinguished position. By Section 4.2 these transfers are injective, and they commute and respect equal-slot symmetries. All $r$ positions now exceed $w$. Additional marked positions can be used above the same cut. The total at these at most $r+2$ positions and the quadratic ones, even after all transfers, is at most
$$
                   (r+2)v+2B+B<a/4 .
$$
Thus Section 6.1 applies whenever $U\ge D$ letters are left to distribute among the active positions. Every preliminary transfer from the distinguished position used here is injective by Section 4.2 since its degree stays at least $a-B$ and all receivers are at most $v+B$.

### 7.1. One very large degree

Suppose $v>2^{20}\ell$. We have $v^2>2^{19}a$, so $D<v/2^{30}$ by (1) and (7). Take a position of degree $v$ to be the donor of new cubics. Use the mark if $k=v$, and otherwise separate one such old position by polarization. Select and raise the $r$ top positions of the other old list as above. There are still more than $r$ old positions before this selection.

Choose an integer
$$
            v/2^{14}\le p\le v/2^{13}
$$
and insert $p$ cubic sites from the chosen position by the Veronese transfer of Section 3. These cubics join the old unselected cubic sites. Require that $y=v-3p$ differ from every unselected old degree. This is possible since the interval provides more than $\ell$ choices, and $y$ decreases strictly with $p$. Also $y>v/2>\ell$ so the insertion is injective and $y>3$.

If the cubic donor was an old position, also increase $k$ from the distinguished position to some $y'\in[\max(k,4),k+\lfloor p/8\rfloor]$ different from $y$ and from every unselected old degree. This is possible since $p>64\ell$ and $\ell>2^{17}r$. Keep each of $y$ and $y'$ when present as a separate spectator if at most $w$, and as a mark on the active list otherwise.

The nonlinear count is $\ell'=\ell+p\le B$ since $v\le1024B$. The remaining number of letters is at least $\ell+p-r-p/8>D$, so Section 6.1 gives the factor $a^{60}$. At fixed parameters the starting data there recover the original input. Remove the marks or their separate spectator positions, remove $p$ cubic slots, undo the increases on the $r$ active unmarked positions, and restore the cubic donor and $k$. All old unselected slots stay at most $w$.

### 7.2. Using the mark or a vacant degree

From now on $v\le2^{20}\ell$. Then $\ell>2^{-11}\sqrt a$ and
$$
              \ell>2^{54}\sqrt B\,z,\qquad
              D<\ell/2^{30},\qquad r+D<\ell/2^{16}                  \tag{8}
$$
by (1) and (7). Take $\ell'=\ell$. Choose the largest $r$ entries of $\omega_+$ and let $w$ denote the largest remaining one. Write $J=k+\ell-r-D$.

* If $J\ge w+1$, raise the selected positions by one each and increase the mark to $\max(k,w+1)$. Give the mark and those positions to Section 6.1 with $U=\ell-r-(w+1-k)_+\ge D$.
* If $J\le w$ and some $y\in[\max(3,k),J]$ is absent from the unselected old list, again raise the selected positions by one each. Increase the mark to $y$ and keep it as a separate spectator. Apply Section 6.1 with $U=\ell-r-y+k\ge D$.

Again the starting data with the parameters recover the input by undoing the indicated operations. In all the applications in Section 7, choose any one permitted assignment per source profile. For counting groups we may fix the case, $\ell,k,v,w,r,p,y,y'$, the cubic donor choice and which positions are marked. Use dummy values for absent parameters. At a given output this allows fewer than $a^{16}$ groups since each displayed integer is at most $a$, the number of discrete choices is bounded by $100$, and $a$ is large by (1). At fixed cut $w$ the output itself records the spectator profile, since these positions are precisely the nonlinear entries through $w$. Thus no additional factor for the spectators is needed. Summing the inequalities with factor $a^{60}$ allows even complete overlap of the groups, at a cost below $a^{-40}$ of the first target region with nonlinear count at most $B$.

## 8. A consecutive interval of old degrees

We have left only the inputs of Section 7.2 with $J\le w$ for which every integer in
$$
                  [\max(3,k),\,k+\ell-P_*],\qquad P_*=r+D,
$$
occurs in $\omega_+$. We have $P_*<\ell/2^{16}$, $v\le2^{20}\ell$, and (8). Here we do not raise the $r$ top positions. Keep $\ell'=\ell$ and $t=i-\ell$.

Use (6), with $m=\ell-\nu$ active positions including the mark at $k$. Thus $m\ge\ell-P_*-1$ and $v\ge\ell-P_*$. As a second ordered mark separate one largest old nonquadratic degree $d_2$ by polarization. Keep the other repetitions. Set
$$
                  Q=\left\lfloor\frac{\ell}{2^{14}z}\right\rfloor .
$$
Then $Q\ge9\sqrt B$ and $Q-1\ge 64 Bv/a$ by (1) and (8). Thus Lemma 1, setting 2, applies with $X=2v$ for all the degrees below, both with power one at the two marks and with uniform power $Q$.

### 8.1. The two marked positions
Use (5) with power one at the two marks and power $Q$ elsewhere. Fix a nonzero mixed summand, with primitive degrees $\gamma_j$, marked indices $1,2$, power-one exponents $e_1=k-\gamma_1$, $e_2=d_2-\gamma_2$, and unmarked exponents $\alpha_j$. Thus the original unmarked levels are $d_j=\gamma_j+Q\alpha_j$ with $3\le d_j\le v$. Put $T=\sum_{j>2}\alpha_j$. On this summand the distinguished primitive degree is $i+e_1+e_2+QT\le M$, so $T\le2B/Q$.

Among the unmarked $\gamma_j$ there are at most
$$
                         E_*=P_*+4+2B/Q
$$
entries beyond the first of each value. Indeed there were at least $\ell-P_*-3$ distinct old unmarked degrees by the consecutive interval at the start of Section 8, and at most $T$ positions decrease upon passing to primitive degrees. Choose $0\le u_1,u_2<Q$ with
$$
               u_1+u_2\equiv\ell+e_1+e_2\pmod Q.
$$
Set $\beta_j=\gamma_j+u_j$ at the two marks, $\beta_j=\gamma_j$ elsewhere. Among the $Q$ choices each shifted mark traverses a full interval of length $Q$ containing at most $Q+E_*$ unmarked primitive entries counted with multiplicity. Choose a pair minimizing the number of unmarked entries equal to either shifted degree, breaking ties lexicographically. The number $d_*$ of unmarked entries equal to either shifted mark satisfies
$$
                             d_*\le2+2E_*/Q.
$$

Application of $E_{10}^{u_1}E_{20}^{u_2}$ as in Section 5.3 followed by projection along uniform incoming images gives an injection
$$
                         P_{\rm mix}(\gamma)\hookrightarrow
                         P_Q(\beta).                         \tag{9}
$$
The shifted initial degree is $i+e_1+e_2+QT-u_1-u_2\ge t$. In the mixed decomposition at this degree the image before projection has mark exponents $u_j<Q$ and all other exponents zero. Every uniform incoming image is a sum of mixed coordinates with a mark exponent at least $Q$ or a positive unmarked exponent. Hence projection is injective here. The map (9) commutes with every permutation fixing the marks and preserving the original primitive tuple. Only the injection at this one pair of offsets is needed.

The final uniform exponent sum at $t$ must be $T+R$, where
$$
            R=(\ell+e_1+e_2-u_1-u_2)/Q\ge\ell/Q-2,\qquad
                   T+R\le D_*=\lfloor 2B/Q\rfloor .
$$

### 8.2. Distinguishing equal primitive degrees

Group the entries by their common uniform primitive value $x$. Suppose this class contains $c_x=1$ or $2$ marks and $n_x$ unmarked entries. At level
$$
               L_x=\max(0,\lceil(3-x)/Q\rceil)\le1
$$
insert $c_x$ consecutive exponents $L_x,\ldots,L_x+c_x-1$ in the prescribed order of the marks. Raise every other exponent in this class by $c_x$, and initially keep every other class unchanged. The original unmarked exponents were at least $L_x$. Thus the two marks are distinguished even when both primitive values coincide and this class originally contained repeated exponents. No preliminary increase of $k$ to three is needed.

This uses
$$
         C=\sum_{x:\ c_x>0}\left(c_x n_x+c_x L_x+\binom{c_x}{2}\right)
                          \le 2d_*+3
$$
steps in addition to $T$. The remaining $J_*=R-C$ satisfies
$$
 J_*\ge\ell/Q-9-4E_*/Q\ge\ell/(2Q)\ge8192 z
$$
by (8). There are at least
$$
                      m-2-2E_*-2\ \ge\ 0.9\ell
$$
unmarked entries that are singleton classes even after adding both shifted marks. Indeed every repeated unmarked class of size $n\ge2$ costs $n\le2(n-1)$ entries, and each new mark spoils at most one further singleton. Choose any $J_*$ of the singleton classes having exponent zero, changing each exponent there to one. There are enough since at most $T$ classes originally had positive exponent and $D_*\le2\sqrt B/9$.

All resulting active degrees lie between three and $v+3Q\le2v$. The upper estimate follows from $\beta_j\le v+Q$ and exponent at most two on marks, while the other positions add at most $2Q$ to their old degree. The use of power $Q$ on the unmarked positions therefore satisfies the criterion throughout. The target levels are below the final cap and Section 4.3 applies since $2v\le2048B\ll a$.

### 8.3. Counting orbits

In the source, take invariants of the direct sum over labelled assignments of ordered marks, primitive entries and exponents. The contribution of a single orbit is $P_{\rm mix}(\gamma)^{\Gamma_0}$, where $\Gamma_0$ fixes each mark and permutes only unmarked entries with equal pairs $(\gamma_j,\alpha_j)$. This is the usual identification of invariants by evaluation at one representative. After polarization, enlarge the image to the full space with two distinguished marks and symmetry on equal unmarked slots. This is an upper bound even when some copies of the separated degree remain unmarked. The original profile is recovered by restoring the separated entry. The orbit decomposition is applied to this enlarged space. The target decomposes into orbits of uniform primitive and exponent pairs. The target stabilizer for each constructed assignment is **exactly** the same $\Gamma_0$. Within each class the ordered marks are singled out by their exponents, all unmarked exponent differences are preserved, and any other changes occur only in singleton classes. Thus (9) gives the required dimension inequality for each individual edge, without losing a factor from any permutation group. Distinct choices of singleton classes give distinct target orbits because those primitive labels occur only once.

Fix $\ell,\nu,k,d_2,v,e_1,e_2,u_1,u_2,J_*$ for the comparison. A target orbit gives the unordered list of pairs consisting of uniform primitive value and final exponent. Recover the two marked primitive values as $k-e_1+u_1,d_2-e_2+u_2$ and recover the ordered marks by their reserved exponents. Undo the shifts in those classes. Among the remaining singleton classes of exponent one choose the $J_*$ changed entries to decrement. There are at most $\binom{D_*}{J_*}$ such choices since the total exponent is at most $D_*$. This recovers every mixed source record up to permutation, including its original unmarked degrees. If some parameters or a reconstructed assignment are inadmissible, there is no such source.

For each source the number of distinct outgoing edges is at least $\binom{\lfloor0.9\ell\rfloor-D_*}{J_*}$, at least $2^{J_*}\binom{D_*}{J_*}$ because $\lfloor0.9\ell\rfloor\ge3D_*$. Count edges weighted by their source dimension and bound this from above by counting incoming edges weighted by target dimension. The source dimension for fixed parameters is thus at most $2^{-J_*}$ times the full available target dimension at this step. There are at most $(a+1)^{10}$ parameter choices, absorbed by $2^{J_*}\ge(a+1)^{3000}$. This costs less than $a^{-40}$ of the gain in this region.

## 9. Summing the increments

The first target region at each step has a filtration by the least nonlinear count. The dimensions of its grades add to its dimension. A lift of a prescribed coefficient may have higher-count corrections, but they all stay in the first region, and they do not change the coefficient at the specified count. Thus the comparison on the grades adds without a loss.

Sections 2 and 3 use only grades above $B$ there. Sections 7 and 8 together use less than the full dimension of the grades at most $B$ and assign those grades by the involution $j_0\mapsto G-1-j_0$. Each such region is therefore charged by only one source step. The large inputs already fit in the separate region of more than $L$ nonlinear positions by Section 1.2. We conclude
$$
                      \sum C_{n,i}\ \le\ \sum K_{n,i}.
$$
Consequently $f(a,b)=f(a,a+G)\le f(a+G,a)\le f(b,a)$ by the fixed-tail argument in F. This proves the theorem. $\square$
