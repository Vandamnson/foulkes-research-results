# Counting with invariant coefficients

Use the notation of [the reduction](Proof.md#3-a-single-alternating-form-at-even-width) and [the equation construction](Lift.md). The two polynomial generator spaces on the core are denoted by $P,C$ as in [interpolation](Interpolation.md). Write $P_*,C_*,Z_*$ here for the three limits in (2) of the reduction, to distinguish them from these generators. Put $B_t=\binom{t+1}2$.

## 1. A free source bound

Fix the pure old exterior count $e$, bounded by $kt$. For fixed residual site count $s$ and residual initial degree $y$, the old commuting counts $N,c$ are forced by
$$
                 N+c=a-s-e,\qquad
             (k-2)N+kc=|\gamma|-y-(k-1)e .
$$
Use the free space $R_{s,y,e}$ of [the construction](Lift.md#1-the-residual-space-and-the-list). It includes the $e$ pure old exterior entries, and uses the prescribed later highest types. For each admissible $\omega,j$ with $N=z+nj$, $z=|\omega|$, define
$$
  M_{s,y,e,\omega}=
      \dim\operatorname{Hom}_{\mathrm{GL}(U)}
       \left(\mathbf S_\gamma U,\ D^{c+(n-1)j}
                            \otimes H_\omega\otimes R_{s,y,e}\right).         \tag{3}
$$
Record zero if a count is impossible. Ignoring all equations except the row and later types and dropping the core type can only increase the multiplicity. The pure old size-$k$ sector contributes at most $\binom{c+B_t-1}{B_t-1}=O(a^{B_t-1})$ times its determinant character. Thus, with $e$ chosen to maximize the sum,
$$
                         S\le C_1 a^{B_t-1}
                               \sum_{s,y,\omega} M_{s,y,e,\omega}.           \tag{4}
$$
The limits in (2) of [the reduction](Proof.md#3-a-single-alternating-form-at-even-width) hold for every nonzero term, since the core degree is automatic from the total degrees, and the row containment still applies.

## 2. A linear factor of arbitrary size

Here $f=2$ or $n=2$. Use the frame case of [the lift](Lift.md#4-the-last-contractions-and-independence). Write $b_0,\chi,m$ for its site count and row and core determinant shifts at fixed $s,y,e$, exclusive of the polarized $H_\omega$ and the $P,C$ multipliers. The old row determinant in (3) must be reproduced. Use the unique integral solution
$$
       n j'+c'=b-b_0-z,\qquad (n-1)j'+c'=c+(n-1)j-\chi .                   \tag{5}
$$
Indeed $j'=j+1+s+e-b_0+\chi$, and $c'-c=O(1+H+E)$. Both are positive eventually, with limits $P_*,C_*$ after division by $a$. The core label still required is $\kappa=\mu_f-(m^f)$. It has positive limiting parts. It satisfies
$$
                                |\kappa|=z+nj'+3c' .                         \tag{6}
$$
This follows directly by counting core degree. Every target site contributes $3-k$ plus its row degree minus its deficit degree. The contractions preserve this relation, the full row degree is $|\gamma|+H$ by (5), and (1) of [the reduction](Proof.md#2-reduction-and-the-odd-case) gives $|\mu_f|$. The core determinant in the lift accounts for $fm$ boxes.

Each term of (3) therefore supplies $M_{s,y,e,\omega}$ times the multiplicity of $\mathbf S_\kappa F$ in
$$
       \operatorname{Sym}^z F\otimes
       \operatorname{Sym}^{j'}(\operatorname{Sym}^n F)\otimes
       \operatorname{Sym}^{c'}(\operatorname{Sym}^3 F).                      \tag{7}
$$
Indeed the row factor in (3) is realized by inserting the polarization on the first factor in (7) and the two determinant sectors on the others. The direct-sum test in the lift ensures independence even across different $\omega,s,y$. These are solutions with the prescribed initial and later highest labels, which combine by the addition equations.

Remove a horizontal strip of size $z$ from $\kappa$, greedily using the capacities $\kappa_i-\kappa_{i+1}$ from the first row to the last, with $\kappa_{f+1}=0$. The result $\nu$ interlaces $\kappa$. This is possible since $\kappa_1/a\to1$ and $z/a\to Z_*<1/2$. Its last part is $\min(\kappa_f,\kappa_1-z)$, still positive on the limiting scale. By (6), $|\nu|=nj'+3c'$. Pieri and [the interpolation estimate](Interpolation.md#2-counting-multiplicities) give a lower bound for the multiplicity in (7) of
$$
                                 c_1 a^{p_f+q_f-f^2-1},\qquad
                  p_f=\binom{f+n-1}n,\qquad q_f=\binom{f+2}3 .
$$
The constant can be taken common to the terms along the sequence. Otherwise choose a sequence of terms where the normalized multiplicity tends to zero. The counts and the greedily reduced label have the same limits there, contradicting interpolation.

After summation, the gain over (4) in the exponent is $p_f+q_f-f^2-B_t$. This is $n$ when $f=2$, and $4,8$ when $n=2$ and $f=3,4$ respectively. This excludes all these failures.

## 3. The scalar six-position case

Take $f=n=3$ with constant $\tau$. Here $z=o(a)$. Choose one term (3) of maximum dimension $M$ in (4). There are at most $O(a^4)$ terms since $s,y$ have $O(a)$ choices each, $\omega$ has at most two nonzero entries bounded by $a$, and $j$ is forced. As $B_t=3$,
$$
                                      S\le C_2 M a^6 .
$$
Use the fixed basis case of [the lift](Lift.md#4-the-last-contractions-and-independence), inserting $H_\omega$ at one coordinate. Take highest vectors for the row type in (3), dropping its determinant twist before insertion. Their projected solutions are independent over the $P,C$ field, with $M$ such vectors. They use $b_0+z=o(a)$ sites, have core degree $m_0=o(a)$ and row highest label $\gamma-((c+(n-1)j-\chi)^k)$. Write this last label as $\gamma_0$. The required $j',c'$ are still (5), and
$$
                              |\mu_f|-m_0=nj'+3c' .                          \tag{8}
$$

For precision about the module in interpolation, take the indicated leading space of [the lift](Lift.md#4-the-last-contractions-and-independence) with later highest types fixed. Retain its row highest vectors in degrees indexed by integers $i,h\ge0$ at
$$
       \text{site count } b_0+z+ni+h,\qquad
       \text{row label }\gamma_0+(((n-1)i+h)^k).
$$
The two shifts determine $i,h$ uniquely. Give this piece extra scalar degree $i$. Multiplication by $P,C$ preserves the resulting direct sum and adds one to $i,h$ respectively. This is a torsion-free module, since the two generator spaces form a polynomial subalgebra and the ambient ring is free over the pure commuting variables. It is polynomial for the core and extra scalar with finite-dimensional components. The input vectors at $i=h=0$ have the correct central character for $(\mu_f,j')$ by (8). Their core span still has degree $o(a)$.

Applying [the same interpolation](Interpolation.md#2-counting-multiplicities) with $p_f=q_f=10$ gives at least $c_2 M a^{10}$ copies at the prescribed label. The core degree and extra degree force $i=j',h=c'$, hence exactly $b$ sites and row label $\gamma$. Equivariant lifts exist degree by degree because the projection from the solution space is equivariant and the fixed-degree representations are completely reducible. The additions give the full row label as before. This proves the gain also in this case. $\square$
