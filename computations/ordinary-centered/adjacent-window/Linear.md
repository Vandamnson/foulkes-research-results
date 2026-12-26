# Adding a variable to linear forms

This lemma gives the regular moment needed at both odd-width steps. It concerns the case in which one old block has degree one. In the new variable the pure square lies in a layer that can meet the tangent space, so the earlier [argument for quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) does not apply to that block.

## 1. Statement

Let $E$ be the old core and $F=E\oplus\mathbb C y$ with $y$ a new unit vector. Use the moment convention of [the padding lemma](../moment-padding/Padding.md#1-statement). Consider a vector on
$$
         (E\otimes L)\oplus\bigoplus_j(\operatorname{Sym}^{q_j}E\otimes L_j),
                         \qquad q_j\ge2 .
$$
The row spaces carry separate unitary groups. Suppose the total core moment $M$ is positive definite and each row density is positive definite on its space. Omit any zero blocks. Assume **at least one of the higher blocks is present**.

**Lemma.** In the representation on $F$ increasing every core degree by one, there is a vector with unchanged row densities and core moment $M\oplus\|v\|^2$. Its infinitesimal unitary stabilizer consists only of the common scalar relation. In particular the moment map is a submersion onto the trace hyperplane at that vector.

## 2. An explicit tuple of quadrics

First handle the higher blocks on their joint old core support by [the padding lemma extended to degree two](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two), which also allows just one row. The new support is the old support plus the line of $y$. Any infinitesimal unitary change of core stabilizing these blocks with their row changes is scalar on this support. In particular it preserves the $y$ line.

Write the linear block by singular value decomposition as
$$
                 \sum_{i=1}^d \sqrt{p_i}\,x_i\otimes u_i ,
$$
with orthonormal systems on both sides, and order so $p_1$ is smallest. If there is no linear block the result is already proved. Put $e_i=p_1/2^{i-1}$ for $1\le i\le d+1$. Let $[xz]$ denote the unit symmetric monomial for distinct orthonormal vectors. On rows $u_i$ use the following quadrics:
$$
 \begin{aligned}
             A_1&=\sqrt{p_1-e_{d+1}}\,y^2+\sqrt{e_{d+1}}\,x_d^2,\\
             A_i&=\sqrt{p_i-e_i}\,[yx_i]+\sqrt{e_i}\,x_{i-1}^2
                                             && (2\le i\le d).
 \end{aligned}                                                        \tag{L}
$$
Every coefficient displayed is positive, including for repeated $p_i$. The row supports in the monomial basis are disjoint and each squared norm is $p_i$. Within a row no two monomials differ by one replacement, so the core moment is diagonal in this basis. The value at $x_1$ is $2e_2=p_1$, with the square in the first row if $d=1$. The value at each $x_i$, $i\ge2$, is $p_i-e_i+2e_{i+1}=p_i$, taking the last square from $A_1$. The trace leaves exactly $\sum_i p_i$ at $y$. This calculation is on the support of the linear block and does not require it to commute with the old higher-block moment.

## 3. The stabilizer

Let the Hermitian core direction preserving all blocks with row changes have value $c$ on $y$. It preserves the subspace spanned by the $A_i$. On $A_1$ it cannot create any mixed $yx_i$ terms since it preserves $y^\perp$. Therefore it acts on $A_1$ by a scalar, necessarily $2c$ by the $y^2$ term. The square $x_d^2$ then forces value $c$ on $x_d$.

Descend from $i=d$ to $2$. Once $x_i$ has value $c$, the action on $A_i$ must equal $2c A_i$. Indeed the only mixed term produced is the original one times $2c$, and there is no $y^2$ term. Comparison of the square forces value $c$ on $x_{i-1}$. Thus the core is scalar on the support of this block as well. The supports together span the core by positive definiteness. Full row support forces exactly the compensating scalars in all row groups. Differentiation proves the lemma. $\square$

## 4. Linear forms alone

If there are only linear forms and $M$ is positive definite in dimension $d\ge2$, the same construction works. In this case the new eigenvalue $\sum p_i$ is strictly larger than every old eigenvalue, so any unitary stabilizer preserves the line of $y$ directly. The proof in Section 3 applies unchanged.

More generally, one can combine several linear blocks before using (L). Contract the core to take the support in their direct sum and preserve the full joint density there, including its zero complement. The individual row densities are its diagonal blocks. A stabilizer acting separately on the original rows preserves the joint support. After the action on the core has been shown scalar, full support in each original row block forces its action to be the compensating scalar. Thus the lemma also applies to several linear blocks with higher blocks, and to just linear blocks when the old core dimension is at least two.

The dimension qualification matters for linear forms alone. One old variable with a single row requires a binary quadratic with equal nonzero core eigenvalues. Writing its symmetric coefficient matrix as $A$, the core moment is $2AA^*$ in the unit tensor metric. Equal eigenvalues make $A$ a scalar times a symmetric unitary, so it can be put in the form of a scalar times the identity by a unitary change of basis. Indeed the corresponding antilinear isometry squares to the identity and an orthonormal basis of its real fixed space gives this form. Rotations preserve the quadratic, obstructing the claimed regularity.
