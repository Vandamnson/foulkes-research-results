# Controlling single-site degrees in mixed harmonic spaces

Research draft, 1 January 2027. All representations are complex. Independent mathematical review and formal verification are pending.

## 1. A small number of ordered sites

At each of $n$ sites use positive variables $x_i$, negative variables $y_j$ and the difference of their degrees as the signed degree. Use the factorial monomial inner product. The site group $U(n)$ acts on the site indices of the positive variables and contragrediently on those of the negative variables. Row groups on the two alphabets commute with these actions. A polynomial is harmonic if every operator
$$
              \sum_{l=1}^n \partial_{x_{il}}\partial_{y_{jl}}
$$
kills it. Use $K_l$ for the diagonal operator counting **both** degrees at site $l$, added together.

Write $H$ for the dimension of the harmonic row highest space of type $(\lambda,\kappa)$ with signed degree $d$ at every site and a fixed trivial or sign character on the sites. This is $H_n^\epsilon(\lambda,\kappa;d)$ in [the notation of the restoration theorem](../harmonic-restoration/Proof.md#1-statement). Assume
$$
          |\lambda|+|\kappa|\le n^{1+o(1)},\qquad
                   n-l(\lambda)-l(\kappa)\ge n^{1-o(1)},              \tag{1}
$$
where $l$ counts parts.

**Theorem.** Fix $0<\xi<1,\ \eta>0,\ C>0$. Set $s=\lceil n^{1-\xi}\rceil$. For all large $n$ there is a subspace $F$ of dimension at least $H/2$, satisfying the same harmonic, highest and signed-degree conditions, with the same permutation character on the **last $n-s$ sites**, such that
$$
        \left\|{\bf1}_{\{\max_l K_l>n^{\xi+\eta}\}} f\right\|^2
                               \le n^{-C}\|f\|^2\qquad(f\in F).       \tag{2}
$$
Here the indicator is the orthogonal projection onto the indicated monomials. No condition on permutations of the first $s$ sites is asserted. The space itself consists of exactly harmonic vectors and need not have a strict degree cutoff.

There are two steps. Branching on the remaining symmetric sites detects when one site could carry a large degree. The total size of the two partitions pays for each such step. The accumulated sites can then be treated by a calculation on two at a time at fixed signed degrees.

## 2. How a small branching change controls a site

We first give a bound inside a representation on $N=n-O(s)$ sites, allowing additional spectators unaffected by their site group. The polynomials have total degree at most $M=|\lambda|+|\kappa|$. Fix site $i$. In an irreducible site type $V$ of $U(N)$ write its highest weight as $(\rho;\tau)$, with positive entries $\rho$, negative entries the negatives of $\tau$ in reverse order and zeros between. Assume $N-l(\rho)-l(\tau)\ge n^{1-o(1)}$. Under restriction to $U(N-1)$ omitting $i$, each occurring type $W=(\rho';\tau')$ has
$\rho'\subseteq\rho,\ \tau'\subseteq\tau$ by interlacing. Define the loss
$$
                        e=|\rho|-|\rho'|+|\tau|-|\tau'|.
$$
For the projection $P_i$ to $K_i>L=n^{\xi+\eta}$ we claim that on the sum of all the branches with $e\le B=n^{\xi+\eta/3}$ within $V$,
$$
                         \|P_i f\|^2\le n^{-D}\|f\|^2                 \tag{3}
$$
for every fixed $D$ and large enough $n$, uniformly also in the copies of $V$.

### 2.1. Averaging over the site group

For any unit vector $v$ in this polynomial space the average of $\|P_i Uv\|^2$ over $U(N)$ is at most $\exp(-cL/n^{o(1)})$ for an absolute positive $c$. To see this consider the positive alphabet alone first. In its degree $m\le M$, embed isometrically into tensor powers with $m$ site indices. For the positive degree $K_i^+$, the operator $\binom{K_i^+}{k}$ is the sum over sets of $k$ indices of the projections requiring them all to be $i$. The unitary average of each such projection acts on the $k$ indices as the projector onto the symmetric power divided by its dimension. This follows by irreducibility and trace one. The other factors, including all the negative letters, carry identity in that projection. Hence
$$
       \mathbb E_U\left\langle Uv,\binom{K_i^+}{k}Uv\right\rangle
           \le \frac{\binom Mk}{\binom{N+k-1}k}\le (M/N)^k.
$$
The same proof works for the dual indices. Use $z=1/(2+2M/N)$ and sum the binomial series to see that the expected value of $(1+z)^{K_i^+}$ is at most two. The event in $P_i$ needs at least one degree greater than $L/2$. This proves the assertion, including superpositions in different total degrees.

### 2.2. Returning to a branch

The compression of $P_i$ to $V$ with its multiplicity space commutes with $U(N-1)$. On each $W$ it is therefore identity tensored with a positive matrix on the copies, since unitary branching is multiplicity free. For a unit vector in those copies take the trace over $V$. By positivity and the preceding average, the expectation on the chosen branch is bounded by
$$
                    \frac{\dim V}{\dim W}\exp(-cL/n^{o(1)}).
$$
Different branches are orthogonal for this form.

Let $V_0$ be the same pair $(\rho;\tau)$ in rank $N-1$, permissible by the rank slack. In passing from rank $N-1$ to $N$ one inserts a zero weight. Insert it in the middle of the zero interval. In Weyl's dimension product the factors between the positive and negative groups can only decrease. The factors involving the newly inserted zero have total log at most $O(M/(N-l(\rho)-l(\tau)))=n^{o(1)}$, since their index differences from every nonzero entry are at least half the length of the zero interval. Thus $\dim V/\dim V_0\le\exp(n^{o(1)})$. By adding back the $e$ boxes via defining or dual defining factors in rank $N-1$, Pieri gives $\dim V_0/\dim W\le N^e$. The two costs are absorbed by the average bound when $e\le B$. This proves (3).

## 3. Moving to the ordered sites

We may assume $H>0$. Start with the full space defining $H$. It lies in the site type $(\lambda;\kappa)$ by matrix Cauchy and the contraction Casimir, as in [the removal argument](../harmonic-restoration/Removal.md#1-a-simultaneous-removal). At a stage with $j$ sites set aside, work in the remaining subgroup $U(n-j)$ on a subspace in a single type, keeping the stated permutation character there. At its first site project to the sum of the branches with loss greater than $B$.

Retain the kernel on our subspace as a terminal summand. Its vectors have the estimate (3) at **every** remaining site, since they transform by the permutation character there. For the rest take the images under the separate high-loss projections and continue with each image. These projections commute with the remaining permutations fixing the selected site, with the full site torus, and with all row operations and harmonic conditions. In particular the action on the omitted site commutes with the remaining subgroup. By rank-nullity the sum of dimensions retained and passed on is at least the incoming dimension.

Different children are in orthogonal isotypic branches. All later projections stay in their preceding path, since subgroup projections preserve every containing representation space. A terminal kernel is orthogonal to all descendants passing through a high-loss child. The sum of the two partition sizes starts at $M$, decreases by more than $B$ on every continuation and never becomes negative. Thus the number ordered before stopping is at most $M/B<s$ for large $n$. The slack required in Section 2 persists by (1) and interlacing.

The terminal summands give an orthogonal direct sum $G$ of dimension at least $H$. Keep the first $s$ sites as ordered even for summands that stopped earlier. Every summand has the required character on the last $n-s$. By (3) and the union bound the average squared norm in the event of a degree above $L$ there, for an orthonormal basis of $G$ adapted to these summands, is $O(n^{1-D})$. We will use this as a trace bound, so no estimate on the number of terminal summands is necessary.

## 4. A two-site calculation

On two of the ordered sites $i,j$, use the diagonal site $SU(2)$, with the contragredient action on the negative letters. Use spin notation, so spin $J$ means $\operatorname{Sym}^{2J}\mathbb C^2$, with weights $m=-J,-J+1,\ldots,J$ for half the difference of the two torus exponents. We use the usual [angular momentum conventions](https://dlmf.nist.gov/34.1). The estimate below is derived directly.

Write $T=K_i+K_j$. Consider a positive density matrix of trace one on the equal signed degrees at this pair, block diagonal with respect to their total spin. For any fixed $T$, conditioning on that value when it has positive probability, we claim
$$
        \mathbb E\big[(K_i-K_j)^2\mid T\big]
                              \le \tfrac23(T^2+4T).                    \tag{4}
$$
The total positive and negative degrees at the pair and the separate spins $u,v$ may also be fixed. Indeed their projections commute with the observable and the total spin. The joint representation in each copy is spin $u$ tensored with spin $v$. In the diagonal group their product decomposes once into every spin $J=|u-v|,\ldots,u+v$ in unit steps, by the character identity or Pieri. Equal signed degrees require weight zero, so $J$ is integral. If $A_z$ is the weight operator of the first spin, the second has opposite weight there, and the dual action gives $K_i-K_j=4A_z$ on this subspace.

### 4.1. The weight-zero component

Use the three Hermitian spin operators $A_x,A_y,A_z$ of the first factor, normalized by $\sum_r A_r^2=u(u+1)I$. They transform together as spin one under the diagonal group by conjugation. This follows as well from the three traceless $2$-by-$2$ generators and the ordinary raising and lowering relations. With $P_J$ the spin projection define nonnegative numbers $c_{JL}$ by
$$
              \sum_{r=x,y,z} P_J A_r P_L A_r P_J=c_{JL} P_J .
$$
This identity follows from equivariance on one tensor product. We have $\sum_L c_{JL}=u(u+1)$ and $(2J+1)c_{JL}=(2L+1)c_{LJ}$ by trace. The three components of the map from spin $J$ to spin $L$, taken together with a spin-one index, vanish unless $L$ is $J-1,J$ or $J+1$, with nonexistent terms omitted. When nonzero, division by $\sqrt{c_{JL}}$ gives an isometry, unique up to scalar by the spin product rule.

On the weight-zero unit vector of spin $J$, the contribution from $L=J$ to the squared norm of $A_z$ vanishes. Indeed this component is proportional to the generators of spin $J$ by the same uniqueness, and vanishes altogether for $J=0$. For $L=J-1$, the isometry is the splitting of a symmetric tensor of degree $2J$ into two letters and the other $2J-2$ letters. The $z$ component is the weight-zero position of the spin-one index. Its squared fraction at total weight zero is the probability of one of each of two letters in a uniform pair from $J$ of each, namely $J/(2J-1)$. Thus this contribution is $c_{J,J-1}J/(2J-1)$. For $L=J+1$, take the adjoint between the two weight-zero lines and use the trace relation. The contribution is
$c_{J,J+1}(J+1)/(2J+3)$.

For $J\ge2$ both fractions are at most $2/3$. At $J=0$ only the latter fraction occurs. At $J=1$ the first fraction is one, but $c_{1,0}=c_{0,1}/3\le u(u+1)/3$ and the other fraction is $2/5$, giving a bound $3u(u+1)/5$. These arguments hold with zero for any missing component. Therefore $\mathbb E A_z^2\le 2u(u+1)/3$, and using the second spin gives the same bound with $v$. Since $\min(u,v)\le T/4$, this proves (4). Multiplicities and spectators do not affect it because the operators are identity on those factors.

## 5. Spreading the degrees

Let $P_G$ denote orthogonal projection onto the space from Section 3. On the first $s$ sites use the group generated by unitaries acting by arbitrary phases on each total-spin projection of any pair. Work in the finite-dimensional space with fixed total degrees and take the compact closure of this group. Each unitary preserves the row and harmonic conditions and all signed degrees, because the pair Casimir commutes with the pair torus. These unitaries commute with the permutations and degree observables of the last $n-s$ sites.

Average the conjugates of $P_G/\dim G$ over that compact group and call the resulting density matrix $R$. It has operator norm at most $1/\dim G$ and is block diagonal for each pair's total spin. In the expectations below $R$ defines a probability distribution on monomials by its diagonal. Thus for every fixed integer $p\ge2$, by (4) and the elementary bound $x^p+y^p\le(x+y)^{p-2}(x^2+y^2)$ at nonnegative $x,y$,
$$
 \mathbb E_R(K_i^p+K_j^p)
   \le \tfrac56\,\mathbb E_R(K_i+K_j)^p
                  +\tfrac43\,\mathbb E_R(K_i+K_j)^{p-1}.              \tag{5}
$$
Write $S_p=\sum_{i\le s}K_i^p$. Sum over unordered pairs and move the pure $p$-th powers on the right back to the left. Mixed terms are bounded in total by $O_p(M S_{p-1})$ pointwise. Indeed $x^l y^{p-l}\le x^{p-1}y+xy^{p-1}$ for $1\le l\le p-1$. The lower power sum over pairs is $O_p(sS_{p-1})$. Thus
$$
   \mathbb E_R S_p\le O_p(1+M/s)\,\mathbb E_R S_{p-1}
                       \le O_p(1)s(1+M/s)^p ,
$$
by induction from $S_1\le M$. Markov's inequality gives an upper bound $O_p(1)s((1+M/s)/L)^p$ for the event of any degree above $L$ among these sites. For each fixed $C$ choose $p$ large enough, since the ratio is at most $n^{-\eta+o(1)}$.

The last $n-s$ sites retain the trace bound from Section 3. Together the two events have probability at most $n^{-C}/2$ for sufficiently large $n$. Some unitary translate of $G$ therefore gives that normalized trace bound. On the spectral subspace of the compressed event projection with eigenvalues at most $n^{-C}$ the desired inequality holds, and its dimension is at least $\dim G/2$. This proves (2). $\square$

The ordered sites have to be accounted for separately in an application to ordinary Foulkes multiplicities. The theorem does not recover their permutation character.
