# Differentiation in the marked receiver

Let $n\ge2$ and $b\ge n$. Write $E_i=w\cdot\partial_{x_i}$, $D_S=\prod_{i\in S}E_i$ for a fresh receiver $w$. Work in characteristic zero. On the invariant marked tuple $(F_i)$ of degree $b-1$ at $i$ and degree $b$ at every other site consider
$$
                        \sum_i D_{[n]-i}F_i=0 .                             \tag{1}
$$
This is the kernel of the [invariant mixed transfer](../pointed-interpolation/Pointed.md#1-values-on-products-with-one-point-omitted), equivalently the adjoint kernel in marked interpolation.

**Theorem.** At $b>n$ there is no kernel on any letter type of height $n-1$ or $n$. The height-$n$ result holds also at $b=n$.

## 1. Differentiation

Take polynomials in the constant-coefficient $x$ differential operators with a linear dependence on an additional direction $\xi$. Denote such an operator by $P(\xi)$, and put $P_i=P(\partial_{x_i})$. If a tuple $(G_i)$ satisfies
$$
                         \sum_i D_{[n]-i}^s G_i=0
$$
for $s\ge1$, then
$$
                         \sum_i D_{[n]-i}^{s+1} P_i G_i=0 .                 \tag{2}
$$
Indeed apply $P(\partial_w)$ and then $D_{[n]}$ to the equation. The product rule gives
$$
               0=s\sum_j D_{[n]-j} P_j
                                  \sum_{i\ne j} D_{[n]-i}^{s} G_i
                =-s\sum_j D_{[n]-j}^{s+1} P_j G_j .
$$
All $G_i$ are assumed independent of $w$.

## 2. One determinant

Take $P(\xi)=[\partial_R,\xi]$, a determinant with rows on any chosen $r$ letters and columns consisting of derivatives at $r-1$ distinct slots $R$ and the displayed extra column. Put $T=[n]\setminus R$. Then $P_j=0$ for $j\in R$ and the argument for (2) gives
$$
                    D_R \sum_{j\in T} D_{T-j}^2 P_j F_j=0 .                 \tag{3}
$$
To obtain a single $D_R$ in (3), multiply $P(\partial_w)$ applied to (1) by $D_T$ instead of $D_{[n]}$ in §1. In detail the terms for a fixed $j\in T$ group as $D_{T-j} P_j\sum_{i\ne j}D_{[n]-i}F_i$, giving the formula without any cancellation.

The donors in $R$ have degree $b-1$ and the initial receiver degree in (3) is $2(n-r)$. Thus $D_R$ cancels whenever
$$
                          b\ge 2n-r .                                      \tag{4}
$$
Indeed the receiver before the final step has degree $2(n-r)+r-2$, strictly below $b-1$. Each step is injective by the ordinary two-slot strings.

At $r=n$ this gives $P_j F_j=0$ for every $j$. At $r=n-1$ use $T=\{i,j\}$ to obtain
$$
                         E_j^2 P_i F_i+E_i^2 P_j F_j=0.
$$
The two terms are interchanged by $(i\,j)$ because $R$ is fixed pointwise. Write $B=P_i F_i$ of degrees $b-2,b$ at $i,j$. The equation reads $(1+(i\,j))E_j^2 B=0$. Polarize it as
$$
                           H(A;B',W)=-H(B';A,W)
$$
with $|A|=|B'|=b-2$, $|W|=2$ and internal symmetry on both sides of the semicolon. In particular exchanging any of the letters of $A$ with either letter of $W$ leaves the right hand side unchanged. This forces full symmetry, hence zero by the equation. We conclude $P_i F_i=0$.

These derivatives cover every minor of size $r$ containing the mark. To see that this suffices at letter height $r$, use a coefficient with a determinant on $r$ arbitrary sites. If these sites omit the mark, multiply their determinant by any one of the residual letters of the marked site. The alternating relation on $r+1$ vectors in dimension $r$ expresses the product as a sum involving determinants containing the mark. Since the marked degree is positive this works term by term. All types of height $r$ are spanned by such products in dimension $r$ by the highest-minor realization. The vanishing of all their pairings proves the theorem there, hence in every dimension by stability of the multiplicity maps.

## 3. What remains below this height

At $r<n-1$ and (4), (3) gives the symmetric transfer
$$
                \sum_{j\in T} D_{T-j}^2 B_j=0,\qquad B_j=P_j F_j ,
$$
with $n-r+1$ sites, degrees $b$ ordinary and $b-2$ marked. The slots in $R$ are spectators. Thus any injectivity result for this order-two mixed transfer gives ordinary order-one mixed injectivity on the stated height. The same conclusion holds if one only knows the former injectivity in dimension $r$.

## 4. An effective bound for every power

Keep $m$ sites and let $L_{m,b}^{(s)}$ denote the equation in §1 of exponent $s$ on equivariant tuples of degrees $b$ at ordinary slots and $b-s$ at the marked one. Put
$$
        B(m,s)=\max\left(\{s+m-2\}\ \cup\
               \{u(m+s-u):2\le u\le m-1\}\right).
$$

**Proposition.** For all $m\ge2$ and $s\ge1$ the map $L_{m,b}^{(s)}$ is injective if $b\ge B(m,s)$. In particular $L_{n,b}^{(1)}$ is injective for
$$
                       b\ge\left\lfloor(n+1)^2/4\right\rfloor .
$$
On types of exact height $r\ge2$ with $t=n-r\ge1$, it suffices that
$$
                       b\ge\max(n+t,B(t+1,2)).
$$

At $m=2$ polarize as in §2 with two blocks of size $b-s$ and one auxiliary block of size $s$. The same symmetry argument proves injectivity also at $b=s$ when both ordinary blocks are empty.

For $m\ge3$ fix a slot $a$ and use $P(\xi)=[\partial_a,\xi]$ on any two letters. Set $T=[m]-a$. The argument of §1, multiplying by $D_T$ after differentiating, gives
$$
                     E_a^s\sum_{j\in T}D_{T-j}^{s+1}P_j G_j=0 .
$$
Here $E_a^s$ cancels at $b\ge (s+1)(m-1)$ since the donor degree $b-1$ exceeds the initial receiver degree $(s+1)(m-2)$ by at least $s$. The ordinary power version of the two-slot strings applies. The remaining tuple is equivariant on $T$ with slot $a$ a spectator and degrees $b$ ordinary and $b-(s+1)$ marked. Thus induction proves $P_jG_j=0$ since
$$
                   B(m,s)=\max((s+1)(m-1),B(m-1,s+1)).
$$
All two-letter minors involving the mark annihilate $G_j$. Its coefficient tensor is therefore symmetric on exchanging any letter of the mark and any letter of another site. The marked degree is positive at this step. Hence it is fully symmetric, and by equivariance all terms of the original equation agree. This fully symmetric component maps injectively, as seen by setting all residual vectors and $w$ equal. This proves the proposition, including the height refinement by §3.

The same reasoning gives the following general recursion on types of height $r\ge2$ in $L_{m,b}^{(s)}$ when $t=m-r\ge1$. Choose $|R|=r-1$ and the corresponding determinant operator. In place of (3) obtain
$$
                     D_R^s \sum_{j\in T}D_{T-j}^{s+1}P_j G_j=0 .
$$
For each donor in $R$ the degree is $b-1$, so cancellation works under $b\ge s(m-1)+t+1$. It suffices in addition to know $L_{t+1,b}^{(s+1)}$ injective in dimension $r$. At full height the single residual term needs just $b\ge s(m-1)+1$ for this cancellation. These statements concern invariant marked interpolation. They give no immediate cancellation of a symmetric-power tensor factor in the ordinary Foulkes comparison.

## 5. Skipping the two binary cases

Binary $L_{m,b}^{(1)}$ is injective for any $b\ge1$. In the notation $A(F;Q)$ of the [mixed formulation](../pointed-interpolation/Pointed.md#1-values-on-products-with-one-point-omitted), if $A(uQ;Q)=0$, then at a fixed squarefree binary form $F$ of degree $b$ the quotients $F/u$ over the linear factors $u$ are a basis of $S^{b-1}$. Hence $A(F;-)=0$ and density gives the assertion.

Binary $L_{m,b}^{(2)}$ is injective at $b\ge m$. Here is a direct identification with [the Wronskian argument](../marked-transfer/Binary.md#2-the-first-three-transverse-weights). Take binary forms $v_i$ of degree one, and write $X=\prod v_i$, $Q_i=X/v_i$. Under binary Hermite reciprocity the dual map prescribes the values of $H_X$ on $Q_i^2$, with $H_X$ a functional on binary forms of degree $2m-2$, polynomial of degree $b-2$ in $X$. Indeed coefficients symmetric in the $v_i$ of equal multidegree $b-2$ are precisely polynomials of this degree in $X$, by the elementary symmetric functions on the monic chart and equality of dimensions. At $b=m$ source and target of this interpolation have the same dimension
$$
                      (2m-1)\binom{2m-2}m
                         =(m-1)\binom{2m-1}{m-1}.
$$
If $H_X(Q_i^2)=0$, the Wronskian of $X$ with an arbitrary form of degree $m$ is annihilated as well since these Wronskians span the indicated squares for squarefree $X$. Thus $H=0$ by [Aprodu, Farkas, Papadima, Raicu and Weyman, Theorem 1.5](https://arxiv.org/pdf/1810.11635#page=4), applied just as in the cited Wronskian argument with binary degree $m$. In detail the dual Wronskian has dimension $2m-1=2(m+1)-3$ and its annihilator contains no nonzero decomposable vector since vanishing Wronskian forces proportionality. The theorem gives injectivity of the second Koszul differential restricted to this subspace with a factor of symmetric degree $m-2$, exactly this vanishing test. Indeed the Wronskian is onto since its values on pairs of distinct monomials give every degree from zero through $2m-2$ in an affine coordinate. Evaluating the differential at $X$ and pairing its remaining linear factor with any $Y$ gives $H_X(\mathcal W(X,Y))$ up to sign.

For propagation in $b$, increasing $b$ by one multiplies by a common letter over all $m$ slots. The resulting tuple space is generated in this way, since the adjoint of this multiplication takes one letter from each site into a fresh receiver. First transfer the marked site of degree $b-1$, then each remaining site of degree $b+1$, giving injectivity by the strings. Average over the site permutations. Multiplication commutes with interpolation, proving propagation.

At $m\ge4$ the order-two threshold $B(m,2)$ can therefore be replaced by
$$
                B_2(m)=\max\{3m-4,\ B(m-2,3)\}.
$$
For the nonbinary types it suffices to annihilate all minors of size three containing the mark by using $|R|=2$ in §4. Indeed the three-letter alternating relation moves any marked letter into an arbitrary triple, at the cost of a four-letter determinant containing the mark which is itself a sum of multiples of three-letter minors containing the mark. At $m=3$ use $B_2(3)=5$ by full-height cancellation and the binary case, and put $B_2(2)=2$.

The same argument for exponent one gives the bound
$$
                b\ge\max(2n-3,\ B_2(n-2))\qquad (n\ge4).
$$
In particular $b\ge\lfloor(n-1)^2/4\rfloor$ suffices at $n\ge10$, by the expression for $B$ above. The height-specific bound in §4 also allows replacing $B(t+1,2)$ by $B_2(t+1)$.
