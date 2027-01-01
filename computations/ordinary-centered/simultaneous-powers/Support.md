# Lifting exterior tensors with a prescribed number of labels

This multilinear observation is independent of plethysm. Let $U$ be the vector space with basis indexed by a set $O$ of $m$ labels. Let $W$ be the sum-zero hyperplane. On a tensor product of $q$ exterior powers of $U$ let $\partial_j$ contract the $j$th slot by the all-ones covector. Different slots commute. A tensor is supported on at least $r$ labels if every coordinate basis term appearing with nonzero coefficient uses at least $r$ distinct labels overall.

**Lemma.** Suppose $r+q\le m$. Every tensor in
$$
                   \bigotimes_{j=1}^q\bigwedge^{d_j}W
$$
supported on at least $r$ labels is a linear combination of tensors of differences $\bigotimes_j\Delta_{D_j}$ for $|D_j|=d_j+1$, with union of size at least $r+q$.

**Proof.** It suffices to show the following assertion for a slot $j$ and a set $A$ of other slots. If $r+|A|<m$, every tensor $T$ supported on at least $r$ labels and killed by all $\partial_i$ for $i\in A\cup\{j\}$ can be written $\partial_j X$ with $X$ supported on at least $r+1$ labels and killed by all $\partial_i$ for $i\in A$. Indeed one can then lift in each slot in turn, preserving the cycles in the remaining slots. A coordinate basis term of the lifted tensor goes to a tensor of differences in the assertion of the lemma.

For $A$ empty, fix all coordinates of all slots except $j$. Choose a label $\ell$ absent from those coordinates, or choose any label if all labels appear in them. Left exterior multiplication by $e_\ell$ in the $j$th slot gives a primitive since $\partial_j T=0$. Every surviving monomial gains at least one label unless the fixed coordinates already contain all $m\ge r+1$ labels.

Now induct first on $|A|$ and then on the exterior degree in $j$. Choose $i\in A$ and put $A'=A\setminus\{i\}$. Apply the assertion for $A'$ and $i$ to produce a primitive $V$ killed by all contractions in $A'$ and supported on at least $r+1$ labels, with $\partial_i V=T$. The tensor $\partial_jV$ is killed by every contraction in $A\cup\{j\}$, since $\partial_jT=0$. Its support is at least $r$. By induction on the degree in $j$, it has a primitive $U'$ through $\partial_j$ killed by contractions in $A$ and supported on at least $r+1$ labels. When $j$ has degree zero simply take $U'=0$.

Thus $V-U'$ is killed by every contraction in $A'\cup\{j\}$. Apply the assertion for $A'$ and $j$, now with threshold $r+1$, to get a primitive $Y$ through $\partial_j$ killed by contractions in $A'$ and supported on at least $r+2$ labels. This is allowed by $r+1+|A'|<m$. Taking $X=\partial_i Y$ yields
$$
                       \partial_jX=\partial_i(V-U')=T ,
$$
with the desired support and cycle conditions. This proves the induction. $\square$

**Dual consequence.** Under $r+q\le m$, a functional on $\bigotimes_j\bigwedge^{d_j}W$ vanishing on tuples of differences whose label union has size at least $r+q$ extends to a functional on the analogous tensor product over $U$ supported on at most $r-1$ labels. Indeed it vanishes on the intersection with the coordinate span on at least $r$ labels, so one may extend through the quotient by that coordinate span.

In the notation of [Height](../staircase-contractions/Height.md) the top coefficient $R_{z,t}$, after contraction by $\ell_z$ in every nonsingleton slot, has this property with $r=k$, $m=n-1$. Thus in its exterior positions it extends to a functional supported on at most $k-1$ labels. Symmetry and the Cartan condition can be retained by averaging and by applying an equivariant projection to the requisite Schur module, since that projection preserves all label multidegrees.

## Relations with a support bound

Here is another consequence of the same proof. Suppose $s\ge0$ and $s+q\le m$. Let $\omega=\sum_{i\in O}x_i$ be the all-ones covector on $U$. Use $\omega\wedge_j$ for left exterior multiplication in slot $j$. In the dual tensor product, any tensor supported on at most $s$ labels which restricts to zero on the exterior powers of $W$ is a sum
$$
                              \sum_j \omega\wedge_j T_j,
$$
where every $T_j$ has support at most $s-1$. A negative bound means zero. Slots of exterior degree zero need no term.

Indeed restrict the pairing to the coordinate space of support at most $s$ in both the primal and dual tensors. The annihilator of the proposed sums consists of primal $Y$ for which every $\partial_j Y$ is supported on at least $s$ labels. Correct $Y$ one slot at a time. If $A$ is the set of already corrected slots, apply the primitive assertion above at $r=s$ to $\partial_jY$, which is a cycle in $A\cup\{j\}$. Subtract the resulting primitive in slot $j$. It has support at least $s+1$, so the uncorrected contractions still have support at least $s$, and the earlier ones remain zero. This uses $s+|A|<m$. At the end $Y$ agrees through support $s$ with a tensor on the exterior powers of $W$. The claimed decomposition follows by taking annihilators.

Combining the two consequences, if a tensor supported on at most $s$ labels vanishes on all tuples of differences with union of size at least $s+q$, one may subtract a tensor supported on at most $s-1$ labels and write what remains in the displayed form. The statements hold with any finite-dimensional coefficient space by taking its components.
