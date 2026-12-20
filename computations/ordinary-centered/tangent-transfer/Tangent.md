# Removing the tangent directions in Foulkes transfer

Research draft of 20 December 2026. Independent review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open.

## 1. A bound for the canonical kernel

Let $V$ be a complex vector space of dimension $h\ge2$, let $a\ge2$ and write $S^m=\operatorname{Sym}^m$. Use the polynomial model
$$
  W=S^a V^\vee,\qquad B_n=S^a(S^n V^\vee),\qquad
        C_n:B_n\longrightarrow S^n W.
$$
Thus the letter space here is $V^\vee$. The canonical map takes a polynomial $F$ of degree $a$ on $S^n V$ to its values $F(L_1\cdots L_n)$ on products of vectors. Put $K_n=\ker C_n$. For $\lambda\vdash ab$ write
$$
       p=ab-\lambda_1,\qquad t=p-\lambda_2.
$$
These count the boxes below the first and the second rows respectively. The ordinary conjecture asks whether each Schur multiplicity in $B_b$ is at most the corresponding multiplicity in $S^b W$ when $b\ge a$.

**Theorem 1.** If $b\ge a$ and $\lambda$ occurs in $K_b$, then
$$
              p\ge 2b-a+4,\qquad 2p+t\ge 6b-4a+10.                    \tag{1}
$$
Consequently the ordinary comparison holds, by the canonical map itself, whenever
$$
           p\le 2b-a+3\qquad\text{or}\qquad 2p+t\le 6b-4a+9.          \tag{2}
$$
There is no height condition. In dimension one the canonical map is an isomorphism.

The argument uses a fixed restriction of the transfer at every degree. It also gives an injection of the kernel into a smaller space built from the preceding kernel. The transfer gives the second inequality of (1) and misses the first by one box. Section 7 excludes that boundary for all orders at once by inverting a change of basis on four marked labels. The assertions concern the kernel of a particular map. A nonzero kernel does not settle the ordinary multiplicity comparison.

## 2. One multiplication

Write a vector in $B_n$ as a polynomial $F(v_1,\ldots,v_a)$, symmetric in the slots of degree $n$ each, using polarization. Extract a new variable $u$ by
$$
           \Delta F(u;v_1,\ldots,v_a)
                =\prod_{i=1}^a (u\cdot\partial_{v_i})F .
$$
The result belongs to $W\otimes B_{n-1}$. Up to a fixed nonzero scalar its value on $u$ and a degree-$(n-1)$ form $Q$ is $F(uQ)$. This follows by polarization on powers spanning $S^{n-1}V$. In particular
$$
                  \Delta K_n\subset W\otimes K_{n-1}.                \tag{3}
$$

Choose dual letters $x,y$ first in an ordered basis of $V^\vee$. Set
$$
      A_1=x^{a-1}V^\vee,\qquad
      A_*=A_1+x^{a-2}y V^\vee \ \subset W .
$$
The first space is the affine tangent space to the cone of pure powers at $x^a$. The second has dimension $2h-1$ and consists of the multiples of $x^{a-2}$ by quadrics in the ideal $(x,y)$. Say the transfer is supported in $A$ when it belongs to $A\otimes B_{n-1}$.

**Theorem 2.** The following two maps, obtained by projecting (3), are injective.
$$
\begin{aligned}
  K_n &\longrightarrow (W/A_1)\otimes K_{n-1} &&(n\ge a),\\
  K_n &\longrightarrow (W/A_*)\otimes K_{n-1} &&(n\ge a).
\end{aligned}                                                       \tag{4}
$$
More precisely, on the entire $B_n$ for $n\ge a$, the subspace with transfer supported in $A_1$ consists exactly of the symmetric tensors
$$
                  (x^n)^{a-1} Q,\qquad Q\in S^n V^\vee,             \tag{5}
$$
with the product taken in the outer symmetric power.

The second injection implies the first, but the full description (5) is essential to its proof. We first prove a statement about individual slot degrees. It avoids an assumption that directional derivatives in different slots can be inverted independently after projecting the transfer.

## 3. Removing one slot at high degree

Write $v_i=X_i e+w_i$ with $x(e)=1$ and $w_i\in U=\ker x$. Choose $e$ dual to $x$ in the given basis. Call the degree in $w_i$ the transverse degree at slot $i$. Use divided powers of $X_i$, so the term of transverse multidegree $\mathbf d$ is
$$
            f_{\mathbf d}(w_1,\ldots,w_a)
                         \prod_i\frac{X_i^{n-d_i}}{(n-d_i)!}.
$$
Let $f=\sum_{\mathbf d} f_{\mathbf d}$. Pair this polynomial with the algebra of constant coefficient differential operators on the $w_i$ by applying an operator at zero. Write $\ell$ for the resulting functional. It is zero on any monomial of degree above $n$ in a slot. For $z\in U$ denote the directional derivative in slot $i$ by $z_i$. Put
$$
             E_k(z)=\sum_{|S|=k}\prod_{i\in S} z_i,\qquad
             E_k^{(i)}(z)=\sum_{\substack{|S|=k\\i\notin S}}
                                                     \prod_{j\in S} z_j.
$$
Set both operators to $1$ at index zero.

At $u=s e+z$ the coefficient of $s^{a-k}$ in the transfer, after the corresponding divided powers are removed, is $E_k(z)f$ with all terms of individual degree above $n-1$ deleted. Indeed an $X_i$ derivative lowers its divided power with coefficient one and kills it at exponent zero. A transverse derivative leaves the divided power alone. In particular, for $0\le r<a$, support in $x^{a-r}S^r V^\vee$ is equivalent to
$$
                \ell(E_j(z)H)=0\quad(j>r)                            \tag{6}
$$
for all $z$ and every operator $H$ of degree at most $n-1$ in each slot.

**Lemma 3.** Suppose $n\ge a$ and (6) holds. Fix any coefficient of transverse degree $m\ge a$ in slot $i$, leaving a polynomial on the other $a-1$ slots. For $r\ge1$ the transfer on those slots has transverse degree at most $r-1$. For $r=0$ the coefficient is zero.

**Proof.** For $r\le k\le a-1$, cancel the terms of indices zero through $k$ in the elementary recurrence to obtain
$$
         (-z_i)^{a-k} E_k^{(i)}(z)
                    =-\sum_{j=k+1}^a(-z_i)^{a-j} E_j(z).             \tag{7}
$$
Indeed $E_j=E_j^{(i)}+z_i E_{j-1}^{(i)}$ and $E_a^{(i)}=0$. Let $H$ use the other slots only, with individual degrees at most $n-1$. Multiply (7) by an arbitrary operator of degree $m-a+k$ in slot $i$ and by $H$. On the right the coefficient multiplying $E_j$ has degree $m+k-j\le n-1$ there, so (6) kills it.

We must separate the common direction $z$ in the two factors on the left. With $v,z\in U$ let
$$
                  P(v,z)=\ell(v_i^m E_k^{(i)}(z)H).
$$
The preceding vanishing says $(z\cdot\partial_v)^{a-k}P=0$. This operator is injective on bidegree $(m,k)$ for $m\ge a$. To see it, put $D=z\cdot\partial_v$, $D^*=v\cdot\partial_z$, with factorial norms. The commutator gives
$$
             \|DG\|^2-\|D^*G\|^2=(\deg_v G-\deg_z G)\|G\|^2 .
$$
In a string starting at a vector of degree difference $q\ge0$ killed by $D^*$, the successive powers of $D$ have nonzero norms through power $q$. Indeed $D^*D^j$ on the initial vector gives $j(q-j+1)D^{j-1}$. These strings span by successively taking orthogonal complements of invariant strings. Starting anywhere at degree difference $m-k\ge0$ leaves at least $m-k$ further steps. Since $a-k\le m-k$, we obtain $P=0$.

Polarize in $v$ to obtain (6) on the remaining slots for all $k\ge r$. If $r=0$ this says their entire transfer is zero. That transfer is injective since each of the $a-1$ donors starts at degree $n$ and the receiver has degree at most $a-2$ before each step. This proves the lemma.

For $r=0$ one must also include $k=0$ in (7). Its right side starts at $j=1$, still within (6). The power of the two-variable transfer in the proof may pass the middle of a string. Single-step injectivity up to that middle would not suffice.

## 4. The tangent space

Call a slot active in a monomial if its transverse degree is positive. We recall the following elementary generation fact. The invariant differential operators for slot permutations are generated by the coefficients of $E_j(z)$, $1\le j\le a$. Newton identities first give the sums $\sum_i z_i^k$ for all positive $k$. Polarizing gives the sums over slots of any nonconstant single-slot monomial. Products of such sums give sums over distinct indices after subtracting terms with coincident indices, by induction on the number of indices. These last sums span the invariants. In particular an invariant functional is determined by its values on the indicated products, by averaging.

If (6) holds at $r=0$, Lemma 3 leaves only terms of individual degree at most $a-1\le n-1$. Hence the restriction on $H$ can be dropped, since all other tests already vanish by degree. Invariance and generation show that $f$ is constant. This includes the same statement for a single slot, where it follows immediately from the derivative in that slot.

Suppose next that $r=1$. Lemma 3 and the result at $r=0$ on one fewer slot show that every monomial with any transverse degree at least $a$ has only one active slot. Remove the sum of these terms. They are killed by every $E_j(z)$ for $j\ge2$, so the remainder still satisfies (6), and its individual degrees allow us again to remove the restriction on $H$.

An invariant functional killing the ideal of all coefficients of $E_j$ for $j\ge2$ is a sum of functionals supported on one active slot or fewer. Indeed its values on products of coefficients of $E_1$ prescribe a single-slot functional, since restriction to one slot sends $E_1(z)$ to $z$ there. Average that single-slot functional over the slots. The result agrees on all invariant operators, hence everywhere. This argument can be made separately in each total degree. Restoring the divided powers proves (5), including the converse by direct differentiation.

A nonzero tensor in (5) cannot lie in $K_n$. Its value at a product $L_1\cdots L_n$ is
$$
                   \left(\prod_j x(L_j)\right)^{a-1}
                                         Q(L_1\cdots L_n).
$$
The second factor is nonzero as a polynomial if $Q$ is nonzero, by taking all $L_j$ equal. This proves the first map of (4).

## 5. Removing a second family of directions

Assume $n\ge a$. Suppose a nonzero $F\in K_n$ has transfer supported in $A_*$. We can choose such an $F$ highest for the letter order beginning with $x,y$. Indeed this kernel is stable under the upper triangular group acting on the dual letters. The lexicographically largest weight present is killed by every simple raise and hence by every raise.

**Two letters and one variation.** In every term of $F$ there are at least two occurrences of letters other than $x,y$. To verify this, take the two-dimensional plane in $V$ dual to the first two letters. All binary forms split, so the part of degree zero outside the plane is zero. At a binary form $T=L_1\cdots L_n$ with distinct projective factors, vary one factor by a vector $z$ outside the plane. The derivative of $F$ at $T$ kills $z(T/L_i)$ for every $i$. The $n$ quotients $T/L_i$ form a basis of binary forms of degree $n-1$, by evaluating at the zeros of the individual factors. Density and polarization prove vanishing in outside degree one too. This argument applies to the polynomial on $S^n V$ and hence also to its symmetric slot tensor.

**Removing high coefficients.** For $a=2$ one has $K_n=0$ for $n\ge2$. Indeed a highest weight in $S^2(S^n V^\vee)$ has at most two rows by Pieri, and any such highest vector uses only the first two letters. Assume $a\ge3$.

We show that every transverse degree is strictly less than $a$. Suppose that the largest transverse degree at slot $i$ is $m\ge a$. Dehomogenize by putting $X_j=1$ in all slots, using ordinary coefficients here. The highest equations raising transverse letters to $x$ become invariance under simultaneous translation of the $w_j$. The top degree $m$ at slot $i$ therefore has coefficients invariant under simultaneous translation of the remaining slots. A derivative at slot $i$ would require an absent degree $m+1$.

Apply Lemma 3 with $r=2$, followed by (5) on $a-1$ slots. Each coefficient just considered has at most one other active slot in every monomial. Passing between ordinary and divided coefficients changes none of those supports. By slot symmetry its dehomogenization has the form
$$
                       c+\sum_{j\ne i} g(w_j),\qquad g(0)=0.           \tag{8}
$$
Translation invariance forces $g=0$, by setting all the remaining slots equal. Finally the constant term here must vanish as well. The restriction of $F$ to the plane spanned by $e$ and any $w\in U$ vanishes identically by binary splitting and polarization. Put $v_i=e+w$ and all other slots equal to $e$ to kill the entire single-slot polynomial. This contradicts the choice of $m$. The argument up to this point used only support in $x^{a-2}S^2 V^\vee$.

**The remaining degrees.** Now all individual degrees are at most $n-1$, so the differential equations from support in $A_*$ are unrestricted. Write $S(z)=E_1(z)$ and let $T(v,w)$ be the symmetric polarization of $E_2(z)$, normalized by $T(z,z)=E_2(z)$. The functional $\ell$ kills the ideal of all coefficients of $E_j$ for $j\ge3$ and all $T(v,w)$ with $v,w$ in $U_0=U\cap\ker y$. By the generation argument it suffices to evaluate $\ell$ on products of single sums and quadratics.

Here we use the highest equations raising transverse letters to $x$. Write $\mathcal E_i$ for the Euler operator in slot $i$ on the differential symbols. The adjoint of the raise in direction $z$ on the divided coefficients is
$$
                  H\longmapsto nS(z)H-\sum_i z_i\mathcal E_i H .
$$
Indeed multiplication by $X_i$ after a transverse derivative contributes $n-d_i$ when the tested monomial has degree $d_i$ in that slot. Thus $\ell$ kills the displayed expression for every $H$. On a product $P$ of $q$ elementary factors this gives
$$
   0=(n-q)\ell(S(z)P)+
           \sum_{\text{single factors } S(v)}
                    2\ell\big(T(z,v)P_{\widehat v}\big),            \tag{9}
$$
when the factors are all single or quadratic. Here $P_{\widehat v}$ omits the designated occurrence. In fact $S(z)$ times one factor minus the Euler contribution from that factor inserts $z$ in a fresh slot. It gives twice $T(z,v)$ for a single sum and a polarized cubic for a quadratic, the latter already killed.

Induct on the number of quadratics in the product. With none the result follows by binary vanishing, since the powers $S(z)^m$ use a single transverse direction and span by polarization. Suppose now the product has $j\ge1$ quadratic factors. Apply (9) with $j-1$ quadratics, so the first term vanishes. Choose $u_0\in U$ dual to $y$ and take all single sums in the basis consisting of $u_0$ and a basis of $U_0$.

* For $z\in U_0$ the only contributions come from $S(u_0)$. Adjoin one such factor to an arbitrary product with $j-1$ quadratics. All contributing terms give the same value with $T(z,u_0)$ inserted. Hence every product with $j$ quadratics containing that mixed quadratic is killed.
* Now use $z=u_0$ in the same test. Terms from $S(v)$ with $v\in U_0$ have just been eliminated. The remaining terms show the vanishing for a factor $T(u_0,u_0)$.

The other quadratics already belong to the annihilated ideal. This finishes the induction and proves Theorem 2.

## 6. Iteration and the ordinary comparison

First the rank consequence settles a question in [the earlier draft, Section 11](../strip-relations/Strips.md#11-what-would-a-defect-of-rank-two-look-like).

**Corollary 4.** For $n\ge a$ every nonzero member of $K_n$ has rank at least four under (3). Equivalently every subspace of the primal multiplier space $W^\vee$ of codimension at most three generates the next cokernel from the preceding one by multiplication.

**Proof.** A nonempty closed projective locus of rank at most three contains a highest line. Indeed take a weight vector by a diagonal limit and maximize its weight lexicographically in the locus. A nonzero raise would give a larger weight by a unipotent limit. The coefficient space in $W$ of a highest tensor is upper triangular invariant, so it is spanned by monomials closed under replacing letters by earlier ones. A monomial using at least three transverse letter occurrences forces at least four monomials by successive replacements by $x$. With two transverse letters, using any letter after $y$ forces at least four, including $x^a,x^{a-1}y,x^{a-1}z'$ and the monomial itself, with $z'$ the third letter. Hence the support lies in $A_*$. Apply (4). The dual assertion follows because a tensor of rank at most $s$ vanishes on a codimension-$s$ subspace of the first dual factor whenever such a subspace exists.

In particular the two polynomial identities together in [Proposition 9 of the preceding paper](../strip-relations/Strips.md#11-what-would-a-defect-of-rank-two-look-like) have no nonzero solution in their stated degree range. This does not decide the first identity alone.

**First estimates for Theorem 1.** On weights let $p$ count all occurrences outside $x$ and $t$ those outside $x,y$. We need a starting estimate for the whole weight space. Every weight of $K_m$ has
$$
                         p\ge m+2,\qquad t\ge2 .                    \tag{10}
$$
The second inequality was proved by the two-letter variation in Section 5. For the first, work on the chart of degree-$m$ forms with coefficient of $e^m$ equal to one. Write such a form as
$$
                  e^m+\sum_{j=1}^m e^{m-j} H_j,\qquad H_j\in S^j U .
$$
This restriction is injective by homogeneity. On products $\prod_{i=1}^m(e+w_i)$ the coordinates $H_j$ become the polarized elementary symmetric functions of the $m$ vectors. Give them weights $j$. In weight $p$ one can formally add the missing elementary generators through $p$ and pass by Newton identities to power sums of weights one through $p$. The substitution has invertible triangular linear part in each new weight and is a polynomial change of variables. Polarize the $p$ occurrences in $U$ using distinct labels.

Products of polarized power sums correspond to set partitions of these labels. Change to sums in which distinct blocks must use different slots. The change is triangular with diagonal one by grouping coincident indices. On $m$ slots the sums with at most $m$ blocks are independent by disjoint monomial support and the rest vanish. For $p\le m$ this gives no kernel. At $p=m+1$ only the all-singleton partition can be lost. Its sum is fully symmetric in the labels. Consequently a possible kernel at that weight lies in the single symmetric letter type $S^{m+1}U^\vee$. This can also be seen by tensoring the labeled calculation with $(U^\vee)^{\otimes p}$ and taking permutation invariants, exact in characteristic zero. That type would contain a nonzero vector using only the second coordinate, contrary to binary vanishing. This proves (10).

Apply (10) at $m=a-1$. In $W/A_*$ each monomial either has at least three transverse letters or has two letters both outside $x,y$. Thus it contributes at least two to $p$ and six to $2p+t$. The quotient is a diagonal-torus representation, which is all that is needed here. Iterating the injections (4) gives
$$
   p\ge (a+1)+2(b-a+1),\qquad
   2p+t\ge (2a+4)+6(b-a+1).
$$
This gives the second inequality of (1) and the preliminary bound $p\ge 2b-a+3$. To improve it by one, it suffices to do so at the square and then to use (4) repeatedly.

**A form keeping the multiplicities.** Since the successive extracted positions are symmetric, the composite embeds $K_b$ into
$$
        S^{b-a+1}(W/A_*)\otimes K_{a-1}.                \tag{11}
$$
These are modules for the upper triangular group. Taking highest vectors gives a bound at each weight. Comparing only the total weights as above forgets the other restrictions in (11).

One can also stop at $K_a$. For instance, if all square kernel types have at least $c$ boxes below their first row, then every kernel type at $b$ has at least $c+2(b-a)$. All weights of a polynomial irreducible satisfy the lower bound given by its highest weight, by dominance. Thus a better square estimate propagates without computing further maps.

## 7. Four marked labels at the square

**Proposition 5.** At $b=a$ every kernel type has $p\ge a+4$.

Assume $p=a+3$, the first possibility by Section 6. The bound on $2p+t$ gives $t\ge4$. We may take $a\ge3$ by the binary argument for $a=2$. We shall prove that a highest vector $F\in K_a$ with this weight must be zero. Use its functional $\ell$ from Section 3. For directional labels indexed by a set $B$, let $E_B$ denote the sum over all assignments of the labels to distinct slots. Thus on a common direction $z$ this is $|B|! E_{|B|}(z)$. Write $E_\pi$ for the product over the blocks of a set partition $\pi$ of the $p$ labels.

**Only one profile is possible.** Every product with at most $a$ blocks has zero value under $\ell$. In fact the polynomial of the full canonical transfer, up to a common scalar, is
$$
             \ell\left(\prod_{j=1}^a
                  \Big(1+\sum_{k=1}^a E_k(z^{(j)})\Big)\right).
$$
One uses the directions $e+z^{(j)}$ in the successive extractions and the divided powers from Section 3. This identity follows also by taking all $a$ derivatives in each slot before evaluation at zero. Taking separate degrees and polarizing proves the assertion.

A profile with $L\ge a+1$ blocks has at least $2L-p\ge a-1$ singletons. The evaluations on that profile form a highest tensor for the transverse letters of type $(\lambda_2,\lambda_3,\ldots)$, since the divided powers commute with the transverse letter action. The singleton positions are symmetric. By Pieri a nonzero tensor therefore requires $\lambda_2$ at least the number of singletons. Since $t\ge4$, we have $\lambda_2\le a-1$. Equality is forced throughout. Put $c=a-1$. The only remaining products have $c$ singletons and two pairs, with $p=c+4$.

Use $y$ as the label for the direction dual to the second letter, and use four more labeled directions $1,2,3,4$ in $U_0$. Denote the possible values by
$$
                  H_{12|34}=\ell(E_y^c E_{12} E_{34})
$$
and the other two pairings. Here $E_y$ is a singleton, and the subscripts on $E_{12}$ are labels, not slot indices. It suffices to prove that these three values are zero for all choices of the directions.

Indeed the weight requires exactly $c$ copies of $y$ and four outside letters. If $r$ outside labels are singletons then $r$ places in the pairs carry $y$. The value is
$$
       \frac{(-1)^r}{(c)_r}
       \sum_{\sigma} H_{\text{pairing after replacement by }\sigma},
             \qquad (c)_r=c(c-1)\cdots(c-r+1),                       \tag{12}
$$
where $\sigma$ ranges over bijections from those singleton labels to those places. For the proof change one outside singleton to $y$, then apply the derivation replacing $y$ by that outside direction. Its value is zero by the highest equation. The singleton terms give $c-r+1$ copies of the original value, and the other terms replace one of the $y$ entries of the pairs. Iteration proves (12), with labels kept distinct even for equal directions. This proves the required sufficiency by the generation and averaging argument of Section 4.

**A relation with too many slots.** For a block $B$ let $P_B$ be the sum in which all its labels use one slot. Let $M_\pi$ require the labels of each block to use one slot and different blocks to use distinct slots. For the partition $\pi_0$ made of $c$ singleton labels $y$ and the two marked pairs $12,34$ one has $M_{\pi_0}=0$, since it needs $a+1$ slots. We compute its value by the two changes of basis
$$
\begin{aligned}
 M_{\pi_0}
   &=\sum_{\tau\ge\pi_0}
           \prod_{B\in\tau}\left((-1)^{d_B-1}(d_B-1)!\ P_B\right),\\
 P_B&=\sum_{\eta\ \text{partition of }B}
       \frac{(-1)^{|B|-|\eta|}(|\eta|-1)!}{(|B|-1)!}\ E_\eta .
\end{aligned}                                                       \tag{13}
$$
In the first line the factor $P_B$ is inside the product, $d_B$ counts original blocks in $B$, and $\tau$ is a coarsening. The formula is inclusion and exclusion on coincidences. The coefficient is the sum of permutation signs on each coincidence block when grouped by cycles. The second line follows by taking the coefficient with each label used once in the logarithm of the elementary generating function. On one side a single-slot power sum has coefficient $(-1)^{|B|-1}(|B|-1)!$. On the other side each partition contributes $(-1)^{|\eta|-1}(|\eta|-1)!$.

Only final partitions $\pi$ with two pairs and the remaining labels single contribute. Every common coarsening $\tau$ of $\pi_0$ and $\pi$ contributes in (13), including coarsenings with very few blocks. A block of size $s$ containing $i$ original pairs and $j$ final pairs contributes
$$
                  (-1)^{s-i-1+j}
                    \frac{(s-i-1)!(s-j-1)!}{(s-1)!}.                \tag{14}
$$
The product of signs is $(-1)^{c+|\tau|}$. Use (12) on the final partition. Running the three possible original pairings gives three equations on the vector $H$ with these values as components. Permuting the four marked labels permutes these equations, so the matrix has constant diagonal and constant off-diagonal.

**The two eigenvalues.** Write $h_c=\sum_{i=1}^c 1/i$. The eigenvalues on the constant and sum-zero spaces, divided by $(-1)^c c!$, are respectively
$$
       -\frac{2c h_c-3c-2}{c(c-3)(c+2)}
                    \quad(c\ge4),\qquad
       -\frac{2(c h_c-1)}{c^2(c-1)}
                    \quad(c\ge2).                                  \tag{15}
$$
The first eigenvalue is needed only when $c\ge4$. Indeed in the tensor with $c$ singletons and two pairs, the singleton horizontal strip uses every column of the transverse shape. Its unique predecessor after removal is the diagram below the first transverse row. On the two pairs the constant part corresponds to symmetrizing all four positions, of type $(4)$. This requires width at least four. Equivalently, summing the three values symmetrizes the four directions and the corresponding tensor factors through $S^c U\otimes S^4 U$ on the differential symbols. All types there have first part at least four. For $c=2,3$ the sum is therefore zero. For $c\ge4$ the first numerator is positive since $2h_4>3+2/4$, and the second is positive throughout its range.

We give the full coefficient calculation below. The matrix is thus invertible on the possible values. This kills all $H$, and (12) kills the remaining evaluations. Generation of invariant operators now gives $F=0$. This proves Proposition 5. Iteration of (4) adds at least $2(b-a)$ to the square estimate, completing Theorem 1.

## 8. Computing the two coefficients

The only unbounded count in (14) is the number of $y$ labels untouched by both pairings. We sum these by an exponential generating function. Write $L=-\log(1-z)$ and
$$
        G_{u,i,j}(z)=\sum_{k\ge0}
          \frac{(u+k-i-1)!(u+k-j-1)!}{(u+k-1)!}\frac{z^k}{k!}.
$$
Here $u$ is the number of labels already in a nonempty block before adding $k$ untouched labels. Use symmetry to take $i\ge j$. Increasing $u$ by one differentiates $G$. At $u=i+1$ the functions for $j=0,1,2$ are respectively
$$
 \frac1{1-z},\qquad \frac{L-\mathbf 1_{i=2} z}{z^i},\qquad
                 \frac Lz-\frac{L-z}{z^2}.
$$
The second expression is used at $i=1,2$ and the third only at $i=2$. Each follows by expanding $L$. A block made solely from $k\ge1$ untouched labels contributes $-(k-1)!$ after the global sign $(-1)^c$ has been removed. A set of these blocks gives $\exp(-L)=1-z$.

For $r=0,\ldots,4$ define $B_r$ for each of the two eigenvalues by the following finite sum. Start with original pairs $12,34$ and $r$ additional named $y$ labels.

* Choose $r$ of the four original labels as final singletons. Pair the other original labels and all $r$ added labels in each of the three ways. For every bijection in (12) record whether the replacement pairing equals the original one.
* Give a replacement weight $1$ for the constant eigenvalue. For the sum-zero eigenvalue give it weight $1$ if equal and $-1/2$ otherwise. This works since the two other pairings occur with equal coefficients.
* Partition the $4+r$ labels in every way keeping both sets of pairs intact within blocks. Equivalently, partition the connected components of the graph of the two sets of edges. For each block multiply by $-G_{u,i,j}$ with its size and two edge counts. Sum over the choices above and multiply by $(-1)^r(1-z)/r!$.

There are at most four connected components. The factorial $r!$ comes from $\binom cr/(c)_r$ in (12). The remaining $c-r$ labels are the untouched ones. The normalized eigenvalue is therefore
$$
                   \sum_{r=0}^{\min(4,c)}
                        \frac{[z^{c-r}]B_r(z)}{(c)_r}.              \tag{16}
$$

For ease of verification the following table gives the result of the finite sum. In each row we display the coefficients $A,b_0,b_1,b_2,b_3,d$ of
$$
     \frac{A}{1-z}
       + L\sum_{j=0}^3\frac{b_j}{z^{r+j}}
       +d L^2\left(\frac{1}{z^{r+2}}-\frac{1}{z^{r+1}}\right)
$$
after dropping strictly negative Laurent powers with no logarithms. Those omitted terms cannot affect (16).
$$
\begin{array}{c|c|rrrrrr}
 &r&A&b_0&b_1&b_2&b_3&d\\ \hline
 \text{constant}&0&0&0&-3&9&-6&1\\
 &1&0&0&-28&96&-72&4\\
 &2&2&2&-152&540&-432&12\\
 &3&12&12&-480&1728&-1440&24\\
 &4&24&24&-696&2520&-2160&24\\ \hline
 \text{sum-zero}&0&0&0&0&0&0&1\\
 &1&0&0&-4&0&0&4\\
 &2&2&2&-8&0&0&6
\end{array}
$$
The two omitted sum-zero rows at $r=3,4$ vanish. As a check at $r=0$, for equal pairings the block products sum to $G_{2,1,1}^2-G_{4,2,2}$ and for either unequal pairing to $-G_{4,2,2}$. The sum-zero expression is $(1-z)G_{2,1,1}^2=(1-z)L^2/z^2$. For the other rows the same rule uses at most $\binom4r\,3\,r!$ choices before partitioning the components. The [exact calculation](boundary.py) expands every row.

Finally $[z^m]L^2=2h_{m-1}/m$ for $m\ge1$ by convolution. Thus the numerator in each summand of (16) is
$$
           A+\sum_{j=0}^3\frac{b_j}{c+j}
                 +2d\left(\frac{h_{c+1}}{c+2}-\frac{h_c}{c+1}\right).
$$
Substitution and $h_{c+1}=h_c+1/(c+1)$ give (15). The calculation of the second eigenvalue uses only $r\le2$ and so includes both small widths without extrapolation.

## 9. Arbitrarily many pairs

The diagonal term of the same inversion suffices for a general asymptotic statement.

**Theorem 6.** Fix $j\ge1$. For all sufficiently large $b$ depending only on $j$, uniformly in $a\le b$ and in dimension, the canonical map is injective on the types with
$$
          p=b+1+j,\qquad \lambda_2=b+1-j .                           \tag{17}
$$
More generally there is no kernel for $p+\lambda_2<2b+2$. On the equality line the possible kernel on each type has multiplicity at most one, and the rows below the second must be even.

**Proof.** Use the functional of Section 3 with $n=b$. As in Section 7, at least $b+1$ elementary factors are necessary, requiring at least $2b+2-p$ singleton factors. This gives the strict assertion. At equality one must have $c=\lambda_2$ singletons and $j=p-b-1$ pairs, with $c+j=b+1$. The case $j=0$ is binary. The evaluations on this single profile determine the functional. Their representation is contained in
$$
                S^c U^\vee\otimes S^j(S^2 U^\vee).
$$
Removing the horizontal strip of size $c$ must remove one box in every column, so the predecessor is unique. The symmetric power of quadrics has just the even-row diagrams, each once. For instance, a highest polynomial on symmetric matrices is determined by restriction to diagonal matrices, by triangular elimination on the open set of nonzero leading minors. A weight there must be even in every coordinate and admits at most one monomial. Products of leading minors realize the dominant even weights. This proves the multiplicity assertion.

Use $2j$ labeled outside directions. As in (12), all possible values follow from putting the $c$ second-coordinate labels at the singleton positions. Index those values by matchings of the other $2j$ labels. The relations $M_\pi=0$ use $b+1>a$ slots. Denote their matrix after replacement (12) by $N_{c,j}$, with no projection to either symmetry. We prove, for fixed $j$ as $c\to\infty$,
$$
       \frac{N_{c,j}}{(-1)^c c!}
           =\frac{(-1)^{j+1}j(\log c)^{j-1}}{c^2}\big(I+o(1)\big).   \tag{18}
$$
This is entrywise on a matrix of fixed size. It implies injectivity without a uniform estimate in $j$.

**Components of the two matchings.** Use the calculation in Section 8 with $2j$ labels instead of four. Keep each contribution in its actual column after replacement. There are $0\le r\le2j$ outside labels made singleton in the final matching. The union of the two matchings consists of cycles, including doubled edges, and exactly $r$ paths, since there are $2r$ vertices of degree one. Untouched singleton labels are still counted by the series variable $z$. The factorials and signs in (14) and (16) persist, with $i,j'$ now the edge counts of the two colors in a block.

If a block contains $q$ paths, its vertex count satisfies $u-i-j'=q$. The coefficient of $z^k$ in $G_{u,i,j'}$ is a rational function of $k$ with leading term $k^{q-1}$ at infinity. Indeed it is
$$
     \frac{\prod_{\ell=1}^{u-i-1}(k+\ell)}
                         {\prod_{\ell=u-j'}^{u-1}(k+\ell)} .
$$
After polynomial division the only poles are simple negative integers, giving Laurent polynomials times $L$ plus Laurent polynomials in the series. For $q=0$ this is the whole expression. For $q\ge1$ the polynomial part gives the leading pole $(q-1)!/(1-z)^q$ and possibly poles of smaller order at $1$.

For a fixed $m\ge1$ the coefficients of $L^m$ have leading term $m(\log k)^{m-1}/k$. For $m=1$ this is exact. In general write $g_{m,k}=[z^k]L^m$. Differentiation gives $k g_{m,k}=m\sum_{i<k}g_{m-1,i}$, proving the claim by induction and summation. Also
$$
       k(g_{m,k}-g_{m,k-1})=m g_{m-1,k-1}-g_{m,k-1},
$$
so the first difference has leading term $-m(\log k)^{m-1}/k^2$. Multiplying by $(1-z)^{-l}$ for $l\ge1$ gives coefficients $O(k^{l-1}(1+\log k)^m)$ by summation, also for $m=0$. Fixed Laurent shifts do not change these estimates.

**The leading terms.** For $r=0$ all components are cycles. The only way to have $j$ different blocks is to keep the original matching and leave every doubled edge separate. Its contribution is the coefficient of $z^c$ in
$$
                         (-1)^j(1-z)(L/z)^j .
$$
This gives the main term of (18). Every other term has at most $j-1$ logarithms before multiplication by $1-z$ and is smaller by the first difference estimate.

For $r\ge1$ a contribution is divided by $(c)_r$. Before multiplying by $1-z$ the total pole order in any term is at most $r$. Terms of order strictly smaller than $r$ are negligible by the coefficient bounds above. For example at order one the factor $1-z$ leaves only logarithms and Laurent shifts, and the hypotheses here give $r\ge2$ in this case. For total order $r$ every block containing a path has to contribute its leading pole. Logarithms then come only from blocks made of cycles alone.

* For $r=1$ there are at most $j-1$ cycles. The pole is cancelled by $1-z$, so the coefficient bound for a power of $L$ gives a lower order term after division by $c$. A Laurent polynomial without logarithms contributes zero eventually.
* For $r\ge2$ there are at most $j-\lceil r/2\rceil$ cycles, since at least $\lceil r/2\rceil$ original edges meet an endpoint absent from the final matching. With at most $j-2$ logarithms the contribution is already negligible. The only remaining possibility is $r=2$ with $j-1$ separate cycle blocks. The two paths may be separate or together. Their leading poles cancel, since the signed coefficients are $(-1)^2(0!)^2$ and $(-1)^1 1!$. This cancellation is for the same replacement and the same final column.

This proves (18) and the theorem. The estimate concerns the equality line. For $p+\lambda_2>2b+2$ several profiles can contribute and the argument does not compare them.

## 10. Scope and examples

At $a=10$, $b=30$ the first condition in (2) gives injectivity through $53$ boxes below the first row. For $\lambda=(242,41,17)$ the counts are $p=58$ and $t=17$. The second condition applies since $2p+t=133\le149$. This is an assertion about the whole isotypic component, whether or not a copy is present.

The two constructions also admit direct tests on nonzero spaces.

* For $(a,n)=(5,5)$ in four letters, the weight $(14,7,2,2)$ has dimension $659$ in $B_5$. Solving the raises leaves four highest vectors. The canonical map has rank three there, giving a line in the kernel, in agreement with [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3). The [direct calculation](square.py) extracts $28$ nonzero coefficient vectors on that line, all in different weights of $K_4$. Projection away from $A_1$ retains $24$ and projection away from $A_*$ retains $21$.
* With $j=3$ and $c=6$, the [matching calculation](matchings.py) on the $15$ pairings gives the matrix $N_{6,3}/6!$ with respective entries
$$
      \frac{35857}{162000},\qquad
      -\frac{30659}{486000},\qquad
      \frac{547}{27000}
$$
for equal matchings, one common edge, and none. Its rank is $15$. The sum of absolute values off the diagonal in a row exceeds the diagonal already from the six matchings with one common edge. This matrix is invertible even though it fails diagonal dominance.

Theorem 2 restricts the permissible directions at every extraction. Theorem 6 inverts the relations when a single profile remains and the number of pairs is fixed. Neither result controls the joint dependencies of all profiles for unrestricted $a,b,\lambda$. In particular, a failure of the canonical map would still leave the comparison of the two multiplicities open on the affected type.
