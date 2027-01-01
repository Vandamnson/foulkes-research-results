# Removing a sample from a harmonic space

Use the [site notation](Proof.md#1-statement) and the [height estimate](Sampling.md#1-result). We use $l$ for partition length and for maximum column height on skew shapes. An exponent $1+o(1)$ in an upper bound allows any subpower loss.

## 1. A simultaneous removal

Let $a\to\infty$, $n=a^{1+o(1)}$ and $1+|d|=a^{o(1)}$. Let $\lambda,\kappa$ have total size at most $a^{1+o(1)}$, with $|\lambda|-|\kappa|=nd$ and
$$
                     n-l(\lambda)-l(\kappa)\ge a^{1-o(1)} .
$$
Use either sign. Suppose $H_n^\epsilon(\lambda,\kappa;d)>0$. For every integer $a^{0.21}\le k\le a^{0.24}$ and large enough $a$, there are partitions $\mu\subseteq\lambda,\ \nu\subseteq\kappa$ with $|\mu|-|\nu|=(n-k)d$ and
$$
 \begin{split}
     |\lambda/\mu|+|\kappa/\nu|&\le a^{0.29},\\
     l(\lambda/\mu)+l(\kappa/\nu)&\le k(1-2a^{-0.006}),\\
 H_{n-k}^\epsilon(\mu,\nu;d)&\ge
                \exp(-a^{0.31}) H_n^\epsilon(\lambda,\kappa;d).
 \end{split}                                                         \tag{1}
$$
There is no upper bound on the individual site degrees in the input beyond the total sizes.

Work on the space $F$ of harmonic row highest vectors of types $\lambda,\kappa$ in the indicated character. Use just $r=l(\lambda),s=l(\kappa)$ rows. All orthogonal projections and norms below use the factorial inner product on monomials. The following elementary comparison will be used on the remaining $N=n-k$ sites. There the sum of the squared contractions as an operator is bounded below by
$$
        \sum_{ij} L_{ij}^*L_{ij}\ \ge\
                (N+2-r-s)(1-P_{\rm harm})                             \tag{2}
$$
with $P_{\rm harm}$ the harmonic projection. For completeness, on full row types $A,B$ and rational site type $(\xi;\zeta)$ with positive part $\xi$ and reversed negative part $-\zeta$, its scalar is
$$
   \tfrac12(c_N(A)+c_N(B)-c_N(\xi)-c_N(\zeta)),\qquad
   c_N(A)=\sum_i A_i(A_i+N+1-2i).
$$
This is half the difference of the sum of the two separate site Casimirs and their diagonal Casimir. The mixed term is the sum of multiplication by $\sum_p x_{ip}y_{jp}$ after the matching contraction. Matrix Cauchy and dual Pieri give $\xi\subseteq A,\zeta\subseteq B$, with equal numbers removed. Indeed tensoring with a dual defining representation subtracts one cell in a rational weight, and one can iterate and use duality. Each removed cell at $i,j$ decreases $c_N$ by $N+2j-2i$. Any positive common removal therefore gives at least $N+2-r-s$, proving (2).

## 2. Sampling only light sites

Set $B=\lfloor a^{0.04}\rfloor$, $\delta=a^{-0.006}$. Call a site light if both degrees are at most $B$. For each $k$-subset $S$ of sites use the orthogonal projection $P_S$ requiring all members of $S$ to be light. Define a map
$$
              T f=(P_S f)_S .
$$
This is injective since every monomial has at least $n-a^{0.96+o(1)}$ light sites. If a monomial has $L$ light sites its squared norm in this map is multiplied by $\binom Lk$. No lower bound on the fraction of successful samples is needed.

On the $S$ component require the row types of the sampled variables to have sum of heights at most $k(1-2\delta)$, and denote this good projection by $G_S$. The two groups act only on the sampled variables here. We claim
$$
           \sum_S\|(1-G_S)P_S f\|^2=o(1)\|Tf\|^2.                      \tag{3}
$$
First fix all site degrees, an orthogonal decomposition commuting with these projections and preserving the original two types. Sample just among the $L$ light sites for this profile. The two types on all light sites have heights at most $r,s$ by restriction. Moreover $r+s\le L(1-8\delta)$ eventually. Embed the symmetric powers on the light sites isometrically in tensor powers, treating all other factors as spectators. By Schur–Weyl duality the [two-alphabet estimate](Sampling.md#4-two-alphabets) applies with $m=k,n=L$ there. Its loss is $O(B^3/(k\delta^3))=o(1)$. Summing with the correct profile weights proves (3).

## 3. Returning to harmonic vectors

Let $D_S$ be harmonic projection on the remaining $n-k$ sites only. It commutes with $G_S$. Harmonicity on all $n$ sites gives, writing $L_{ij}^{S}$ for contractions summed on $S$,
$$
                 L_{ij}^{S^c}P_S f=-P_S L_{ij}^{S} f.
$$
For a single site $l$, the squared norm sum over $i,j$ of the derivatives of a monomial is the product of its two degrees times its squared norm. For each fixed $i,j,l$ distinct monomials have distinct surviving images. A term of $P_S L_{ij}^{\{l\}} f$, $l\in S$, can come only from a monomial with degrees at most $B+1$ there and light degrees on $S\setminus\{l\}$. For fixed $l$ and a monomial with $L$ light sites, at most $\binom L{k-1}$ choices qualify. Cauchy–Schwarz for the sum of $k$ contractions now gives
$$
 \sum_{S,i,j}\|L_{ij}^{S^c}P_S f\|^2
       \le k n(B+1)^2\max_L\frac{\binom L{k-1}}{\binom Lk}\|Tf\|^2
       \le 2k^2(B+1)^2\|Tf\|^2.
$$
The maximum is over the possible light counts, all asymptotic to $n$. In particular terms crossing the cutoff have been counted. Dividing by $n-k+2-r-s$ in (2) proves
$$
                    \sum_S\|(1-D_S)P_S f\|^2=o(1)\|Tf\|^2 .
$$
Together with (3) this proves that the map $f\mapsto(G_SD_SP_S f)_S$ is injective for large $a$. In fact a single fixed $S$ suffices, since the initial character on permutations is scalar and the maps are permuted equivariantly.

## 4. Counting the retained copies

On the remaining sites the permutation character is unchanged. The map preserves the total highest conditions and intertwines the diagonal row groups. Its sampled sites have total degree at most $2kB\le a^{0.29}$. Restrict the remaining harmonic space to a pair of row types $\mu,\nu$. For a contribution to the original highest weight, Littlewood–Richardson gives containment and exactly the two loss bounds in (1), by the last paragraph of [Sampling](Sampling.md#4-two-alphabets). The remaining site weights give the asserted difference.

The sampled tensor factors can be enlarged to all ordered tensors of total degree at most $2kB$ with the degrees and sites recorded. There are $\exp(O((1+kB)\log a))$ choices of the records and of the two remaining partitions, since at most $2kB$ cells were removed. For fixed records and a fixed copy of $\mu,\nu$, the number of original highest vectors in this enlarged tensor product costs at most another such factor, by Pieri on each individual tensor position. This bound concerns the multiplicity, so there is no factor for the dimensions of $\mu,\nu$. Comparing with the injection and taking a largest multiplicity proves (1). $\square$
