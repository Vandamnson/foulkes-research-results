# Factorization of the skew coefficient

Let $A=\{1,\ldots,p\}$, $p=|\nu|$, and impose the hypotheses of [Content](Content.md), with $\epsilon>0$ fixed and $\theta=\epsilon/1000$. Recall the notation of [Dual](../short-suffix/Dual.md),
\[
 D_\nu=f^\nu/p!,\qquad
 \mathcal P_\nu(F)=D_\nu^{-1}[s_\nu]e^{p_1}F,\qquad
 R_c(L)=\prod_{i,j}(1-L_i/c_j).
\]
Here $L$ is the symmetric-function alphabet, $p_j$ its power sums, and $f^\nu$ the dimension of the irreducible representation $[\nu]$ of $S_A$. Let $G=\sum_{k\ge2}G_k$ with $G_k$ homogeneous of degree $k$ and
\[
    \sum_{\rho\vdash k}|[p_\rho]G_k|\le K^k M^{1-k},
     \qquad  K=a^{o(1)},\quad p/M\le a^{-\epsilon}.                 \tag{1}
\]
It suffices to assume this through degree $p$.

**Factorization.** Uniformly under these conditions,
\[
 \boxed{\displaystyle
   \mathcal P_\nu(R_c e^G)
    =\mathcal P_\nu(R_c)\,\mathcal P_\nu(e^G)
                    (1+O(a^{-\epsilon/10})) .}                     \tag{2}
\]
Each factor on the right is nonzero for large $a$. In particular the factor $\mathcal P_\nu(e^G)$ can have a logarithm of order $a^{o(1)}p^2/M$. Formula (2) does not require this logarithm to be small. This distinction matters for suffixes containing more than $\sqrt M$ boxes.

## 1. Two expansions on subsets

For a set $D\subseteq A$ and a symmetric series $F$ write
\[
 \mathcal L_D(F)=|D|!\sum_{\rho\vdash |D|}[p_\rho]F\,
                              \operatorname{Av}_D(\rho),
\]
where the average is uniform over permutations of cycle type $\rho$ supported within $D$. Extend by the identity on the complement. For the empty set take the constant coefficient. The class algebra multiplication rule we need is
\[
 \mathcal L_B(F_1 F_2)=\sum_{D\subseteq B}
                    \mathcal L_D(F_1)\mathcal L_{B\setminus D}(F_2).
                                                                    \tag{3}
\]
Indeed for specified cycle types and sizes the average over the choice of $D$ gives the uniform class of their union. The binomial coefficient times the two factorials is $|B|!$. By the character formula $\mathcal L_B(e^{p_1}F)$ acts on $[\xi]$, $\xi\vdash |B|$, by $\mathcal P_\xi(F)$.

Use
\[
 W_D=\mathcal L_D(R_c),\quad
 \mathcal R_B=\sum_{D\subseteq B}W_D,\quad
 J_B=\mathcal L_B(e^{p_1+G}).
\]
Since $\mathcal L_D(e^{p_1})=1$ here, $\mathcal R_B$ is the operator of Content. The expansion of $J_B$ in (3) sums over families of disjoint subsets of size at least two with weights $\mathcal L_D(G)$, including the empty family. Give the weight of $D$ a multiplier $\prod_{i\in D}w_i$ to obtain $J_B(w)$. This is a multi-affine polynomial. At zero weights on $E$ and ones elsewhere $J_A(w)=J_{A\setminus E}$.

## 2. Difference bound for the site term

Take $T=a^{\epsilon/4}$ and $|w_i|\le1+T$. In the sum-of-absolute-coefficients norm in the group algebra, the activity on $k$ labels is at most $k!((1+T)K)^k M^{1-k}$. The deletion argument of [Subsets, Section 3](../disjoint-cycles/Subsets.md) gives invertibility on this polydisc and for each $i\in B$,
\[
       \|J_B(w)J_{B\setminus\{i\}}(w)^{-1}-1\|_1
                        \le a^{-\epsilon/2+o(1)}.                   \tag{4}
\]
Indeed remove the unique marked subset containing $i$, when present. The resulting bound by induction on $|B|$ is
\[
   \sum_{k=2}^{|B|}\binom{|B|-1}{k-1} k!((1+T)K)^k M^{1-k} 2^{k-1}
       =O(((1+T)K)^2p/M).
\]
It is smaller than $1/2$, so the inverse ratios have norm at most two. This uses no centrality of the weighted elements. At $w=1$ one can use $T=0$ in this estimate, giving the nonvanishing and log bound stated above by one-box branching. In particular for a subshape $\xi\subseteq\nu$ with $k$ boxes removed,
\[
 \left|\frac{\mathcal P_\xi(e^G)}{\mathcal P_\nu(e^G)}\right|
                         \le \exp(k a^{o(1)}p/M).                   \tag{5}
\]

For $H\subseteq A$ put
\[
  K_H=\sum_{E\subseteq H}(-1)^{|H|-|E|}J_{A\setminus E}J_A^{-1}.
\]
It is the coefficient of $\prod_{i\in H}t_i$ in $J_A(1-t)J_A^{-1}$. On the polydisc $|t_i|\le T$ for $i\in H$ and $t_i=0$ otherwise this polynomial has norm at most $2^{|H|}$. To see this, change the coordinates of $H$ one at a time. Each ratio is bounded by two by comparing both products through deletion of the changed label in (4). The ordered product telescopes. Cauchy's bound gives
\[
                  \|K_H\|_1\le(2/T)^{|H|}.                        \tag{6}
\]
This also bounds its operator norm in every unitary representation.

## 3. Combining the differences

By (3) followed by Boolean inversion,
\[
 \begin{aligned}
 \mathcal L_A(e^{p_1+G}R_c)J_A^{-1}
    &=\sum_{D\subseteq A} W_D J_{A\setminus D}J_A^{-1}
      =\sum_{H\subseteq A}\widehat R_H K_H,\\
 \widehat R_H&=\sum_{D\supseteq H}W_D
              =\sum_{E\subseteq H}(-1)^{|E|}\mathcal R_{A\setminus E}.
 \end{aligned}                                                       \tag{7}
\]
The term $H=\varnothing$ is $\mathcal R_A$. This identity keeps the indicated multiplication order.

In $[\nu]$, the sum of terms with $1\le h=|H|\le a^\theta$ has operator norm at most
\[
   |\mathcal P_\nu(R_c)|\sum_{1\le h\le a^\theta}
             \binom ph (h a^{12\theta}/U)^h (2/T)^h
                       \le |\mathcal P_\nu(R_c)| a^{-\epsilon/5}
\]
eventually by [Content, (1)](Content.md) and $p/U\le a^{o(1)}$.

For the larger sets take the trace divided by $f^\nu$, denoted $\operatorname{tr}_\nu$. The left side of (7) is central, so this determines its scalar. Let $W_D^+=\mathcal L_D(R_{-|c|})$, replacing each inverse root by its negative absolute value. On a summand of type $\xi$ under $S_D$ the eigenvalue of $W_D$ is $[s_\xi]R_c/D_\xi$. By dual Cauchy its modulus is at most $[s_\xi]R_{-|c|}/D_\xi$. Orthogonal decomposition therefore gives
\[
    |\operatorname{tr}_\nu(W_D K_H)|
                \le (2/T)^{|H|}\operatorname{tr}_\nu(W_D^+).
\]
In particular no simultaneous diagonalization with $K_H$ is involved. Set $\rho=T^{-1/2}$. Sum over $D$ first and use
\[
  \sum_{\substack{H\subseteq D\\ |H|>a^\theta}} (2/T)^{|H|}
                \le (2/(T\rho))^{a^\theta}(1+\rho)^{|D|}.
\]
The large-set error in trace is thus at most
\[
 (2/(T\rho))^{a^\theta}
           \mathcal P_\nu(R_{-|c|/(1+\rho)}).
\]
The modified centers still satisfy the separation from $\nu_1$ of [Dual, (3)](../short-suffix/Dual.md), since $\rho$ is smaller than every inverse subpower. By (4) there this last coefficient and $1/|\mathcal P_\nu(R_c)|$ are bounded by $\exp(a^{o(1)})$. This proves a relative error smaller than any inverse power for the large sets. Together with the small-set estimate, (7) proves (2).

## 4. Perturbations

For any additional symmetric factor $F$, write $\|F\|_t=\sum_\rho |[p_\rho]F|t^{|\rho|}$. Equations (2), (5), and [Dual, (4)–(5)](../short-suffix/Dual.md) show that the normalized coefficients of $R_c e^G$ on subshapes with $k$ boxes removed have modulus at most $2\cdot 2^k$ times that on $\nu$, for all sufficiently large $a$. Apply the skew character estimate in [Extraction, (1)](../short-suffix/Extraction.md) to obtain
\[
       \left|\frac{\mathcal P_\nu(R_c e^G F)}
                        {\mathcal P_\nu(R_c e^G)}-1\right|
                      \le 2\|F-1\|_{2p}.                            \tag{8}
\]
All the bounds apply on complex neighborhoods satisfying the same hypotheses. For real coefficients the site scalar is positive by deformation from $G=0$ in (4). For holomorphic coefficients its logarithm with value zero at $G=0$ can be chosen by summing logs of the near-one restriction ratios. This is also a direct consequence of the unweighted deletion argument.

