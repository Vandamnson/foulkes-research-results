# Obtaining a bounded residual highest weight

Use [Growth](Growth.md), now with $c$ even and $M=|\alpha|$ bounded. Pass to subsequences on which $\alpha$ and the bounded part of $\beta$ are fixed, and the other entries tend to infinity. Write
\[
           \beta=(\beta^+,\theta),\qquad
           \gamma=(c^q,\beta)=(\gamma^+,\theta),\quad
           h=\ell(\gamma^+)\ge q+j=d .
\]
Here $\theta$ is fixed, the entries of $\gamma^+$ all diverge and $\beta^+$ has length $h-q$. Assume
\[
                           d\ge3,\qquad h\ge4.                      \tag{1}
\]

**Proposition for review.** Along such a sequence $S\le T$ eventually. In fact on a subsequence with $S>0$ one has $S/T\to0$.

## 1. A finite set of residue classes

Use the degree-$d$ symmetric harmonic algebra of [Algebra](../harmonic-products/Algebra.md). Write $H=\mathbb C^h$ for the first positive variables, $Z$ for the remaining positive variables and $Y$ for the deficits, of dimensions $\ell(\theta),\ell(\alpha)$. Its linear site generators are
\[
          \operatorname{Sym}^{d+v-u} H\otimes
                  \operatorname{Sym}^u Z\otimes\operatorname{Sym}^v Y
                        \qquad (u,v\ge0,\ d+v-u\ge0).
\]
The ground generators have $u=v=0$. Fix a common step $J$ from [Multipliers](Multipliers.md) and [Algebra, Section 4](../harmonic-products/Algebra.md), divisible by $d$.

Define a fixed partition $\nu$ after passing to a further subsequence. Its first $h-1$ successive differences are the least nonnegative residues modulo $J$ of the corresponding differences of $\gamma^+$. Put $\nu_h=\theta_1+((\gamma_h^+-\theta_1)\bmod J)$, using zero if $\theta$ is empty. Then
\[
                      |\nu|+|\theta|-|\alpha|\equiv0\bmod d .
\]
We will produce a nonzero harmonic highest vector of weight
\[
             \big((\nu_1+t,\ldots,\nu_h+t,\theta),\alpha\big)       \tag{2}
\]
for a sufficiently large **fixed** multiple $t$ of $J$. Its required number of sites is the total weight difference divided by $d$, which we can take above the alphabet length.

## 2. Removing the raising and contraction equations on a slice

Take the balanced form $F\in(\operatorname{Sym}^d H)^*$ from [Balanced](Balanced.md), normalized to norm one. The polynomial algebra on the generators is the algebra of functions on their duals. We use the point with ground component $F$. Keep a finite truncation $u\le\max(1,|\theta|)$, $v\le\max(1,|\alpha|)$, stable under all the lowerings below.

Write $x,z,y$ for the three sets of letters. On single modes consider
\[
     A_{it}=x_i\partial_{z_t},\qquad
     B_{is}=\partial_{x_i}\partial_{y_s},\qquad
     C_{ts}=\partial_{z_t}\partial_{y_s}
\]
extended to the polynomial algebra by derivations. They are locally nilpotent, fix the ground and generate a two-step nilpotent algebra with $[B_{is},A_{kt}]=\delta_{ik}C_{ts}$ and all other brackets zero apart from reversals. Their exponential group acts on dual points by substitutions. Every group element has an ordered expression as an exponential of the $A$ combination, then one of the $B$ combination and finally one of the $C$ combination, by commuting the first two past each other with a central correction.

At the fixed ground point these three families give independent translations on selected coordinates of the $(1,0),(0,1),(1,1)$ modes respectively, in the following triangular sense.

* On the first kind, for each $t$ the translation matrix has rows indexed by $p\in\operatorname{Sym}^{d-1}H$ with entries $F(x_i p)$. It has rank $h$ since $F$ is sufficiently near the normalized Fermat form. Select $h$ rows with invertible minor, identically for each $t$. The other two families fix these coordinates.
* On the second kind, for each $s$ use the matrix with entries $F(\partial_{x_i}p)$ for $p\in\operatorname{Sym}^{d+1}H$. It too has rank $h$ near the Fermat point, using pure powers. Select its rows identically for all $s$. The other two families fix these coordinates.
* After these two operations, on the third kind choose one $p\in\operatorname{Sym}^d H$ with $F(p)\ne0$. The $C_{ts}$ translate the selected coordinate of each $(t,s)$ by this same nonzero multiple. They do not disturb the previous choices.

The minors and scalar remain nonzero on a ground open set. There every point has a unique normalization by the ordered operations setting all the selected coordinates to zero. For example with no $Z$ or no $Y$ omit the corresponding operations. The normalized point is constant along each orbit: the ordered expression exists and each parameter in it is uniquely determined by the zero conditions. This normalization is equivariant under $GL(Z)\times GL(Y)$ by the identical choices of rows and uniqueness. It is rational with denominators involving only the ground minors and scalar.

On the resulting slice over $F$ all the other coordinates are free. Its polynomial generators of each nonground type transform as $\operatorname{Sym}^u Z\otimes\operatorname{Sym}^vY$ with multiplicity
\[
           \dim\operatorname{Sym}^{d+v-u}H
             -h\,\mathbf1_{(u,v)=(1,0)\text{ or }(0,1)}
             -\mathbf1_{(u,v)=(1,1)} .                             \tag{3}
\]
Here indices with no such letters have zero representation and can be omitted. For every type present in the **source**, (3) is at least $\dim\operatorname{Sym}^{j+v-u}\mathbb C^{h-q}$. In fact let $k=j+v-u\ge0$. Embed the source monomials by multiplying by $x_h^q$. For $k\ge1$ at least $\binom{h}2\ge h$ other monomials of degree $k+q$ use only the first $h-1$ variables. If $k=0$ and a subtraction is needed then $(u,v)=(1,0)$, $j=1$, and $\dim\operatorname{Sym}^{d-1}H\ge h+1$.

If $S>0$, ignore the source equations involving the first $h-q$ positive letters. A source highest vector has a nonzero coefficient in its expansion in the ground generators that is highest of type $(\theta,\alpha)$ under $GL(Z)\times GL(Y)$. This uses only nonground generators and the truncation suffices. Thus (3) supplies a nonzero highest polynomial of that type on the slice. Pull it back by normalization and clear denominators by a ground polynomial nonzero at $F$. The result is killed by $A,B,C$ since it is invariant on the open set, and remains highest in the two small alphabets. It is nonzero at some dual point with ground $F$.

Choose a component homogeneous in site count still nonzero at such a point. The derivations preserve site count. This component $P$ has a fixed total core degree $D$, with
\[
                           D+|\theta|-|\alpha|\equiv0\bmod d .
\]
There is no requirement that $P$ be highest in the core alphabet yet.

## 3. Projection and growth

[Balanced, Section 2](Balanced.md) applied to $P$ supplies the vector (2). Indeed the space of the three simultaneous kernels with the two small highest conditions is $GL(H)$ stable. Multiplying by ground generators preserves it. After projection select a core highest vector. The $A$ equations give all the remaining raising equations inside the full positive alphabet, and $B,C$ are all the contractions. This proves the residual occurrence.

The unused partition $\rho=\gamma^+-\nu-(t^h)$ now has nonnegative decreasing parts divisible by $J$ for large $a$. Extend it by zeros through the height of $\theta$. Multiplication by (2) embeds the whole ground highest space of label $\rho$ into the target. When $j\ge3$ the step heights of [Growth, Section 3](Growth.md) have differences of size $a^{\tau_i+o(1)}$ in $\rho$, since only fixed remainders were taken and all positive logarithmic orders occur within the diverging rows. Thus [Multipliers](Multipliers.md) beats the source bound (2) of Growth. Here the number of nonground choices is bounded since $M$ is fixed.

When $j=1,2$ the source is bounded by Section 2 of Growth. At $d\ge3,h\ge4$ we have $E(h,d)\ge E(4,3)=4$, since the increment in height is $\binom{h+d-1}{d-1}-(2h+1)>0$ there. Choose two independent invariant polynomials at height $h$ and include their common width in $J$ at the start. The last part $\rho_h$ diverges. The products of those two polynomials at this prescribed width give unbounded multiplicity, with all other columns supplied by one nonzero ground factor. This completes the proof.
