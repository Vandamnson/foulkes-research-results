# The first step beyond the sum of the two rows

This supplement uses the notation of [Powers](../simultaneous-powers/Powers.md) and [Charge](../simultaneous-powers/Charge.md).

**Proposed theorem.** Suppose $b=a+1$, $B=a+k$, $q+k=a+1$, $k\ge3$, $q\ge2$, $\ell(\lambda)\le a$ and $K=k-1$. The ordinary comparison holds if either $q\ge K+2$ or $K\ge5$.

Write $N=a-1=K+q-1$, $n=a+1=K+q+1$, $l=\ell(\nu)$ and $p=B-q=2K+1$. In particular $l$ may now exceed $K$.

## 1. Direct use of high-site coefficient functionals

The restriction functional $G$ on products of initial minors used in [Height](../staircase-contractions/Height.md) has a decomposition $G=\sum_z G_z$ equivariant under site permutations, where $G_z$ consists of coordinate covector tensors with at least $a+1$ occurrences of $\ell_z$ in total across all slots.

Indeed take the space of translation-invariant, site-symmetric highest polynomials of type $(B,\nu)$ inside the entire polynomial space on $n$ vector arguments of that total degree. A functional vanishing on its cap-$a$ subspace is a linear combination of coefficient functionals at monomials exceeding the cap at some site. This is the annihilator of the intersection of the kernels of those coefficient functionals. Extend by these same coefficients and average over site permutations. Mark an excessive site on each monomial before averaging. Pulling the resulting functional back to products of initial minors gives the claimed decomposition. In each coefficient extraction the site covectors in a minor become an alternating product, and in the short slots they are symmetrized. Each $G_z$ separately satisfies the determinant exchange.

There are at most $q$ occurrences of $\ell_z$ in the nonsingletons. Hence $G_z$ on the short diagonal $y$ is divisible by $\ell_z(y)^{a+1-q}=\ell_z(y)^{K+1}$. The decomposition into short terms
$$
                 \ell_z(y)^{p-j}R_{z,j},\qquad 0\le j\le K
$$
is unique by the isolation in [Defect](../simultaneous-powers/Defect.md), since $p\ge2K+1$ and $n-1=K+q\ge K+2$. Equivalently, uniqueness follows by the binary string calculation there with exponent $K+1$ and residual degree $K$, since $3K+1\le(n-1)K$. The top coefficient $R_{z,t}$ therefore factors by contraction with $\ell_z$ in each nonsingleton position. For $t<K$ the usual isolation and exchange apply with a free short slot. For $t=K$ the direct count of occurrences just proved forces $\ell_z$ to occur in every such position. As in Section 1 of [Defect](../simultaneous-powers/Defect.md), after contraction the transverse component belongs to $S_\nu H_z^*$.

## 2. The ordinary power levels

Set
$$
       d_0=\begin{cases}
           2,&q\ge K+2,\\
           3,&q<K+2\quad\text{and}\quad K\ge5.
           \end{cases}
$$
For fixed $t$ put $u=K-t$. For an exponent $d$ set $e=d-u$, $Q=q+e$, $L=n-Q=K+1-e$. Then $p-t-L=d$ as before. For all $d\ge d_0$ the string inequality $2t+d\le(n-1)(d-1)$ holds. At $3$ this uses $t\le K$ and $q\ge2$, and at $2$ we use $q\ge K+2$.

For $1\le e\le K$ with $d\ge d_0$, test tuples of union at least $q+e$ with $L$ short directions in the covering equation. The string argument of [Defect](../simultaneous-powers/Defect.md) applies as just checked. Modulo $J_d$ the dual support bound at $e+q\le n-1$ gives transverse support at most $e-1$. We use $F_e=0$ below $l$.

At residual degree $t$, begin the scalar filtration at $d=\max(d_0,u+1)$, even when this exceeds $t$. Before entering the ideal $J_d$ the preceding argument bounds the contribution by
$$
 \dim\left(
   (\operatorname{Sym}^t V_{N+1}^*/(J_d)_t)\otimes F_{d-u-1}(N+1)
       \right)^{\mathfrak S_{N+1}}.                                   \tag{8}
$$
In particular this is zero when $d=u+1$. When $d_0=2$ it is always zero. Indeed the sole extra possibility is $u=0,d=2$, and the scalar quotient is the Specht module $[(N+1-K,K)]$. To see this, before dividing by the sum of the variables the squarefree monomials in degree $K$ are indexed by $K$-subsets. Multiplication by the sum is injective from degree $K-1$ since $2K-1\le N+1$. Pieri gives the stated difference of subset permutation modules, using $2K\le N+1$. This Specht module has tail size $K\ge2$, while $F_1$ has tail sizes at most one.

For $d$ from $\max(d_0,u+1)$ to $t$ with $e<K$, apply [Powers](../simultaneous-powers/Powers.md) starting at its Section 3. The support bound modulo $J_{d+1}$ uses $q+e+1\le n-1$. In its notation the $m$ simultaneous powers still satisfy $q+e\le |O|$. Indeed for $2\le e<K$,
$$
              m\le\lfloor K/e\rfloor\le K-e
$$
by $(e-1)(K-e)>0$, and for $e=1$ we have $m\le\lfloor K/2\rfloor\le K-1$. The string bound for the simultaneous extraction holds by $2t+d\le(n-1)(d-1)$. All further arguments are unchanged. Thus at these levels the contribution is at most
$$
          \dim\left((J_d/J_{d+1})_t\otimes F_{e-1}(N+1)\right)^{\mathfrak S_{N+1}}.
$$
The only remaining level is $e=d=t=K$.

## 3. The last scalar power

Here the scalar coefficient on $H_z$ belongs to $J_K$ in degree $K$. It is a sum $\sum_{i\ne z}\ell_i^K C_{zi}$ where $C_{zi}\in S_\nu H_z^*$ and the powers are independent. Fix $i\ne z$, write $O=\Omega\setminus\{i,z\}$ of size $N$, $W=H_z\cap H_i$, and $C=C_{zi}$. The coefficient is invariant under permutations of $O$. The covering equation for $L=1$ on a tuple $D$ of union $\Omega\setminus\{z\}$ gives
$$
                            C((zi)D)=(n-1) C(D).                    \tag{9}
$$
Indeed the scalar extraction in Section 3 of [Powers](../simultaneous-powers/Powers.md) works at $d=K$, $m=1$, without its transverse support bound.

We claim that the allowed space has dimension at most
$$
                \dim F_{K-1}(N+1)^{\mathfrak S_O}+ \dim\left(S_\nu V_N^*/F_{K-1}(N)\right)^{\mathfrak S_N}.            \tag{10}
$$
The first term is exactly the contribution prescribed by the ordinary power estimate at this last level. Use a complement of $F_{K-1}$ inside the entire $S_\nu H_z^*$, equivariant for $\mathfrak S_O$ and respecting the descending filtration by the number of occurrences of $i$ among raw exterior covectors, as in Section 5 of [Powers](../simultaneous-powers/Powers.md). There is no support bound on the raw representatives here. Project along this complement to $F_{K-1}$ and also restrict the transverse arguments to $W$, taking the latter result modulo $F_{K-1}(N)$.

A nonzero coefficient in the joint kernel has a representative with minimum $i$-count $r\ge1$, maximal modulo $F_{K-1}$. Indeed restriction sends $F_{K-1}(N+1)$ onto $F_{K-1}(N)$ by lifting the coordinate expressions. Subtracting such a lift makes the restriction zero without changing the class modulo $F_{K-1}(N+1)$. The kernel on restricting from $H_z$ to $W$ is represented by tensors with at least one occurrence of $\ell_i$, by splitting off its line in the dual and applying the Cartan projection. The filtration-preserving section therefore allows the positive minimum for $C$ itself. Choose the representative already in the Cartan summand so its image in the centered exterior tensor product is $C$.

Fix the set of $r$ slots in which $i$ occurs at this minimum. Test on $D$ containing $i$ in precisely these slots, excluding $z$ and otherwise using sets in $O$ whose total union is $O$. By the determinant expansion of Section 5 of [Powers](../simultaneous-powers/Powers.md), only the chosen pattern contributes, and the swap in (9) multiplies the result by $(-1)^r$. Thus the corresponding outside coefficient vanishes on all tuples of differences covering $O$. By [Support](../simultaneous-powers/Support.md) at $s=K-1$ with $s+q=N$, its restriction to the exterior powers on $W$ extends to a raw tensor supported on at most $K-2$ labels. The difference restricts to zero there, so it is a sum of insertions of the outside all-ones covector, by splitting off that line. In $H_z^*$ this covector is $-\ell_i$. Restoring the $r$ copies of $i$, the low support term uses at most $K-1$ labels and every insertion strictly increases the $i$-count. Doing this for every minimal pattern, then applying the Cartan projection, increases the minimum count modulo $F_{K-1}$. This contradiction proves (10).

## 4. Summing the cost

As in [Charge](../simultaneous-powers/Charge.md), the loss from the unrestricted source on imposing the degree cap is
$$
                           \sum_{j=0}^{K-1} I_N(j,\nu).
$$
Indeed $j+q\le K-1+q=a-1<a+2$ and the first gap estimate is
$$
         a^2-2k-|\nu|\ge a^2-2k-(a-2)q=aK+2q-2k\ge a-1 .
$$
Use the part of the term $j=0$ from $S_\nu V_N^*/F_{K-1}(N)$ for the extra summand of (10). The other terms in (10) and Section 2, except (8), telescope in the scalar filtration. In the notation of [Charge](../simultaneous-powers/Charge.md), at transverse support $1\le e\le K-1$ and scalar degree $t$ they give the bound
$$
        \dim\left(J_{\max(d_0,u+e+1)}(t,N+1)
                     \otimes A_e(N+1)\right)^{\mathfrak S_{N+1}}.
$$
Adding (8) gives the same expression with scalar module
$$
 C_{e,t}=\begin{cases}
      \operatorname{Sym}^t V_{N+1}^*,&d_0=3,\ u+e\le2,\\
      J_{u+e+1}(t,N+1),&\text{otherwise}.
       \end{cases}                                                \tag{11}
$$
In fact the first case adds the quotient modulo $J_3$ to $J_3$ itself. For $d_0=2$ we have proved (8) contributes nothing.

At every $e\ge3$ and also at $e=1,2$ when $d_0=2$, use the proof of [Charge](../simultaneous-powers/Charge.md) directly. Its Lemma 1 applies whenever $c+e\le K$ because $N=K+q-1\ge e+q$, and the scalar lemma uses $Q=N-K=q-1\ge1$. The same scalar proof at $e=1,2$ only needs injectivity of multiplication by the sum from degree $t-1$ in the individual truncation at $D=u+e+1$. This holds even at $D=2$ when $d_0=2$, since $2K-1\le N+1$. All remaining counting estimates there use only $e\ge1$, $c\le e$.

It remains to handle $d_0=3$ at $e=1,2$. The case $q=2$ follows already from [the bound $B+2q\le2a+3$](../missing-scalar/Proof.md), so assume $q\ge3$. Here $K\ge5$. We do not need either support if $l\ge3$.

## 5. The two small supports

Let $s(e,\kappa)$ denote the scalar surplus, the right side of (4) of [Charge](../simultaneous-powers/Charge.md) minus its left side with module $C_{e,t}$ from (11). The following table gives lower bounds for this surplus.
$$
\begin{array}{c|c|r|r}
 e&\kappa& K=5 & K\ge6\\ \hline
 1&\varnothing&0&0\\
 1&(1)&-1&-1\\
 2&\varnothing&0&0\\
 2&(1)&1&2\\
 2&(2)&1&0\\
 2&(1,1)&-1&-1
\end{array}                                                        \tag{12}
$$
Here the column entries are lower bounds, including when the actual surplus is larger. All the corresponding transverse multiplicities stabilize by Lemma 1 of [Charge](../simultaneous-powers/Charge.md).

Use the counting proof of the scalar lemma there. In these small shapes the positive top entries are unrestricted at all degrees needed, since even at maximal cost the number of zeros is at least $q\ge3$. Hence a full scalar module in a degree counts all relevant triples without a large entry test in that degree. For the nonempty $\kappa$ there is just one standard tableau. Write $m=K-t$, $X=K-v$ with $(v,h)$ respectively $(1,1)$, $(2,1)$, $(3,2)$ for $\kappa=(1),(2),(1,1)$.

For empty $\kappa$, removal of a largest part from a partition without ones uses $m\ge2$ throughout. At those $m$ the large entry test still applies, so the previous bound remains valid.

For the other shapes the baseline exclusions in equation (7) of [Charge](../simultaneous-powers/Charge.md) are $\lambda_1\le m+c$, $\gamma_1\le m$, with $m+|\lambda|+|\gamma|=X$, all parts of $\lambda$ at least two and $\ell(\gamma)\le c$. Their **full** count suffices to prove nonnegative surplus. At $e=1$ the test is omitted for $m=0,1$. Of the baseline exclusions none occur at $m=0$, and only one occurs at $m=1$ because $\lambda$ then consists of twos and $\gamma$ is empty or $(1)$ according to parity. This proves the first two rows.

At $e=2$ the test is omitted only for $m=0$. At $c=2$ this costs at most one, the choice of all twos and empty $\gamma$, available only when $X$ is even. This proves the bound for $\kappa=(1,1)$. When $\kappa=(2)$ we have $h=1$, so an additional excluded triple for $m=1$ uses $\gamma=(2)$ if $X$ is odd and $(2,1)$ if $X$ is even, filling out the rest with twos. The remaining weight is nonnegative since $X=K-2\ge3$. This proves the bound for $\kappa=(2)$.

Finally at $e=2$, $\kappa=(1)$, the lost $m=0$ exclusions are empty. At $m=1$ the test also discards $\lambda_1\le3$, $\gamma_1\le2$. One extra choice uses a three in $\lambda$ and fills out the rest with twos and at most one box of $\gamma$, since $X-1=K-2\ge3$. Another for $K\ge6$ takes $\gamma=(2)$ and fills $K-4\ge2$ with twos and threes. This proves (12).

We check the net surplus using the representation on pairs of labels. Let $r=\nu_2$, allowing $r=0$. There is no support-one contribution unless $r=0$, in which case $A_1(N)$ is a quotient of the permutation module on labels, with at most one copy of tail $(1)$.

Before imposing the support relations in Lemma 1 of [Charge](../simultaneous-powers/Charge.md), the exact support-two part is induced from the $\mathfrak S_2$-module of full-support weights of $S_{(q,r)}\mathbb C^2$ with the remaining labels acting trivially. Let $b_+$ and $b_-$ be its multiplicities of trivial and sign. By Pieri the tails furnished by one trivial copy are $\varnothing,(1),(2)$ and by one sign copy are $(1),(1,1)$. The support relations can remove only copies from the permutation representation on one label, hence cannot change the multiplicities of tails $(2)$ and $(1,1)$. The number of copies of $(1)$ that they remove is at most
$$
                     \delta=\mathbf1_{r\le1}.
$$
Indeed to wedge the all-ones covector into a term on one label all other slots must have degree at most one. Thus no slot works for $r\ge2$, and only the unique degree-two slot works at $r=1$. At $r=0$ there are only singleton slots, and projection to the symmetric power identifies all choices of slot. This proves the assertion. For $r\le1$ both $b_+$ and $b_-$ are positive. The two weights $(q+r-1,1)$ and $(1,q+r-1)$ are distinct, present, and exchanged. This follows also from $S_{(q,r)}\mathbb C^2=(\det)^r\otimes\operatorname{Sym}^{q-r}\mathbb C^2$.

Consequently (12) gives a total surplus at least
$$
 \begin{cases}
   (b_++b_- -\delta)+b_+-b_- - \mathbf1_{r=0},
                           & K=5,\\
   2(b_++b_- -\delta)-b_- - \mathbf1_{r=0},
                           & K\ge6 .
 \end{cases}
$$
Each expression is nonnegative. This finishes the comparison of the defect with the loss at the source, and proves the proposed theorem. $\square$
