# Removing the upper row condition at the quadratic core

Research draft of 25 December 2026, developed with OpenAI Codex. The argument and the earlier project inputs it uses await independent mathematical review and formal verification. Everything is over $\mathbb C$.

## 1. A one-sided bound for every gap

Let $b>a$, $\lambda\vdash ab$, and
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
$$
If $\ell(\lambda)>a$ then $S=0$ by Pieri. Otherwise use zero padding.

**Theorem 1.** For every fixed $r\ge2$ there are $\eta_r>0$ and an onset depending only on $r$ such that for every sufficiently large $a$ and every $b>a$,
$$
 \boxed{\quad\sum_{i=1}^{a-r}(b+r-1-\lambda_i)_+\le\eta_r a
                                \quad\Longrightarrow\quad S\le T .\quad}
$$
The last $r$ rows are unrestricted. No separate upper bound on the length of any row is needed. Both constants are nonexplicit. The unrestricted ordinary conjecture remains open in this work.

For $r+b-a\ge4$ this is [the comparison with all row letters on each added site](../packed-rows/Proof.md#1-removing-the-upper-bound). At odd $b+r-1$ use [the odd-width result](../wide-sites/Proof.md#1-results). This draft treats
$$
                r=2,\qquad b=a+1,\qquad c=b+1=a+2\text{ even}.
$$
In this case the single ground form on the target is a ternary quadratic. Its rotations prevent the free-orbit argument. The [earlier quadratic comparison](../quadratic-core/Proof.md#1-statement) used an additional bound on the first row.

The idea is to move a small positive fraction of a long exterior column onto separate linear sites. Those sites can supply every required rotation type, with multiplicity to spare. We will recover products in the lowest possible degree in the pure linear variables. Only after the rotations have been imposed do we complete the rectangle on the ternary core.

**Theorem 2.** In this even adjacent case, for every fixed $\kappa>0$ there are $\eta,C>0$ such that for all sufficiently large $a$,
$$
     E=\sum_{i\le a-2}(c-\lambda_i)_+\le\eta a,\qquad
     J=\sum_{i\le a-2}(\lambda_i-c)_+\ge\kappa a
              \quad\Longrightarrow\quad T\ge C a^3 S .
$$
Here the upper deviations need not be concentrated in a single row. The constants and onset may depend on $\kappa$.

## 2. Starting with a long column

If Theorem 1 fails, the earlier comparisons reduce us to this case along a sequence with
$$
      E=\sum_{i\le a-2}(c-\lambda_i)_+=o(a),\quad
      L=(\lambda_1-c)_+,\quad S>T,\qquad a\to\infty .
$$
Such a sequence follows by negating uniformity with allowance $1/j$ and onset $j$. Failure of Theorem 2 would instead give $E=o(a)$, $J\ge\kappa a$, $S>0$ and $T/(a^3 S)\to0$, using the same argument for both constants. Pass to a subsequence where $L/a$ has a limit. Write $\delta=(\lambda_{a-1},\lambda_a)$ and let $\alpha,\beta$ be the positive excesses and deficits from $c$ through row $a-2$, listed in decreasing order. Then
$$
              J=|\alpha|,\quad J+|\delta|=a+4+E,\quad
                            J\ge L .
$$
If $J=o(a)$, only Theorem 1 is at issue and the [earlier quadratic comparison](../quadratic-core/Proof.md#1-statement) applies. Passing to a further subsequence we may thus take $J\asymp a$ and $\delta_1<c$ eventually. Let $\tau=\alpha'$ of length $L$. Thus the first column of $\tau$ contains $L$ boxes.

Use the [even harmonic model and binary source estimate](../quadratic-core/Proof.md#2-reduction-to-free-spaces). Write $Y,W$ for the alphabets of dimensions $L,\ell(\beta)$ and keep their highest types $\tau,\beta$. On the target the core is $F=\mathbb C^3$ and
$$
        P_{ij}=\operatorname{Sym}^{p}F,\qquad p=2+i-j,\qquad
        Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^i Y .
$$
Generators $P_{ij}\otimes Z_{ij}$ have parity $i$ in the free supercommutative algebra. Use nonnegative indices and degrees. The empty variables $P$ have $(i,j)=(0,0)$, and the pure linear variables $\theta$ have $(1,0)$. The joint kernel conditions are replacements $A$ from deficits to the core and odd contractions $B,C$ of core and deficit letters against row letters. All auxiliary factors are untouched by these operators.

In the binary source the core space per type has dimension $p$ since its degree is $p-1$. Let $N$ be the sum over counts up to $a$ of the free dimensions at the two highest types, omitting the empty sites, the auxiliary, and type $(0,1)$ by [injective restriction](../paired-sites/Proof.md#3-a-bound-on-the-source). In particular all occupied source types have $p\ge1$. Then
$$
                                  S\le N .                         \tag{1}
$$
Indeed at a fixed residual site count $n$ the empty power tensored with the auxiliary is
$\operatorname{Sym}^{a-n}\mathbb C^2\otimes\mathbb S_\delta\mathbb C^2$. Its restriction to the binary special linear group is multiplicity free by Clebsch–Gordan. Each residual irreducible therefore contributes at most one invariant. The restriction deleting $(0,1)$ preserves this group action and both alphabet types, and ignoring the other equations gives an upper bound.

If $L=o(a)$, [the earlier proof with small first row excess](../quadratic-core/Proof.md#4-from-rotations-to-the-full-rectangle) gives $T\ge a^3 N$ eventually under precisely $E+3L=o(a)$ and $J\asymp a$. That construction is independent of its final source bound. Thus (1) rules out both failure sequences in this case. From now on let $L\ge\ell a$ with fixed $0<\ell\le1/2$.

## 3. Site counts and two evaluations

Use the [bottom construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites) with successive differences rounded down to multiples of four. It suffices to construct solutions with the small auxiliary $\mathbb S_{\delta^1}F$, $|\delta^1|=O(1)$, on $b-X_\delta$ sites with total core degree $3c'$ where $c'=c-\delta_1^0$ is even. Here $X_\delta\le\delta_1$, $\delta=\delta^0+\delta^1$ and $2X_\delta+|\delta^0|=3\delta^0_1$. Multiplying back the bottom invariant is injective.

Let $K=\mathrm{SO}(3)$ be the real rotations preserving $P^0$, the identity quadratic. Use the following two maps on expressions in the site algebra, retaining auxiliary entries.

* $\mathcal E$ evaluates $P$ at $P^0$ and sets the pure linear variables $\theta$ to zero. It commutes with $K$ and both other alphabets.
* After $\mathcal E$ we may also set to zero all pure powers on the pure sites, all pure sites with more than $B_*=\lceil a^{3/4}\rceil$ row letters, all sites of type $(0,1)$, and the core coordinate $x_1^2$ at $(1,1)$. This second test commutes with the two alphabets. We use it only to certify a rank before taking rotations.

Write $[M]_{\tau,\beta}$ for the dimension of the indicated highest spaces in an alphabet representation $M$. We apply [the column lemma](Column.md#1-what-we-will-keep). With $k=64$, $0\le h_i<k$ and
$$
          \delta_* a\le t\le\ell a/2000,\qquad
          s=t+\sum_{i=1}^4 h_i,\qquad
       D_{t,\mathbf h}(Y)=\bigwedge^t Y\otimes\bigotimes_{i=1}^4\bigwedge^{h_i}Y
$$
for some fixed $\delta_*>0$, that lemma gives
$$
       \sum_{t,\mathbf h,n}
            [(\mathcal R_0 U_{n,s})\otimes D_{t,\mathbf h}(Y)]_{\tau,\beta}
                            \ \ge\ c_1 N .                         \tag{2}
$$
The $U_{n,s}$ use $n\le(J-s)/2+E$ residual sites with no pure linear sites or type $(0,1)$. Their two degrees are $J-s,E$. They have arbitrarily small fixed spread bound $\epsilon a$ and the indicated pure degree cap. Spread means the difference of largest and smallest parts on the entire core span. The map $\mathcal R_0$ on these inputs is just the second test. The spread constant will be chosen below, after $\delta_*$ has been fixed. It only affects the constant in (2) and the onset.

For each $s$ choose one pair $t,\mathbf h$ maximizing the **sum over $n$** at that $s$, omitting zero spaces. Write $D_s$ for the corresponding $D_{t,\mathbf h}$ and $M_s$ for the chosen sum. There are at most $k^4$ choices of $\mathbf h$, each determining $t$. Therefore
$$
                              \sum_s M_s\ge c_2 N .                \tag{3}
$$

## 4. Solutions with the linear sites set aside

Adjoin one fixed nonzero small auxiliary vector to $U_{n,s}$. Apply [the lift using all row letters on each added site](../packed-rows/Lift.md), leaving the whole $Y$ alphabet of dimension $L$ in place. We need the following details about its use at $d=3$.

1. The deficit replacements use all three core entries of $(0,1)$ as pivots and the deficit contractions use $x_1^2$ at $(1,1)$. At $P^0$ the two matrices are identity and one. The ordered normalization costs $O(E)$ sites and increases spread by $O(E)$.
2. The product on three sites has $L$ row letters on each and uses all $3L$ odd core contractions. It preserves both alphabet actions even when the input has row degree $J-s$ and uses only some of the letters. The additional pure degree cutoff gives divisibility by $\det(Z)^{(L-3B_*)_+}$ in the three direction columns. The projected tensor of [the determinant argument](../packed-rows/Lift.md#2-projecting-the-direction-tensor) therefore increases spread by at most $3(2+3B_*)=o(a)$. Setting all pure linear sites to zero is a further deletion and preserves the recovery test since the free inputs have none.
3. Formula (1) of that lift at $P^0$ is a nonzero scalar times the restricted input. This step only needs the pivot systems and the three nonzero values on pure powers. It does not require a free quadratic orbit.

For each count let $V_{n,s}$ be the full core and alphabet span of the polynomial solutions on $n+O(E+1)$ sites. Its spread is at most $\epsilon a+o(a)$. On $V_s=\bigoplus_n V_{n,s}$ use the **sum** of the evaluations $\mathcal E$ into the same residual algebra with auxiliary. Call its image $Q_s$, keeping **all** remaining coordinates free. It is a $K$ and alphabet module. Under the second test its image contains the recovered inputs for every $n$. These have distinct residual site counts $n$ after that test, because the added sites have all become empty scalars. Hence we have a rank bound on the summed image
$$
                            [Q_s\otimes D_s]_{\tau,\beta}\ge M_s . \tag{4}
$$
Here one can use exactness of the alphabet highest spaces by complete reducibility. We keep $Q_s$ itself for the rotation action. The further rank test need not commute with $K$.

Every rotation spin $m$ of $Q_s$ is at most $\epsilon a+o(a)$. Indeed the rotation torus on the ternary core has weights $1,0,-1$, so its maximum weight on any type is the spread. The image consists of spins from $V_s$ since $\mathcal E$ commutes with rotations.

## 5. Restoring the linear sites

A pure linear site has core space $\operatorname{Sym}^3F$. Write $H\subset\operatorname{Sym}^3 F$ for the seven-dimensional traceless cubics relative to $P^0$, so $H$ has spin three. There is a $K\times\mathrm{GL}(Y)$-equivariant linear assignment of harmonic polynomials to $H\otimes Y$, each using four sites, homogeneous of degree one in the variables $\theta$. At $P^0$ it recovers the given linear coordinate.

Indeed, write $P_{ij}$ here for the matrix entries of the quadratic on $x_i x_j$. With the notation $B_{iv}$ for contraction on the core letter $i$ and row letter $v$, put
$$
         T_{iv}=\frac15\sum_{j,l}(P^{-1})_{jl}
                          [x_i x_j x_l\,;\,y_v].
$$
Then $B_{ku}T_{iv}=\delta_{ki}\delta_{uv}$ by the three contributions $3,1,1$ to the derivative. Send a linear site $z$ to
$$
              (\det P)\left(z-\sum_{i,v} T_{iv} B_{iv}z\right).
                                                                    \tag{5}
$$
The contractions of $z$ are empty entries, so (5) is killed by $B$, as well as by $A,C$. It is polynomial, and the tensor contractions in it respect rotations and rows. For $z$ traceless all $B_{iv}z$ evaluate to zero at the identity. Since (5) is odd, multiplication gives a map on $\bigwedge^s(H\otimes Y)$ into solutions on $4s$ sites with exactly $s$ pure linear entries per monomial. Its specialization at the identity is the inclusion into the exterior algebra of $\theta$. It has core degree $9s$.

By [the rotation multiplicity estimate](Rotations.md#2-adding-a-bounded-number-of-short-columns), for every $m\le c_0 t$ there is a row-module inclusion
$$
  \operatorname{Hom}_K(H_m,\bigwedge^s(H\otimes Y))
                 \ \supseteq\
               D_s^{\oplus\lfloor c_3 t^3(2m+1)\rfloor},            \tag{6}
$$
where $H_m$ is spin $m$. Choose $\epsilon<\min(c_0\delta_*/3,\ell/100)$. All spins in $Q_s$ are then allowed, and $t\ge\delta_* a$. Decompose $Q_s$ as $\bigoplus_m H_m\otimes Q_{s,m}$, with the alphabet actions on the multiplicity spaces. By self-duality and (4)–(6),
$$
 \begin{aligned}
 \left[(Q_s\otimes\bigwedge^s(H\otimes Y))^K\right]_{\tau,\beta}
     &\ge c_4 a^3\sum_m(2m+1)[Q_{s,m}\otimes D_s]_{\tau,\beta}\\
     &\ge c_4 a^3 M_s .
 \end{aligned}                                                     \tag{7}
$$

Lift $Q_s$ back to $V_s$ equivariantly for $K$ and the alphabets, using a section of the summed evaluation by complete reducibility. Multiply each component by (5) on the exterior factor. This gives tuples of actual $K$-fixed solutions in the required highest spaces. Evaluate the empty entries at $P^0$, sum the components and keep the part with exactly $s$ pure linear entries. Since the second factor has precisely $s$ such entries, only the degree-zero part of the first factor contributes. The sum is exactly the original tensor in $Q_s\otimes\bigwedge^s(H\otimes Y)$, embedded using the remaining variables and the independent exterior generators $\theta$. This is injective by the free monomial basis. No component has any terms of lower $\theta$ degree.

## 6. Filling the empty sites

Fill each component separately. Write $n'=n+O(E+1)+4s$ for its site count. The empty degree still needed satisfies
$$
       X=b-X_\delta-n'\ \ge\ J/2-7s/2-o(a)\ \ge\ \ell a/3          \tag{8}
$$
eventually, since $s\le\ell a/2000+4k$. Here $b-X_\delta\ge b-\delta_1\ge J-3-E$ and $n\le (J-s)/2+E$. Let $V$ be the core span of the $K$-fixed solutions in this component. The core degree $e=3c'-2X$ is even. The spread is at most $\epsilon a+o(a)+9s$ by Sections 4–5. Consequently every type $\gamma$ in $V$ has
$$
                       \gamma_1\le e/3+\epsilon a+9s+o(a)<c' .
$$
We may now apply [quadratic evaluation](../quadratic-core/Proof.md#4-from-rotations-to-the-full-rectangle). For clarity, on the first tensor factor evaluation at $P^0$ maps
$$
             (\operatorname{Sym}^X(\operatorname{Sym}^2F)\otimes V)
                         ^{\mathrm{SL}(F)}\quad\text{onto}\quad V^K .
$$
Indeed the [rotation restriction rule](../quadratic-core/Proof.md#3-keeping-the-rotations) makes each contributing type all even since $e$ is even. Its complementary partition in the $c'$ rectangle is nonnegative, all even and of size $2X$. Products of leading principal minors realize it in the empty power with nonzero value at $P^0$.

Lift each component through this evaluation and multiply the two factors in the site algebra. The products have the same final site count $b-X_\delta$. Sum them over $n$ for each tuple. At $P^0$ the summed values are unchanged by multiplicativity. No lower $\theta$ degree can occur since the core action preserves that degree. Thus the resulting core invariants remain independent by Section 5, even across different $s$, by taking the smallest $\theta$ degree in any putative relation after evaluation. Restore the full auxiliary by the injective bottom operation. Now (3) and (7) give
$$
                           T\ge c_5 a^3 N ,
$$
with $c_5>0$ fixed along the subsequence. By (1) this contradicts either failure sequence. This proves both theorems. $\square$

## 7. A family on the quadratic side

For even $L\ge4$ take
$$
     n=7L+4,\quad a=L+2n-4=15L+4,\quad b=a+1,\quad c=a+2,
         \qquad\lambda=(c+L,(c+2)^n,c^{a-3-n},0^2).
$$
Then $E=0$, $J=L+2n=a+4$, and $L/a\to1/15$. We have $S>0$ throughout and $T\ge C a^3 S$ for some $C>0$ and all sufficiently large even $L$.

Indeed take $n$ pure binary sites of row degree two, each with the first two letters, and one of row degree $L$ carrying all letters. They commute and give row highest type $((n+1)^2,1^{L-2})$. In the former variables use $n/2$ copies of the highest quadratic product of second part two on binary cubics. In two slots it is $(x_1y_2-x_2y_1)^2 x_1 x_2$. The resulting binary weight difference is $n$. The separate last site contributes the binary symmetric power of degree $L+1$. By Pieri use three increments in the second row. The new difference is $n+L+1-6=a-n-1=8L-1$. Pair with exactly that many empty variables. The [projection on commuting sites](../beyond-pairs/Proof.md#3-passing-from-even-coordinates-to-solutions) in dimension two and row dimension $L$ applies at this empty degree. This proves positivity.

Since $J=a+4$, the gain follows from Theorem 2 with $\kappa=1$.
