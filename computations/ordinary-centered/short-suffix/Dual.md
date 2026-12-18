# A differential formula for a short suffix

Work in characteristic zero. Let $\nu$ be any partition of size $p$ and length at most $s$, with zero padding allowed. Use $\Delta(x)=\prod_{i<j}(x_i-x_j)$ and $p_j(L)=\sum_i L_i^j$. Write
\[
 D_\nu=[s_\nu]e^{p_1}=\frac{f^\nu}{p!}
      =\frac{\Delta(\beta)}{\prod_i\beta_i!},
 \qquad \beta_i=\nu_i+s-i,\qquad
 \mathcal P_\nu(F)=\frac{[s_\nu]e^{p_1}F}{D_\nu}.
\]
Here $f^\nu$ counts standard tableaux. The first equality for the value follows by multiplying by $p_1$ one box at a time. The last follows by Weyl extraction and the determinant of the falling factorials. The empty value is one.

## 1. Interchanging the two sets of letters

For nonzero $c_1,\ldots,c_d$ put
\[
 R_c(L)=\prod_{i=1}^s\prod_{j=1}^d(1-L_i/c_j).
\]
There is an exact formula
\[
 \boxed{\displaystyle
 \mathcal P_\nu(R_c)=
 \frac{1}{\Delta(c)}
 \left(\prod_{j=1}^d
 \left(1+\partial_{c_j}-\frac{\nu_1}{c_j}\right)
 \cdots
 \left(1+\partial_{c_j}-\frac{\nu_s}{c_j}\right)\right)\Delta(c).}       \tag{1}
\]
The row operators act from right to left. At collisions use the removable value. This replaces a determinant of order $s$ by one of order $d$.

Indeed at first take positive distinct $c_j$ and independent Poisson variables $N_j$ of those means. In $\Delta(c,L)$ replace each monomial $L_i^r$ by $(\beta_i)_{\downarrow r}$. This operation is extraction of $L^\beta$ after multiplication by the exponential, times $\prod_i\beta_i!$. The same operation on the first $d$ rows of the determinant can be performed with $N_j$ and then averaged, since $\mathbb E (N_j)_{\downarrow r}=c_j^r$. The monic falling factorials have the usual Vandermonde determinant. Hence with $Q(t)=\prod_{i=1}^s(t-\beta_i)$,
\[
 \mathcal P_\nu(R_c)=
 \frac{\mathbb E\{\Delta(N)\prod_j Q(N_j)\}}
      {\Delta(c)\prod_j c_j^s}.
\]
Poisson averaging takes multiplication by $N_j$ to $T_j=c_j(1+\partial_{c_j})$, by differentiating the exponential series. Also $\mathbb E\Delta(N)=\Delta(c)$ by using falling powers. In $Q(T_j)$ commute the successive factors $c_j$ out to the left via $T_j c_j^r=c_j^r(T_j+r)$. This cancels every $s-i$ in $\beta_i$ and proves (1). The original extraction gives a polynomial in the $c_j^{-1}$, proving the continuation assertion as well. No interpretation of a complex Poisson distribution is required.

## 2. A single inverse factor

If $C>\nu_1$ then
\[
 \mathcal P_\nu\left(\prod_i(1-L_i/C)^{-1}\right)
 \le \prod_i (1-\nu_i/C)^{-1}.                                      \tag{2}
\]
In fact the inequality holds coefficientwise in $C^{-1}$. Transposition of Schur functions fixes $p_1$ and exchanges complete and elementary symmetric functions. Thus the left side is $\mathcal P_{\nu'}(\prod_i(1+L_i/C))$, with sufficiently many letters for $\nu'$. This uses symmetric functions before specializing. For $\xi$ padded to length $l$ expand
\[
 \prod_{i=1}^l(t-\xi_i-l+i)
   =\sum_{j=0}^l(-1)^j E_j(\xi)(t)_{\downarrow l-j}.
\]
By the Poisson computation for $d=1$, $E_j(\xi)=\mathcal P_\xi(e_j)\ge0$, unchanged by padding. Build $\nu'$ by adding the columns of heights $\nu_i$ from shortest to longest. At each step of height $l$, pad the previous partition to length $l$. The polynomial changes by $t\mapsto t-1$, so
\[
 E_j(\xi+1^l)=\sum_{k=0}^j E_k(\xi)(l-k)_{\downarrow j-k}
       \le\sum_{k=0}^j E_k(\xi)l^{j-k}.
\]
Here $(t-1)_{\downarrow m}=\sum_{i=0}^m(-1)^i(m)_{\downarrow i}(t)_{\downarrow m-i}$ by telescoping. Iterating proves (2).

## 3. Uniform relative estimate

Let $a\to\infty$, take $U\ge a^\epsilon$ for fixed $\epsilon>0$ and suppose
\[
 d+1=a^{o(1)},\qquad p\le U a^{o(1)},\qquad s\le U a^{-\epsilon},
 \qquad |c_j|\ge U a^{-o(1)},\qquad
                 1-\nu_1/|c_j|\ge a^{-o(1)} .                      \tag{3}
\]
Use the actual length or any padding satisfying the bound. Then uniformly for every $\xi\subseteq\nu$,
\[
 \mathcal P_\xi(R_c)=r_\xi(c)(1+O(a^{-\epsilon/3})),\qquad
          r_\xi(c)=\prod_{i,j}(1-\xi_i/c_j).                        \tag{4}
\]
The absolute log of the modulus of this product is at most $a^{o(1)}$ by summing $\xi_i/(|c_j|-\xi_i)$. The error is relative even when the product is small.

Here is a proof that allows arbitrary collisions. Set $H=Ua^{-\epsilon/4}$. Around all the original centers $c_j$ use unions of open discs of radius $jH/(d+1)$ as the domain for coordinate $j$. All these discs retain (3) up to constant changes. Points on the product of boundaries are pairwise separated by at least $H/(d+1)$, since distance to the set of centers is 1-Lipschitz. The desired quotient by $r_\xi$ minus one is holomorphic across the collisions by (1). It suffices to bound it on this product of boundaries by the maximum principle in each variable.

At each such boundary point use the polydisc of radii $h=H/(4(d+1))$ about it. In (1) act by one operator at a time. Write the current function as $A F$, where $A$ is $\Delta$ times all the multiplication factors $1-\xi_i/c_j$ used so far. Initially $F=1$. With $g=1-\xi_i/c_j$ at the next step, the new function divided by $Ag$ is
\[
             F+g^{-1}(\partial_{c_j} F+F\partial_{c_j}\log A).
\]
On the polydisc $|g|^{-1}\le a^{o(1)}$ and
\[
 |\partial_{c_j}\log A|\le O(d/h)+a^{o(1)}p/U^2\le a^{o(1)}/h.
\]

Expand the product of the displayed updates of $F$ by the positions at which the second summand is taken. The multipliers $A$ at each position are fixed independently of this choice. For a term with exactly $k\ge1$ such positions, shrink the radii by $h/(2k)$ at each of those positions. Cauchy's bound gives a factor at most $a^{o(1)} k/h$ per position, uniformly in $k$. Their sum in modulus is at most
\[
 \sum_{k=1}^{ds}\binom{ds}{k}(a^{o(1)}k/h)^k
       \le\sum_{k=1}^{ds}(a^{o(1)}ds/h)^k
       \le a^{-3\epsilon/4+o(1)} .
\]
The term with no derivatives is one. This proves (4) even for $s$ much larger than $\sqrt U$.

We will use two consequences. The unnormalized cross products without their signs have the same upper bound $\exp(a^{o(1)})$ after applying $\mathcal P_\xi$, by (4) with negative real centers. Also
\[
 \left|\frac{r_\xi(c)}{r_\nu(c)}\right|
       \le \exp\{a^{o(1)}|\nu/\xi|/U\}                               \tag{5}
\]
by integrating the logarithmic derivatives in the row lengths. The product $r_\nu$ changes by a relative $O(a^{-\gamma+o(1)})$ under simultaneous relative changes $O(a^{-\gamma})$ in the centers, for any fixed $\gamma>0$. This follows from $d p/U\le a^{o(1)}$ and (3). In particular (4) gives a positive real value at positive real centers for large $a$.

