# Descent at a pair of equal arguments

Research draft of 23 December 2026. Work over $\mathbb C$. This note gives a necessary condition for loss in the adjacent ordinary Foulkes comparison. It does not establish the full comparison. Independent review and formal verification are pending.

## 1. The part of the derivative detected by a smaller comparison

Let $a\ge4$, $b=a+1$, $d=a-1$, $n=a-2$. Suppose $\lambda\vdash a(a+1)$ has exactly $a$ parts and $\lambda_a=1$. Write $\mu=\lambda-(1^a)$ and take $V$ of dimension $d$. Put $V_i=S^i V$ and $X=\bigwedge^a V_a$. Removing the determinant gives the ordinary source multiplicity as $[X]_\mu$. A vector in $X$ is an alternating polynomial of degree $a$ in each of $a$ covectors.

Use arguments $x,y,Z$, where $Z=(z_1,\ldots,z_n)$. Define the first derivative at coincidence and its determinant of derivatives by
$$
 \begin{aligned}
 H_F(x;w,Z)&=\left.\frac{d}{dt}F(x,x+tw,Z)\right|_{t=0},\\
 JF(x;Z)&=\delta H_F,\qquad
                 \delta=\det(\partial_w,\partial_{z_1},\ldots,\partial_{z_n}).
 \end{aligned}
$$
Here $x$ is held fixed by $\delta$. The output is symmetric in $Z$ and has degree $a-1=n+1$ at each $z_i$. The first argument has degree $2a-1$. An invariant description includes the one-dimensional determinant factor on the output.

**Theorem 1.** If $\lambda_{a-1}\ge4$, every $F$ of type $\mu$ lost by the [two-equation map](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) satisfies
$$
                              JF=0.                                  \tag{1}
$$
In fact $H_F$, considered in the variables $w,Z$, has no component of length $d$. If $S,T$ denote the ordinary source and target multiplicities, then
$$
                    T\ge [\operatorname{im}J]_\mu,\qquad
                    S-T\le [\ker J]_\mu
$$
with the determinant twist retained for the image.

The proof uses the averaged transfer on the smaller pair $(a-2,a-1)$, where the condition on the penultimate row supplies two complete columns. Section 5 exhibits a kernel on an enlarged space. Section 6 exhibits two vectors of the same highest weight that behave differently under (1).

## 2. A transfer with a distinguished argument

For covectors $p,q$ write $E_{pq}=p\cdot\partial_q$. Given $n\ge1$ and $t\ge0$, let $H(w;Z)$ have degree $t$ at $w$ and $n+t+1$ at each $z_j$. Assume it transforms under permutations of $Z$ by the $t$th power of the sign. For $Y=(y_0,\ldots,y_n)$ put
$$
 U_{n,t}H(Y)=
  \sum_{i=0}^n(-1)^{ti}
      \left(\prod_{j\ne i}E_{y_i y_j}\right)
                H(y_i;Y\setminus y_i).
$$
The list after deletion retains its order. All $n+1$ positions now have degree $n+t$, with the same permutation character extended to all positions. Use $\delta$ for the determinant in all $n+1$ positions, in the given order. We allow spectator variables.

**Lemma 2.** For $t\ge1$ in $n+1$ letters,
$$
                       \delta U_{n,t}H=U_{n,t-1}\delta H.              \tag{2}
$$
Indeed $\delta$ commutes with each transfer among its positions. Its commutator replaces one derivative column by another already present. Moving the distinguished position to the front contributes $(-1)^i$ to the determinant, changing the sign in the sum as required. The new distinguished degree is $t-1$. In particular
$$
                  \delta U_{n,1} H=(n+1) M_n(\delta H),              \tag{3}
$$
where $M_n:S^n V_{n+1}\to S^{n+1} V_n$ is the ordinary transfer taking one letter from each of $n$ donors into an empty argument and averaging over all $n+1$ positions. At distinguished degree zero the $n$ other positions are symmetric and the sum has exactly $n+1$ terms.

**What differentiation retains.** On polynomials in $n+1$ slots, $\delta$ kills exactly the components of length below $n+1$. Indeed its Fischer adjoint is multiplication by the maximal determinant. By matrix Cauchy this multiplication shifts both labels by $(1^{n+1})$ and reaches every full-length component, with the corresponding shift of multidegrees. The adjoint is consequently injective on those components. For $t=1$ the distinguished degree forces the last part of a full-length type $\nu$ to be one. The resulting type is $\rho=\nu-(1^{n+1})$, of length at most $n$. The determinant changes alternating symmetry in $Z$ to symmetry. Thus (3) identifies the kernel of $U_{n,1}$ at full length with the kernel of $M_n$ on the shifted type, including the determinant twist. At lower length it gives no such identification.

## 3. The diagonal equation

Recall the [determinant quotient](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities). With receiver $u$ and old positions $v=(x,Y)$ write
$$
 G=DF=\prod_{v_i}E_{u v_i} F,\qquad
 BF=G+\sum_i s_{u v_i}\left(\prod_{j\ne i}E_{u v_j}\right)F ,
$$
where $s_{u v_i}$ swaps the two variables. A lost input means one killed by $\pi(D+\mathrm i B)$, where $\mathrm i^2=-1$ and $\pi$ quotients by the image of $j$ below. The [joint kernel test](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) gives $BF=0$ and $DF=jT_0$ for any lost input, where $jT_0(u;v)=\langle u,T_0(u,v)\rangle$ and $T_0$ is alternating in all arguments. In particular $G|_{u=x}=0$. Both vanishings are needed.

For every alternating $F$, before imposing either condition, we have
$$
     (BF)|_{u=x}=(1+1/a)\,G|_{u=x}-(U_{n,1} H_F)(x;Y).             \tag{4}
$$
The term with $v_i=x$ equals $G|_{u=x}/a$ by Euler's identity. For $v_i=y_k$ with $0\le k\le n$, the original $y_k$ is set to $x$ and the other transfers use direction $y_k$. Moving the coincident argument next to the original $x$ supplies $(-1)^k$. The derivative in the first argument at coincidence is minus the derivative in the second by alternation. The other $n$ derivatives are exactly those in $U_{n,1}$. This proves (4).

For a lost input it follows that
$$
                     U_{n,1}H_F=0,\qquad M_n(JF)=0.                  \tag{5}
$$
The second equality follows by (3).

## 4. Counting the remaining columns

The map $F\mapsto H_F$ is equivariant and takes values in
$$
                       V_{2a-1}\otimes V\otimes\bigwedge^n V_a.
$$
For a type $\nu$ in the last two factors contributing to $\mu$, Pieri gives the interlacing $\mu_i\ge\nu_i\ge\mu_{i+1}$. For the full-length contributions to $JF$ the shifted label in Section 2 therefore satisfies
$$
             \rho_n=\nu_n-1\ge \mu_{n+1}-1=\lambda_{a-1}-2 .          \tag{6}
$$
In particular $\rho$ has exactly $n$ parts and at least two complete columns under the hypothesis of Theorem 1. Its size is $n(n+1)$. By [Four slots, Theorem 1](../four-slot-transfer/Four.md#1-statements), $M_n$ is injective on the entire corresponding component for both parities of $n$. This use of the older result requires injectivity of that particular averaged transfer. The numerical comparison alone would not imply (1).

By (5) each such component vanishes. The other components are killed by $\delta$ automatically. By the full-length injectivity in Section 2 this also excludes every component of length $d$ in $H_F$. The rank bounds follow by applying rank-nullity on the multiplicity space of the two-equation map. This proves Theorem 1. $\square$

More generally, at $\lambda_{a-1}<4$ the same reasoning restricts any surviving $JF$ to the kernels of $M_n$ on the interlacing labels in (6). The threshold comes from the available smaller-map theorem.

## 5. Shorter types can lie in the marked kernel

The missing shorter types are a real limitation on an argument using only $U_{n,1}$. For every odd $n\ge3$, in $n$ letters let $l$ be a nonzero linear form and put
$$
                     H(w;Z)=l(w)\det(Z)^{n+2}.
$$
This is alternating in $Z$ and has type $(n+3,(n+2)^{n-1})$. It has a large last part in dimension $n$, but one row too few for (3) to detect it. The example also embeds into $n+1$ letters by using the first $n$ coordinates.

For $Y=(y_0,\ldots,y_n)$ put $p_i=(-1)^i\det(Y\setminus y_i)$. Replacing $y_j$ by $y_j+s_j y_0$ for $j>0$ changes the initial determinant $p_0$ to $p_0-\sum_{j>0}s_j p_j$ by multilinearity. The term in $U_{n,1}$ with distinguished position zero is therefore
$$
               (-1)^n\frac{(n+2)!}{2}\,l(y_0)p_0\prod_{i=0}^n p_i .
$$
Under the permutation moving position $i$ to the front the signed minors acquire the common sign $(-1)^i$ besides their permutation. There are $n+2$ minor factors, an odd number. Their sign cancels the sign in the definition of $U_{n,1}$. The sum vanishes by $\sum_i l(y_i)p_i=0$.

This only rules out injectivity on an enlarged space. In particular, $H_F(x;x,Z)=0$ by alternation of $F$, whereas this example, taken independent of $x$, fails that condition. We make no assertion that such a marked kernel gives an actual lost input.

## 6. What is left at the same weight

For odd $a\ge5$, take $d=a-1$ letters, a first-coordinate linear form $l$ and $a$ arguments $v_0,\ldots,v_{a-1}$. Write
$$
  p_i=(-1)^i\det(v_0,\ldots,\widehat v_i,\ldots,v_{a-1}),\qquad
  q_i=l(v_i)p_i,\qquad
  F_0=\sum_i q_i^a,\quad F_1=\prod_i q_i .
$$
A permutation of the arguments permutes the $q_i$ up to a common sign. Thus both polynomials alternate and have degree $a$ per argument. They are highest vectors of weight $\mu=(2a,a^{a-2})$ since each uses $a$ determinants and $a$ first-coordinate factors. The ordinary label is
$$
                         \lambda=(2a+1,(a+1)^{a-2},1).
$$
The product $F_1$ is nonzero and has order at least $a-2$ when two arguments coincide, since that many determinants contain both. Hence $H_{F_1}=0$.

For $F_0$ put $v_0=x$, $v_1=x+tw$. Only the first two summands contribute to the derivative. With $D_Z(v)=\det(v,Z)$ this gives
$$
      H_{F_0}=a\,l(x)^{a-1} D_Z(x)^{a-1}
                              \big(l(x)D_Z(w)-l(w)D_Z(x)\big).
$$
At $x=e_1$ the expression in parentheses is the part of $D_Z(w)$ with $w_1$ removed. Pair $\delta H_{F_0}$ there against $D_Z(e_1)^{a-1}$ in the Fischer product. By adjunction this gives $a$ times the squared norm of
$$
                   D_Z(e_1)^{a-1}\big(D_Z(w)-w_1 D_Z(e_1)\big),
$$
since the omitted term is orthogonal by its $w$ multidegree. The polynomial is nonzero. Thus $JF_0\ne0$, proving both that the necessary condition detects a nonzero source direction and that the two vectors are independent.

**The second vector.** The other necessary condition $G|_{u=x}=0$ detects $F_1$. Set $x=v_0$ and replace $v_i$ by $v_i+t_i x$ for $i>0$. For $i>0$ the minor $p_i$ is unchanged, so $q_i$ becomes $q_i+t_i l(x)p_i$. Also $q_0=-\sum_{i>0} q_i$ throughout by the signed cofactor relation. As a polynomial of the independent variables $q_i$ with $i>0$,
$$
     \left(\prod_{i>0}\partial_{q_i}\right)
            \left[\left(-\sum_{i>0}q_i\right)\prod_{i>0}q_i\right]
        =-2\sum_{i>0}q_i=2q_0,
$$
where the differential operator acts on the entire product. The omitted derivative in $x$ contributes $a$ by Euler's identity at $u=x$. Thus
$$
                    (DF_1)|_{u=x}=2a q_0 l(x)^{a-1}\prod_{i>0}p_i\ne0 .
$$
Any lost linear combination of $F_0,F_1$ must first have zero coefficient of $F_0$ by (1), then zero coefficient of $F_1$ by this diagonal test. This proves rank at least two for the two-equation map on the indicated multiplicity space.

The ordinary inequality for this example already follows from the [one-short-row comparison of December 19](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row), since $\lambda_{a-1}=b$. The extra information here concerns the action of the particular two-equation map on these two vectors.

The calculation does not prove full rank in this family. In general the descent leaves first derivatives supported in shorter types, as well as inputs that vanish to higher order at coincidences.
