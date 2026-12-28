# Omissions in the adjacent Foulkes transfer

Research draft of 28 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A finite comparison from two rows

Let $b=a+1$, $a\ge2$, and let $\lambda\vdash ab$ have length at most $a$, padding by zeros. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 w=\lambda_1-b,\qquad \delta=\lambda_a .
$$
The case of length greater than $a$ has $S=0$ by Pieri. In the range $0\le\delta\le1$ put
$$
 k=\min(a,\lambda_{a-1}-\delta).
$$

**Theorem 1.** Suppose $0\le\delta\le1$ and
$$
                  k\ge20,\qquad k>5w .                                   \tag{1}
$$
At even $b$ the ordinary comparison $S\le T$ holds if
$$
      8w<b-\delta\qquad\text{or}\qquad \lambda_9>b
                     \qquad\text{or}\qquad \lambda_{a-8}<b .             \tag{1a}
$$
At odd $b$ it holds if
$$
                         b\ge24w^2+18 .                                   \tag{2}
$$
The tests with $8w<b-\delta$ at even $b$, or with (2) at odd $b$, leave the intermediate rows unrestricted. In particular for **even** $b$ it suffices at any height to have
$$
             \lambda_{a-1}\ge 21+8(\lambda_1-b)
$$
when the source is nonzero. Indeed for $\delta\ge2$ use the [two full columns theorem](../four-slot-transfer/Four.md#1-statements). Otherwise the size bound $(a-1)\lambda_{a-1}\le ab$ gives $\lambda_{a-1}\le b+1$ for $a\ge4$, and the displayed test implies (1) and (1a). The cases $a=2,3$ cannot satisfy that test.

**Theorem 2.** Use the averaged one-letter transfer $M$ in Section 2. Under (1) the transfer is injective on the whole component of type $\lambda$ at even $b$ assuming (1a). At odd $b$ a nonzero kernel forces
$$
 \begin{split}
      \sum_j(\lambda_j-b-1)_+&\le 3w^2,\\
           \lambda_l\ge b+1,\qquad\lambda_{a-l+1}&\le b+1
                 \quad\text{for some }l\ge k-\max(2w,10).
 \end{split}                                                              \tag{3}
$$
The first bound controls the total even if $a-k$ is large. A more precise estimate is in Section 6.

To deduce the odd case of Theorem 1, note that
$$
            \sum_j(\lambda_j-b)_+\le a+3w^2 < b+3w^2
$$
in the possible kernel. Apply [the odd-width comparison, Corollary 2](../binary-rows/Comparison.md#1-the-ordinary-comparison) with $K=3w^2$. This is the only earlier project input to Theorem 1 for $\delta\le1$. Theorem 2 is proved below directly. The unrestricted conjecture remains open in this work.

**An example with many varying rows.** For even $b$, let $w=\lfloor b/16\rfloor$. Take $b$ sufficiently large, set $\lambda_a=0$, give the first $a-1$ rows reference length $b$, and move $b$ boxes into those rows by increments at most $w$. One can also add equal numbers of increments and decrements of size $w$ on unused rows, then sort. This includes shapes with total excess of quadratic order and smallest positive part $b-w$. Section 7 gives a family with a positive lower bound for the source multiplicity.

## 2. A graph of determinant derivatives

Use an $a$-dimensional letter space. In the source take symmetric polynomials $F$ in $a$ vector arguments $z_i$, each of degree $b$. With a new argument $u$ set
$$
 E_{ij}=z_i\cdot\partial_{z_j},\qquad
       M F=\operatorname{Av}_{a+1}\Big(\prod_{j=1}^a E_{uj}\Big)F,
                 \qquad E_{uj}=u\cdot\partial_{z_j}.
$$
Here the average is normalized. It takes values in the symmetric polynomials of degree $a$ per argument on $a+1$ arguments. Dimension $a$ detects all the types in the source. Take $F$ in a single isotypic component of type $\lambda$ and suppose $MF=0$.

Fix one alternating form of order $a-1$ on derivative columns. Use it for every determinant derivative below. On the ordered old list let $D_j$ be that derivative on all slots except $j$, in increasing order, multiplied by $(-1)^{j-1}$. For a nonnegative vector $v$ of total $q\le a$ put
$$
                    f_v=\prod_j D_j^{v_j} F .
$$
The old degrees are $b-q+v_j$. Under permutations the family transforms by $\operatorname{sgn}^q$ along with permutation of its indices.

On the $a+1$ output slots choose a loopless multigraph with $q$ edges. Apply one determinant derivative per edge, using all output slots **except** its two endpoints. This gives the following rule for the resulting zero polynomial.

* Choose the receiver $i$. Relabel the other slots as the old list. For every edge not incident to $i$, choose one endpoint. Require that all the chosen endpoints be distinct. Write $J$ for the list of old slots left unchosen.
* With $d_j$ the degree in the original graph set
$$
          v_j=d_j-\mathbf1_{\{j\notin J\}}\quad(j\ne i).
$$
The contribution, up to sign and the common normalization $1/(a+1)$, is
$$
                            \Big(\prod_{j\in J} E_{ij}\Big) f_v .         \tag{4}
$$
Sum over the choices and receivers. Two assignments interchanging the choices on identical parallel edges have the same sign.

To verify the rule, use symmetrized products of $\ell_j(z_j)^b$ for arbitrary linear forms $\ell_j$. These span the source by polarization. Before averaging, the receiver has $\prod_j\ell_j(u)$ up to the scalar $b^a$, and the remaining slots have powers $\ell_j(z_j)^a$. In a determinant involving the receiver, all old labels except the two endpoints of the edge already appear. Differentiation of the receiver must supply one of those endpoints, and each label can be used only once. Order the resulting determinant, inserting that endpoint into its place. It is the cofactor omitting the other endpoint, up to a sign independent of the forms. A determinant avoiding the receiver is already an old cofactor up to sign. This proves the formula for $v$ and the sign observation. The remaining receiver factors are precisely those indexed by $J$. At every old slot the scalar on either calculation is
$$
                      b\,a^{\underline{q-d_j}}
                             =b^{\underline{q-d_j+1}},
$$
where the underline denotes a falling factorial. This proves (4). Slot transfers commute with the letter action, so the whole identity also holds after projecting every $f_v$ to any one letter type, using the corresponding projection on the output with the receiver included.

## 3. Twelve derivatives

Call $j$ repeated if $v_j\ge2$. For any nonnegative $v$ put
$$
       h(v)=\#\{j:v_j\ge2\},\qquad e(v)=\sum_j(v_j-1)_+ .
$$

**Lemma 3.** Under (1), assuming also (1a) at even $b$, for any $q\le a$ and $|v|=q$,
$$
   |\operatorname{supp}v|\ge6,\quad h(v)\ge3,\quad e(v)\ge6
                            \quad\Longrightarrow\quad f_v=0.              \tag{5}
$$

Choose six positive positions with largest entries. The sum of the excesses there is at least six, since either all repeated positions are present or at least six are repeated. Select three of them with entries at least two. It suffices to use twelve derivatives on these six positions, one at each, one more at the three selected positions and three more within the available entries. Any further derivatives commute. Write $v^*$ for this sublist of counts. Pair each selected position with one of the other three. Call the set of six positions $P$ and its complement $C$. Write
$$
   N=|C|=a-6,\qquad d=b-12=N-5,\qquad f=f_{v^*}.
$$

Use a double edge on each pair. Join the new vertex $u$ to the three selected positions. For the three additional counts use three distinct vertices of $C$ as leaves, joining each to its specified position in $P$. Only $u$ can be the receiver. Indeed a different receiver avoids at least two intact pairs and their edges to $u$. On these two pairs and $u$ there are six edges needing distinct choices on five vertices. For receiver $u$ both positions in each pair must be chosen by the double edge and the extra leaves must be chosen by their edges. The $2^3$ choices add with a common sign. Varying the leaves in (4) gives
$$
                     \prod_{i\in I} E_{ui} f=0
                   \quad (I\subset C,\quad |I|=N-3=d+2).                 \tag{6}
$$

Here $f$ is symmetric in $C$ and has degree $d$ in each of those slots. We give details of the two commutations needed to use (6). With the factorial monomial inner product,
$$
     \|E_{ij}p\|^2-\|E_{ji}p\|^2
                          =(\deg_j p-\deg_i p)\|p\|^2                     \tag{7}
$$
by adjunction. A transfer from a strictly larger degree is injective.

First transfer any $d+1$ slots into $u$, giving $H$. By (6), $H$ is killed by the transfers to $u$ from all four remaining slots in $C$. Under the group on $u$ and these four, all components of $H$ have first part $d+1$. Indeed the common kernel of the indicated raising operators on each irreducible generates its top first-coordinate space under the group on the last four slots. To see this, the kernel is stable under that group, and each of its highest vectors is highest also for the whole group. The degree at $u$ is $d+1$. Hence
$$
                         E_{pq}E_{pr} H=0
$$
for remaining $p,q,r$ with $q,r\ne p$, allowing $q=r$. The resulting degree at $p$ would be $d+2$.

Commute these two operators to the input. Choose $i,j$ distinct outside $\{p,q,r\}$ in $C$, and choose $d$ other slots avoiding all these indices. After their transfers on $E_{pq}E_{pr} f$, either of $i,j$ may be the last of the $d+1$ donors. Both choices give zero, and by (7) so do the reverse transfers by equality of degrees. The commutator gives $E_{ij}$. Commute it back past the $d$ transfers and cancel these in reverse order by (7). We obtain
$$
                         E_{ij}E_{pq}E_{pr} f=0.                           \tag{8}
$$

At equal degrees $d,d$, a symmetric pair has only two-row types $(2d-t,t)$ with $t$ even. On such a summand one transfer vanishes only at $d-t=0$ and its square vanishes only at $d-t\le1$. These assertions follow from the $\mathfrak{sl}_2$ strings, with the sign given by the $t$ alternating pairs.

If $b$ is odd, then $d$ is odd. The first transfer on the symmetric pair $i,j$ is injective. Thus $E_{pq}E_{pr}f=0$ for every such triple. All types of $f$ under $\mathrm{GL}(C)$ have first part at most $d+1$. In fact applying $\exp(\sum_{q\ne p} t_q E_{pq})$ to $f$ raises the $p$ degree by at most one. Following by block lower triangular matrices in the order starting with $p$ cannot increase that degree. These products are dense by block elimination. The same bound therefore holds throughout the span of the orbit.

Dualize the slot module and twist by $\det^{d+1}$, or equivalently take the dual vector using the unitary inner product and apply the twist. This is now polynomial by the first-part bound. The weight becomes $(1^N)$, with trivial permutation character because $d+1$ is even. Only the type $(N)$ has that character there, by the multilinear case of Schur–Weyl duality. But the complemented first part cannot exceed $d+1<N$. This gives $f=0$.

If $b$ is even, take $q=r$. On the symmetric pair $p,q$ of $E_{ij}f$, vanishing of the square already gives vanishing of the first transfer. If $E_{ij}f\ne0$, all root operators therefore kill it on the other $N-2$ slots, with character $\det^d$ there. If every $E_{ij}f$ vanishes, the same conclusion holds on any $N-2$ slots of $f$.

For clarity about passing back to $F$, let $A$ be any of these $N-2=a-8$ slots. Every cofactor in $f$ includes all of $A$. Their product as a differential operator transforms by $\det^{-12}$ under $\mathrm{GL}(A)$. The operators on $i,j$ commute with this group when these positions are outside $A$. A nonzero result thus requires that $F$ contain the character $\det^b$ on $A$. Matrix Cauchy gives slot type $\lambda$, so interlacing requires $\lambda_9\le b$ and $\lambda_{a-8}\ge b$. Thus (1a) gives
$$
       b-\delta\le\sum_j(\lambda_j-b)_+\le8w<b-\delta ,
$$
a contradiction. This proves Lemma 3. $\square$

## 4. Passing to one residual type

Suppose $F\ne0$. Use $q=k$ from (1), and project the $f_v$ to the letter type
$$
                      \theta=\lambda-(k^{a-1},0).
$$
It is a partition since $k\le\lambda_{a-1}-\delta$. Denote the projections by $g_v$. We can choose the alternating form used in Section 2 so that at least one $g_v$ is nonzero. In fact the common kernel over the forms and $v$ in the entire matrix component of type $\lambda$ is stable under both general linear groups. The cofactors for a fixed form span a space stable under slot substitutions, and the changes of letter variables just change the form. The joint component is irreducible. These operators are not all zero, since their adjoints include multiplication of a highest polynomial of type $\theta$ by the $k$th power of the leading $(a-1)$-row minor, giving a nonzero highest polynomial of type $\lambda$.

Put $D=b-k$. Each slot has degree $D+v_i$ in $g_v$. Matrix Cauchy and the first-part bound on individual weights give
$$
              D+v_i\le\theta_1=\lambda_1-k=D+w
                      \qquad(g_v\ne0).
$$
In particular $w\ge1$. By $k>5w$ the support has size at least six. Take a nonzero $g_v$ maximizing $h=h(v)$ and among those maximizing $e=e(v)$. Write $l$ for the number of singletons, that is, entries equal to one. Lemma 3 gives
$$
 \begin{array}{lll}
        h\le2: & e\le2(w-1),&l=k-h-e\ge k-2w,\\
        h\ge3: & h\le e\le5,&l\ge k-10 .
 \end{array}                                                              \tag{9}
$$
Consequently $l\ge10$ and $l\ge h+4$. In the first line use $l\ge\max(20-2w,3w+1)$.

**Lemma 4.** The group on the $l$ singleton slots acts on $g_v$ by $\det^{D+1}$.

Choose three singleton slots and a set $J$ of $D-1$ zero slots. There are $a-k+e=D-1+e$ zeros. On the output use the following graph with new vertex $u$.

1. Pair each repeated vertex $j$ with a distinct singleton outside the three chosen slots. Use a double edge and attach $v_j-1$ of the remaining zero slots to $j$ as leaves. This accounts for all $e$ zeros outside $J$.
2. Join $u$ to the three chosen singletons in a star. If an odd number of singletons is left, put one of them inside one star edge, subdividing it into two.
3. Pair the remaining singletons by double edges. Leave $J$ isolated.

There are $k$ edges, by counting in each component or from the assignments below. A receiver different from $u$ makes $u$ repeated in (4) because it has degree three. Every old repeated vertex remains repeated, except possibly the receiver itself. If the receiver is an old repeated vertex, its double-edge partner is unchosen and hence becomes repeated as well. Thus every such term vanishes by maximality of $h$.

For receiver $u$ each double edge must choose both its endpoints, so every attached leaf must be chosen as well. In a subdivided arm the internal singleton must be chosen, since otherwise it would be repeated. The remaining choices agree up to interchanging identical edges. By (4) we have
$$
             \Big(\prod_{i\in J} E_{ui}\Big) E_{up} E_{uq} E_{ur} g_v=0
$$
for any three distinct singletons $p,q,r$. The first $D-1$ donors have degree $D$ and the next two have degree $D+1$. In that order all these steps are injective. The last step is at equal degrees. Holding back any two singletons for the last choice and using (7) and the commutator as in (8), we get every root operator on the singleton slots. They all kill $g_v$. This proves the lemma. $\square$

On swapping two such slots, comparison with the sign in Section 2 gives
$$
                (-1)^{D+1}=(-1)^k,\qquad\text{so } b\text{ is odd}.
$$
This proves the even assertion. By interlacing the character in Lemma 4 with $\theta$, we have $\theta_l\ge D+1$ and $\theta_{a-l+1}\le D+1$. These indices are at most $a-1$ since $l\ge10$ and $l\le k\le a$, with $l=a$ impossible because $\theta_a=\delta<D+1$. Thus the second assertion of (3) follows.

## 5. A bound from the zero slots

We now have $b$ odd. Put $d_0=D-\delta\ge0$, let $I$ be the singleton set and let $Z$ be the set of zero entries of $v$. Write $z=|Z|=d_0+\delta-1+e$. Put $\Delta=\det(z_1,\ldots,z_a)$, using $z_i$ for the vector arguments as before. Divide every $g_t$ by $\Delta^\delta$, giving $p_t$ of degrees $d_0+t_i$. This is polynomial by the determinant twist since $\theta_a=\delta$. Form
$$
             H=\sum_{|t|=k}\frac{k!}{\prod_i t_i!}\,y^t p_t
$$
where $y$ spans the dual of the slot space. For each letter coordinate $s$ we have
$$
                      \sum_j\partial_{y_j}\partial_{(z_j)_s} H=0 .       \tag{10}
$$
Indeed the signed cofactor operators transform on slots by the defining module times $\det^{-1}$, by the complementary minor formula. Pairing with $y$ and taking the $k$th power gives exactly these multinomial coefficients. The map to $H$ is slot equivariant with input twist $\det^{-k-\delta}$. Its input therefore has last coordinate $-k$ in the highest weight. The displayed contractions are equivariant, and their range uses only $k-1$ dual letters times a polynomial slot module. No weight there has a coordinate below $-(k-1)$.

For $p=p_v$ and $i\in I$, use the coefficient with $y$-exponents $v-\epsilon_i$ in (10). Moving the singleton to another singleton raises $h$. Moving it to a repeated position raises $e$ at fixed $h$. Both are excluded. Moving it to a zero just applies the transposition $s_{ij}$ times the sign $\varepsilon=(-1)^{k+\delta}$. Multiply the coordinate identities by the corresponding coordinates of $z_i$ and add. We get
$$
                (d_0+1)p+\varepsilon\sum_{j\in Z} E_{ij}s_{ij}p=0.      \tag{11}
$$

Consider $I$ together with one $j\in Z$. By Lemma 4 and Pieri its possible types on $p$ are
$$
       (d_0+1+m,(d_0+1)^{l-1},d_0-m),\qquad 0\le m\le d_0 .
$$
Let $P_j(m)$ be the squared norm fraction of $p$ on that type. Use the Fischer metric, equivalently a unitary metric on the slot representations. Compression of $E_{ij}s_{ij}$ to the determinant space of $I$ acts there on type $m$ by
$$
                      (-1)^{d_0-m}\frac{m+l}{\binom{m+l}{l-1}}.          \tag{12}
$$
Here is a direct calculation. Multiplicity one follows by interlacing for the restriction to $I$ with its remaining coordinate fixed. Remove $d_0-m$ full determinants on these $l+1$ positions. The transfer commutes with these determinants and the swap acquires the displayed sign. The group projection passes through this twist. In $l$ letters we may compute the remaining scalar on
$$
                    \det(z_I)^{m+1}(z_j)_1^m.
$$
This vector has the desired letter type since the first factor is a determinant, and the last power is highest. The normalized reduced density on slot $i$ of the determinant power is the identity on $\operatorname{Sym}^{m+1}\mathbb C^l$ divided by its dimension, by unitary invariance and irreducibility. Equivalently, in computing the matrix coefficient take the normalized trace over that slot. With $z_j$ in its first pure power, the only diagonal entries come from degree $m$ in the first coordinate of slot $i$ with one further letter. They are $m+1$ for the first letter and $1$ for each of the other $l-1$ letters. This proves (12).

At $m=0$ the magnitude is one. At $m\ge1$ it is at most $2/l$ by taking ratios. Pairing (11) with $p$ and using these bounds gives
$$
               (1-2/l)\sum_{j\in Z} (1-P_j(0))\le z-(d_0+1)
                                                 =e+\delta-2 .           \tag{13}
$$
In particular this last number must be nonnegative.

## 6. Total excess from a sum of transfers

Twist by $\det^{-(d_0+1)}$ on the slots. This leaves the root operators unchanged and the group on $I$ fixes $p$. The new highest weight is
$$
   \omega=(\lambda_1-b-1,\ldots,\lambda_{a-1}-b-1,-(d_0+1)).
$$
Write $P$ for its positive part, $Q$ for its reversed negative part in absolute values. For a weakly decreasing weight $\xi$ in dimension $n$ put
$$
                 \kappa_n(\xi)=\sum_i \xi_i(\xi_i+n+1-2i).
$$
This is the eigenvalue of $\sum E_{ij}E_{ji}$ in the indicated dimension, by moving the raising operators to the right on a highest vector. Use $n=a-l>0$ for the number of positions outside $I$.

We claim
$$
                l|P|\|p\|^2\le\sum_{i\in I,\ j\notin I}\|E_{ij}p\|^2.    \tag{14}
$$
To see this, consider a type $\chi$ of the remaining $n$ positions in the fixed space for $I$. We have
$$
        \kappa_n(\chi)\le\kappa_n(P)+\kappa_n(Q),\qquad
        \sum_j\chi_j=|P|-|Q| .                                         \tag{15}
$$
For details, interlacing gives lengths at most $n$ for $P,Q$. Write the defining slot space as $U\oplus W$ for the two sets. Realize type $\omega$ as the top summand of
$\mathbf S_P(U\oplus W)\otimes\mathbf S_Q(U\oplus W)^*$. Its $U$-group fixed space is a quotient of $\mathbf S_P W\otimes\mathbf S_Q W^*$ as a $W$-group module. Indeed project from the corresponding mixed tensor power, using fixed Young projections and then the top projection. Fixed tensors map onto the fixed space by complete reducibility. In each assignment of the tensor factors to the two alphabets, the invariant $U$ letters are spanned by products of identity pairings by Schur–Weyl duality. Replace each $U$ identity by the full identity minus the $W$ identity. A term with a full identity disappears under the top projection since it is an image of a mixed tensor power with fewer than $|P|$ positive letters. Its weights cannot have positive part of size $|P|$. This leaves exactly the claimed quotient description.

Consequently $\chi$ is dominated by the sum of the highest weights of $\mathbf S_P W$ and $\mathbf S_Q W^*$. The Casimir is increasing in dominance at fixed total by pairing the weight difference with the decreasing sum of the two shifted weights. The cross term for the displayed sum of highest weights is nonpositive. This gives (15). Since
$$
      \kappa_a(\omega)=\kappa_n(P)+\kappa_n(Q)+l(|P|+|Q|),
$$
the two orders of the mixed root products and their commutators give the scalar
$$
      \tfrac12\big(\kappa_a(\omega)-\kappa_n(\chi)+l(|P|-|Q|)\big)
$$
for $\sum_{i\in I,j\notin I}E_{ji}E_{ij}$ on this space. This proves (14).

For a single additional position $j$ put $c=v_j-1$. Its twisted degree is $c$. On $I$ together with $j$ the possible twisted types are
$$
                    (m,0^{l-1},c-m),\qquad
                           \max(0,c)\le m\le w-1 .
$$
The upper bound follows from interlacing with $\omega$. Applying the same mixed Casimir identity on this group gives the scalar $m(l+m-c)$ for $\sum_{i\in I}E_{ji}E_{ij}$. It is at most $(w-1)(l+w)$ and vanishes at $m=0$. The parameter $m$ for a zero slot is the one in (12). Thus (13) and (14) give the finer bound
$$
 \boxed{\displaystyle
 \sum_j(\lambda_j-b-1)_+=|P|\le
       (w-1)(1+w/l)\left(h+\frac{e+\delta-2}{1-2/l}\right).}           \tag{16}
$$
By (13) we may take $e\ge1$, hence $w\ge2$. For $h\le2$, use $l\ge3w+1$. The last parenthesis is at most $2+(2w-3)(1+2/(3w-1))\le2w+1$. This gives at most $4(w-1)(2w+1)/3\le3w^2$. For $h\ge3$ the parenthesis is at most ten, giving at most $(10+w)(w-1)\le3w^2$ since $(2w-5)(w-2)\ge0$ at integral $w\ge2$. This completes Theorem 2. $\square$

## 7. A family with positive source

Take $b=16w$ with $w\ge2$ even, $a=b-1$. Use $8w+7$ rows of size $b+w$ and $8w-9$ rows of size $b-w$, followed by a zero. Their number is $a$ and the difference of the two counts is $16$, so their total is $ab$. We have $k=b-w>8w$. In particular the comparison holds by (1). The total excess above $b$ is $(8w+7)w$.

Every row length is even. In the diagram of half the row lengths, label the boxes successively down each column and then on to the next column, cycling through $1,\ldots,a$. Each column uses distinct labels and each label occurs $b/2$ times. Form the product of the corresponding minors on the initial letter rows, square it and average over the slots. This is a highest polynomial of the required type and multidegree. It is nonzero on a general real matrix by the squares. Hence $T\ge S\ge1$ throughout this family.
