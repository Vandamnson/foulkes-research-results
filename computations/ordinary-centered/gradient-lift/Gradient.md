# One exchange for the Foulkes transfer

Research draft of 20 December 2026. We characterize the image of the simultaneous transfer by a single symmetry condition. For the ordinary conjecture this gives two operators on the same space whose ranks remain to be compared.

## 1. The exchange

Work over the complex numbers on a finite dimensional letter space $V$, writing $V_j=S^j V$ and $V_0=\mathbb C$. Use polynomial slots $u,v_1,\ldots,v_a$ in $V^*$. For a tuple $\mathbf t$ of nonnegative integers put $P_{\mathbf t}=\bigotimes_i V_{t_i}$. Take $a\ge2$ and $t_1\ge1$, $t_i\ge i-1$ for $2\le i\le a$. For this order of the slots consider the condition
$$
        t_j\ge j\quad\Longrightarrow\quad
        \max_{1\le i<j}t_i\ge j-1 \qquad(2\le j\le a).                \tag{1}
$$
It holds for all equal degrees $t_i\ge a-1$. The implication is only needed when slot $j$ has letters to spare beyond the $j-1$ used for inversion.

Write $\mathbf 1$ for the tuple of ones. We want to recognize the image of
$$
 D_{\mathbf t}:P_{\mathbf t+\mathbf 1}\longrightarrow V_a\otimes P_{\mathbf t},
       \qquad F\longmapsto \prod_{i=1}^a E_i F,\qquad
                        E_i=u\cdot\partial_{v_i}.                    \tag{2}
$$
We call $u$ the receiver. Each other slot donates one letter to it. The $E_i$ commute. For equal $t_i=a$ and symmetric donors this is the step immediately above the square in the ordinary Foulkes problem.

There is a special choice of smaller degrees
$$
       \mathbf s=(0,1,\ldots,a-1),\qquad
       \mathbf p=(1,2,\ldots,a)=\mathbf s+\mathbf 1 .
$$
The transfer $D_{\mathbf s}$ is an isomorphism. Starting with the empty receiver, process the donors in order. Immediately before step $i$ the two degrees are $(i-1,i)$ and immediately after they are $(i,i-1)$. With the Fischer metric, monomials are orthogonal with squared norms their exponent factorials. The adjoint of $E_i$ is $R_i=v_i\cdot\partial_u$ and
$$
        \|E_i f\|^2-\|R_i f\|^2=(\deg_{v_i}-\deg_u)\|f\|^2 .
$$
Thus each step is injective between spaces of the same dimension. The same commutator proves injectivity of (2) whenever $t_i\ge i-1$ for every $i$.

**The test.** Given $g\in V_a\otimes P_{\mathbf t}$, do the following.

* Split each donor by polarization into degrees $i-1$ and $t_i-i+1$. Set the second piece aside. Use the adjoint of ordinary polynomial multiplication for this splitting.
* On the receiver and the first pieces apply $D_{\mathbf s}^{-1}$. The recovered degrees are $1,2,\ldots,a$.
* Test symmetry of the recovered letter in the first slot with one letter of its reserved piece, which has degree $t_1$. Leave all other slots free.

To write the last operation let $\partial_j$ differentiate with respect to coordinate $j$ in a fixed basis, and put
$$
   \omega_t(\ell\otimes p)=\sum_j(\ell\wedge e_j)\otimes\partial_j p
                 \quad (\ell\in V,\ p\in V_t).
$$
Its kernel is the fully symmetric copy of $V_{t+1}$ in $V\otimes V_t$. Indeed, writing the input as $\sum e_i\otimes p_i$, vanishing says $\partial_j p_i=\partial_i p_j$. The tuple is the gradient of $\sum x_i p_i/(t+1)$ by Euler's identity. Apply $\omega_{t_1}$ at the last step and call the composite $\mathcal E_{\mathbf t}$. No other recovered letter is tested.

**Theorem 1.** Under (1),
$$
                     \ker\mathcal E_{\mathbf t}=\operatorname{im}D_{\mathbf t}.
                                                                         \tag{3}
$$
In fact when this one symmetry holds, each of the recovered pieces is fully symmetric with its own reserved piece. Joining the pieces recovers the original $F$, up to the fixed polarization factors. No permutation symmetry of the donors is required. If $\dim V\ge2$, condition (1) is also necessary for (3).

For example at $a=4$ and $\mathbf t=(4,4,4,4)$, split off degrees $0,1,2,3$. The reserved degrees are $4,3,2,1$. After inversion the four pairs have degrees $(1,4),(2,3),(3,2),(4,1)$. Testing the first pair suffices for all four.

## 2. Generating the relations from one extra letter

Let $W=V_a$. In the ring $P$ of the donor slots write $w(v_1,\ldots,v_a)$ for the symmetric multilinear polarization of $w\in W$. Define
$$
       m_{\mathbf t}:W\otimes P_{\mathbf t}\to P_{\mathbf t+\mathbf 1},
          \qquad w\otimes f\mapsto w(v_1,\ldots,v_a) f,\qquad
       Z_{\mathbf t}=\ker m_{\mathbf t}.
$$
With our norms $D_{\mathbf t}=a!\,m_{\mathbf t}^*$. This can be checked on the spanning powers $w=\ell^a$ by differentiating in $u$ with $R_1\cdots R_a$. In particular $m_{\mathbf s}$ is invertible. For any $\mathbf q$ which after reordering has $q_i\ge i-1$, the map $m_{\mathbf q}$ is onto.

We recall a degree reduction from the [linear presentation](../cartan-relations/Presentation.md#3-lowering-the-degrees-of-a-relation). Let $\epsilon_j$ be the $j$th unit vector. If $t_j\ge2$ and $m_{\mathbf t-2\epsilon_j}$ is onto, then
$$
                Z_{\mathbf t}=P_{\epsilon_j} Z_{\mathbf t-\epsilon_j}.
                                                                         \tag{4}
$$
Products on relation spaces multiply the coefficients only. To see this, split one coefficient letter at $j$ from a relation to get an element of $V\otimes W\otimes P_{\mathbf t-\epsilon_j}$. Applying $m_{\mathbf t-\epsilon_j}$ to the last two factors gives a tensor killed by multiplication of the split letter back into slot $j$. This kernel is spanned by exchanges of two letters in that slot. Indeed two choices of the split letter of a monomial differ by such an exchange. The remaining coefficients have degrees $\mathbf t+\mathbf 1-2\epsilon_j$. Lift those coefficients through $m_{\mathbf t-2\epsilon_j}$. The exchange of the two letters now gives a correction to the split tensor, zero after recombining the coefficient letters and with the required image after applying $m_{\mathbf t-\epsilon_j}$. Subtracting it proves (4).

**Lemma 2.** Put $\mathbf r=\mathbf s+\epsilon_1=(1,1,2,\ldots,a-1)$. Under (1),
$$
                  Z_{\mathbf t}=P_{\mathbf t-\mathbf r} Z_{\mathbf r}. \tag{5}
$$
At the starting degree there is a natural identification
$$
           Z_{\mathbf r}\simeq
              \bigwedge^2 V\otimes\bigotimes_{i=2}^a V_i .             \tag{6}
$$

**Proof.** Lower the slots in descending order $a,a-1,\ldots,2,1$ to their entries in $\mathbf r$. Write $\mathbf q$ for the tuple before a decrement in slot $j$. If $j\ge2$, then $q_j\ge j$, so (1) gives some $i<j$ with $q_i=t_i\ge j-1$. In $\mathbf q-2\epsilon_j$ the entry at $j$ is at least $j-2\ge i-1$. Interchanging positions $i,j$ now gives a tuple dominating $0,1,\ldots,a-1$ coordinatewise. At $j=1$ no interchange is necessary since $q_1\ge2$. This verifies the surjectivity needed at every step of (4). Products of all the extracted letters span $P_{\mathbf t-\mathbf r}$, proving (5).

At $\mathbf r$ slot one has just one coefficient letter. Pull it out, exposing $W\otimes P_{\mathbf s}$. Apply $m_{\mathbf s}$, leaving that letter untouched. This is an isomorphism onto $V\otimes P_{\mathbf p}$. The last multiplication joins two single letters in slot one. The kernel there is exactly (6), with the inverse of the preceding isomorphism understood.

**Proof of Theorem 1 under (1).** By adjunction the image in (2) annihilates $Z_{\mathbf t}$ and is its full orthogonal complement. By (5) it suffices to split off the factors of degrees $\mathbf t-\mathbf r$ and test against $Z_{\mathbf r}$. The adjoint of the inverse used in (6) is $(m_{\mathbf s}^*)^{-1}=a!\,D_{\mathbf s}^{-1}$. Thus one antisymmetrization of the two single letters is precisely the required test. Splitting the reserve first and then extracting one letter from its first slot gives the same polarization by associativity of multiplication. This proves (3).

For the recovery assertion, factor $m_{\mathbf t}$ by multiplying a coefficient of degree $\mathbf s$ by one of degree $\mathbf t-\mathbf s$. The order of this multiplication and $m_{\mathbf s}$ is immaterial. Taking adjoints shows that splitting $D_{\mathbf t}F$ and applying $D_{\mathbf s}^{-1}$ gives the adjoint splitting of $F$ itself into degrees $\mathbf p$ and $\mathbf t-\mathbf s$. This proves all the claimed symmetries. With the stated factorial norms, multiplying the pieces back gives $F$ times $\prod_i\binom{t_i+1}{i}$.

**Necessity of the degree condition.** The inclusion of the image in the kernel holds without (1) by the recovery identity. We now prove that equality fails if some $j$ violates (1). It suffices to use two letters. Our example stays outside the image in larger dimensions by projecting back to these letters.

Put $m=j-1$. All earlier slots satisfy $t_i\le m-1$, while $t_j\ge j$. We first construct a nonzero $F$ of the earlier residual degrees with the following property. For every receiver polynomial $q\in V_m$, the product $q(u)F$ lies in the simultaneous transfer image for the first $m$ donors.

To do this, start with all $m$ residual degrees equal to $m-1$. Take a nonzero alternating determinant $F_0$ of a monomial basis of $V_{m-1}$ on the $m$ slots. The transfer on alternating tensors is
$$
       \bigwedge^m V_m\longrightarrow
                      V_m\otimes\bigwedge^m V_{m-1}.
$$
It is injective by the commutator and both dimensions are $m+1$. Thus every $q(u)F_0$ is in the image. Differentiate the donor slots to the prescribed degrees $t_i$, choosing a nonzero derivative $F$ of $F_0$. Such a choice exists by taking exponents from one monomial. These derivatives commute with all the transfers and leave $q$ untouched, as desired.

With brackets denoting two by two determinants and $p$ any nonzero form of degree $t_j-j$, use the following marked tensor for the first $j$ donors.
$$
                 g=[u,v_j]^j p(v_j)F(v_1,\ldots,v_{j-1}).
$$
It is killed by $R_j$ and hence orthogonal to the transfer image. Nevertheless the first inverse step, after splitting off the reserve in slot $j$, leaves a sum of terms $q(u)F$ with the pieces of slot $j$ as spectators. All pass the remaining test by construction.

Append the later slots one at a time. For each $i>j$ replace $g$ by $E_i(g p_i(v_i))$ with $p_i$ any nonzero form of degree $t_i+1$. Injectivity of this last step preserves failure to lift, since one could cancel $E_i$ and take a nonzero coefficient of $p_i$. Splitting the new slot and undoing its transfer restores $g$ tensored with the split $p_i$, so the single exchange still vanishes. This proves necessity.

For example $\mathbf t=(1,1,3)$ fails at $j=3$. The tensor $[v_1,v_2][u,v_3]^3$ passes the test and has no lift.

**Counting independent failures.** The same argument gives a quantitative bound. In two letters write $J$ for the set of indices violating (1). Then
$$
  \dim\ker\mathcal E_{\mathbf t}-\dim\operatorname{im}D_{\mathbf t}
       \ \ge\ \sum_{j\in J}(t_j-j+1)\prod_{i>j}(t_i+2).               \tag{6a}
$$
Indeed keep the earlier derivative $F$ fixed for each $j$ and allow all choices of $p$. At slot $j$ these give $t_j-j+1$ independent vectors in $\ker R_j$. All the previously constructed directions and the true transfers come through $E_j$, whose image is orthogonal to this kernel. Tensoring the old directions with the entire new donor space and applying the injective $E_j$ multiplies their number by $t_j+2$. This proves (6a) by induction. For instance $(1,1,3,3,5)$ fails at both 3 and 5, giving at least $5\cdot7+1=36$ extra directions. The [exact calculation](orders.py) gives 54, so the bound can be strict. The same lower bound holds in more letters by restriction to the chosen two letters.

## 3. The ordinary comparison at every gap

Put $W=V_a$, $Y=S(W)$ and $X_n=S^a(V_n)$ with multiplication in corresponding donor slots. Let $G=Y_a=X_a$. Use $\mathbf t=(a,\ldots,a)$ and abbreviate the restriction of $\mathcal E_{\mathbf t}$ to $W\otimes G$ by $\mathcal E$. Its output space can be taken to be
$$
    A=\bigwedge^2 V\otimes V_{a-1}\otimes
                \bigotimes_{i=2}^a (V_i\otimes V_{a-i+1}).
$$
An element of $W\otimes G$ has symmetric donors. By injectivity and equivariance under permutations, its preimage under (2), if it exists, has symmetric donors as well. Hence $\ker\mathcal E$ is the image of the adjoint to $W\otimes X_a\to X_{a+1}$.

For $d\ge1$ start both tests on $Y_d\otimes G$. Separate one of the $d$ multipliers from the others by symmetric inclusion. Keep the other $d-1$ factors as spectators.

* Apply $\mathcal E$ to the distinguished multiplier and the $a$ donors. Call the resulting map $C_d:Y_d\otimes G\to Y_{d-1}\otimes A$.
* Instead subtract the interchange of this multiplier with the first donor, both whole factors of $W$. Call that map $B_d$, retaining the labeled slots as output.

**Theorem 3.** There are equivariant identifications
$$
              \ker C_d\simeq X_{a+d},\qquad
              \ker B_d\simeq Y_{a+d}.                               \tag{7}
$$
Consequently the ordinary Foulkes comparison at $(a,a+d)$ is equivalent to
$$
                      \operatorname{im} C_d\succeq
                      \operatorname{im} B_d,                          \tag{8}
$$
where $\succeq$ compares all irreducible multiplicities. Here $C_d$ denotes the letter test, distinct from the canonical Foulkes map. The left test uses one letter exchange after the same fixed inverses for every $d$. The right test uses one whole-factor exchange. In particular, the transfer membership test does not have to be repeated separately for all receivers.

**Proof.** For $B_d$, the initial symmetries and the chosen interchange generate all permutations of the $a+d$ factors. For $C_d$, put $L=\ker(W\otimes G\to X_{a+1})$ using the slot product. Then $\ker\mathcal E=L^\perp$ by Theorem 1, so the image of $C_d^*$ is exactly $Y_{d-1} L$ in $Y_d\otimes G$. We need the following presentation.
$$
   Y_{d-1}\otimes L\longrightarrow Y_d\otimes G
                   \longrightarrow X_{a+d}\longrightarrow0.         \tag{9}
$$
This is [Theorem 1 of the presentation paper](../cartan-relations/Presentation.md#1-two-degrees-determine-the-rest). We give the proof here using the new degrees in Lemma 2.

Write $Z(n)$ for the labeled relations $Z_{(n-1)\mathbf 1}$ of Section 2. For $n\ge a+2$, put $\mathbf e=(n-1)\mathbf 1-\mathbf r$. The reversed list of its degrees dominates $1,2,\ldots,a$ coordinatewise. Thus $P_{\mathbf e}=W P_{\mathbf e-\mathbf 1}$, and (5) gives
$$
                Z(n)=P_{\mathbf e}Z_{\mathbf r}=W Z(n-1).
$$
A relation $\sum_i w_i\otimes p_i$ multiplied on coefficients by $w\in W$ is the image of $\sum_i(w\wedge w_i)\otimes p_i$ under the map sending $(x\wedge y)\otimes p$ to $y\otimes xp-x\otimes yp$. The term with first factor $w$ vanishes by the relation. Averaging over donors now shows that every relation in $W\otimes X_{n-1}$ is a sum of such elementary interchanges with coefficients in $X_{n-2}$. Multiplication onto $X_n$ is surjective for $n\ge a+1$ by (2) and averaging.

For $d\ge2$, split off one multiplier in a relation in $Y_d\otimes G$. After multiplying the others into $X_{a+d-1}$ we have a sum of elementary interchanges as above. Lift their coefficients through $Y_{d-2}\otimes G\to X_{a+d-2}$ and subtract the lifted interchanges. They vanish after the first two multipliers are symmetrized. The remainder is a sum of single multipliers tensored with relations at $d-1$. This proves (9) by induction from $d=1$. Taking orthogonal complements proves (7). Subtraction in the common domain gives (8).

## 4. Using only the part missed by the square

For clarity, (8) is an exact reformulation. A smaller sufficient test is injectivity of the letter exchange on the polynomial relations among square equations. We give the precise multiplicity identity. Write $\phi:Y\to X$ for the map induced by the identity of $W$ and let $I=\ker\phi$, $D=X/\phi(Y)$ as a graded module. Set $K=I_a$. The map $\phi_a$ is the compression of transposing the square tensor array and is self-adjoint. Thus $D_a$ identifies with $K$ as in the [square argument](../square-correction/Correction.md#2-why-one-multiplication-suffices).

Use unitary invariant metrics, so orthogonal complements and adjoints respect the unitary group and hence its complexification. For any submodule $U\subseteq K$, put $H=K\ominus U$. The adjoint of $Y_d\otimes X_a\to X_{a+d}$ identifies
$$
        D_{a+d}/Y_d H\ \simeq\
                 \ker C_d\cap(Y_d\otimes U).                         \tag{10}
$$
Indeed (9) identifies the full adjoint image with $\ker C_d$. Killing $\phi(Y_{a+d})$ is exactly killing the products with $\phi(Y_a)=K^\perp$, since $Y_dY_a=Y_{a+d}$. Killing the additional products with $H$ imposes the indicated support.

In particular let $N_d=\ker(Y_d\otimes K\to I_{a+d})$ for ordinary polynomial multiplication, and write $[M]_\lambda$ for a multiplicity. Then
$$
 \begin{aligned}
  [Y_{a+d}]_\lambda-[X_{a+d}]_\lambda
       ={}&[I_{a+d}/Y_d K]_\lambda\\
          &+[\operatorname{im}(C_d|_{Y_d\otimes K})]_\lambda
                 -[N_d]_\lambda .
 \end{aligned}                                                       \tag{11}
$$
To see this, cancel the common image and apply (10) with $U=K$. The two remaining rank calculations have domain $Y_d\otimes K$.

**A necessary witness.** If a type $\lambda$ fails the ordinary comparison, then for every equivariant automorphism $T$ of $Y_d\otimes K$,
$$
       [N_d\cap T(\ker C_d\cap(Y_d\otimes K))]_\lambda
                    >[I_{a+d}/Y_d K]_\lambda.                         \tag{12}
$$
This follows by the dimension inequality for intersection, using (11). More precisely, the intersection has multiplicity at least the unused ideal multiplicity plus the amount of the failure. With $T=1$, an element here is a polynomial relation passing the single exchange, with all its $G$ coefficients in the square kernel. Merely finding one relation of this kind does not imply a failure.

**Testing the common flag.** Equation (10) also removes the next slot space from the [successive correction test](../successive-corrections/Successive.md#3-a-common-flag-for-every-correction). At an equal remainder $U$ take equivariant $B:G\to U$ killing $H$. Let $J=\ker(W\otimes Y_a\to Y_{a+1})$. The allowed corrections $B|_U$ are exactly those obtained by solving
$$
             (1\otimes B)J\ \subseteq\
                          \operatorname{im}\big((\mathcal E|_{W\otimes U})^*\big) .
                                                                         \tag{13}
$$
Indeed the right side is orthogonal in $W\otimes U$ to the kernel in (10) with $d=1$. This is precisely exchange modulo $W H$ in $D$. At an ordinary failure, on some nonzero $U$ all these restrictions must be strictly upper triangular in one basis on each multiplicity space. This last implication uses the common flag theorem in the linked draft. The new input is the explicit right hand side of (13).

**Corollary 4.** For every subspace $U\subseteq K$ of dimension at most $d+2$, the restriction of $C_d$ to $Y_d\otimes U$ is injective. More generally, every nonzero $f\in\ker C_d\cap(Y_d\otimes K)$ has matrix rank at least $j+3$ in each splitting
$$
              Y_j \otimes (Y_{d-j}\otimes K),\qquad 1\le j\le d.    \tag{13a}
$$
Here the rank measures ordinary vector space dimension, with no invariance requirement on $U$.

**Proof.** In degree one put $P=\ker\mathcal E\cap(W\otimes K)$. By (10) and the [rank-four bound](../tangent-transfer/Tangent.md#6-iteration-and-the-ordinary-comparison), every nonzero element of $P$ has rank at least four. Indeed the adjoint of the first multiplication gives precisely the transfer of the orthogonal complement of the canonical image in $X_{a+1}$. This is the kernel used in that bound.

Here is the general argument with four replaced by any $r\ge2$. Every contraction of $f$ by $d-1$ multiplier arguments lies in $P$. Let $L\subseteq K$ be the span of the coefficients of these contractions, of dimension $k$. This is the rank for $j=d$, and $k\ge r$. Project $L$ onto a quotient $L'$ by any $r-2$ directions. All nonzero contractions still have rank at least two, since projection costs at most $r-2$ in rank. In particular the projected tensor is nonzero.

Let $P'\subset W\otimes L'$ be the span of the projected contractions. Form the graded module over $S(W^\vee)$ with generators $(L')^\vee$ and linear relations $(P')^\perp$. Every hyperplane in $W^\vee$ generates the next degree from the generators, since failure would give a rank-one tensor in $P'$. By [the generator bound, Lemma 1](../cartan-relations/Cartan.md#2-omitting-generators), this module vanishes from degree $\dim L'$ on. The projected tensor belongs to the dual of its degree $d$ since each contraction annihilates the relations. Thus $d<k-r+2$, or $k\ge d+r-1$.

For any $j$ contract the other $d-j$ multipliers so the resulting tensor is nonzero. The same argument gives rank at least $j+r-1$ after contraction, hence also before it. This proves (13a).

At $T=1$ the intersection in (12) must therefore avoid all nonzero tensors of rank at most $d+2$ in the last splitting. For instance, on the highest vectors of type $\lambda$ in $N_d$, it suffices to exhibit a linear subspace consisting of tensors of rank at most $d+2$ and having codimension at most $[I_{a+d}/Y_d K]_\lambda$. Indeed such a subspace would meet the required intersection nontrivially. This is a sufficient test for the ordinary comparison on that type.

**An eight-dimensional subspace at the singular square.** Take four letters $x,y,z,w$ and $a=5$. Let $F$ be the highest vector of type $(14,7,2,2)$ in $K$ constructed by the [square calculation](../tangent-transfer/square.py). Put $F_s=(y\partial_x)^s F$, with the operator summed over all donors. For $U$ spanned by $F_0,\ldots,F_7$, the map $\mathcal E$ is injective on the $448$-dimensional space $W\otimes U$. Consequently $C_d$ is injective on $Y_d\otimes U$ for every $d\ge1$ by separating one multiplier.

To verify this, $x\partial_y F_s=s(8-s)F_{s-1}$ for $s>0$, and the two other simple raises kill all $F_s$ since they commute with $y\partial_x$. Thus $U$ is stable under upper triangular matrices and has dimension eight. A nonzero kernel contains a highest weight vector by taking a lexicographically largest weight. The last two raises force its first factor to use only $x,y$. The first raise then gives precisely six possible lines, spanned by
$$
       \sum_{i=0}^j (-1)^i\binom ji\frac{(7-j+i)!}{(7-j)!}
                x^{5-i}y^i\otimes F_{j-i},\qquad 0\le j\le5 .
$$
Indeed consecutive coefficients obey $(i+1)c_{i+1}=-(j-i)(8-j+i)c_i$. For $j>5$ the right endpoint forces zero. The [integer calculation](singular.py) finds a nonzero exchange coordinate for every line with the same reserved exponents throughout. The [values](singular.txt) include the scaling of the inverse transfers. This test allows cancellation along one string of the square kernel. It leaves combinations involving other directions undecided.

## 5. What the gradient equations can detect

There is a different test using one possible inverse for each transfer. We determine its behavior at the smallest degrees used by Lemma 2. Write $c_i=t_i+1$. For $g$ as in (2) seek polynomials $f_i$ of degree $a-1$ in $u$ and donor degrees $\mathbf t+\epsilon_i$ such that
$$
       E_i f_i=g\quad(1\le i\le a),\qquad
                        \partial_u g=\sum_i \partial_{v_i} f_i .       \tag{14}
$$
These are vector gradients in the last equation. Any $g=D_{\mathbf t}F$ satisfies (14) by taking $f_i=\prod_{j\ne i}E_j F$ and using the product rule. The [earlier gradient test](../pair-equations/Pairs.md#31-what-the-test-means-on-arbitrary-inputs) asked about the converse for equal donor degrees. For the unequal degrees below the $f_i$ need not be unique.

**Proposition 5.** For $a=2,3$ and all tuples satisfying (1), (14) characterizes the image in (2). For every $a\ge4$ this converse fails in two letters at
$$
                (c_1,\ldots,c_a)=(2,2,3,4,\ldots,a).
$$
These counterexamples concern labeled unequal degrees. The converse at equal degrees $c_i=a$ or $a+1$ for general $a$ is unresolved here.

**Reduction for the positive assertion.** Suppose the converse holds at $\mathbf r=(1,1,2,\ldots,a-1)$. Apply arbitrary constant coefficient derivatives of donor degrees $\mathbf t-\mathbf r$ to (14). They commute with every $E_i$ and every gradient, so all the resulting polynomials satisfy (14) at $\mathbf r$. By hypothesis they are in the image there. Pairing with $Z_{\mathbf r}$ and using adjunction for derivatives shows that $g$ annihilates $P_{\mathbf t-\mathbf r} Z_{\mathbf r}$. Apply Lemma 2.

Here is a finite rational proof for the two starting degrees. The local solution space means the projection onto $g$ of the simultaneous kernel in all variables $g,f_i$. If its quotient by the transfer image were nonzero, some such quotient would be nonzero in $a+1$ letters. Indeed the ambient tensor product of $a+1$ symmetric powers has partitions of length at most $a+1$ by Pieri. Choose a highest representative in an invariant complement of the image and restrict to the first $a+1$ letters. The equations restrict with it. A lift on the smaller alphabet would also be a lift on the original alphabet. A nonzero quotient in $a+1$ letters has a nonzero balanced weight. Starting from any weight with two entries differing by at least two, transfer one occurrence from the larger to the smaller. The commutator in Section 1, now on the letters of the polynomial representation, gives injectivity at that weight. Iterate and permute coordinates.

In the table, $n$ counts coefficients of $g$. Let $r_0$ be the rank of the coefficient matrix of (14) on all $f_i$ and $r_1$ its rank after including $g$. The space of possible $g$ has dimension $n+r_0-r_1$.
$$
 \begin{array}{c|c|r|r|r|r|r}
   a&\text{weight}&n&r_0&r_1& n+r_0-r_1&\dim\operatorname{im} D_{\mathbf r}\\ \hline
   2&(2,1,1)&7&14&17&4&4\\
   3&(2,2,2,1)&87&327&363&51&51
 \end{array}
$$
All dimensions in the last column refer to the indicated weight. The [rational elimination](three.py) uses monomials with the prescribed slot degrees and total weight. In a column for $f_i$, moving a letter to $u$ gives the corresponding exponent in row $i$, and deleting the letter gives the same exponent in its gradient row. For $g$ the entries are the negatives of the identity and the receiver derivative. The last column counts the input monomials using injectivity of (2). Equality proves the positive assertion.

**A four-donor example.** Use binary coordinates $(x_i,y_i)$ with index zero for $u$. Within a fixed multidegree, denote by $[e]$ the monomial with $y$ exponents $e$ and complementary $x$ exponents. For the marked degrees $(4,1,1,2,3)$ take
$$
      g=12[0,0,1,2,0]-24[0,1,1,1,0]+36[1,1,1,0,0].
$$
The [integer preimages](gradient.txt) give (14) for this $g$. For a polynomial $h$ denote its coefficient of $[e]$ by $h_e$. Write the five indices consecutively. The functional
$$
        h\longmapsto 6 h_{30000}-h_{00111}-h_{01011}
                                 -2 h_{01101}-3 h_{01110}             \tag{15}
$$
takes value $72$ on $g$ and vanishes on every simultaneous transfer. To see the latter, only input monomials with three $y$ letters can contribute. If two are in the same donor, neither three extracted $y$ letters nor three distinct residual $y$ letters are possible. Otherwise let $i$ be the donor without a $y$ letter. The coefficient with all three extracted is $c_i$. The coefficient with none extracted is $c_i\prod_{j\ne i}(c_j-1)$. The corresponding negative weight in (15) is $-6/\prod_{j\ne i}(c_j-1)$, so the terms cancel. The [calculation](gradient.py) verifies both the equations and the annihilation by integer substitution after rational elimination.

**Extension to every larger number of donors.** Given a counterexample with $a$ donors, append a donor $v$ of degree $a+1$, take a nonzero form $p(v)$ of that degree and put $E=u\cdot\partial_v$. Replace $g$ by $E(p g)$, each old $f_i$ by $E(p f_i)$ and take $p g$ as the new preimage. The product rule verifies (14). The new $E$ acts from degrees $(a,a+1)$ and is injective. A simultaneous lift would give $p g$ as the old transfer with $v$ as a spectator. Taking a nonzero coefficient of $p$ would lift $g$, a contradiction.

## 6. The open step

The single exchange characterizes actual lifts with no gradient hypothesis. In (8) it remains to compare the ranks of two explicit exchanges on every multiplicity space. Equivalently, (11) allows all the additional ideal equations to offset a shortfall on the square kernel. The [computed ranks](staircase.txt) include ordinary weight spaces at several gaps. They check the identifications and do not imply a general Schur multiplicity inequality. See the [review](REVIEW.md) for the exact scope.
