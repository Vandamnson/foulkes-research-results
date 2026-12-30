# The adjacent transfer at odd width

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Work over $\mathbb C$. Let $b=a+1$ be odd. For a letter space $V$, write symmetric tensors as polynomials on vectors $v_i\in V^*$. Put $E_{ij}=v_i\cdot\partial_{v_j}$ and
$$
 M=\operatorname{Av}_b\prod_{i=1}^a E_{bi}\colon
        \operatorname{Sym}^a(\operatorname{Sym}^b V)
             \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$

**Theorem (proposed).** The map $M$ is injective on every isotypic component indexed by a partition $\lambda$ of $ab$ with
$$
                              \lambda_{a-1}\ge17.
$$
The result allows $\lambda_a=0$. It concerns the averaged one-letter transfer. The [even-width example](../adjacent-kernel/Proof.md) shows why parity matters for this map.

Our starting point is the [two-full-column result](../four-slot-transfer/Four.md#1-statements) and the [one-receiver commutator](../fixed-centers/Proof.md#83-one-receiver). The commutator constrains the representation on unused slots. We extend that constraint across slots carrying a single omission. Two tests with cubic labels and a third test with a cubic and a linear label then exclude all remaining patterns. A key step in the small constant is to cancel the transfers whose donors are already specified.

## 1. Omission counts

Suppose there is a nonzero symmetric highest vector $F$ in the kernel on the stated type. By Pieri it has at most $a$ rows. The two-full-column result implies $\lambda_a\le1$. Put $N=\lambda_{a-1}$. We have $a\ge16$ and $b\ge17$, since $17\le N\le ab/(a-1)=a+2+2/(a-1)$ and $a$ is even. In particular $N\le b+1$.

Let $[i]$ be the signed maximal minor differential on the first $a-1$ letter rows omitting old slot $i$. Its sign lists $i$ first and then the other slots in order. A profile $d$ of order $K=\sum d_i$ gives
$$
                  H_d=\left(\prod_i[i]^{d_i}\right) F,\qquad
                  \deg_i H_d=b-K+d_i .
$$
Call $d$ viable if $H_d\ne0$. In a list of counts we write just the positive entries, using exponents for repetition. Its support size is $S=\#\{i:d_i>0\}$, and its excess is $e=K-S$. A slot is heavy when its entry is at least two, a singleton at one and vacant at zero. A viable profile remains viable after lowering entries or permuting positions.

Every viable profile has order at most $N$ and extends to one of order $N$. Indeed the result is highest in the first $a-1$ rows with last of those weights $N-K$, by determinant covariance. While this is positive the result belongs to the ideal of maximal minors on these rows, by the initial-minor description of highest vectors, treating the last row as coefficients. At least one adjoint maximal minor acts nontrivially by the factorial inner product. Iterate. In particular some profile of order $N$ is viable.

### 1.1. Binary tests

Use [the signed coefficient rule (15)](../fixed-centers/Proof.md#71-the-coefficient-rule) in rank one at gap one. We recall its exact specialization. A binary bracket polynomial $P$ of order $K$ is a linear combination of products of $K$ factors
$$
                    [i,j]=z_i x_j-x_i z_j
$$
on the output labels, of fixed separate degrees $e_i$. As a differential the bracket is the signed complementary minor on the first $a-1$ rows of the output. Choose the receiver $u$. There we use all $e_u$ occurrences as color $z$. At each old label $i$ take either zero or one color, calling the latter a mark. The other occurrences give an old exponent $d_i$, the power of $x_i$. Take the coefficient of this monomial in $P$. The associated term of $bP(\partial)MF$ is that coefficient times
$$
           \epsilon(u)^K(-1)^{K-e_u}
                 \left(\prod_{i\ne u\ \mathrm{unmarked}} E_{ui}\right) H_d ,
$$
with the old labels in their induced order and $\epsilon(u)$ the sign of listing $u$ first. Thus the sum over all such patterns vanishes. With $D=b-K$ there are $D-1+e_u$ donors. We say the receiver is full, allowing also slots of degree zero.

If a reference pattern with receiver $v$ is relabeled by $\pi$ taking $v$ to $u$, the relative sign on the relabeled vector is
$$
                    (\operatorname{sgn}\pi)^K(-1)^{e_v-e_u}.               \tag{1}
$$
Indeed the induced permutation between old lists has sign $\epsilon(u)\epsilon(v)\operatorname{sgn}\pi$. The polynomial coefficients themselves are kept separate.

Use the factorial norm on monomials. For a vector $G$ of fixed separate degrees,
$$
            \|E_{ij}G\|^2-\|E_{ji}G\|^2
                           =(\deg_j G-\deg_i G)\|G\|^2 .
$$
This follows by adjunction and the commutator. We call a transfer strict when the donor has higher degree than the receiver before it acts. It is then injective.

### 1.2. Polarization

For a quadratic slot write $(A,B,C)=(x^2,zx,z^2)$ on pure powers. Use
$$
 Q(i,j)=A z_i z_j-B(z_i x_j+x_i z_j)+C x_i x_j,\qquad \delta=B^2-AC .
$$
Polarize homogeneous degree $n$ in $(A,B,C)$ into $n$ distinct quadratic slots, with the convention of recovering the polynomial on equal inputs. These are binary tests since $Q(i,j)$ is a product of two brackets against the probe, and $\delta$ polarizes to a scalar times a squared bracket. A power of $A,B,C$ counts slots with zero, one, two marks respectively. A scalar coefficient before polarization is the **sum** over those placements, equally divided among them. A quadratic slot with two marks must be the receiver.

## 2. What a forced cubic implies

Suppose an order-$K$ test forces one cubic receiver $u$ and three private labels, each linear, marked and hence of old degree zero. Terms already known to vanish may be ignored. Take the transfers from the remaining occupied labels first. Write $G$ for the sum so obtained, with coefficients, of degree $h$ at $u$. Assume it stays the same up to a common nonzero factor when the three private labels are reassigned among the vacant positions. In all applications this follows from the displayed monomials, since each private label supplies its entire degree as a mark.

The vacant set $Z$ consists of these private labels and all unused positions. Each has degree $D=b-K$ in $G$, and $G$ transforms on $Z$ by $\operatorname{sgn}^K$ since every old determinant uses every such label. Suppose $h\le D$. For all $J\subset Z$ of size $D+2-h$, where $|Z|=D+5-h$, we have
$$
                           \prod_{j\in J} E_{uj}G=0.
$$
We claim
$$
                      E_{xy}E_{xz}G=0
           \quad (x,y,z\in Z,\quad x\ne y,\ x\ne z).                    \tag{A}
$$
We allow $y=z$.

Here are details of the commutator, including the parity check. After any $D+1-h$ transfers, the degree at $u$ is $D+1$ and all transfers to $u$ from the remaining four labels kill the result. On these five slots all its types have first part at most $D+1$. In each irreducible the common kernel of transfers into $u$ has the top $u$ degree, as seen by taking highest vectors for the other four slots with $u$ ordered first. Hence the double transfer in (A) on remaining labels kills this intermediate result by degree.

Choose $i,j$ outside $\{x,y,z\}$ and $D-h$ other donors avoiding all five, then use either $i$ or $j$ as the last donor. Commute the double transfer back, since all donors used avoid its labels. Just before that final donation the degrees at $i,j,u$ are equal. Annihilation by $E_{ui}$ then gives annihilation by $E_{iu}$ by adjunction. Commuting this with $E_{uj}$ gives annihilation by $E_{ij}$. The $D-h$ common donations commute with that operator and are strict, giving $E_{ij}E_{xy}E_{xz}G=0$.

The equal-degree pair $i,j$ has swap character $(-1)^K$. Its two-row types $(2D-p,p)$ have $p\equiv K\pmod2$, as is seen on the middle weight of $\det^p\operatorname{Sym}^{2D-2p}$. Since $b$ is odd, $D-p$ is odd and positive. Thus one transfer on this pair is injective, proving (A).

### 2.1. Complementing the vacant slots

The first part on $Z$ is at most $D+1$. Indeed exponentiating a sum of transfers into $x$ increases its degree by at most one by (A). Following by a block lower triangular matrix with $x$ first does not increase it further. These products are dense, so the bound holds on the entire cyclic submodule. After complementing at $D+1$ the weight is multilinear and the permutation character is trivial, as $K+D+1=b+1$ is even. Thus the only possibility, allowing zero, is
$$
       \det^{D+1}\otimes\operatorname{Sym}^{|Z|}(\mathbb C^Z)^\vee
                   \quad\text{with direction }\prod_{j\in Z}y_j          \tag{B}
$$
in the negative variables, with arbitrary multiplicity vector. Here and below the dual symmetric power means $\operatorname{Sym}^{|Z|}((\mathbb C^Z)^\vee)$. The assertion follows by Schur–Weyl duality on the multilinear weight. In particular if $|Z|>D+1$ the last part would be negative and $G=0$.

When a unique pattern survives and the internal donations are strict, (A) holds for the old $H_d$ itself. Those donations use none of $Z$, so we may commute them past the double transfer and cancel them. Thus (B) holds for $H_d$ on its vacant positions without applying any further determinants.

### 2.2. Four initial exclusions

Use three disjoint pairs of quadratic probes $p_j,q_j$ and three private slots $t_j$. On the binary space with basis $x,z$ use the product
$$
   \prod_{j=1}^3
      \det_{\operatorname{Sym}^2}\big(p_j^2,q_j^2,u\,t_j\big).
$$
The notation inside the determinant denotes binary symmetric products. Each determinant is a linear combination of products of three brackets by polarization of the binary Vandermonde determinant. The test has order nine.

If neither probe of a pair is full, the only allowed probe entries are $x^2$ and $xz$. Thus the last argument of that determinant must supply $z_u z_{t_j}$. Even a receiver in a probe leaves two such factors, which cannot be supplied at an old $u$. Thus $u$ is forced. In each pair exactly one label is an unmarked double and the other is a marked singleton. Their two coefficients are opposite. The internal donations are from the three doubles, so $D=b-9$, $h=3$ and $|Z|=D+2$. By (B) the entire internal sum $G$ vanishes.

Suppressing a common nonzero constant, $G$ is obtained by applying to $F$ the product over pairs $(p,q)$ of
$$
                   v_u\cdot\big(\partial_p[p]^2[q]
                                  -\partial_q[p][q]^2\big).
$$
Here $\partial_p$ is the full column of letter derivatives at $p$. For each pair choose a differential vector $L$ as follows, supported in the first $a-1$ rows. All the derivatives commute.

* Taking the cofactor at $p$ of $[r]$ for a fresh label $r$ gives $L\cdot\partial_p=[r]$. Pairing with any other probe column gives zero by repetition.
* Taking the cofactor at $p$ of $[q]$ gives $L\cdot\partial_p=[q]$, $L\cdot\partial_q=-[p]$, and zero on every other probe column. The minus sign follows by the complementary-minor convention, or by swapping $p,q$.

Substitute a linear combination of the three chosen $L$ for $v_u$ and take the coefficient using all three parameters. Each vector contributes only at its chosen pair. The two options give respectively $[p]^2[q][r]$ and $2[p]^2[q]^2$. All fresh labels are distinct. Thus the following profiles are impossible.
$$
                   (2^{3+j},1^{6-2j})\quad(0\le j\le3).                 \tag{C}
$$

## 3. An extremal profile within a class

For $q\in\{1,2,3\}$ consider all viable profiles with at least $q$ heavy entries. If this class is nonempty choose a member maximizing the support size $S$, and subject to this maximizing the number $h$ of heavy entries. Extend it to order $N$ without decreasing either number.

We claim that each of the following cases is impossible.

1. $q=3$, $S\ge5$.
2. $q=2$, $S\le11$, and $h=2$ whenever $S\ge5$.
3. $q=1$, $S\le11$, and $h=1$.

In case 1, (C) bounds the heavy count $h$ as follows, since we may lower entries. Support at least nine is excluded.
$$
   \begin{array}{c|rrrr}
       S&5&6&7&8\\ \hline
       h\text{ at most}&5&5&4&3
   \end{array}
$$
In all cases $S+2h\le16$, so there exists a heavy $C$ of degree $d_C\ge4$. Indeed otherwise $N\le S+2h$. In cases 1 and 2 we can arrange a second heavy $C'$ of degree at least three. If all other heavies have degree two, then $d_C=N-S-h+2\ge6$ because $S+h\le13$. At $C$ the residual polynomial has degree $b-N+d_C\ge3$, and there is at most one letter outside the first $a-1$ rows. Some differentiation there in those rows survives. Apply the signed adjugate identity
$$
                         \sum_j\partial_{\alpha j}[j]=0,\qquad \alpha<a,
$$
to move one occurrence of $[C]$ to another omission while preserving viability. The recipient must be heavy, since otherwise this increases support or the heavy count and stays in the class. This produces $C'$ and leaves $C$ of degree at least four. In case 3 the only heavy has degree at least seven. The same shift immediately gives a contradiction since there is no other heavy.

In the first two cases use a fresh intended receiver $u$. Call a bracket to a fresh position a satellite. Select the following target profile by decreasing entries on the same $S$ old positions.

* Keep $C,C'$ at degrees four and three. Use $[C,u]^3[C,v]$ and three separate satellites $[C',v_i]$.
* In case 1 keep a further heavy $H$ at degree two. Use $[H,p]^2[H,w]$, taking $p$ among the remaining old support positions with its entry decreased to one.
* There are now $S-(2q-2)$ support positions left. If that number is odd and $h>q$, reserve one extra heavy $J$ there, decreasing its degree to two and using two separate satellites $[J,w_i]$. Choose $p$ above to leave such a heavy available. In case 1 this is possible since $S\ge5$.
* Keep all remaining support positions at degree one, pairing them by squared brackets. If a singleton $s$ remains, necessarily $h=q$. Replace $[C,v]$ by $[C,s][s,v]$.

All satellites and the extra $w$ in $H$'s block are on distinct fresh labels. The order $k$ is $S+5+(q-2)$ plus one if $J$ is used. The occupied count including $u$ is $S+5+(q-2)$ plus two if $J$ is used. In particular both are at most $16$. In case 1 this follows from $S\le8$, and in case 2 the optional $J$ is possible only for $S\le4$.

One of $C,u$ must be full since their three shared brackets cannot be marked otherwise. Thus every paired singleton block is fully marked, giving its old singletons. If present, the $H$ block must be fully marked too, giving exactly the intended heavy and singleton. The old $C'$ always remains heavy, and marking it would add a new occupied satellite. The optional $J$ stays positive even if marked and then also adds an occupied satellite. These additions preserve the $q$ protected heavies.

If $C$ is full, $u$ replaces $C$ by an old triple and $[C,v]$ gives a fresh positive at $v$. In the path variant $[C,s][s,v]$, $s$ is positive and either $v$ is positive too or $s$ is a new heavy. This last possibility has unchanged support only with more than the maximal $h=q$ heavies. The very same alternatives hold if $u$ is full and $C$ marked, since $C$ then remains an old triple.

All those alternatives are impossible, so $u$ is full, the satellite donors $C,C'$ and optional $J$ are unmarked, and every other occupied label is marked. The coefficient is the prescribed viable old profile times a nonzero scalar. Put $D=b-k$. Each unoccupied label donates from degree $D$ first. There are $D$ such labels or $D-1$ if $J$ is used. The remaining two or three donations from the unmarked heavies each start at least at $D+2$ and bring $u$ to degree $D+2$. Every step is strict and thus injective. This contradicts $MF=0$.

## 4. Four forced profiles

By Section 3, case 1, every viable profile with three or more heavy entries has support at most four. We will successively use the four rows of the following table. The list in the first column consists of the heavy entries $d_i$ on labels $v_i$. Write $q$ for their number and $e=\sum_i(d_i-1)$ for the excess.

| Heavy entries | Test order $k_0$ | Internal donors $h$ | Base singletons $t_0$ | Final singletons $t$ | Final order $K$ |
|---|---:|---:|---:|---:|---:|
| $2,2$ |11|4|7|10|14|
| $3$ |9|4|6|9|12|
| $2$ |10|5|8|11|13|
| none |9|6|9|11|11|

In the first row use the support bound just proved. For the next two rows we will already have excluded every profile with at least two heavy entries. For the last row we will have excluded every heavy entry.

### 4.1. Construction

For each heavy label use
$$
                         [v_i,p_i]^2
                                \prod_{j=1}^{d_i-1}[v_i,w_{ij}].
$$
If the receiver is elsewhere all $d_i+1$ labels must be marked, giving the old coefficient $[v_i]^{d_i}[p_i]$ up to a nonzero scalar. If the receiver is here the $d_i$ remaining old labels must carry $d_i+1$ old letters, so at least one heavy entry persists.

Take a designated receiver $u$ of degree three. Use $e$ brackets $[u,s]$ with separate labels $s$. For each of the other $f=3-e$ occurrences of $u$ take
$$
                   [u,s]Q(t',v)+[t',v]Q(u,s)
$$
with a fresh quadratic probe and three fresh labels $s,t',v$. Each such factor has order three. All labels in the construction are distinct unless explicitly shared. With one mark in the quadratic probe, the expression is proportional to
$$
                   2(z_u x_s z_{t'} x_v-x_u z_s x_{t'} z_v).
$$
Thus if $u$ is full and each probe has one mark, the marks are forced. The three private marks in Section 2 are on the $e$ positions $w_{ij}$ and the $f$ positions $t'$. The internal donors are exactly the $h=3+f$ fresh positions $s,v$. The order is $k_0=2q+2e+3f=2q+6+f$, and $t_0=k_0-\sum_i d_i$.

If the receiver is displaced, the old $u$ has degree at least two. If $u$ is full, any probe without a mark similarly supplies a new heavy entry. Thus every undesired term has at least $q+1$ heavy positions. For the first row we also need its support to be at least five. The excess is at most six. Indeed each untouched heavy block contributes one, and at most one hit there can raise this to two since three old letters remain. The cubic contributes at most two and the single probe at most one. All other positions are linear outside the blocks. This proves the required support bound $11-6=5$. Thus only the intended pattern survives under the assumptions for the respective row.

With $D=b-k_0$ all internal donors start at $D+1$ and the receiver reaches $h\le D$. They are strict. Section 2 therefore gives (B) for the base profile itself. The free set has $D+5-h$ slots. At $b=17$ and in every larger odd width all the stated counts fit.

### 4.2. Extending across the singletons

Fix a set $T$ of $t$ singleton positions, choose a subset $T_0$ of size $t_0$ and put $L=t-t_0$, either two or three. If the base profile is zero the final profile is zero. Otherwise apply (B) on the $m_0=a-q-t_0$ initially vacant positions. Here $m_0\ge7$. Let $W$ be their slot space. The $L$ new bracket differentiations give an equivariant map on
$$
                   \operatorname{Sym}^L W\otimes
                   \operatorname{Sym}^{m_0}(W^\vee)                       \tag{D}
$$
up to the determinant twist $\det^{b-K+1}$. Indeed a signed complementary differential transforms as a vector times the inverse determinant. We work on the cyclic submodule of the base vector, a single copy of the stated negative symmetric power after untwisting.

The kernel contains
$$
                  X_1^2 X_2\cdots X_{L-1}\ \otimes\
                                  \prod_{i=1}^{m_0}y_i ,
$$
where the product after $X_1^2$ is empty for $L=2$. This adds a new heavy position on a profile already of support at least five, which is excluded in every row under its assumptions. By Pieri, (D) contains one copy of each type $(L-c,0,\ldots,0,-m_0+c)$ for $0\le c\le L$. Every $c<L$ is detected on the displayed tensor by
$$
                  \left(\sum_i\partial_{X_i}\partial_{y_i}\right)^c
               \quad\text{followed by restriction to }\sum_i X_i y_i=0 .
$$
Indeed quotient by the trace in bidegree $(L-c,m_0-c)$ retains just the Cartan component, by subtracting the preceding Pieri decomposition using multiplication by the trace. The differentiated expression is nonzero because distinct subsets of $c$ indices among the first $L-1$ positions leave distinct residual $y$ monomials. An unused $X$ variable imposes the trace relation without changing the expression on a dense open set. Multiplicity one therefore leaves only $c=L$ possible.

The final derivative thus has type $\det^{b-K+1}\operatorname{Sym}^{m_0-L}(W^\vee)$ on the initially vacant positions, with one negative variable on each position still vacant. A shear into a new singleton kills it, and any two shears into a vacant position kill it, with distinct donor and receiver for each shear. These identities extend to **all** nonheavy slots. For a shear into a singleton, at most two singleton indices must be avoided when choosing $T_0$. For two shears into a vacant position only the two donors could require singleton indices. Thus $L\ge2$ suffices.

On the nonheavy slots the first part is at most $b-K+1$ by the dense-cell argument of Section 2. The complement has degree zero on singletons and degree one on vacant labels. It is symmetric on those vacant labels by the same parity argument. Hence on the entire space $W'$ of nonheavy slots the final profile has
$$
          \text{type }\det^{b-K+1}\otimes\operatorname{Sym}^{a-q-t}((W')^\vee),
          \qquad\text{direction }\prod_{j\ {\rm vacant}} y_j.           \tag{E}
$$
This again allows zero.

## 5. Two ingredients for the last calculations

Use the first three rows of the table one by one. Write $X$ for the resulting old polynomial (E),
$$
         D=b-K,\qquad m=D+1,\qquad Z=\{\text{vacant slots}\},
         \qquad d=|Z|=D-1+e .
$$
Thus $d=m$ for excess two, and $d=m-1$ for excess one. It is even in all three rows, with $d\ge4$ at $b=17$.

### 5.1. Exterior transfers

Add an empty receiver $u$ and make the transfers from $Z$ only.
$$
                        T_u=\left(\prod_{j\in Z}E_{uj}\right) X.
$$
This operation is injective on the prescribed old slot direction. Indeed, now including the empty label, strip the twist $\det^m$ on the activated singles, $Z$ and $u$. The complementary slot partition is $(m,d)$. With negative planar vectors $z_i$ (new notation for this paragraph) and a fixed nonzero linear form $\ell$, the source vector in this model is
$$
                         \ell(z_u)^{m-d}\prod_{j\in Z}[z_u,z_j].
$$
This is the required subspace by the ordinary two-row realization and restriction to the maximal negative $u$ degree $m$. It replaces each old negative variable by $[z_u,z_i]$, and has the prescribed weight at every position. Each donation is $-z_j\cdot\partial_{z_u}$. For a direct nonvanishing test, write the receiver variable as $W=(X,Y)$ and take $\ell(W)=X$. Put $d/2$ of the vacant columns at $(1,0)$ and $d/2$ at $(0,1)$. Before differentiation the displayed expression becomes
$$
                  (-1)^{d/2} X^{m-d+d/2} Y^{d/2}.
$$
After the donations and evaluation at $W=(1,0)$ the value is
$$
                  (-1)^{d/2}\,(d/2)!\,(m-d+d/2)!/(m-d)!\ne0.
$$

All multiplicity factors are spectators in this calculation. In the image each activated single has degree $m$ and $u$ has degree $d$. The largest possible part on this entire slot group is $m$. Thus any collection of slots of degree $m$ here transforms by $\det^m$.

### 5.2. A compression bound

Use the factorial inner product and write $s_{xz}$ for exchange of slots. Let a vector transform by $\det^m$ on $n$ positions $S$ while $x\notin S$ has degree $m+c$, with $c=1,2$. Let $z\in S$. The compression of $E_{xz}^c s_{xz}$ to this determinant subspace has eigenvalues
$$
       (-1)^{m-j}\frac{(j+c)_{\underline c}}{\binom{n+j-1}{j}},
                    \qquad 0\le j\le m,                                \tag{2}
$$
where the numerator is a falling factorial. Other slots can be fixed.

Indeed the letter representation is the multiplicity-free Pieri product of the $m$ by $n$ rectangle with the row $(m+c)$. At index $j$ the highest vector has the form
$$
            \det(x,S)^{m-j}\,\det(S)^j\,x_1^{j+c},
$$
with initial rows of the correct sizes in both determinants. This has first part $m+c+j$, middle $n-1$ parts $m$, and last part $m-j$. The large determinant power contributes sign $(-1)^{m-j}$ and passes through the transfer and the determinant projection, realized by averaging over the special unitary group on $S$.

In the remaining $n$ letters the determinant subspace on $S$ is the line of $\det(S)^j$. The unit vector on that line has scalar reduced density on $\operatorname{Sym}^j\mathbb C^n$ at $z$, by unitary invariance and irreducibility. Its trace is one. Thus compression is normalized partial trace over $z$. On $x^\alpha z^\beta$, $|\alpha|=j+c$, $|\beta|=j$, a diagonal $z^\beta$ term after the swap requires transferring exactly $\alpha-\beta$ from the former $x$ position. Summing its coefficients over $\beta$ gives $(j+c)_{\underline c}$ by the multinomial formula. This proves (2).

For $c=1$ and $n\ge2$ the absolute values are at most one. For $c=2$, $m$ even and $n\ge4$, every eigenvalue exceeds $-2$. Indeed negative values require odd $j\ge1$, and the absolute values at these indices are at most $6/n$ since the ratio of successive absolute values is $(j+3)/(n+j)$.

## 6. Excess two

First take $K=14$, then $K=12$, with $n=K-3$. Thus $m$ is even. Take cubic labels $x,y$, $n$ regular labels $S$ and $m$ other positions $Z$. Use the two tests
$$
       [x,y]^2Q(x,y)\delta^{(n-1)/2},
             \qquad Q(x,y)^3\delta^{(n-3)/2}.                           \tag{3}
$$
Each has order $K$ and $K-1$ occupied labels, so an exterior receiver is impossible. For an occupied receiver the old support has size at most $K-2$. For a regular receiver all other occupied labels are marked, and for a cubic receiver exactly one of the other occupied labels is unmarked. As every occupied degree is at least two the old support is exactly $K-2$. There are just three patterns.

* A regular receiver $h$ has both cubics marked once, and all other regulars marked once. The two old doubles are $x,y$ and the activated singles are $S\setminus\{h\}$. Its contribution before signs is $T=T_h$ of Section 5.1. This vector transforms by $\det^m$ on $S$, so is independent of $h$ since $m$ is even.
* A cubic receiver, say $x$, with a regular $h$ unmarked gives doubles $h,y$. Relabel the preceding configuration by $s_{xh}$ and then make the additional donation from $h$. The term before signs is $E_{xh}s_{xh}T$. Write $\overline A$ for the average of these operators over the two choices of cubic and all $h\in S$.
* A cubic receiver $x$ with $y$ unmarked gives a triple at $y$. Write $B_y$ for the result after the exterior transfers. The remaining donation gives $E_{xy}B_y$. The other orientation gives $s_{xy}E_{xy}B_y$. Put $R$ equal to the average of the two.

To verify the coefficients set the cubic colors equal to $p,q$ and their old scalars to one. The two polynomials in (3) become
$$
 (p-q)^2(Apq-B(p+q)+C)\delta^{(n-1)/2},\qquad
 (Apq-B(p+q)+C)^3\delta^{(n-3)/2}.
$$
The coefficients of $pq\, CB^{n-1}$, the combined pair $p^3q,pq^3$ with $AB^{n-1}$, and the combined pair $p^3,q^3$ with $B^n$ are respectively
$$
                      (-2,2,-2),\qquad (6,6,-2).
$$
All placements in each average are equivalent under permutation. Relative to a regular receiver both cubic contributions have a negative sign by (1). The two equations are therefore
$$
                  -2T-2\overline A T+2R=0,\qquad
                   6T-6\overline A T+2R=0.
$$

At $K=14$, subtracting gives $(2-\overline A)T=0$. Compress to the determinant character on $S$. Formula (2) for $c=1$ forces $T=0$. By exterior injectivity the profile $(2,2,1^{10})$ vanishes. This step needs no type information for the triple term, which cancels. Every profile with at least two heavy entries now has support at most eleven. At support at least five there can be only two heavy entries in this class by Section 3, case 1. Thus case 2 rules out the entire class.

Use the second row of Section 4 and repeat (3) at $K=12$. The two-double terms vanish by the preceding paragraph, so $R=0$. Here $B_y$ transforms by $\det^m$ on $S\cup\{x\}$, while $y$ has degree $m+2$. Pair $2R$ with $E_{xy}B_y$. The first term is $\|E_{xy}B_y\|^2\ge2\|B_y\|^2$ by factorial adjunction. The second is the quadratic form on $B_y$ of $E_{yx}^2s_{xy}$. Its compression is strictly greater than $-2$ by (2) for $c=2$ and $|S\cup\{x\}|\ge4$. Thus $B_y=0$ and the triple profile $(3,1^9)$ vanishes.

## 7. Excess one

Use the third row of Section 4 at $K=13$ with $n=K-2=11$. Thus $D$ is even and $m$ odd. Use a cubic $x$, singleton $y$, $n$ regular labels $S$ and $D$ exterior positions $Z$. The test is
$$
                [x,y]Q(x,x)\delta^{(n-1)/2}.
$$
With $p,q$ the color variables for $x,y$ it becomes
$$
               (p-q)(Ap^2-2Bp+C)\delta^{(n-1)/2}.
$$
For an occupied receiver, the old support has size at most $K-1$ and equality is required. Indeed at least $n-2=9$ regular labels remain singletons. Larger excess would give two heavy entries or a triple with at least nine singletons, already excluded. For an exterior receiver every occupied label must be marked.

* The singleton receiver $y$ leads to the old double at $x$ and all regular labels activated. Its term $T=T_y$ is given by the exterior transfers alone. It has degree $m+1$ on $x$, degree $m-1$ at $y$ and determinant character $\det^m$ on $S$.
* A regular receiver $h$ gives the same double at $x$, with $y$ an activated single. Its term is $A_{hy}T$ where $A_{ij}=E_{ij}s_{ij}$. Indeed exchange $h,y$ then donate from $y$ into $h$.
* A cubic receiver $x$ requires one regular $h$ unmarked and the singleton unmarked. Its term is $A_{xh}A_{hy}T$, by exchanging $x,h$ in the preceding pattern and then donating from $h$.
* An exterior receiver $r$ leaves the singleton marked. Let $P_r$ denote the term for receiver $y$ before the donation from $r$, so $T=E_{yr}P_r$. Then the exterior term is $s_{yr}P_r=A_{yr}^{-1}T$. This inverse exists on the indicated pair of slot degrees $m-1,m-2$ by strict transfer and the swap.

All relabelings have positive relative sign in (1). The regular and exterior relabelings are odd with degree change one, and the cubic relabeling is even with degree change two. In particular the exterior sum is a scalar times $\sum_{r\in Z} A_{yr}^{-1}T$. The coefficients of $pq B^n$, $p CB^{n-1}$ and $p^3 AB^{n-1}$ are $2,1,1$ respectively. Thus the occupied terms give
$$
                      2T+\frac1n\sum_{h\in S}
                             (A_{hy}+A_{xh}A_{hy})T .                   \tag{4}
$$

We claim the exterior sum is zero. In the binary negative model of Section 5.1 the type is $(m,m-1)$, of special linear highest weight one. The activated slots in $S$ use no negative variables, $y$ uses a linear variable and all $D=m-1$ positions in $Z$ use quadratics. The result is symmetric on $Z$ after the twist, by old symmetry with sign $K$ and $m\equiv K\bmod 2$. As $D$ is even, the special linear constituents of $\operatorname{Sym}^D(\operatorname{Sym}^2\mathbb C^2)$ have weights $2D,2D-4,\ldots,0$, each once, by the elementary binary weight count. Only the trivial constituent can couple to the linear slot to yield highest weight one. Thus $T$ lies on the product of the linear slot and the invariant line in the symmetric quadratic slots.

In this model $A_{yr}$ is $z_r\cdot\partial_{z_y}$ after the swap, with the two signs cancelling because $m$ is odd. On the binary pair this operator has eigenvalues $2,-1$ on the special linear types $3,1$ respectively, by applying it to the pure cubic and the product of a bracket and a single letter in the degree-two position. The inverse therefore has trace $4/2-2=0$. Compressing to the indicated invariant line in $Z$ takes the normalized partial trace over the quadratic slot $r$ by irreducibility, and the resulting operator on the linear slot is scalar by equivariance. Its trace is zero. The sum over $r$ remains symmetric on $Z$ and in highest weight one, so the vanishing of the compression proves the claim.

Finally $A_{hy}T=T$ for each $h$. Indeed the degrees at $h,y$ are $m,m-1$ with largest part at most $m$, so only the type $(m,m-1)$ is present on the pair. The eigenvalue is $(-1)^{m-1}=1$, as seen on the determinant power $m-1$ times one extra letter at $h$. Equation (4) now reduces to
$$
                       \left(3+\frac1n\sum_{h\in S}A_{xh}\right)T=0.
$$
Compression by (2) forces $T=0$. Exterior injectivity proves vanishing of the one-double profile.

## 8. Completion

The excluded profile is $(2,1^{11})$. Any remaining profile with a heavy label has support at most eleven and just one such label. Section 3, case 3, now excludes every heavy entry.

Apply the last row of Section 4. With eleven singletons, (E) holds on **all** old slots, and the least part is
$$
                           (b-11+1)-(a-11)=2 .
$$
But the slot type of $F$ is $\lambda$ by matrix Cauchy. Every partial derivative has slot type obtained by removing a box by Pieri, and the same containment of diagrams holds after an arbitrary number of derivatives. Since $\lambda_a\le1$, this proves that the profile with eleven singletons vanishes. A viable profile of order $N\ge17$ can now have neither a heavy entry nor eleven singletons, a contradiction.

This proves the stated injectivity. The proof leaves the small penultimate parts open for this map and does not resolve unrestricted Foulkes.
