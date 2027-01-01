# One marked argument in the Foulkes comparison

Research draft of 1 January 2027, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Let $V$ be a finite-dimensional complex vector space and put $U_j=\operatorname{Sym}^j V$. For $b\ge n\ge2$ consider the linear map
$$
 \begin{aligned}
 L_{n,b}: U_{b-1}\otimes\operatorname{Sym}^{n-1}U_b
    &\longrightarrow U_{n-1}\otimes\operatorname{Sym}^n U_{b-1},\\
             A&\longmapsto \big((w,F)\longmapsto A(F,wF)\big).
 \end{aligned}                                                        \tag{1}
$$
Here $A$ is linear in $F\in U_{b-1}^*$ and of degree $n-1$ in an argument in $U_b^*$. Multiplication by $w\in V^*$ gives $wF\in U_b^*$. We use the [one-mark problem](../pointed-interpolation/Pointed.md#6-omitting-several-points). A mark means that one factor has degree $b-1$ and stays in place while one letter moves from each of the other factors.

**Theorem.** Let $\lambda\vdash nb-1$. The map (1) is injective on the $\lambda$-isotypic part in any of the following ranges, using zeros for absent parts.

* $\lambda_2\le b-1$.
* $\ell(\lambda)=n$.
* $b>n$ and $\ell(\lambda)=n-1$.
* $b=n\ge6$ and $\lambda_{n-1}\ge4$.
* $n\ge10$ and $b\ge\lfloor(n-1)^2/4\rfloor$, at all heights.

For all $b\ge n$ the second assertion already follows from [pointed interpolation, Theorem 3](../pointed-interpolation/Pointed.md#6-omitting-several-points). Its new proof here uses a derivative that also handles the third assertion. For the fourth assertion the derivative alone encounters a transfer whose receiver already has degree two. Section 3 explains how relations among four cofactors avoid requiring that transfer to be injective.

## 1. The adjoint problem

Use $n$ slots $v_i$ and set $Q_i=\prod_{j\ne i}v_j$. A symmetric $(n-1)$-linear form with coefficients of degree $b-1$ at each slot gives a tuple of values $(C(Q_i))_i$ by evaluating on the $n-1$ distinct arguments indicated by $Q_i$. The resulting entry $i$ has degree $b-1$ at $i$ and degree $b$ at every other slot. A tuple is invariant if simultaneous permutations of arguments and entries preserve it. A tuple is compatible if $G_i=G_j$ when $v_i=v_j$. An invariant tuple is always compatible.

Interpolation on invariant tuples is dual to (1). To see this use powers to test the common symmetric factors, or use the factorial pairing on monomials. With $x_i$ dual slots, $E_i=w\cdot\partial_{x_i}$, $D_S=\prod_{j\in S}E_j$ and $[n]=\{1,\ldots,n\}$, the adjoint sends an invariant tuple to a nonzero constant times
$$
                          \sum_i D_{[n]\setminus\{i\}}F_i.              \tag{2}
$$
An invariant tuple identifies with its last component, symmetric in the other $n-1$ slots. By polarization this is exactly the domain of (1), and (2) is its substitution. Averaging over the finite permutation group is exact. The same partition indexes a letter type and its dual when the respective alphabets are $V$ and $V^*$. Multiplicity maps are unchanged on passing to letter dimension equal to the length of the partition, by Schur–Weyl duality.

## 2. What one derivative gives

The [small second part proof](MixedMarker.md#1-centering-and-translation) takes a highest vector and dehomogenizes the first letter. The coefficient in that direction of each transfer is a degree operator. Its inverse has an integral formula, and translating the dehomogenized arguments detects the largest degree in the marked argument. The proof also explains the role of the width bound.

The [differentiation argument](MarkedDerivative.md) applies a determinant of derivatives containing one derivative in $w$ and $r-1$ old-slot derivatives. Use a set $R$ of $r-1$ slots in a fixed order and put $T=[n]\setminus R$. For $j\in T$ let $P_j$ denote the determinant obtained by replacing the derivative in $w$ by the one at $j$. In the kernel of (2) the result is
$$
                   D_R\sum_{j\in T}D_{T\setminus\{j\}}^{\,2}P_j F_j=0. \tag{3}
$$
The common transfer $D_R$ can be cancelled for $b\ge2n-r$. At $r=n$ a single term remains. At $r=n-1$ the two terms become equal up to exchange of the free slots. Their sum detects the input by polarization. Taking all choices of the minors gives the asserted height bounds.

At $b=n,\ r=n-1$, the last donor of $D_R$ and the receiver have equal degrees just before that step. This argument does not cancel it.

**Iterating the derivative.** The [power recursion](MarkedDerivative.md#4-an-effective-bound-for-every-power) proves injectivity on all shapes once $b$ is large enough. One step decreases the number of sites while increasing the power extracted from each unmarked site. Skipping height two in the first two steps using [binary interpolation](MarkedDerivative.md#5-skipping-the-two-binary-cases) gives the last assertion of the theorem. The essential external result is [Aprodu, Farkas, Papadima, Raicu and Weyman, Theorem 1.5](https://arxiv.org/pdf/1810.11635#page=4). It applies to the binary Wronskian in the second step.

More precisely set $B_2(2)=2$, $B_2(3)=5$ and for $m\ge4$ take
$$
 B_2(m)=\max\big(\{3m-4\}\cup\{u(m+1-u):2\le u\le m-3\}\big).
$$
For height $r=n-t\ge2$ and $1\le t\le n-2$, a sufficient bound is $b\ge\max(n+t,B_2(t+1))$. For all heights together and $n\ge4$ it suffices that $b\ge\max(2n-3,B_2(n-2))$. The latter bound is at most $\lfloor(n-1)^2/4\rfloor$ for $n\ge10$ since $(n-1)^2-4(3n-10)=(n-7)^2-8$.

## 3. Four cofactors and a moving pair

The [cofactor argument](FourCofactors.md) proves the last assertion. Work in $n-1$ letters. Write $p_i$ for the signed maximal minor omitting $v_i$. Having last part at least four means that products containing four such minors span the relevant types. The basic relation is $\sum_i p_i v_i=0$.

To construct actual interpolating forms use $u=\sum_i t_i p_i v_i$. At a general frame the parameters are unique up to common translation. A translation-invariant polynomial in these parameters with specified degree caps gives a polynomial in $u$ after clearing the cofactor denominators. Evaluating it on the products $Q_i$ gives squarefree coefficients. This yields two sets of identities, one from the cofactor relation and one from interpolation, recorded in [Section 1 of the argument](FourCofactors.md#1-the-dual-equations).

The main issue is the case of four different minors, none omitting the mark. A reduction using paths of differences leaves a polynomial $Y$ on the profiles with three distinguished indices. At $b=n$ the [one-factor theorem](../three-donors/Proof.md) permits a single rectangular type on the other slots. The cofactor identity with two distinguished indices fixed eliminates that rectangular type by Pieri. After $Y=0$ the original pair relations can be compared on three different pairs. They give
$$
                      T_i+T_j=T_j+T_h=T_h+T_i=0.
$$
Each term therefore vanishes. Subtracting one such identity leaves an ordered sequence of transfers in which the last two donors have an extra degree. Every step is now injective. Pair coincidences dispose of the remaining terms.

For $b>n$ this proof gives more on the types with $\lambda_{n-1}\ge4$. **Every compatible labelled tuple lifts**, before averaging. A separate [frame argument](FrameMarks.md#3-a-labelled-result-at-height-one-less-than-full) covers $b\ge n\ge5$, height $n-1$, $\lambda_{n-1}\ge n$ before averaging, with the single sign obstruction at $b=n$ even, $\lambda=((n+1)^{n-1})$. The sign and its multiplicity are from [the earlier rectangular calculation](../pointed-interpolation/Pointed.md#5-a-rectangular-obstruction-and-its-symmetry).

## 4. Consequence for the ordinary problem

At $b=n$ write
$$
                 D_n(\mu)=[s_\mu]\big(h_n[h_{n-1}]-h_{n-1}[h_n]\big).
$$
Both sides of (1) have the same extra tensor factor $U_{n-1}$. Thus on every type in the theorem
$$
                \sum_{\substack{\mu\subset\lambda\\
                 \lambda/\mu\ \mathrm{horizontal},\ |\lambda/\mu|=n-1}}
                      D_n(\mu)\ \ge\ 0.                                  \tag{4}
$$
This follows directly from Pieri. The restriction on a single map in (1) is stronger than a dimension comparison there. However (4) sums several ordinary differences. Cancelling a common Schur factor in a coefficient inequality would require an additional argument. The unrestricted ordinary conjecture remains open here.
