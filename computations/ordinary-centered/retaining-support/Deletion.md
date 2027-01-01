# Deleting one label at large supports

Let $V_m$ be the sum-zero representation on $m$ labels and $U_m$ the permutation representation. Write $R_j(m)=\operatorname{Sym}^j V_m^*$ and $P_j(m)=\operatorname{Sym}^j U_m$. Thus $P_t(m)\cong\bigoplus_{j=0}^t R_j(m)$ by splitting off the trivial line. All representations are over $\mathbb C$. For a partition $\nu$ of width $q$ take the support filtration $F_e(m)$ and its graded module $A_e(m)$ as in [the scalar count](Scalar.md). For $\mathfrak S_m$-modules put $\langle A,B\rangle_m=\dim(A\otimes B)^{\mathfrak S_m}$.

**Deletion lemma.** If $e\ge1$ and $e+q\le N$, there is an injection
$$
             A_e(N+1)\ \hookrightarrow\
                \operatorname{Ind}_{\mathfrak S_N}^{\mathfrak S_{N+1}}
                                                    A_e(N).         \tag{1}
$$
Indeed for each label $i$ restrict to the sum-zero space on the other labels. The corresponding coordinate covector becomes zero. This gives the displayed equivariant map since support bounds are preserved. To see injectivity, include the Schur module in the tensor product of its exterior columns. A tensor in $F_e(N+1)$ vanishes on tuples of difference wedges of union larger than $e+q$. In fact a raw representative on at most $e$ labels must use all but at most one label of each of the $q$ input wedges in a nonzero term. On a tuple with union exactly $e+q$ some label is absent. If all restrictions are in $F_{e-1}(N)$, the value on this tuple must then also vanish. The [dual exterior support lemma](../simultaneous-powers/Support.md) implies membership in $F_{e-1}(N+1)$, using the Cartan projection as usual. This proves (1). In particular (1) needs no stability of individual Specht multiplicities.

## A scalar packing lemma

Suppose
$$
      K\ge2^{18},\qquad N\ge9K/10,\qquad f=\lfloor K/4\rfloor .
$$
There is an injection of $\mathfrak S_N$-modules
$$
  \bigoplus_{j=0}^{\lfloor4K/5\rfloor}
       \left((\mathbf 1\oplus U_N)\otimes P_j(N)\right)^{\oplus 3}
                       \ \hookrightarrow\ P_{K-1}(N).             \tag{2}
$$

A monomial orbit on the left gives an exponent multiset of sum $j$, a possible marked label (including possibly a zero exponent), and a copy number. We assign each such orbit to its own orbit on the right in such a way that the output stabilizer is contained in the corresponding input stabilizer. This yields the equivariant injection by summing the basis elements over each fiber of the resulting projection of coset spaces. We use the finite marriage theorem to choose the assignment.

Put $s=\lfloor\sqrt K\rfloor\ge512$ and $b=\lfloor s/25\rfloor$. Any multiset of sum at most $K$ has fewer than $1.5s$ distinct positive entries, by summing the first $\lceil1.5s\rceil$ positive integers. Also it has at most $0.51s$ entries in the interval $I=[2s,4s-1]$, by $K<(s+1)^2$.

For each input proceed as follows.

1. For an unmarked input, temporarily mark one of the zero labels. Raise the marked exponent by any amount in $[1,3s]$ giving a positive exponent distinct from every other exponent. The preceding count gives at least $s$ choices.
2. Among the unused values in $I$, choose any $b$ distinct ones. Assign each to a fresh zero label. At least $1.49s$ values were available after Step 1.
3. The remaining weight $T$ to reach degree $K-1$ satisfies
$$
               T\ge K/5-1-3s-4sb\ge K/25-1-3s\ge17s .
$$
Choose a value $p\in[4s,8s-1]$ such that both $p$ and $T-p$ are unused. There are fewer than $3s$ forbidden choices, and $T-p>8s$. Use every such choice of $p$, giving at least $s$ choices. Assign the two values to fresh zero labels.

There are enough labels since the positive entries and a possible marked zero use at most $4K/5+1$ labels and $4K/5+b+3\le9K/10$. The output stabilizer condition holds because the newly distinguished exponents are all distinct and absent among unchanged exponents.

Consider the resulting bipartite multigraph, using an edge for every choice in these steps. For a fixed output there are at most
$$
            6K(2s)(0.26s)^2\binom{\lfloor0.51s\rfloor}{b}
$$
incoming edges. Each of the final two exponents is at least $4s$, with at most $K/(4s)\le0.26s$ choices present in the output multiset. Indeed choose $j$, the copy and marking status, specify the two final exponents and the raised marked exponent if present, then choose the $b$ exponents in $I$. After removing these, the old marked exponent is determined by the prescribed $j$ and the sum of the remaining entries. This recovers the increment and all choices. Ignore the temporary mark if applicable. Fill the unrecorded labels by zeros.

Each input has at least $s^2\binom{\lceil1.49s\rceil}{b}$ outgoing edges. The ratio of this binomial to the one in the upper bound exceeds $(14/5)^b$. For $b\ge20$,
$$
          (14/5)^b > (25(b+1))^3 \ >\ Ks \ >\ 6K(2s)(0.26s)^2/s^2 .
$$
The first inequality holds at $20$ and persists since $((b+2)/(b+1))^3<14/5$. The second uses $s+1\le25(b+1)$. Double counting edges from any input subset now proves the marriage condition. This proves (2).

## Paying for the larger supports

Use the notation of [the small-support comparison](Scalar.md), with $D\ge2$, $2\le q\le2D$, $K\ge\max(2^{18},10D)$ and $N=K+q-D$. Set $E=K-D$ and take any $0\le J\le \lfloor4K/5\rfloor$. For each $f<e\le E$ we claim
$$
 \langle C_e,A_e(N+1)\rangle_{N+1}
    +\langle L\oplus R_J(N), A_e(N)\rangle_N
          \le \langle R,A_e(N)\rangle_N .                          \tag{3}
$$

By (1) and Frobenius reciprocity the first term is at most the pairing of $A_e(N)$ with the restriction of $C_e$ to $\mathfrak S_N$. In scalar degree $t=K-u$ the ideal of $(u+e+1)$st powers on $N+1$ labels is the image of multiplication from
$$
                 U_{N+1}\otimes R_{K-2u-e-1}(N+1),
$$
using zero for negative degrees. Its restriction is thus a quotient of $(\mathbf1\oplus U_N)\otimes P_{K-2u-e-1}(N)$ because the restricted standard module is the permutation module. All residual degrees are distinct and at most $\lfloor4K/5\rfloor$.

Likewise $L$ is a quotient of the sum of $U_N\otimes R_{D-2-2u}(N)$ for $u\ge0$. These summands embed in a second copy of the input in (2). A third copy suffices for $R_J(N)\subset P_J(N)$. Since representations split and $R\cong P_{K-1}(N)$, (2) proves (3). On $S_\nu V_N^*/F_E(N)$ the same bound holds for the second term alone. Thus all supports above $f$ permit the reservation of scalar degree $J$. $\square$
