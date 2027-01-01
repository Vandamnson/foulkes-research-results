# Removing a prescribed pair of tails of equal size

Research draft, 1 January 2027. This local device allows small violations of upper bounds on row types after a first projection. Its proof is elementary and involves no local degree cap. Work over $\mathbb C$.

## 1. A derivative onto every predecessor

Let $V,W$ be finite-dimensional unitary spaces with the polynomial inner product. In the Cauchy decomposition of $\operatorname{Sym}^m(V\otimes W)$ write $C_\lambda=\mathbf S_\lambda V\otimes\mathbf S_\lambda W$ for the summand of diagram $\lambda\vdash m$. Suppose $C_\lambda\ne0$. For any removable cell of $\lambda$, put $\mu$ equal to the partition after its removal. Then the map
$$
         C_\lambda\longrightarrow (V\otimes W)\otimes C_\mu
$$
given by all first derivatives, projecting the remaining polynomial factor onto type $\mu$ of $V$, is injective.

Indeed embed the symmetric power in the ordered tensor power and separate out one tensor position. This is the differential map up to a nonzero constant. By Schur–Weyl the multiplicity tensor for $C_\lambda$ in the symmetric part of $(V^{\otimes m})\otimes(W^{\otimes m})$ is the canonical invariant line in $[\lambda]\otimes[\lambda]$ for diagonal permutations. Identifying the second Specht module with its dual, the generator corresponds to the identity. Restricting to permutations of the $m-1$ other positions gives one summand for each removable cell by branching. The orthogonal projection of the identity onto $[\mu]\otimes[\mu]^*$ is the identity there and is nonzero. Thus projection on the corresponding type of the remaining tensor positions is nonzero, which proves injectivity by irreducibility. The same argument works with arbitrary spectator factors.

## 2. Harmonic multiplicities with ordered sites

Use the notation $H_{n;s}^\epsilon(A,B;d)$ from [ordered-site interpolation](../ordered-site-interpolation/Proof.md#1-the-comparison). The same conclusion below holds with any fixed collection of at most $s$ ordered sites. Let $A'\subseteq A,\ B'\subseteq B$ satisfy
$$
               e=|A|-|A'|=|B|-|B'|\ge0 .
$$
Then
$$
 \boxed{\displaystyle H_{n;\min(n,s+2e)}^\epsilon(A',B';d)
               \ge n^{-2e}\,H_{n;s}^\epsilon(A,B;d).}                 \tag{1}
$$

For one cell on each side fix a removable pair leading to the prescribed predecessors. On a highest vector take all positive and all negative first derivatives, one from each side. Project the remaining polynomial to the two predecessor types. These maps are jointly injective by §1. The result stays harmonic, since derivatives commute with contractions and projection to row types preserves the harmonic space by its row invariance.

Split the maps according to the two choices of derivative sites $p,q$. Fix one pair retaining at least $n^{-2}$ of the dimension in rank. Keep the derivative row indices at first. The map is equivariant for the row groups with these indices included as a defining factor on each side. It therefore maps highest vectors to highest vectors for the combined row actions. For each copy of the two predecessor types in the remaining variables, the space of such highest vectors of the original types has dimension one by Pieri. All descendants have the given character on the previously unordered sites other than $p,q$.

If $p=q$ the signed degrees are unchanged. Otherwise site $p$ now has degree $d-1$ and site $q$ has degree $d+1$. Use the rational site root moving one unit from $q$ to $p$ on the remaining variables. It is injective by the commutator with its adjoint, since its squared norm exceeds that of the reverse operation by twice the squared norm of the vector. It respects harmonicity, the row action and all permutations outside the enlarged ordered set. Thus every site again has signed degree $d$, proving (1) at $e=1$ by the multiplicity observation. Iterate along arbitrary chains of the prescribed removals.

## 3. Application to an upper cap

For partitions $A,B$ over the desired limits $\alpha,\beta$ in some rows, $A\cap\alpha$ and $B\cap\beta$ denote the coordinatewise minima. Set
$$
          e=\max(|A|-|A\cap\alpha|,\ |B|-|B\cap\beta|).
$$
Assume there is room on the other side to remove the needed additional cells, within the permitted leading rows if low skew heights must be maintained. Choose resulting $A',B'$ and apply (1). For example, if the overshoot occurs only on side $B$, there is enough freedom to choose all matching removals among the first $h$ rows of $A$ whenever $A_h-A_{h+1}\ge e$.

Thus a bound by $e\le a^{.51}$ costs only $\exp(O(a^{.51}\log a))$ in multiplicity and at most $2a^{.51}$ additional ordered sites. If $s\le a^{.52}$, the ordered-site-interpolation theorem applies, for instance, with $\kappa=.521,\eta=.004$, $H=500$, $j\le a^{.003}$, when the leading positive and selected negative margins exceed $a^{.545}$ and its usual size and rank conditions hold. All margins here refer to the shapes after the described trims.
