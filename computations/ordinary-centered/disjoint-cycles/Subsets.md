# A symmetric group calculation for both sets of smaller rows

Use [the setup](Theorem.md). All identities are over $\mathbb C$ or in formal symmetric functions, taking degrees up to the desired coefficient. In particular the number of rows in a smaller partition need not be bounded.

## 1. Exact reduced coefficient

Write $E_k(X)=\sum_{r=0}^k h_r(X)$, zero for $k<0$. Use
\[
 \mathcal P_F(z,X)=\prod_{|\alpha|\le F}(1-\epsilon zX^\alpha)^{-\epsilon},
 \qquad D(X)=\prod_i(1-X_i)\prod_{i<j}(1-X_j/X_i),
 \qquad \epsilon=(-1)^c .
\]
The target has $(n_0,F,\xi)=(b,f,\eta)$ and the source $(a,f+q,\beta)$. Let $v=|\xi|$, $A_-=zE_{F-1}(X)$, $A_+=zE_{F+1}(X)$. For the alphabet $Z$ of smaller positive changes and $Y$ of deficits define the series $\mathcal H$ by
\[
\begin{aligned}
\log\mathcal H={}&
 \sum_{\substack{i,j\ge0,\ i+j>0\\ \ell\ge1}}
 \frac{\epsilon^{\ell-1}}{\ell}
 z^\ell E_{F-i+j}(X^\ell)h_i(Z^\ell)h_j(Y^\ell)\\
 &-\sum_{\ell\ge1}\frac1\ell\left[
 (1+p_\ell(X^{-1}))p_\ell(Z)+(1+p_\ell(X))p_\ell(Y)
        +p_\ell(Z)p_\ell(Y)\right].
\end{aligned}                                                    \tag{1}
\]
Here $p_\ell$ is the power sum. The second line is the log of the five prefactors in [the site expansion](../many-changes/Marks.md). The first follows by taking the log of the product over sites involving at least one of $Z,Y$. Thus the requested multiplicity equals
\[
 [z^{n_0}X^\mu]\,\mathcal P_F D\,[s_\sigma(Z)s_\xi(Y)]\,\mathcal H . \tag{2}
\]
Schur extraction in unbounded alphabets gives the same answer because specialization to the two label lengths kills precisely the longer Schur functions. The cross factor with $X^{-1}$ is retained. The series (1) includes all ways of putting changes on the same site.

## 2. The disjoint subsets

For the moment take $A_\pm\ne0$. In (1) replace $Z,Y$ by $Z/A_-,Y/A_+$, meaning scale **each variable**. Subtract $p_1(Z)+p_1(Y)$ and write the result as
\[
                      \sum_{\rho,\nu} c_{\rho\nu}p_\rho(Z)p_\nu(Y).
\]
These two subtracted terms come exactly from the site part at degree one. The degree-one terms of the prefactors remain.

Use a set $A$ of $p$ red and $v$ blue labels. In the group algebra of permutations preserving colors, for a nonempty subset $C$ of $i'$ red and $j'$ blue labels put
\[
 W(C)=i'!j'!\sum_{\rho\vdash i',\ \nu\vdash j'} c_{\rho\nu}
                                   \operatorname{Av}_C(\rho,\nu).
\]
The average has total coefficient one on the indicated conjugacy class in the subgroup supported on $C$. It fixes the complement. Form
\[
        J_A=\sum_{\mathcal C}\prod_{C\in\mathcal C}W(C),            \tag{3}
\]
over unordered families of pairwise disjoint nonempty subsets, including the empty family. Unused labels are fixed. Products in one family commute. Relabeling shows that $J_A$ is central. Denote its scalar on $(\sigma,\xi)$ by $J^F_{\sigma,\xi}$, and write $D_\delta=f^\delta/|\delta|!$ for the number of standard tableaux divided by the factorial, with $D_\varnothing=1$.

**Identity.**
\[
 [s_\sigma s_\xi]\mathcal H
       =D_\sigma D_\xi A_-^p A_+^v J^F_{\sigma,\xi}.               \tag{4}
\]
Indeed the trace of a joint permutation is $\chi^\sigma(\rho')\chi^\xi(\nu')$ for the two full cycle types. This is the Schur coefficient of the two power sums of these types by the Frobenius formula. To see the factorials directly, order the $k$ used subsets and divide by $k!$. With $r,s$ unused labels of the respective colors there are
\[
 \frac{p!v!}{r!s!\prod_C i'_C!j'_C!}
\]
assignments for prescribed successive color sizes. The factorials of the subsets cancel against $W(C)$. Division of the trace by $p!v!$ now gives the expansion of the exponential including $\exp(p_1(Z)+p_1(Y))$. Taking the trace of the central scalar proves (4). The power sum formula here also follows by taking the trace of a permutation and a diagonal matrix acting together on tensor powers in the Schur–Weyl decomposition.

Define
\[
       M^F_{\sigma,\xi}= E_{F-1}^p E_{F+1}^v J^F_{\sigma,\xi}.
\]
By (4) this is a Laurent polynomial in $z,X$ even where a denominator vanishes. In particular (2) becomes
\[
 D_\sigma D_\xi [z^{n_0-p-v}X^\mu]\,\mathcal P_F D M^F_{\sigma,\xi}. \tag{5}
\]
The two required count exponents differ by $q(c-1)$.

## 3. A deletion estimate

Use the sum of absolute coefficients as algebra norm, submultiplicative and unchanged by embedding into a larger label set. Suppose throughout a domain of parameters that
\[
 \|W(C)\|\le
 \begin{cases}
 K/B & |C|=1,\\
 k!K^k B^{1-k} & k=|C|\ge2 ,
 \end{cases}                                                       \tag{6}
\]
where $K$ is constant, $|A|\le m$ and $m/B\to0$. Then for every $i\in A$,
\[
     J_A\text{ is invertible},\qquad
     \|J_A J_{A\setminus\{i\}}^{-1}-1\|\le C_0|A|/B .              \tag{7}
\]
Start with $J_\varnothing=1$ and separate the subset containing $i$. The exact recursion is
\[
   J_A=J_{A\setminus\{i\}}+\sum_{C\ni i}W(C)J_{A\setminus C}.
\]
In the quotient on the right by $J_{A\setminus\{i\}}$, each factor $J_{A\setminus C}J_{A\setminus\{i\}}^{-1}$ has norm at most $2^{k-1}$ by successive deletions. Indeed the inverse of each smaller quotient in (7) has norm at most two by the geometric series. With $j=|A|$ the deviation is bounded by
\[
 \frac K B+\sum_{k=2}^j\binom{j-1}{k-1}k! K^k B^{1-k}2^{k-1}
              \le C_0 j/B .
\]
This is less than $1/2$ for all sufficiently large parameters. Invertibility and the induction follow. No commutation of overlapping subsets is used.

For removal of any corner in either diagram, the ratio of the two scalars lies within $C_0|A|/B$ of one. Indeed the smaller representation occurs upon restriction, by one-box branching (equivalently induction by one fixed letter and Pieri). On that summand the quotient in (7) acts by the ratio. A unitary realization bounds its deviation by the algebra norm. Consequently for real coefficients the scalars are positive, and for holomorphic coefficients there is a holomorphic log obtained by summing logs of the near-one ratios on a fixed chain. It satisfies
\[
  |\log J^F_{\sigma,\xi}|\le C m^2/B,\qquad
  \left|\log\frac{J^F_{\sigma,\eta}}{J^F_{\sigma,\beta}}\right|
                                   \le C qc\,m/B .                \tag{8}
\]
For the second bound use $\beta\subseteq\eta$ and add $qc$ boxes by any chain of partitions. Logs are chosen compatibly along the chain.

A change of activities satisfying the same bounds (6) **multiplied by** $q/a$ changes the log of any scalar by $O((q/a)m^2/B)$, assuming $q=o(a)$. Interpolate linearly between the activities with a complex parameter $\zeta$, comparing zero with one. Up to radius $a/q$ the original bounds hold with a larger constant. The log constructed by (7) satisfies (8) throughout that disc. Cauchy's derivative estimate proves the claim.

