# All exterior pairs in the ordinary Foulkes comparison

Research draft of 25 December 2026, developed with OpenAI Codex. This proposed proof and its project inputs await independent mathematical review and formal verification. We work over $\mathbb C$.

## 1. A band of row lengths

Fix $r\ge2$, $K\ge3$. Let $b=a+g$, $g\ge1$, $d=r+g$ and $c=b+r-1$. Take $c$ **even**. Put $B_t=\binom{2t}{t+1}$ and assume
$$
                              \binom K2<B_d .                       \tag{1}
$$
For $\lambda\vdash ab$ of length at most $a$ pad with zeros and write
$$
 \begin{aligned}
    S&=[s_\lambda]h_a[h_b],&T&=[s_\lambda]h_b[h_a],\\
    E&=\sum_{i\le a-r}(c-\lambda_i)_+,&
    H_K&=\sum_{i\le a-r}(\lambda_i-c-K)_+,\qquad
    \Delta=\sum_{i>a-r}\lambda_i .
 \end{aligned}
$$
A longer partition has $S=0$ by Pieri.

**Main comparison (Theorem 2).** There is $\epsilon_{r,K}>0$ such that for all sufficiently large $a$ and all indicated gaps,
$$
               \boxed{\quad E+H_K\le\epsilon_{r,K}a
                                \quad\Longrightarrow\quad T\ge S .\quad}
$$
In particular the last $r$ rows are unrestricted. The proof first establishes a quantitative result with a restriction on their total size. [Theorem 2 and its proof](Bottom.md) then remove that restriction using determinants on empty sites. The [family at the end](Bottom.md#7-positive-sources-with-arbitrarily-small-relative-height) has a positive source with $h=28$ as $a\to\infty$, where $h$ counts rows above the band’s lower endpoint through row $a-r$.

**Theorem 1.** There exist positive constants $\eta,C$ and an onset depending only on $r,K$ such that for all sufficiently large $a$ with the indicated parity and (1),
$$
                   \boxed{\quad E+H_K+\Delta\le\eta a
                              \quad\Longrightarrow\quad T\ge S .\quad}       \tag{2}
$$
Under this hypothesis $T\ge C a^5 S$ if $b\le a^2$. For a suitable $g_0$ depending only on $r,K$ the same hypothesis gives
$$
         g_0\le g\le2e^{280}\log b\quad\Longrightarrow\quad
                                  T\ge a^{d^3}S .                   \tag{3}
$$
The constants and onset are nonexplicit. [Combining with odd widths](Bottom.md#8-a-consequence-at-either-parity) gives a band comparison at either parity. For fixed $K$ condition (1) holds for every sufficiently large gap. In particular, $K=5$ works for every $r\ge2$ and gap $g\ge1$, since $B_3=15$. For $r=3$ one can use $K=11$ for every gap, since $B_4=56$.

Thus the first $a-r$ rows can vary throughout $[c,c+K]$ with a small linear total deviation outside it. The stronger gains of Theorem 1 apply when the last $r$ rows contain a small linear total number of boxes. The [earlier boundary estimate](../uniform-pairs/Proof.md#1-results) required $h=\#\{i\le a-r:\lambda_i>c\}$ to be at least nearly $a/2$ and allowed arbitrary upper widths. Here $h$ has no such restriction. [Section 6](#6-a-positive-source-away-from-half-height) exhibits positive sources near $h/a=1/3$. The unrestricted ordinary conjecture remains open in this work.

The central change is to use the entire exterior square of a space of row letters. The row types that pairs can supply form a cone. Near one face we use the boundary estimate. In the interior we set aside the pure even variables, keep independent residual vectors and restore the required type by first imposing a nearly rectangular row condition. The [row calculation](Rows.md), [lift](Lift.md) and [fixed-dimensional orbit argument](Orbit.md) are given separately.

## 2. Counting the residual sites

For $E\le a$, the [large-gap reduction](../uniform-pairs/Proof.md#2-reductions) gives $T\ge e^{ga/8}S$ when $g>2e^{280}\log b$ and $b\le a^2$, and the comparison for $b>a^2$. We may therefore consider sequences with
$$
      a\to\infty,\qquad g\le2e^{280}\log b,\qquad
      E+H_K+\Delta=o(a),\qquad S>0 .
$$
We have $d=O(\log a)$ and $b\sim a$. Take either a fixed gap or $g\to\infty$. In the former case we exclude $T/(a^5 S)\to0$, and in the latter we exclude $T<a^{d^3}S$. These suffice for uniform constants. For failure of (3) with every allowance, lower gap and onset, take allowance $1/j$ and $a,g\ge j$ for each $j$. After obtaining those constants, take common minima of the positive constants and a common onset for the remaining finitely many gaps satisfying (1).

Eventually the last $r$ parts $\delta$ are below $c$. Let $\alpha,\beta$ list in decreasing order the positive excesses and positive deficits from $c$ through row $a-r$. Set
$$
           \tau=\alpha',\qquad J=|\tau|=a+r(d-1)+E-\Delta\sim a .
$$
Use [the even harmonic model](../uniform-pairs/Proof.md#2-reductions) with core dimension $t=r,d$ and site count $a,b$ respectively. The free supercommutative generators are
$$
        \operatorname{Sym}^{t-1+i-j}F\otimes
              \operatorname{Sym}^j W\otimes\bigwedge^iY,
            \qquad i,j\ge0,\quad j\le t-1+i                        \tag{4}
$$
of parity $i$. Use $\dim W=\ell(\beta)$, $\dim Y=\ell(\tau)$. Take highest types $\beta,\tau$ and impose the replacements from $W$ to $F$ and the odd contractions of core or deficit letters against row letters. Tensor with the auxiliary $\mathbb S_\delta F$ and take core special linear invariants. This computes $S,T$. The original row bound before transposition holds since $\ell(\alpha)+\ell(\beta)\le a-r=b-d$.

Pass to a subsequence with limits for the first $K$ entries of $\tau/a$. Their limits sum to one by the assumption on $H_K$. By [the first-letter count](../uniform-pairs/Proof.md#3-the-source-space), $2\tau_1\le a+r(d-1)+2E+\binom{2r-1}r$. If $\tau_1/a\to1/2$, then the [boundary theorem](../uniform-pairs/Proof.md#1-results) excludes the stated failures, for both fixed and growing gaps. We can therefore assume that the last index $k$ with positive limit satisfies
$$
     3\le k\le K,\qquad\gamma=(\tau_1,\ldots,\tau_k),\qquad
     \gamma_k\asymp a,\qquad|\gamma|-2\gamma_1\asymp a .
$$
Write $\sigma=(\tau_{k+1},\ldots)$, $H=|\sigma|=o(a)$ and split $Y=U\oplus V$ at $k$. Here $U$ has dimension $k$, and $V$ carries the remaining rows.

Call a site pure when $j=0$. On the source set aside all pure even sites using only $U$ rows, including the empty ones. Write
$$
 G_t=\binom{2t-2}{t-1},\quad m=\binom k2,\qquad
 h_{t,i}=\binom ki\binom{2t-2+i}{t-1+i},\qquad
 A_t=\sum_{\substack{4\le i\le k\\ i\ {\rm even}}}h_{t,i},
 \qquad V_t=G_t+m B_t+A_t .
$$
There are $V_r$ set-aside coordinates. In the case $r=2$ first omit the empty sites with one deficit by [injective restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). On all residual sites plus the auxiliary tensor keep highest types $\sigma,\beta$ for $V,W$. Keep counts $n_0$ of residual sites, $n_U$ of their $U$ letters and $u$ of pure linear sites with a letter in $U$. Ignore the remaining constraints. Take $N$ maximal among dimensions of these spaces for counts compatible with the full weights in the free source. We have
$$
               S\le C_1 a^{V_r}N,\qquad
                n_U\equiv|\gamma|\pmod 2 .                          \tag{5}
$$
In fact for each set-aside monomial both $n_0,n_U$ are determined and $u$ is bounded independently of $a$ by exterior multiplication. The remaining highest conditions commute with this expansion. There are at most $(a+1)^{V_r}$ such monomials.

The residual site count and total row, deficit and old core degrees including auxiliary are bounded in sum by $M=C_{r,k}(1+E+H+\Delta)=o(a)$. Indeed any residual site with no deficit or later row is pure odd on $U$, giving only boundedly many by the exterior rule in the fixed source. At most $E+H$ other sites occur, each with at most $k$ first letters. The remaining degrees follow from (4).

## 3. Returning to a nearly rectangular type

Apply [the lift](Lift.md#1-the-assertion) to the chosen residual space. Its $N$ vectors have common site and $U$ degrees $n',n'_U=o(a)$ with $n'_U\equiv n_U\bmod2$. They lie in the module of leading components described there. For the moment use only empty sites $p$ and pure pairs $q$ on $U$ to fill the remaining degrees. The numbers needed are
$$
             Y_0=(|\gamma|-n'_U)/2,\qquad X_0=b-n'-Y_0 .
$$
Both are asymptotic to $a/2$. Each pair has core degree $d+1$ and each empty site $d-1$.

Use [the cone decomposition](Rows.md#1-the-cone-and-the-step-size) to write
$$
               \gamma=R{\bf1}+\mu+\sum_\xi n_\xi\,2w\xi .
$$
Here $R\asymp a$ and $\mu$ has size bounded by a fixed polynomial in $d$. The last sum has a nonzero core invariant highest multiplier in $q$ of pair degree $t_*$, with $d\mid(d+1)t_*$. Reserve this multiplier until the end. Put
$$
     t_0=Y_0-t_*=(kR+|\mu|-n'_U)/2\asymp a,\qquad
     D_\mu=\det_U^{\mu_1}\otimes(\mathbb S_\mu U)^* .
$$
The auxiliary $D_\mu$ is polynomial of degree $k\mu_1-|\mu|$. After tensoring with it we seek simultaneous special linear invariants on $F,U$ before the reserved multiplication. Indeed the $U$ degree after adding $t_0$ pairs and the auxiliary is $k(R+\mu_1)$. By duality their dimension counts highest vectors of type $R{\bf1}+\mu$ before tensoring. This works without restrictions on ties among the parts of $\gamma$.

If $e_0$ is the common core degree in the lift, including the original auxiliary, then
$$
                    e_0+(d-1)X_0+(d+1)(t_0+t_*)=dc .               \tag{6}
$$
This is the final grading $(d-1)b+J-E+\Delta=dc$ from (4). Both (6) and the row count apply in the leading module.

After obtaining these highest vectors, multiplication by the reserved nonzero polynomial is injective by torsion-freeness and makes the type exactly $\gamma$. Together with $\sigma$ and the additions of $U$ to $V$ imposed by the lift this gives the full highest type $\tau$. The equivariant splitting in the lift yields genuine solutions on $b$ sites. Thus any lower bound on the number of simultaneous invariants just described is a lower bound on $T$.

## 4. Growing gaps

Use the core and row span $L_0$ of the lifted vectors. They are independent over the field of $\mathbb C[p,q]$ and the spread in the core is $O_{r,k}(M+d^3)=o(a)$. By [the Casimir estimate for empty sites](../uniform-pairs/Proof.md#4-filling-the-empty-sites), at least half the dimension of the polynomials of degree $X_0$ in $p$ lies in a core submodule $P$ of spread $o(a)$. Here $d\to\infty$, $d=O(\log a)$ and $X_0\sim a/2$ as required. Let
$$
                      L=(P L_0)\otimes D_\mu .
$$
It has dimension at least $N\binom{X_0+G_d-1}{G_d-1}/2$ by field independence, spread $o(a)$ by adding weight spreads, core degree $e=e_0+(d-1)X_0=O(da)$ and row degree $n=n'_U+k\mu_1-|\mu|=o(a)$.

Apply [Lemma 2](Rows.md#2-interpolation-for-growing-core-dimension) at $t=t_0$. Section 3 gives both scalar congruences. The cost bound holds since $t_0\asymp a$ and every fixed polynomial in $d$ is $o(a)$. The module remains torsion-free over the pair ring after tensoring by $D_\mu$. Consequently
$$
             T\ge\frac{N\binom{X_0+G_d-1}{G_d-1}}
                         {2(e+1)^{d^2}(n+1)^{k^2}} .
$$
Eventually $G_d\ge d^5$. Just the monomials on $d^5$ empty variables give a binomial factor at least $(X_0/d^5)^{d^5-1}\ge a^{(d^5-1)/2}$. The losses including (5) total at most $a^{O_{r,k}(1+d^2)}$. This proves (3) along the subsequence.

## 5. Fixed gaps

The fixed-dimensional lift gives $N$ vectors independent after evaluating $p,q$ at [the chosen point](Orbit.md#1-a-choice-of-point) and setting the higher pure even $U$ sites to zero. Hence after evaluating only $p,q$ these vectors remain independent over the polynomial ring in the higher sites, by the nonzero minor at the origin. The module permits multiplication by all of these variables.

For every higher pure even $U$ coordinate independently take exponents between zero and $\lfloor\epsilon a\rfloor$, where $\epsilon>0$ is a sufficiently small constant on the chosen subsequence. This gives at least $c_1 a^{A_d}$ different monomials. Use the empty product if $k=3$. Multiply each of the $N$ vectors by each monomial, then tensor with a fixed nonzero vector in $D_\mu$. All these expressions remain linearly independent after evaluating $p,q$. Group by the counts $s_i$ at the various even row degrees $i\ge4$. For a group put
$$
     x=X_0+\sum_i(i/2-1)s_i,\qquad t=t_0-\sum_i(i/2)s_i .
$$
These are the remaining empty and pair degrees before the reserved multiplication. Indeed one higher site supplies $i/2$ pairs' worth of row letters and uses a single site. Its core cost is also correct since
$$
                  (d-1+i)+(d-1)(i/2-1)-(d+1)i/2=0 .
$$

The current degrees $e,n$ of the expressions in the group, including both auxiliary factors, are $O_{r,k,d}(M+1+\epsilon a)$. By (6) we have $x-t\equiv e\bmod d$ and $2t+n\equiv0\bmod k$. Choose positive $x_1,t_1$ satisfying the same residues with
$$
             C(e+n+1)\le\min(x_1,t_1),\qquad
             \max(x_1,t_1)\le C(e+n+1)+k+d+2
$$
where $C$ is from [the evaluation lemma](Orbit.md#2-evaluation-in-two-degrees). First take $t_1$ in the residue of $t$ modulo $k$ and then $x_1$ in the residue of $e+t_1$ modulo $d$. The bounds on all dimensions here are fixed. Choose $\epsilon$ so small that $x-x_1,t-t_1$ are both bounded below by a positive constant times $a$ for all groups, possible since $X_0,t_0\asymp a$ and $M=o(a)$.

Multiply by the polynomial of bidegree $(x_1,t_1)$ from that lemma and project to the simultaneous special linear invariants. This preserves all the independent values at the **same** $p,q$, over all groups, by equation (2) there. The projected vectors therefore have a nonzero coefficient minor over $\mathbb C[p,q]$ in a monomial basis including every other variable and the auxiliary tensors. This is independence over the fraction field, even across different groups. The argument only needs $p,q$ evaluated at this step.

For each vector use [the invariant multiplier count](Orbit.md#3-counting-multipliers) at its remaining bidegree $(x-x_1,t-t_1)$, which lies in the lattice there. Field independence allows the dimensions from different vectors to be added. The resulting simultaneous invariants lie in a common site and row degree, with the duality of Section 3. We obtain
$$
                   T\ge c_2 N a^{V_d-d^2-k^2}.
$$
The exponent gain over (5) is at least
$$
           G_d-G_r+m(B_d-B_r)-d^2-k^2 .
$$
Here $A_d\ge A_r$ by inclusion. Since $k\ge3$ we have $k^2\le3m$ and $m\ge3$. At $d=3,r=2$ this lower bound is at least $6-2+3(15-4-3)-9=19$. For $d\ge4$, $B_d>2B_{d-1}$ gives a lower bound $3(B_d/2-3)-d^2$, greater than five at four and increasing thereafter. This excludes a sequence with $T/(a^5S)\to0$. The reductions in Section 2 finish the proof of Theorem 1. $\square$

## 6. A positive source away from half height

The following direct construction witnesses the new row range. Use $r=3$, $g\ge1$, $s\ge1$ and any **even** integer $n\ge g+s+12$. Set
$$
        a=6n-3g-6-2s,\qquad b=a+g,\qquad c=b+2,
        \quad
        \lambda=((c+3)^{2n},c^{a-3-2n-s},(c-2)^s,0^3).
$$
Then $c$ is even, the multiplicities are nonnegative, $|\lambda|=ab$ and
$$
                    E=2s,\quad H_3=\Delta=0,\quad h=2n.
$$

**Proposition 2.** For every such choice, $S>0$.

**Proof.** Work in the source model (4). We have three core letters, $\beta=(2^s)$, and three row letters of type $(2n,2n,2n)$. The pair variables are quartics indexed by the three basis elements of $B=\bigwedge^2 U$. We give a polynomial $Q$ of degree six on these pair sites, invariant under both special linear groups with $U$ character $\det_U^4$ under the full row group.

Arrange the six occurrences in two blocks of three with indices $1,2,3$ in each. Insert the alternating tensor on $B$ across each block. For the four core positions per occurrence use two determinants per position, one per block in index order, with the following exchanges. At position one exchange the entries of index one between the blocks, and at position two exchange those of index two. Leave the other positions unchanged. This contracts eight core determinants and two row determinants on $B$. It gives the stated row character because $\det(\bigwedge^2 U)=\det_U^2$ in dimension three.

Give the pair entry for basis index $i$ value one on $x_i^4$ and zero on all other monomials. The $B$ determinants force a permutation in each block. The exchanged determinants force agreement at indices one and two, hence everywhere. Each surviving permutation contributes one since the signs occur in pairs, so $Q$ has value six there. In particular $Q^{n/2}$ supplies $3n$ sites of row type $(2n,2n,2n)$.

Use the [explicit source construction](../uniform-pairs/Proof.md#6-an-explicit-nonvanishing-result) with three row letters. In detail write $P_{ij}=[x_i x_j\,;\,1]$. For each of the nine core contractions $B_{i,j}$ with row letter $y_j$, use the odd variable
$$
         T_{i,j}=\frac15\sum_{u,v=1}^3(P^{-1})_{uv}
                                  [x_i x_u x_v\,;\,y_j].
$$
As there, $B_{i,j}T_{i',j'}=\delta_{ii'}\delta_{jj'}$. Apply $\prod_{i,j}(1-T_{i,j}B_{i,j})$ to $Q^{n/2}$. The projection is equivariant as the span of the dual variables and the joint kernel are stable, and it selects the constant coefficient in the dual variables. Multiply by $(\det P)^9$ to clear denominators, using 27 empty sites. The result at zero pure linear entries is $(\det P)^9 Q^{n/2}$.

For the deficits multiply by the determinant of the full symmetric matrix of empty entries on $F\oplus W$. It contributes $s+3$ sites, is invariant under the deficit replacements and has highest deficit weight $(2^s)$. None of the pure factors uses $W$ and the empty entries have no contractions. Finish with $(\det P)^{n-g-s-12}$ to reach $a$ sites. The result is nonzero on setting the pure linear entries to zero since it is then a product of nonzero polynomials. All conditions in (4) hold. $\square$

For instance $n=14,g=s=1$ gives $(a,b)=(73,74)$ and positive source at $(79^{28},76^{41},74,0^3)$. For a sequence take $n$ even with $g,s\to\infty$ and $g+s=o(n)$, for example $g=\lfloor\log n\rfloor$, $s=\lfloor\sqrt n\rfloor$. Then $h/a\to1/3$, and Theorem 1 applies eventually. One may also take $s$ a sufficiently small positive fraction of $n$, using the nonexplicit allowance in (2). Proposition 2 has its own explicit size requirement and does not give an onset for the comparison.
