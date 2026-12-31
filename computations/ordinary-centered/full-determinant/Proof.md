# A projective complex for the complete adjacent transfer

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

The [exterior insertion argument](../exterior-promotion/Proof.md) leaves a residual exterior power as a separate factor. Here a complex includes the final multiplication as well. It gives an alternating formula for the ordinary multiplicity difference at every adjacent pair and a bound on the kernel of the one-letter transfer. The [application to first rows](First-rows.md) gives the proposed ordinary comparison for **$\lambda_1\le a+3$ at every gap and every $a$**. The unrestricted conjecture remains open.

## 1. The statements

Fix $a\ge2$, $b=a+1$, $\lambda\vdash ab$, $\ell(\lambda)\le a$. Write
$$
       S_\lambda=[s_\lambda]h_a[h_{a+1}],\qquad
       T_\lambda=[s_\lambda]h_{a+1}[h_a].
$$
The adjacent transfer $M$ takes one letter from each of the $a$ symmetric factors of degree $a+1$, multiplies the extracted letters, and symmetrizes that new factor with the $a$ remaining factors of degree $a$. This is the sparse transfer of [Liu, §1](https://hexagonmath.org/pdf/2612.05491v1#page=2), up to normalization. It can lose rank even when $S_\lambda<T_\lambda$.

Use $q\ge\max(\lambda_1,a+2)$ and pad the transpose $\lambda'$ to $q$ parts. For $0\le i\le q-1$ put
$$
 \rho_i'=(\lambda'_1+1,\ldots,\lambda'_i+1,\lambda'_{i+2},\ldots,\lambda'_q).
$$
Thus $\rho_i$ is formed by deleting column $i+1$ and inserting a row of length $i$. For $1\le v\le a$ put
$$
 A_{v,i}=
 \begin{cases}
 [s_{\rho_i}]\,s_{(v,1)}[h_{a+1}]\,e_{a-v}[h_{a-1}],
          &\lambda'_{i+1}=a-2v-1+i,\\
 0,&\text{otherwise}.
 \end{cases}                                                     \tag{1}
$$
Write $A_d=\sum_{i-v=d} A_{v,i}$. These numbers are nonnegative integers.

**Theorem.** The difference and the multiplicities in the kernel and cokernel of $M$ satisfy
$$
 \begin{aligned}
     T_\lambda-S_\lambda &= \sum_d (-1)^d A_d,\\
     [\ker M]_\lambda &\le A_1,\qquad
     [\operatorname{coker} M]_\lambda \le A_2 .
 \end{aligned}                                                    \tag{2}
$$
Here brackets with a module denote its Schur multiplicity. In particular a nonzero kernel requires some $1\le v\le a$ with
$$
            \lambda'_{v+2}=a-v,\qquad A_{v,v+1}>0.                 \tag{3}
$$
The equality alone can be weak. If $\lambda_a\le1$ then $a-v-\lambda'_{v+2}$ starts positive at $v=0$, ends nonpositive at $v=a$, and decreases by at most one per step. Also, the bounds in (2) are on early terms of a spectral sequence and need not be sharp. For $\lambda=(12,12,6)$ at $a=5$, the nonzero $A_d$ for $d=0,1,2,3$ are $46,210,203,38$. Their alternating sum is $1$ and the source multiplicity is $5$. [Liu, Table 1](https://hexagonmath.org/pdf/2612.05491v1#page=2) reports rank $4$.

## 2. Transposition and the complex

Let $B$ have dimension $q$. Write $P_d^m$ for symmetric power of degree $m$ if $d$ is even and exterior power of degree $m$ if $d$ is odd. Transposition of polynomial types sends
$$
  \operatorname{Sym}^m(\operatorname{Sym}^d)
           \quad\text{to}\quad P_d^m(\Lambda^d).
$$
Indeed in the multilinear model one twists the letter permutations by sign, turning symmetry within each block into alternation. Interchanging two blocks contributes $(-1)^d$. By Schur–Weyl duality this transposes every type and preserves maps of multiplicity spaces. Evaluation on $B$ retains the required type $\lambda'$ since $q\ge\lambda_1$. See also [the transposition argument, §C](../one-over/Proof.md).

The transposed map from $P_{a+1}^a(\Lambda^{a+1}B)$ to $P_a^{a+1}(\Lambda^a B)$ has the following description on a product of $a$ generators $u_j$. In a basis $e_k$ of $B$ write $\iota_k$ for contraction by its dual basis vector. Up to a common nonzero scalar it is
$$
  \sum_{k_1,\ldots,k_a}
      (e_{k_1}\wedge\cdots\wedge e_{k_a})
                    (\iota_{k_1}u_1)\cdots(\iota_{k_a}u_a).        \tag{4}
$$
The exterior block at the front is multiplied in the same algebra as the other $a$ blocks. In fact the ordinary multilinear map splits each block into its first letter and the rest and permutes the first letters to the front, with symmetrizers before and after. After twisting, the fixed shuffle contributes a common sign, the first-letter splitting is exterior coproduct, and the two block symmetries are the ones just described.

Use the free supercommutative algebra with generators $\Lambda^d B$ of parity $d$ modulo two, $a\le d\le q$. For $\xi\in B^*$ let $D_\xi$ be the odd derivation taking each generator of degree $d>a$ to $\iota_\xi$ of its argument in degree $d-1$, and killing the generators of degree $a$. These operators anticommute, as is seen on generators including the two lowest levels.

At site degree $a+1$ take only monomials with **at most one generator of degree above $a+1$**. Let $R_i$ be this space at total letter degree $a(a+1)+q-i$. It is zero outside $0\le i\le q$, and $D_\xi$ sends $R_i$ to $R_{i+1}$. At the two ends
$$
 R_0=\det B\otimes P_{a+1}^a(\Lambda^{a+1}B),
 \qquad R_q=P_a^{a+1}(\Lambda^a B).
$$
On the projective space $P$ of lines in $B^*$ put
$$
       \mathcal C^i=R_i\otimes\mathcal O(i-q),\qquad d=D_\xi
                 \ \text{on the line }\langle\xi\rangle .
$$
Linearity in $\xi$ gives a well-defined differential with the indicated twists.

## 3. The first filtration gives the transfer

Use the [two spectral sequences for a bounded complex](https://stacks.math.columbia.edu/tag/015J). Taking cohomology of the terms first, [the line bundle formula](https://stacks.math.columbia.edu/tag/01XS) leaves only
$$
       H^{q-1}(\mathcal C^0)=\det B^*\otimes R_0,
                 \qquad H^0(\mathcal C^q)=R_q .
$$
Here $H^{q-1}(\mathcal O(-q))=\det B^*$ equivariantly, by the canonical bundle of the space of lines in $B^*$. The unique possible differential is $d_q$ between these two spaces.

This differential is a nonzero scalar times the map evaluating the full exterior product of the $D_\xi$. To verify the scalar is nonzero, use the exact complex $\Lambda^i B^*\otimes\mathcal O(i-q)$ with differential $\xi\wedge-$. Local contraction by a functional taking value one on $\xi$ gives exactness. Its unique possible differential between two copies of $\det B^*$ must be an isomorphism. Tensor this complex by $R_0$ and map it into $\mathcal C^\bullet$ by
$$
 (\xi_1\wedge\cdots\wedge\xi_i)\otimes u
                              \longmapsto D_{\xi_1}\cdots D_{\xi_i}u .
$$
This commutes with the differentials and is the identity at the start. Naturality proves the assertion.

On a volume generator times $u_1\cdots u_a$ the full product gives exactly (4) up to a fixed sign. To track signs, work first with labelled factors, applying the odd product rule on the tensor product and multiplying at the end. A contributing term contracts the volume $q-a$ times and every other factor once. The labelled contractions on distinct factors anticommute. Start with contractions by the dual basis in order and reorder them to use all those on the volume first in increasing order, then those on $u_1,\ldots,u_a$ in that order. For fixed distinct indices $k_1,\ldots,k_a$ on the latter factors the reordering sign is the sign of the list of the remaining indices in increasing order followed by $k_1,\ldots,k_a$. Contracting the volume by that increasing complement gives $e_{k_1}\wedge\cdots\wedge e_{k_a}$ times the same sign. All further product-rule signs depend only on the degrees and the order of the slots. There is precisely one assignment for each such ordered tuple. Repeated indices in (4) give zero.

Consequently the hypercohomology is concentrated in degrees $q-1$ and $q$, giving the transposed kernel and cokernel respectively.

## 4. Cohomology sheaves

Write $L=\mathcal O(-1)\subset B^*\otimes\mathcal O$ and $Q=(B^*\otimes\mathcal O)/L$. The dual sequence has $Q^*$ as the kernel of $B\otimes\mathcal O\to L^*$. For convenience set
$$
 U=\Lambda^{a+1}B,\quad X=\Lambda^a B,\quad
 K=\Lambda^{a+1}Q^*,\quad C=\Lambda^{a-1}Q^*,\quad
 F=P_{a+1},\quad G=P_a .
$$

First take the subcomplex with no factor above $a+1$. Locally split the dual sequence. Contraction pairs the summands of $U$ containing the distinguished line of this splitting with the summands of $X$ entirely in $Q^*$. In the free algebra the anticommutator with the reverse odd derivation counts the degree in these paired variables. Thus all positive degrees in them contract. The surviving generators are $K$ from $U$ and $L^*\otimes C$ from $X$ before the term twist. These descriptions glue because the first is the kernel of contraction and the second is its untwisted cokernel. With $u$ remaining factors in $U$ the cohomology sheaf in degree $q-u$ is
$$
       F^u K\otimes G^{a+1-u} C\otimes\mathcal O(a+1-2u).
$$
Indeed the term twist is $-u$ and each of the $a+1-u$ bottom factors supplies a copy of $L^*$.

In the quotient by this subcomplex there is exactly one factor of degree at least $a+2$. Its truncated contraction sequence has only the bottom cohomology at degree $a+2$, namely $L^*\otimes K$ before twisting. In the splitting, every other summand is paired by contraction with its neighbor, including at the top. Tensor with the remaining $a$ factors as before. Having $v$ remaining factors in $U$, the resulting cohomology sheaf in degree $q-v-2$ is
$$
     K\otimes F^v K\otimes G^{a-v} C\otimes\mathcal O(a-2v-1).
$$
Here one copy of $L^*$ comes from the distinguished factor, $a-v$ more come from bottom factors, and the term twist is $-v-2$.

The connecting map into subcomplex cohomology is multiplication $K\otimes F^v K\to F^{v+1}K$, tensored with the identity on the remaining factors. Indeed representatives in the splitting are cycles except for contraction on the distinguished factor, which inserts its argument into the $U$ group. This map is onto. All subcomplex cohomology with $u\ge1$ is covered. Writing
$$
     Z_v(K)=\ker(K\otimes F^v K\longrightarrow F^{v+1}K),
$$
we have $Z_0=0$. The long exact sequence of cohomology sheaves gives precisely
$$
 \begin{aligned}
   \mathcal H^q &=G^{a+1}C\otimes\mathcal O(a+1),\\
   \mathcal H^{q-v-2}&=Z_v(K)\otimes G^{a-v} C\otimes\mathcal O(a-2v-1),
                         \qquad 1\le v\le a .
 \end{aligned}                                                    \tag{5}
$$

## 5. The second filtration

Use Borel–Weil–Bott on $P$, in the dual-bundle convention of [Theorem 3.1 in this account](https://arxiv.org/pdf/2511.03519#page=10). For $\mathbf S_\eta Q^*(t)$ with $\eta$ padded to $q-1$ entries, sort
$$
                  (t+q-1,\eta_1+q-2,\ldots,\eta_{q-1}).
$$
Repetitions give zero. Otherwise if the first entry moves right $i$ places, the only cohomology occurs in degree $i$ and has $\mathrm{GL}(B)$ label
$$
                    (\eta_1-1,\ldots,\eta_i-1,t+i,
                                  \eta_{i+1},\ldots,\eta_{q-1}).
$$
The top sheaf in (5) has $t=a+1$ and every $\eta_1\le a+1$ by exterior Pieri, so it has no contribution at $\lambda'_1\le a$. For the other sheaves we must have $t=a-2v-1$ and $\eta=\rho_i'$ with $\lambda'_{i+1}=t+i$. Conversely under this condition the shifted list sorts as required since $\lambda'$ is a partition.

On transposing the polynomial factors in (5), $Z_v(\Lambda^{a+1})$ becomes the kernel of $\operatorname{Sym}^{a+1}\otimes\operatorname{Sym}^v(\operatorname{Sym}^{a+1})\to\operatorname{Sym}^{v+1}(\operatorname{Sym}^{a+1})$, with character $s_{(v,1)}[h_{a+1}]$ by Pieri. The second factor $G^{a-v}(\Lambda^{a-1})$ becomes $\Lambda^{a-v}(\operatorname{Sym}^{a-1})$, since the parities of $a$ and $a-1$ are opposite. Evaluation on the rank $q-1$ bundle loses none of the multiplicity in question since $\rho_i'$ has length at most $q-1$. This gives exactly (1).

The entry indexed by $(v,i)$ occurs in total degree $q-2+i-v$. The spectral sequence is equivariant and has only finitely many terms. Its limiting terms are subquotients, so (5) gives the kernel and cokernel bounds in (2). Taking the Euler characteristic with sign positive in degree $q$ proves the difference formula. $\square$
