# A single linear inequality in the second and third rows

Work in characteristic zero. Write $\lambda=(A,B,\nu)\vdash ab$ and put
$$
 \begin{gathered}
  S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],\\
  q=\nu_1,\quad K=B-a-1,\quad D=B+q-2a,\quad
       N=a-1,\quad M=N-q=K-D .
 \end{gathered}
$$
Missing parts are zero. When varying $b$ keep $a,B,\nu$ fixed, with multiplicity zero for an illegal partition.

**Proposed theorem.** Let $b\ge a\ge4$. At every height the ordinary comparison $T_b\ge S_b$ holds if
$$
          \boxed{\quad 9B+10q\le19a-1,\qquad q\le a-1-2^{18}.\quad} \tag{1}
$$
For $a\ge2^{55}$ the first inequality alone suffices.

In terms of excess, the first inequality is $9D\le M$. Thus each nine boxes of distance between the third row and $a-1$ allow one additional box in the sum of the second and third rows above $2a$. The second inequality in (1) is an absolute cutoff on that distance.

For instance take $a=36u+1$, $q=27u$, $B=46u+2$, where $9u\ge2^{18}$. Then $B+q=2a+u$ and $9D=M$. Both heights and gaps can vary freely, subject to the partition conditions. This example has a third row three quarters of $a-1$.

The [coordinate transfer](../uniform-powers/Proof.md) deals with the smaller third rows. For the larger ones the main step is to retain a determinant **before** projection to full support. Its presence forces injectivity of a transfer even after the projection. One case with every available position occupied uses an additional contraction on a Grassmannian. The argument bounds multiplicities. The unrestricted ordinary conjecture remains open here.

## 1. Reductions

Take $b>a$ and $\ell(\lambda)\le a$ since the diagonal gives equality and the source vanishes at greater height. Suppose $9D\le M$. This implies $q\le a-1$ since $B\ge q$. The case $D\le2$ follows from the [two largest powers](../double-power/Proof.md), and $q\le1$ is covered by the [column comparison](../polarized-quotient/Comparison.md#5-endpoints). We can therefore take $D\ge3$ and $K=M+D\ge10D$.

If $a\ge 2^{36}(K+1)$, the [linear second-row corollary](../linear-second-row/Proof.md#1-statement) handles $\ell(\lambda)-1\le 2(K+1)$ since $2(K+1)\le a/50000$. At larger height the [covering criterion](../all-height-excess/Cover.md) applies, because all $K+1$ columns beyond $a$ in $(B,\nu)$ have height one. This handles in particular the case $M<2^{18}$ when $a\ge 2^{55}$, since then $K+1\le10M/9+1<2^{19}$.

It remains to work under
$$
                 M\ge2^{18},\qquad a<2^{36}(K+1).
$$
If $3q\le2K$, use [the smaller third-row consequence](../uniform-powers/Proof.md#6-a-consequence-at-smaller-third-rows). We will prove the adjacent estimate in Section 2 under
$$
       D\ge2,\quad M\ge\max(2^{18},9D),\quad
                  3q>2K,\quad q\le K^4,\quad \ell(\nu)\le N-1 .     \tag{2}
$$
The polynomial bound in (2) is used only to count the information carried by the scalar exponents. It follows from the preceding reduction and will still hold at every step where the estimate is used.

## 2. The adjacent estimate

Assume (2). Use $U_m$ for the permutation module, $V_m$ for its sum-zero submodule, $P_j(m)=\operatorname{Sym}^j U_m$, $R_j(m)=\operatorname{Sym}^j V_m^*$ and $\langle X,Y\rangle_m=\dim(X\otimes Y)^{\mathfrak S_m}$. Let $F_e(m)$ be the subspace of $S_\nu V_m^*$ spanned by tensors using at most $e$ coordinate labels before centering. Write $A_e(m)=F_e(m)/F_{e-1}(m)$. Set
$$
    I_N(K,\nu)=\langle R_K(N),S_\nu V_N^*\rangle_N,\qquad
    f=\lfloor K/5\rfloor,\quad J=\lfloor9K/10\rfloor,\quad
                   Z=S_\nu V_N^*/F_f(N).
$$
Our goal is
$$
                        T_{a+1}\ge S_a+ I_N(K,\nu).                \tag{3}
$$

As in [the preceding adjacent estimate](../uniform-powers/Proof.md#1-the-adjacent-estimate), write $\mathcal U_a$ for the unrestricted centered highest space of type $(B,\nu)$ on $a$ sites, and $c$ for the codimension in it of the image by restriction of the cap-$a$ space on $a+1$ sites. Then $T_{a+1}\ge\dim\mathcal U_a-c$. Use $R,L,C_e$ from [the scalar comparison](../retaining-support/Scalar.md), extending the displayed definition of $C_e$ through $e=M$.

We use the following part of that estimate, with $E=M$ there.
$$
 \begin{aligned}
 \dim\mathcal U_a-S_a-I_N(K,\nu)
         &\ge \langle R-L,S_\nu V_N^*\rangle_N,\\
 c &\le\sum_{e=1}^M \langle C_e,A_e(N+1)\rangle_{N+1}
                    +\mathfrak c,\\
 \sum_{e=1}^M \langle C_e,A_e(N+1)\rangle_{N+1}
                  +\langle P_J(N), Z\rangle_N
         &\le\langle R-L,S_\nu V_N^*\rangle_N .
 \end{aligned}                                                      \tag{4}
$$
The virtual pairing means the difference of dimensions. We specify the remainder $\mathfrak c$ below. To see precisely which estimates are used, note that $N\ge K$, $K\ge10D$, $q\ge2$ and $a^2-2B-|\nu|\ge a(M-1)+2q-2K-2>0$. The proof of [the initial filtration](../retaining-support/Proof.md#1-starting-the-scalar-filtration-at-four) gives the first line and the calculation of the supports up to $M$ in the second line. In the last line the scalar count through $f$ applies support by support. For $f<e\le M$ use [deletion](../retaining-support/Deletion.md#paying-for-the-larger-supports) and the [matching lemma](../uniform-powers/Matching.md) exactly as in the preceding adjacent estimate. Its larger reserved module $(U_N\otimes P_J(N))^{\oplus(K+1)}$ contains $P_J(N)$. Neither the area hypothesis nor the interpolation from that proof enters (4).

In detail, use the space of [marked families](../double-power/Cap.md) satisfying the determinant exchanges and the full-cover vanishing of their sum. The dual of the cokernel is contained in the image by summation. Thus we may bound $c$ by the dimension of these families minus any exhibited subspace of families summing to zero. Filter by the largest residual scalar degree $t\le K$ and then by the decreasing ideals $J_d$ generated by $d$th powers of the other coordinate covectors. Put $u_0=K-t$. The levels $d\le u_0+M$ are treated in the initial filtration, starting at $\max(4,u_0+1)$ with a preliminary quotient. The only levels still needed are
$$
                         u_0+M+1\le d\le t.                        \tag{5}
$$
On these levels the full allowance on $F_M(N+1)$ is already in the sum in (4). Indeed $J_{u_0+M+1}$ is contained in the ideal for every $C_{e,t}$ with $e\le M$, and the contribution from (5) on these supports is exactly the sum of its successive scalar quotients paired with those supports. The unused part of each $C_{e,t}$ pays for the earlier levels. Define $\mathfrak c$ to be the sum of the dimensions still to be bounded at (5) after projecting off $F_M(N+1)$ and subtracting the lower bounds for the zero-sum families in [the pair analysis](Incidence.md). We take a nonnegative upper bound at each level.

Our new estimate is
$$
                         \mathfrak c\le\langle P_J(N),Z\rangle_N .   \tag{6}
$$
Together (4) and (6) give (3).

## 3. Proof of the remaining estimate

The following parts give (6), in order.

1. [Pair coefficients and incidence](Incidence.md) isolates a first mark and a second large scalar power. Restriction removes the first two elementary terms. The scalar exchange gives an explicit completion, which exhibits removable coefficients, and a vanishing condition on the remaining generators. A column projection expresses the latter condition in terms of two active exterior powers.
2. [Removing one generator](Contraction.md) handles the case in which all positions would otherwise be occupied. A vanishing on a Grassmannian shows that contracting one entire generator into a negative exterior power jointly detects all these coefficients. The [adjoint calculation](Adjoint.md) gives the projection and normalization details.
3. [The determinant and the transfer](Transfer.md) recovers the other negative degrees by a single raising operator. The determinant is retained in a representative before the projection to specified label degrees. Orthogonality gives injectivity on the projected space. The [support lemma](Raw.md) then embeds the resulting raw components into $Z$.
4. [The degree count](Transfer.md#5-scalar-payment) assigns distinct scalar monomial orbits of degree $J$ to the resulting spaces and the elementary terms. Frobenius reciprocity gives (6).

## 4. Propagating to every gap

Under the reductions in Section 1 consider $i=a+1+j\le B$ for $j\ge0$ and use $B'=B-j$, $K'=K-j$ and $D'=D-j$. If $D'\le1$ then $K'+q\le a$ and the [earlier first-difference theorem](../last-power/Proof.md) applies. Otherwise $M$ is unchanged, $K'\ge M\ge0.9K$, $3q>2K'$, and
$$
             q<a<2^{36}(K+1)<2^{37}K'\le(K')^4 .
$$
All hypotheses of (2) hold for the shifted tail. By (3) and equality on the diagonal, at least $I_N(K',\nu)$ classes are available in the positive-site kernel. [Positive-site propagation](../growing-row-sum/Proof.md#4-propagating-the-difference) multiplies by $j$ copies of the first linear bracket to give
$$
                     T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}.
$$
The required first-row condition follows from $2B'+|\nu|\le a^2$ in the adjacent estimate and $a\ge2$ at each further step. For $i>B$ the source is constant and the target nondecreasing. Summing the differences proves (1) and the stated consequence. $\square$
