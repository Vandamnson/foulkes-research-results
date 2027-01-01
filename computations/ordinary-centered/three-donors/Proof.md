# The first possible equations of forms with a linear factor

Research draft of 1 January 2027, developed with OpenAI Codex. This is a proposed proof in characteristic zero. Independent mathematical review and formal verification are pending.

For a complex vector space $V$ and $d\ge1$ put
$$
       X_d=\{uR:u\in V,\ R\in S^{d-1}V\}\subseteq S^dV .
$$
Write $I_t(X_d)$ for its space of degree-$t$ equations in $S^t((S^d V)^*)$. The nonzero elements of $X_d$ have slice rank one in the terminology of [Bik and Oneto](https://arxiv.org/abs/2005.08617).

**Theorem.** In every dimension $I_t(X_d)=0$ for $0\le t\le d$, and
$$
    \boxed{\quad I_{d+1}(X_d)=
       \begin{cases}
          0,&d\text{ odd},\\
          \mathbf S_{(d^{d+1})}V^*,&d\text{ even}.
       \end{cases}\quad}
$$
The rectangular representation has multiplicity one when $\dim V\ge d+1$ and is zero otherwise. In particular all equations in the displayed degree are spanned by determinant powers in the polarized description below. There is no restriction on the order or dimension and the proof uses no computational cases.

This completes the proposed classification in the [earlier draft](../critical-factor/Proof.md). The point is to keep one common factor as a variable after obtaining constraints from four of them. The [two-receiver calculation](TwoReceivers.md) and [exchange coefficients](Swaps.md) give two local possibilities. The [four-receiver and overlap lemmas](Overlap.md) remove the exceptional possibility and propagate the remaining restriction to every donor. The statement concerns forms having a linear factor. It does not imply the ordinary Foulkes inequality or a general assertion of injectivity on completely split forms.

## 1. The extremal pair

For a degree-$t$ equation $F$ write $f(v_1,\ldots,v_t)=\widetilde F(v_1^d,\ldots,v_t^d)$ using its symmetric polarization. Let $E_{i,j}=v_i\cdot\partial_{v_j}$ and $D_{w,S}=\prod_{j\in S} E_{w,j}$ for a fresh vector $w$ and a set $S$ of slots. Vanishing on $X_d$ is exactly
$$
                         D_{w,[t]} f=0 .
$$
Indeed fix the common linear factor, polarize in the cofactor, and test on powers. At $t\le d$ the transfers are injective in succession because each donor has degree strictly above the receiver degree. For $t=d+1$, the [odd case](../critical-factor/Proof.md#1-polarization) follows by omitting one donor and using two receivers, whose exchange both fixes and negates the result. At $d=2$ use binary splitting and [full-height descent](../critical-factor/Descent.md).

Take even $d\ge4$ and $t=d+1$. If every off-diagonal slot operator kills $f$, the slot action is the $d$th power of the determinant. Matrix Cauchy gives precisely the indicated rectangular letter type once. Conversely a power of a maximal minor is symmetric for even $d$, and each term extracting one letter per donor uses a determinant twice, so the common transfer kills it. This also applies to the span under letter transformations.

It therefore suffices to exclude $E_{x,y} f\ne0$ for a pair $x,y$. Take $P>0$ maximal with $g=E_{x,y}^P f\ne0$, and write $I$ for the $d-1$ other donors. Use the slot representation twisted by $\det^{-d}$ on every block under consideration. This subtracts $d$ from every weight and highest-weight entry, preserving the slot permutations since $d$ is even.

## 2. Keeping a receiver

Put $G=D_{u,I}g$. It is nonzero by elementary injectivity. On $C=\{x,y,u\}$ it has weight $(P,-P,-1)$ and is supported only on
$$
                         (P,0,-P-1).                                     \tag{1}
$$
Indeed $D_{u,I}f$ satisfies the [two-donor lemma](../critical-factor/Pair.md#1-one-receiver) because $E_{u,x}E_{u,y}D_{u,I}f=0$, and the maximal transfer out of $y$ into $x$ is still $P$. In particular $P$ is even.

For any $z\in I$ take $w_1=u$ and three additional receivers $w_2,w_3,w_4$. Define
$$
             K_r=\prod_{j=1}^r D_{w_j,I\setminus\{z\}} f,\qquad
             L_r=E_{x,y}^P K_r,\quad 1\le r\le4 .
$$
By the [two-factor theorem](../two-linear-factors/Proof.md) the four extractions together are injective on the $d-2$ symmetric donors of degree $d$, since $d-(d-2)+2=4$. They commute with $E_{x,y}$. Thus $L_4\ne0$ and $P$ is still maximal. Each receiver has twisted weight $-2$. The receivers are symmetric, as are $x,y,z$ in $K_4$. Also
$$
                        E_{w_j,x}E_{w_j,y}E_{w_j,z}K_4=0
$$
since the polarization then has $w_j$ in every argument.

The [two-receiver theorem](TwoReceivers.md) applies to every pair of receivers in $K_4$, with the other two as spectators. By [the exclusion of the exceptional type](Overlap.md#3-four-receivers), only
$$
                   (p,q,0,0,-p-q-4),\qquad p\ge P\ge q\ge0
$$
can support $L_4$ on $x,y,z$ and any two receivers. Restricting to $C,z$ by interlacing gives at most one negative part.

The same holds for $L_1$. Indeed the three extractions from $L_1$ to $L_4$ use $d-2$ symmetric donors of degree $d-1$, and $(d-1)-(d-2)+2=3$. Hence they are injective by the same theorem and commute with every isotypic projection on $C,z$. Finally
$$
                              G=E_{u,z}L_1.
$$
This operator is internal to $C,z$. Thus $G$ has at most one negative part on $C,z$ for every $z\in I$.

## 3. Propagation

For any block of $n$ slots containing $C$, interlacing from (1) gives at most $n-2$ positive parts in every supporting type. The sum on the block is $2-n<0$, so at least one part is negative.

We prove by induction that the negative part is unique. The cases $n=3,4$ were just proved. Take $n\ge5$ and choose two slots outside $C$ in this block. Call their common complement $H$, of size $c=n-2$. We can project simultaneously to a type on the entire block and a type on $H$. These projections preserve the support assertions on each of the two intermediate blocks since the subgroups are nested along either chain.

By induction the type on $H$ and both intermediate types have one negative part each. The full type has at most two by interlacing. Twist the action by the automorphism $g\mapsto g^{-\mathsf T}$, reversing and negating every highest weight. The type on $H$ now has one positive part with at most $c-2$ negative parts. The two intermediate types each have one positive part. These are exactly the hypotheses of the [overlap lemma](Overlap.md#4-an-overlap-lemma-for-one-positive-row), which rules out two positive parts in the full type. This proves the induction in the original convention.

Apply this result to all $d+2$ slots of $G$. The twisted label sums to $-d$ and has first part at least $P>0$. With just one negative part its last entry is strictly less than $-d$. Untwisting would give a negative part in a polynomial representation. This contradicts $G\ne0$ and proves the theorem.

The [checks](README.md) test formulas against the original operators. No output from those checks is used in the argument.
