# Two estimates when the lower row lengths have bounded square sum

Local research draft, 15 December 2026. Use [Transfers](Transfers.md) with
\[
        \sum_i\beta_i^2\le C n^3,\qquad N\asymp n,\qquad
                        |\bar k-\mu|=O(1).                         \tag{1}
\]
Thus $\beta_1$ may be of order $n^{3/2}$. Denote the ordinary dimension law by $\Pr_0$, put $v_i=|K_i-\mu|/n$ and let $|s|\le C_1 n^{-3/2}$ be real. We separate two cases by subsequences.

## 1. If $\beta_1=o(n^{3/2})$

For each fixed $L>0$ and all large $n$,
\[
                \mathbb E_s\exp(L\sqrt n\sum_{i\in I}v_i)
                           \le C_L^{|I|}.                          \tag{2}
\]
We give the extra argument required for the transfer proof. Use $Q$ and the weights $W$ there with $0\le t\le L/\sqrt n$. Write $\langle A\rangle=\operatorname{Tr}(W A)/\operatorname{Tr}(W)$ on $V$. Put $D_{ij}=(Q^2)_{ij}$ in defining-representation block notation, so $D_{ij}^*=D_{ji}$ and $D_{ii}=\sum_j E_{ji}E_{ij}$. In particular
\[
        \sum_i D_{ii}=\kappa_\beta I_V,\quad
        0\le\kappa_\beta=\sum_i\beta_i(\beta_i+N+1-2i)=O(n^3).
\]
The bound follows from (1) and Cauchy–Schwarz on $|\beta|$. We claim $\langle D_{ii}\rangle\le C n^2$ for every $i$. This estimate on the weighted trace suffices in place of the operator norm bound in Transfers (3).

The blocks $D_{ij}$ transform as the blocks of $Q$. Explicitly $[E_{ab},D_{ij}]=\delta_{bj}D_{ia}-\delta_{ai}D_{bj}$ by multiplying out or using invariance of $Q$ under the diagonal action. Thus $D_{ij}$ has weight $e_j-e_i$ and commutes with all permutations avoiding $i,j$, and
\[
               N D_{ii}-\kappa_\beta I_V
                                    =\sum_{j\ne i}[E_{ij},D_{ij}]. \tag{3}
\]
To estimate its trace use the reduced weight $W^0$, dropping transpositions meeting $i,j$ as in [Transfers, (4)](Transfers.md). The total operator $W^{-1}(W-W^0)$ commutes with $W$ and has norm $\le e^{2N|s|}-1$. Also
\[
        \operatorname{Tr}W^0 E_{ij}D_{ij}
                    =e^{t(\sigma_i-\sigma_j)}
                                  \operatorname{Tr}W^0 D_{ij}E_{ij}
\]
by cyclicity and the unchanged contents off $i,j$. Therefore
\[
     |\langle [E_{ij},D_{ij}]\rangle|
          \le C(t+N|s|)
                  \sqrt{\langle E_{ij}E_{ji}\rangle
                                      \langle D_{ji}D_{ij}\rangle}. \tag{4}
\]
Indeed write the commutator trace as the difference between a product trace and its reverse. In the $W^0$ term use the cyclic identity to keep $E_{ij}$ first. In the $W-W^0$ terms the reverse order initially uses $\langle D_{ij}D_{ji}\rangle$ and $\langle E_{ji}E_{ij}\rangle$. Each is within a factor $e^{2t+4N|s|}$ of its reversed version by (4)–(5) of Transfers applied to the corresponding operator and its adjoint. This applies to $D_{ij}$ by its weight and commutation properties. The trace Cauchy–Schwarz bound used here is $|\langle A B C\rangle|\le\|A\|\sqrt{\langle B B^*\rangle\langle C^* C\rangle}$ for $A$ commuting with $W$.

Sum (4) over $j$ by Cauchy–Schwarz. The sum of the first factors under the square root is at most $C\langle D_{ii}\rangle$ by (5) of Transfers. The sum of the second is at most $\langle(Q^4)_{ii}\rangle\le\|Q\|^2\langle D_{ii}\rangle$. Thus
\[
             N\langle D_{ii}\rangle
               \le\kappa_\beta+C(t+N|s|)\|Q\|\langle D_{ii}\rangle.
\]
The second coefficient is $o(n)$ since $\|Q\|\le\max(\beta_1,N)=o(n^{3/2})$. Absorb it and use the scalar bound on $\kappa_\beta$. This proves the claim. Now the derivative proof of [Transfers, (1)](Transfers.md) holds up to $t=L/\sqrt n$. Summing over signs there proves (2).

## 2. If $\beta_1\ge c_0 n^{3/2}$

For each $A>0$ there exists $M_A$ such that under the ordinary law
\[
           \Pr_0\{\max_k\#\{i:K_i=k\}> M_A\sqrt n\}
                                             \le e^{-A\sqrt n}.   \tag{5}
\]
Here and below estimates apply for sufficiently large $n$. The argument uses single-coordinate branching, including repeated row lengths.

**Atom bound.** Suppose the current rank $l\asymp n$ and shape $\gamma$ obey $\gamma_1\ge(c_0/2)n^{3/2}$ and $\sum\gamma_i^2\le C n^3$. Then every atom of the last letter's content has probability $\le C'/\sqrt n$. Indeed there is a gap $\gamma_j-\gamma_{j+1}\ge c' n^{3/2}$ for some bounded $j$. To see this, at most $16C/c_0^2$ entries can be $\ge (c_0/4)n^{3/2}$, so sum the gaps up to the first smaller one. Branching assigns weights proportional to $s_\rho(1^{l-1})$ for interlacing $\rho$, with last-letter content $|\gamma|-|\rho|$. Fix all entries of $\rho$ except $\rho_j$. It ranges freely over the integers in $[\gamma_{j+1},\gamma_j]$ and different entries give distinct contents. By the Weyl dimension formula the factors varying with $\rho_j$ are proportional to
\[
                \prod_{i<j}(\rho_i-\rho_j+j-i)
                        \prod_{i>j}(\rho_j-\rho_i+i-j).
\]
From any value move toward the more distant endpoint through the next $\lfloor c''\sqrt n\rfloor$ integers. All decreasing factors start at least half the gap in size and each retains a fraction $1-O(1/n)$. The other factors increase. Thus the conditional sum is at least $c'''\sqrt n$ times the value at that point. This proves the uniform atom bound, also after removing the conditioning.

For (5), first ignore contents greater than $C_* n$ with $C_*$ large. By [Lower, (2)](../intermediate-rows/Lower.md), $\mathbb E_0 e^{c_1\sqrt n v_i}\le C'$, where $c_1$ depends only on (1) and the rank bounds. As $\mu=O(n)$ we may take $C_*$ large enough for the excluded probability to be $\le e^{-2A\sqrt n}$ by a union bound. Put $l_0=\lfloor c_3\sqrt n\rfloor$ for $c_3$ small enough that $l_0 C_* n\le (c_0/2)n^{3/2}$. For a specified integer $k\le C_* n$ the event that the last $l_0$ coordinates all have value $k$ has probability at most $(C'/\sqrt n)^{l_0}$. Indeed after each branching the remaining tableau conditional on its shape is uniform, the total removed area is $\le l_0 C_* n$, and the new largest part can decrease by at most that area, so the atom bound still applies.

By exchangeability, given at least $M\sqrt n$ letters of content $k$ the conditional probability of that specified event is at least $(M\sqrt n/(2N))^{l_0}$ if $M>2c_3$. Divide the two bounds and sum over $O(n)$ choices of $k$. This gives $O(n)(C''/M)^{l_0}$ in addition to the earlier cost, proving (5) by choosing $M=M_A$ large. On the complementary event
\[
                |s|\|T_K\|\le |s| N M_A\sqrt n/2=O_A(1).          \tag{6}
\]
In particular $Z_N(s)\asymp J$: for an upper bound on the omitted event take $A$ larger than the constant in $|s|\|T_K\|\le C\sqrt n$.

## 3. Consequences for exceptional sets

Both regimes have a subset estimate
\[
                 \mathbb E e^{c_1\sqrt n\sum_{i\in I} v_i}
                                     \le C_1^{|I|}                 \tag{7}
\]
for some $c_1>0$. In Section 1 take either the ordinary law or $\Pr_s$ and any fixed $c_1$ by (2). In Section 2 take only the ordinary law by [the concentration argument](../square-sum/Concentration.md) or by the proof of (2) with $s=0$ and $L$ small enough that $CL\|Q\|/\sqrt n\le N/2$.

For any $A>0$ there is a constant $L_0$ with
\[
                   \Pr\{\sum_i v_i^2>L_0\}\le e^{-A\sqrt n}.       \tag{8}
\]
To see it sort $W_i=\sqrt n\,v_i$ in descending order. For each $j$ and $t\ge0$,
\[
     \Pr\{W_{(j)}>C_4\log(eN/j)+t/j\}
              \le {N\choose j} C_1^j e^{-c_1 C_4 j\log(eN/j)-c_1 t}
              \le e^{-j-c_1 t}
\]
with $C_4$ large enough. Off the union of these events $\sum W_i^2\le C_5(n+t^2)$ by summing the squares, giving (8) with $t$ a large multiple of $\sqrt n$. Also for any fixed $\epsilon_0>0$, $\Pr\{\max_i v_i>\epsilon_0\}\le C_1 N e^{-c_1\epsilon_0\sqrt n}$. In Section 1 the coefficient in this last exponent may be made arbitrarily large.

Finally [Transfers, (6)–(8)](Transfers.md) hold under (7) even for a small $c_1$. For the product bound at fixed $p$ use $b_i^*\le (C'_p P/\sqrt n)e^{c_1\sqrt n v_i/(2p)}$ for large $n$, valid since $P=o(\sqrt n)$. The maximum bound for $b_i^*$ follows directly by the union bound and (7), as $\sqrt n\log n/P$ divided by $\log n$ tends to infinity.
