# Mixed differences of the cross factors

Use the parameters of [Transform](Transform.md), including $\theta=\epsilon/1000$, and the hypotheses of [Dual, (3)](../short-suffix/Dual.md) with the same $\epsilon$. Let $A=\{1,\ldots,p\}$, where $p=|\nu|$. Work in a unitary irreducible representation of $S_A$ of shape $\nu$. For $B\subseteq A$ let $\mathcal R_B$ be the central element of $\mathbb C[S_B]$ acting on each shape $\xi$ of size $|B|$ by $\mathcal P_\xi(R_c)$. Embed by fixing the complement. Only $\xi\subseteq\nu$ occur by one-box branching.

**Claim.** For $H\subseteq A$ with $1\le h=|H|\le a^\theta$,
\[
   \left\|\sum_{L\subseteq H}(-1)^{|L|}\mathcal R_{A\setminus L}\right\|
       \le |\mathcal P_\nu(R_c)|\, (h a^{12\theta}/U)^h.             \tag{1}
\]
This is an operator norm bound. The summands need not commute.

## 1. Content products and the exact transform

Let $J_i(B)=\sum_{k\in B,\ k<i}(k\, i)$ for $i\in B$. The Jucys–Murphy elements of this ordered set commute, are self-adjoint and have eigenvalues the successive box contents, column minus row, in the Young basis. See [Induction Relations in the Symmetric Groups and Jucys-Murphy Elements, Theorem 2.11](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/b6d691dc-6d91-4be5-a5a4-530b84762fa5/content#page=32). Define the central rational function
\[
     V_B(t)=\prod_{i\in B}\prod_{j=1}^d
                      (1-(t_j+1-J_i(B))^{-1}).
\]
In shape $\xi$, telescoping along rows gives the scalar
\[
      v_\xi(t)=\prod_{j=1}^d\prod_{i=1}^s(1-\xi_i/(t_j+i)).
\]
In particular $\Delta(t)V_B(t)$ lies in the class of Transform with simple poles only at the indicated negative integers, even though the individual factors may have other poles.

In the given representation, for distinct $c_j$,
\[
                \mathcal R_B=\frac{\Phi_c(\Delta(t)V_B(t))}{\Delta(c)} .
                                                                    \tag{2}
\]
Indeed for each $j$ and $n\ge-s$ we have
$(N_j)_{\downarrow s}(N_j-s)_{\downarrow n}=(N_j)_{\downarrow s+n}$
as a polynomial identity after cancellation. The shifted Poisson operation with the first falling factor, divided by $c_j^s$, therefore duplicates $\Phi_{c_j}$. In shape $\xi$ the product $(N_j)_{\downarrow s}\prod_i(1-\xi_i/(N_j-s+i))$ is exactly $Q_\xi(N_j)$ in the proof of Dual, (1). Also $\Delta(N-s)=\Delta(N)$. This proves (2) by that calculation and continuation. Using a common $s$ for all subshapes is legitimate by padding.

## 2. A local matrix estimate

At $|t_j-c_j|\le |c_j|a^{-4\theta}$ the resolvents on every subset have norm at most $a^{o(1)}/U$, by the spectral bound $|\operatorname{cont}|\le\max(s,\nu_1)$ and the hypotheses. Let $B$ be any subset and $k\in B$. Since the definition of $V_B$ is independent of the chosen order by its eigenvalues, place $k$ last. Then
\[
 \|V_B V_{B\setminus\{k\}}^{-1}-1\|\le a^{o(1)}/U
\]
and the same holds for the inverse ratio. This follows also by bounding the last $d$ factors directly. In particular for $k\in B$ and $i\notin B$,
\[
                \|V_B(k\,i)V_B^{-1}\|\le 2                         \tag{3}
\]
eventually. Indeed move the permutation to the right, compare $V_B$ and $V_{(k\,i)B}$ through the common subset $B\setminus\{k\}$, then use unitarity. This argument avoids a dimension-dependent condition number.

To interpolate deletions set $w_i=1$ for $i\notin H$ and otherwise allow
\[
                   |w_i-1|\le R_0=U a^{-10\theta}/h .
\]
For $i$ in increasing order put
\[
 L_i(w)=\prod_{j=1}^d
   \left(1-w_i\Big(t_j+1-\sum_{k<i}w_k(k\,i)\Big)^{-1}\right),
 \qquad P_i(w)=L_1(w)\cdots L_i(w),\quad P_0=1 .
\]
At zeros on $L\subseteq H$ and ones elsewhere this gives $P_p=V_{A\setminus L}$. For general complex weights there is no commutativity assumption between different $L_i$.

Take $B=\{1,\ldots,i-1\}$. Then $P_{i-1}(1)=V_B$. This commutes with $J_i(A)$ since the latter is invariant under permutations of $B$. After conjugation by $V_B$, the perturbation in the sum inside each resolvent has norm at most $2\sum_{k<i}|w_k-1|$ by (3). Since $h R_0=U a^{-10\theta}$ the resolvents remain invertible, with norm at most $a^{o(1)}/U$, by the geometric series. The resolvent identity gives
\[
 \|V_B L_i(w)L_i(1)^{-1} V_B^{-1}-1\|
 \le a^{o(1)}
 \left(\frac{|w_i-1|}{U}+\frac{\sum_{k<i}|w_k-1|}{U^2}\right).
\]
To see this, first compare the factors with numerator one, then change the numerator on the perturbed resolvent. Telescoping the $d$ factors costs only $a^{o(1)}$ since the largest increment in a factor is $a^{-10\theta+o(1)}$. The sum of the displayed bounds is at most $a^{-10\theta+o(1)}$ since $p\le U a^{o(1)}$. These factors multiply in order to $P_p(w)P_p(1)^{-1}$, giving a norm bound of two. This estimate is uniform on the closed polydisc, where the products are holomorphic.

Expand at $w_i=1$ and take the mixed difference between zero and one on $H$. Only terms with positive power in each variable contribute. Cauchy's bound at radius $R_0$ gives
\[
      \left\|\sum_{L\subseteq H}(-1)^{|L|}V_{A\setminus L}(t)\right\|
         \le 2 |v_\nu(t)|(R_0-1)^{-h}.                              \tag{4}
\]

## 3. Returning from the transform

First suppose the centers have separations
\[
         |c_i-c_j|\ge a^{-2\theta}\max(|c_i|,|c_j|)/(3(d+1)).
\]
Apply [Transform, (1)](Transform.md) to $\Delta(t)$ times the sum in (4) divided by $\Delta(c)r_\nu(c)$, with $r_\nu$ from Dual. On the local discs the ratio of Vandermondes is $1+o(1)$ by separation, and $v_\nu(t)/r_\nu(c)=1+o(1)$ since $s/U\le a^{-\epsilon}$ and the sum of the logarithmic changes is bounded by $a^{o(1)}(p/U)(a^{-4\theta}+s/U)$. Thus the local norm is at most $4(R_0-1)^{-h}$. On the global circles $|t_j|=(1-a^{-\theta})|c_j|$, each $v_\xi(t)$ has modulus at most $\exp(a^{o(1)})$ by summing $\xi_i/|t_j+i|$. Orthogonal decomposition gives the same operator norm bound. Also $|\Delta(t)/\Delta(c)|$ and $1/|r_\nu(c)|$ are at most $\exp(a^{o(1)})$. Hence the global norm is at most $2^h\exp(a^{o(1)})$. The resulting error is negligible compared to $R_0^{-h}$ since $h\le a^\theta$ and $\log U=O(\log a)$. By (2) this proves (1) with $|r_\nu(c)|$ on the right and exponent $11\theta$ instead of $12\theta$.

For arbitrary centers divide the desired operator by the **holomorphic** scalar $r_\nu(c)$, which stays nonzero. For coordinate $j$ use the union of discs about all original centers $c_i$ of respective radii $j a^{-2\theta}|c_i|/(d+1)$. The size and gap hypotheses persist. On a boundary the function $\min_i |t-c_i|/|c_i|$ equals $j a^{-2\theta}/(d+1)$. At two boundary points of different levels compare the distances to a minimizing center for the smaller level. Their separation is at least $a^{-2\theta}/(d+1)$ times the modulus of that center. If their moduli differ by more than a factor two the required separation is automatic. Otherwise the latter modulus is at least a third of their larger modulus. Thus the preceding estimate holds on the product boundaries. Use the maximum principle on all matrix coefficients against unit vectors and (4) of Dual at the center. This proves (1).

