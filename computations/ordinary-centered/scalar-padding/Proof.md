# Beyond half the width in the adjacent determinant lift

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $a\ge7$ be odd and $b=a+1$. Let $\lambda\vdash ab$ have length $a$, with
$$
                      \lambda_a=1,\qquad \lambda_{a-1}\ge a+1.
$$
Use $d=a-1$, $m=a-2$, $\mu=\lambda-(1^a)$ with the trailing zero omitted, and $V$ of dimension $d$. Write $X=\bigwedge^a\operatorname{Sym}^a V$. Use the [two-operator lift and notation](../receiver-support/Proof.md#1-statements)
$$
 \mathcal L=\pi(D+\mathrm i B),\qquad D=\prod_j E_{u v_j},\qquad
 B=D+\sum_j s_{u v_j}\prod_{l\ne j}E_{u v_l},
$$
where $E_{u v}=u\cdot\partial_v$, $s$ interchanges arguments, and $\pi$ takes the quotient specified there. At highest weight $\mu$ the dimensions of the domain and codomain are the two ordinary multiplicities
$$
                         S=[s_\lambda]h_a[h_b],\qquad
                         T=[s_\lambda]h_b[h_a].
$$
Write $X_{\ge j}$ for vanishing to order at least $j$ when two arguments coincide.

**Theorem 1.** If $0\ne F\in\ker\mathcal L[\mu]$ has order $r$, then $r$ is odd and
$$
       \boxed{\quad 5\le r\le a-2,\qquad 2r>a-1,\qquad
                         a-r<\left\lfloor\frac{3r+9}{4}\right\rfloor .\quad}        \tag{1}
$$
Consequently, with $R$ the largest odd integer at most $a-2$ satisfying either $2R\le a-1$ or $a-R\ge\lfloor(3R+9)/4\rfloor$,
$$
                T\ge\operatorname{rank}\mathcal L[\mu]
                            \ge S-\dim X_{\ge R+2}[\mu].
$$
For example $R=11$ at $a=21$, and $R=113$ at $a=201$. The order range has asymptotic endpoint $4a/7+O(1)$. No further condition is imposed on the transverse shape.

The [previous order theorem](../receiver-support/Proof.md#1-statements) gives the first two restrictions in (1) and additional shape-dependent ones. The [ordinary comparison](../one-deficit/Comparison.md) already gives $S\le T$ in this region. The issue here is how much of $S$ a particular lift sees. Higher orders and unrestricted Foulkes remain open in this work.

## 2. The centered equation

We use the [leading polynomial](../receiver-support/Proof.md#2-a-polynomial-on-the-remaining-slots) and the [frame equation](../receiver-support/Proof.md#3-isolating-one-receiver). A lost vector as above gives a nonzero homogeneous polynomial $H$ of degree $r$ symmetric in $m$ vector arguments. Write $c=a-r=2k$ and $\alpha=(k+1)/(2k+1)$. Use a list $(X_i,w_i)$ of $d$ vectors and scalars with $\sum_i X_i=0$, centering even the previously free first row. For each $i$ put
$$
 \begin{aligned}
         U&=1-\sum_{j\ne i}q_j,\qquad
         A_j=w_jU-w_i+\sum_{l\ne i}q_l w_l,\\
         K_i&=\left[\prod_{j\ne i}q_j\right]U^c
                          H\big(((X_j+q_j X_i) A_j)_{j\ne i}\big).
 \end{aligned}
$$
The two equations, written with a formal variable $\xi$, are
$$
             \sum_i\left(\partial_{w_i}
                         -\alpha(\xi+w_i)\partial_{w_i}^2\right)K_i=0.             \tag{2}
$$
We prove that the centered equation itself is injective when
$$
                         c\ge\left\lfloor(3r+9)/4\right\rfloor,\qquad r\ge5.       \tag{3}
$$
Here and below $r$ is odd. Centering every row makes the kernel stable under all invertible changes of vector coordinates. If nonzero, it contains a highest vector of some weight $\rho\vdash r$. From now on take such an $H$ and put $h=\rho_1$. Its weight can differ from that of the original leading polynomial.

A moment $[X^\beta w^j]$ is the sum over sites, of degrees $(n,j)=(|\beta|,j)$. A constant sum is replaced by the number of sites. We distinguish a formal polynomial in these symbols from its evaluation. Products of at most $N$ nonconstant moments are independent on unrestricted lists of $N$ sites. In the expansion of a product the terms using distinct sites give a unique maximal-length orbit sum, with nonzero multiplicity. This also gives existence of a power sum expansion by induction on length.

On the $m\ge r$ input slots write $H$ uniquely as a sum of parts represented by
$$
           P(Z,Y_1,\ldots,Y_J),\qquad z+\sum_{i=1}^J d_i=r,\quad d_i\ge2.
$$
Here $Z$ collects the linear sums, of total degree $z$, and a monomial in $Y_i$ codes a moment of degree $d_i$. Use the symmetric representative among equal degrees. In estimates let $J$ be maximal among the nonzero parts. Each part has weight $\rho$ by equivariance.

Expand (2) into moments as in the [coefficient calculation](../receiver-support/Transfers.md#2-coefficients). After setting $[X]=0$, the linear sums inside $H$ become precisely $U Z$ for $Z=[Xw]$. This follows by summing $(X_j+q_jX_i)A_j$ over $j\ne i$. Differentiate before discarding any factors that depend on the receiver. Call a moment **counted** if $n>0$ and $(n,j)\ne(1,1)$. The two equations have the following bounds after setting $[X]=0$.

* The vector degree is $r$, the scalar degree is at most $r-1$, and the number of counted factors is at most $J+1$.
* A term with $J+1$ counted factors requires one from each higher input factor and one from the receiver, all separate.

Indeed untouched linear sums stay as $Z$ and derivatives of those sums give letters at the receiver. A higher moment has one donor and can move at most one letter to the receiver by squarefree extraction. Additional scalar labels do not supply vector letters. Expanding distinctness by signed permutations only merges labels. Under (3) we have $c\ge6$ and $c\ge J+1$, so $k\ge2$ and $J+r-1\le m$ as required by that calculation.

## 3. Separating a selected set of products

Consider moments in any positive number of vector coordinates. Omit the pure linear sums $[X]$ and keep the components of $Z=[Xw]$. Call a counted factor **in excess** if $j>n$.

**Lemma 2.** Let $Q$ be a polynomial in moments with positive vector degree, omitting $[X]$. Each monomial uses at most $L$ counted factors and any number of $Z$ factors. Suppose $Q$ vanishes on every centered list of $N$ sites. For $0\le t\le L$, every coefficient with at least $t$ factors in excess vanishes if
$$
                                   N\ge 2L-t+2 .                                  \tag{4}
$$

First suppose no factor is in excess and let $B$ be the actual maximum counted length, assuming the polynomial nonzero. For $N\ge2B+2$ take $B$ pairs of sites
$$
                      (A_i,w_i),\quad (-A_i+C_i,w_i).
$$
Use two more sites with scalars $0,1$ and vectors $-\sum_i C_i-D,D$ respectively, with $D=Z-\sum_i w_i C_i$. Set unused sites to zero. The list is centered and realizes the freely prescribed $Z$ independently of the $A_i$.

Read the part of positive $A_i$-degree for every $i$. This forces exactly one counted factor at every pair, since each counted sum uses just one site at a time. For a given pair the available polynomials are
$$
                      w^j\big(A^\beta+(-A+C)^\beta-C^\beta\big).
$$
Here $n\ge2$ since neither $[X]$ nor $Z$ is counted in this step and $j\le n$. The polynomials are independent. The joint multidegree in $A,C$ gives $\beta$ and the power of $w$ gives $j$. For even $n$ the term $2A^\beta$ survives, and for odd $n\ge3$ a term $A^{\beta-e_l}C_l$ survives for any $\beta_l>0$. Tensoring over the pairs separates the symmetrized products of length $B$, with nonzero factorials for repeats. Their coefficients in $Z$ must vanish, a contradiction. This includes $B=0$ with just the two extra sites.

Now suppose some nonzero coefficient has at least $t$ factors in excess. Let $u$ be the largest number of such factors present, and $M$ the largest sum of $j-n$ over these factors at that $u$. We may take $u>0$ by the preceding paragraph. On $u$ selected sites set
$$
                              X_i=t_i Y_i,\qquad w_i=t_i^{-1}.
$$
Begin the remaining $N-u$ sites with an arbitrary centered list, then subtract $\sum_i t_iY_i$ from one remaining vector. There are at least two remaining sites by (4). In the Laurent expansion take strictly negative exponents on all $u$ parameters, of sum $-M$.

Each selected site must receive one factor in excess, necessarily bijectively. Only terms at the chosen maximum $M$ survive. All other contributions must use the constant terms of factors with $j\le n$, including the correction to centering. Thus the negative exponents record the individual differences $j-n$. On the remaining list, moments with $j<n$ are unchanged and those with $j=n$ are translated by $\sum_i Y_i^\beta$, including the translation of $Z$. For every choice of the $Y_i$ the resulting expression vanishes on all centered lists of $N-u$ sites. Because
$$
                        N-u\ge 2(L-u)+2,
$$
the first part makes this a formal identity in the remaining moments. Undo their translations, which are independent of those moments. Now the monomials at the selected sites record the individual $\beta$ as well. This recovers each original coefficient at $u,M$, up to nonzero multiplicities for permuting equal factors. This is again a contradiction. $\square$

**Corollary 3.** Allow pure scalar moments and let the scalar degree be at most $R_0$. If the expression vanishes on centered lists of length $d$, the conclusion of Lemma 2 holds for $N=d-R_0$.

Indeed, take any centered list of length $N$ and add $R_0$ sites with zero vector. The added scalar values can prescribe the total pure scalar sums of powers $1,\ldots,R_0$ arbitrarily. Subtract the already present sums, use Newton's identities for the elementary symmetric polynomials of the extra scalars, then take the roots of the resulting monic polynomial. All positive-vector moments are unchanged. Apply Lemma 2 to each coefficient in the pure scalar sums. $\square$

For (2), $R_0=r-1$ leaves $N=c$. This gives access to selected coefficients even where full independence of the remaining products would fail.

## 4. How many coefficients are needed

There are two bounds. The first uses the highest weight, the second the number of higher factors that can move.

**First bound.** If
$$
                              c\ge A=\lfloor(r+h)/2\rfloor,                       \tag{5}
$$
both equations hold formally after $[X]=0$. To see this, first keep the linear sums in the expansion, then center each vector by subtracting $[X]/d$ on an unrestricted list. The formal result is highest of weight $\rho$ or zero. Grade it by the number $v$ of pure linear vector moments. These moments form a single vector, so each nonzero graded part lies in a tensor product of $\operatorname{Sym}^v V$ with a polynomial representation. By Pieri, $v\le h$. The pure vector factors therefore number at most $v+\lfloor(r-v)/2\rfloor\le A$. At most $r-1$ further factors involve scalars. Thus every product has length at most $d$ and vanishing on unrestricted lists gives formal vanishing. Setting $[X]=0$ recovers the desired expression. This is the [centering argument](../receiver-support/Proof.md#6-when-the-products-of-moments-are-independent) applied to all the coordinates. The [recovery lemma](../receiver-support/Transfers.md#1-recovery-lemma) now gives $H=0$.

**Second bound.** If $J\le1$ we have $c\ge6\ge2(J+1)+2$. Corollary 3 with $t=0$ gives full formal vanishing, including coefficients with pure scalar factors needed for [the last single factor](../receiver-support/Transfers.md#6-the-last-factors).

Take $J\ge2$. For each maximal part form
$$
                   Q_I=\prod_{i\in I}(W\cdot\partial_{Y_i})P,\qquad
                               I\subseteq\{1,\ldots,J\}.
$$
Let $s$ be the maximum $|I|$ with $Q_I\ne0$ over these parts. We claim that
$$
                         J-s\le \lfloor(r-h)/2\rfloor .                          \tag{6}
$$
Choose a monomial in one such $P$. At most $\lfloor(r-h)/2\rfloor$ higher factors fail to contain a first coordinate, since each of those uses at least two of the $r-h$ other letters. Transfer once from each higher factor containing a first coordinate, specializing $W$ to the first basis vector. The indicated partial derivatives are nonzero on this monomial, and distinct surviving monomials still differ after these fixed derivatives. This proves (6).

Here is the precise use of the [transfer calculation](../receiver-support/Transfers.md). For $J\ge2$ it suffices that the formal coefficients with $J+1$ counted factors, no pure scalar factors and at least
$$
                                   t=\min(s,J-1)                                  \tag{7}
$$
factors in excess vanish. We detail the bookkeeping because the other coefficients need not be independent.

1. When $s<J$, a remaining degree above $s$ would allow a further transfer, by the factorial inner product identity (2) of the calculation. Hence all remaining degrees are at most $s$ and $s\ge2$. [Section 3](../receiver-support/Transfers.md#3-if-some-factors-stay) uses $s$ pairs $(d_i-1,d_i)$, one per moving label. The other pairs have scalar degree at most vector degree. The receiver has degree $s$ and the possible exchanges have total absolute ratio less than one. These equations rule out the chosen nonzero $Q_I$.
2. If $s=J$, the same argument with $J-1$ movers rules out a nonzero full transfer with some degree below $J$. The receiver and the remaining position in that argument have degrees at most $J-1$, so an extra mover cannot enter. The linear-letter equation (5) of [Section 4](../receiver-support/Transfers.md#4-when-every-higher-factor-moves) requests all $J$ pairs $(d_i-1,d_i)$. It is available for every maximal part.
3. In the two rows (6) of that section, one degree $D\ge3$ is distinguished. The remaining $J-1$ moving pairs are unchanged and the two additional pairs are $(J,0)$ and either $(D-1,D-1)$ or $(D-1,D-2)$. Hence these rows have exactly $J-1$ factors in excess. The [exchange argument](../receiver-support/Transfers.md#5-the-exchanges-in-the-two-equations) eliminates the possible second receiver using those two rows and the linear-letter equation. This includes the case of two quadratic factors by using $D=3$ in the companion list. All the cited rows have $J+1$ counted positions. They give the contradiction to a nonzero full transfer before any reduction to smaller $J$.

Corollary 3 supplies the coefficients specified by (7) whenever $c\ge 2(J+1)-t+2$. By (6) this holds if
$$
                     c\ge B=J+4+\max\{1,\lfloor(r-h)/2\rfloor\}.                 \tag{8}
$$

## 5. Combining the bounds

Write $r=2n+1$. When $h\le r-2$, (5) and (8) give
$$
                  A+B\le r+J+4\le3n+5,\qquad
                  \min(A,B)\le\lfloor(3n+5)/2\rfloor.
$$
When $h\ge r-1$, we have $A\le r$ and $B\le n+5$. For $n=2,3$ the first bound suffices under (3), and for $n\ge4$ the second does, since $n+5\le(3n+6)/2$. Thus (3) always implies a contradiction. Both order tests in the statement cover initial intervals of odd orders, so the rank bound follows by containment of the kernel in $X_{\ge R+2}[\mu]$. $\square$
