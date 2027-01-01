# Moving a pair of exterior indices

Work over $\mathbb C$. Put $[N]=U_{N-1}=\operatorname{Sym}^{N-1}\mathbb C^2$ for positive $N$, $[0]=0$, and $E_j^N=\bigwedge^j U_{N-1}$ with zero outside $0\le j\le N$. For $0\le x\le N/2$ and $i\ge0$ set
$$
 B_j=E_j^N,\qquad T_i=B_{x+i}-B_{x-i}.
$$
Character inequalities refer to nonnegative binary multiplicities.

**Proposition.** For every $i\ge1$,
$$
                 [N]T_i\succeq T_{i+1}                                       \tag{1}
$$
when $N$ is even. For odd $N\ge45$ the same conclusion holds after multiplying both sides by any $U_e$ with $e$ odd. At $x<i$ there is no parity or size condition.

Indeed $x<i$ follows by the surjection from exterior multiplication. In the other cases write $K=x-i$, $J=\min(x+i,N-x-i)$ and $d=N-2x$. By duality $T_i=B_J-B_K$.

## 1. Odd $N$

If $d<2i$ then $T_{i+1}=B_{J-1}-B_{K-1}$ and the result follows by summing [the first neighboring exterior inequality](../binary-kernel/Exterior.md#1-statement) over $K+1\le j\le J$, using $Z_0=1$ there.

Suppose $d\ge2i+1$, so $J=x+i$. For $2\le r\le (N-1)/2$ we claim
$$
 [N](B_r-B_{r-2})-(B_{r+1}-B_{r-3})
     =[r](E_{r+1}^{N+1}-E_{r-1}^{N+1})+E_{r-1}^{N+2}.                     \tag{2}
$$

Indeed the Gaussian factorial formula gives
$$
 [N]B_r-B_{r+1}=[r]E_{r+1}^{N+1},\qquad
 [N]B_{r-2}-B_{r-3}=[N-r+2]E_{r-2}^{N+1}.
$$
To compare the second term with $[r]E_{r-1}^{N+1}$ use
$$
             [r][N-r+3]-[r-1][N-r+2]=[N+2].
$$
This proves (2). Its right side is genuine by the invariant symplectic bivector on the even-dimensional $U_N$.

Sum (2) over $r=K+2,K+4,\ldots,J$. This gives
$$
                [N]T_i\succeq T_{i+1}+T_{i-1}.                             \tag{3}
$$
For $i=1$ the last term vanishes. Otherwise it is $B_{J-1}-B_{K+1}$ with both indices positive and separated by at least two. By [the exterior classification, Lemma 4](../exterior-drops/Proof.md#3-the-exterior-differences) this is genuine except possibly at $(J-1,K+1)=(4,2)$. That exception dominates $U_0-U_2+U_4$, whose product with every odd $U_e$ is genuine by Clebsch–Gordan. This proves (1) in the stated form.

## 2. Even $N$

Let $W=U_{N-1}$ carry its invariant symplectic form, and let $P_j$ denote primitive exterior degree $j$ for $0\le j\le N/2$, zero outside. Thus its character is $B_j-B_{j-2}$. For $1\le j\le N/2$ we have
$$
                           W P_j\succeq P_{j-1}+P_{j+1}.                      \tag{4}
$$

For a direct verification write $n=N/2$, $L$ for wedging with the symplectic bivector, and $\Lambda$ for contraction by the symplectic form, normalized so $[\Lambda,L]=n-j$ on degree $j$. Let $\partial:\bigwedge^lW\to W\otimes\bigwedge^{l-1}W$ be the usual exterior coproduct, so wedging its factors gives $l$ times the input and $(1\otimes\Lambda)\partial=\partial\Lambda$. Then $\partial$ embeds $P_{j+1}$ into $W\otimes P_j$. For $\eta\in P_{j-1}$ take
$$
         \partial L\eta-
             \frac{n-j+1}{n-j+2}(1\otimes L)\partial\eta .
$$
This lies in $W\otimes P_j$ by the commutator formula. Wedging gives $(j+1-(j-1)(n-j+1)/(n-j+2))L\eta$. The scalar is positive, and $L$ is injective on $P_{j-1}$. Its image is disjoint from $P_{j+1}$ by the same commutator formula. This proves (4).

Finally $T_i$ is the sum of $P_j$ at $j=K+2,K+4,\ldots,J$. When $J=K$ we have $d=0$ and both differences vanish. At $d\ge2i+2$ use the upward terms of (4) and also the downward term for the first $j$, giving all degrees from $K+1$ to $J+1$ in steps of two. At $d\le2i$ take the downward terms, through $J-1$. This proves (1).
