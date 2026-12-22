# Four slots in the ordinary Foulkes comparison

Research draft of 22 December 2026. Work over $\mathbb C$. We show that at odd degree $d$, a homogeneous polynomial of degree $d+1$ on forms of degree $d$ is determined by its values on forms having a linear factor. The proof works in every dimension. At even degree a second determinant identity gives a sign inequality. Together they give the adjacent ordinary Foulkes comparison for every diagram with two full columns. Independent review and formal verification are pending.

**Project history.** The [December 6 proof guide](../../ordinary-1015/bottom-comparison.txt) already records the range of Theorem 1, the averaged map and the odd-degree vanishing in Theorem 2. This December 22 draft revisits those conclusions with a direct four-slot argument and reproducible checks. The ordinary range is unchanged.

## 1. Statements

Use symmetric powers $S^r$ and denote Schur multiplicity by $[\,\cdot\,]_\lambda$.

**Theorem 1.** Let $a\ge2$, $b=a+1$, and let $\lambda\vdash ab$ have exactly $a$ rows with $\lambda_a\ge2$. Then
$$
                  [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda       \tag{1}
$$
in stable dimension. The averaged transfer in Section 5 is injective on the entire input component of type $\lambda$.

The proof uses two identities. With equal omitted slots in two determinants, the transfer reduces to the following question about equations of forms. With different omitted slots, Section 7 gives a second test on the same polynomial. The first test suffices for even $a$. The two together suffice for odd $a$. The restriction to $a$ rows and $\lambda_a\ge2$ will only enter the application to (1). Let $d\ge2$ and take $V$ finite dimensional. For a homogeneous polynomial $P$ of degree $d+1$ on $S^d V^*$ write $F$ for its symmetric multilinear polarization. Let
$$
       \mathcal K_d(V)=
          \{P:P(uQ)=0\ \text{for every }u\in V^*,\
                                             Q\in S^{d-1} V^*\}.
$$

**Theorem 2.** The map
$$
 \begin{aligned}
       \mathcal K_d(V)&\longrightarrow
              \mathbf S_{(d,d,d)} V\otimes S^d(S^{d-2} V),\\
       P&\longmapsto
          \big((x,u,w;R)\longmapsto F(x^d,uwR,\ldots,uwR)\big)
 \end{aligned}                                                        \tag{2}
$$
is injective. Here $x,u,w\in V^*$ and $R\in S^{d-2}V^*$. The first factor is realized by polynomials that transform by the $d$th power of the determinant under changes of the three arguments. In particular
$$
                          \mathcal K_d(V)=0
                             \qquad (d\text{ odd}).                  \tag{3}
$$

The value in (2) is the derivative of $P$ at $uwR$ in the direction $x^d$, divided by $d+1$. The forms being tested need only have the indicated factors. The proof proceeds in two steps. Vanishing on forms with one linear factor forces determinant covariance of the derivative at forms with two such factors. If that derivative vanishes, extracting from the unmarked arguments leaves a polynomial in four marked arguments. Commutativity of two transfers gives a relation that fails on every irreducible summand available to this polynomial.

## 2. The sign at two factors

For slots $v,z$ write $E_{vz}=v\cdot\partial_z$. The first slot named is the receiver. We use the following two consequences of the Fischer product, with orthogonal monomials of squared norm the product of exponent factorials,
$$
      E_{vz}^*=E_{zv},\qquad
      \|E_{vz} f\|^2-\|E_{zv} f\|^2
                     =(\deg_z-\deg_v)\|f\|^2 .                       \tag{4}
$$
They follow by taking the adjoints of multiplication and differentiation and commuting the transfers. Thus a transfer from higher to lower degree is injective. At equal degrees, if one direction kills a polynomial the other kills it too. The polynomial is then fixed by determinant-one changes of these two slots, since the two elementary shears generate that group.

Write $Z(x,u,w;R)$ for (2) and take $P\in\mathcal K_d(V)$. Polarizing $P(uQ)=0$ in $Q$ gives
$$
                F(uQ_0,\ldots,uQ_d)=0
                       \quad\text{for arbitrary }Q_j .              \tag{5}
$$
In $E_{ux}Z$ the first argument of $F$ becomes $d u x^{d-1}$. All the others already have the factor $u$. Thus $E_{ux}Z=0$ and similarly $E_{wx}Z=0$. The three degrees are all $d$, so (4) supplies the opposite directions. Together these elementary shears generate $\mathrm{SL}_3$, including the shears between $u$ and $w$ by commutators. Scaling one argument gives the determinant character asserted in Theorem 2. Matrix Cauchy decomposition identifies this subspace in the three arguments with $\mathbf S_{(d,d,d)} V$.

Exchanging $u,w$ now acts by $(-1)^d$. But $uwR=wuR$, so for odd $d$ the value of (2) vanishes. It remains to prove injectivity, which will hold at either parity.

## 3. Two orders of transfer

Use old arguments $x,y,z_1,\ldots,z_{d-1}$, all of degree $d$, and two empty receivers $u,w$. For this section put
$$
 \begin{aligned}
      f &= F(x^d,y^d,z_1^d,\ldots,z_{d-1}^d),\\
      K &= \left(\prod_{j=1}^{d-1} E_{u z_j} E_{w z_j}\right) f,
            & H&=E_{uy}K .
 \end{aligned}                                                        \tag{6}
$$
The slot notation $x^d$ denotes a pure symmetric tensor. Polarization makes $P\mapsto f$ injective. All transfers in (6) commute. Perform the transfers to $u$ first, then those to $w$, and finally $E_{uy}$. In the first group the donor degree is $d$, in the second $d-1$. Neither receiver exceeds $d-2$ before a step in its group. The last transfer acts from $y$ of degree $d$ into $u$ of degree $d-1$. Thus $P\mapsto H$ is injective by (4).

Assume the image of $P$ in (2) vanishes. We claim that
$$
        E_{ux}H=E_{wy}H=0 .                                         \tag{7}
$$
In fact up to a nonzero factor,
$$
       H=F(x^d,u y^{d-1},uw z_1^{d-2},\ldots,uw z_{d-1}^{d-2}).
$$
The first identity in (7) follows by (5). In the second, differentiating $u y^{d-1}$ gives $(d-1)uw y^{d-2}$. Thus the second identity follows by polarizing the assumed vanishing in $R$. This also works for $d=2$ when $R$ is scalar.

In the order $(u,x,w,y)$ the degrees of $H$ are $(d,d,d-1,d-1)$. So $H$ transforms under independent changes of the first and second pairs by determinant powers $d$ and $d-1$. Let $\tau$ exchange the pairs, interchanging $u,w$ and $x,y$ simultaneously. Then $\tau K=K$ by symmetry of the receivers in their common product of transfers and symmetry of the old slots. In particular $\tau H=E_{wx}K$. Commutativity gives
$$
                       E_{wx}H=E_{uy}\tau H .                        \tag{8}
$$
We now prove that (8) forces $H=0$ under the two determinant conditions. The remaining $z_j$ can be kept fixed during the argument.

## 4. The four-slot calculation

**Lemma 3.** Let $H(u,x,w,y)$ transform by the $d$th power of the determinant in $u,x$ and by the $(d-1)$st power in $w,y$. If (8) holds, then $H=0$.

**Proof.** It suffices to use four coordinates. Any four arguments lie in a subspace of dimension at most four, and the transfers under consideration commute with restriction to that subspace. In smaller dimension one may pull back polynomials along a surjection from a four-dimensional space.

By matrix Cauchy the space of these polynomials is
$$
             \mathbf S_{(d,d)} V\otimes\mathbf S_{(d-1,d-1)} V .
$$
In four letters its constituents occur once each and are indexed by
$$
         (2d-1-s,\,2d-1-r,\,r,\,s),\qquad 0\le s\le r\le d-1 .       \tag{9}
$$
For clarity, apply Littlewood–Richardson to $(d,d)$ with content $(d-1,d-1)$. Write $i\ge j$ for the numbers of boxes added in the top two rows. The first row of the skew diagram is all ones and the second all twos by the word condition and column strictness. The fourth row of length $s$ must be all twos under ones. Hence $s\le d-1-i$. In the third row the twos are read first, so there are at most $i-j$ of them. Thus $s\ge d-1-i$ as well. Counting gives $s=d-1-i$ and $r=d-1-j$ in the third row. These lengths give exactly one legal filling for each pair in (9).

For a pair of vectors let $[u,x]_{ij}=u_i x_j-u_j x_i$. Define
$$
 \begin{gathered}
        p=[u,x]_{12},\qquad q=[w,y]_{12},\\
        B=p[w,y]_{13}-[u,x]_{13}q,\qquad
        C=\det(u,x,w,y) .
 \end{gathered}
$$
A highest polynomial for (9) is
$$
                   h_{r,s}=p^{d-r}q^{d-1-r}B^{r-s} C^s .            \tag{10}
$$
Indeed $B$ has weight $(2,1,1,0)$ and is fixed by adding an earlier coordinate to a later one. For the third coordinate raised from the second, the two added products cancel. All other factors are initial minors. The weights and two determinant characters now follow by multiplication.

The kernel of $E_{wx}-E_{uy}\tau$ is invariant under the simultaneous letter group. By multiplicity one it suffices to test (10). Evaluate at
$$
      u=e_1,\qquad x=e_2,\qquad w=e_1+e_2+e_4,\qquad y=e_2+e_3 .
$$
Here $p=q=B=1$, $C=-1$, $[u,w]_{12}=1$ and $[u,w]_{13}=0$. Both transfers kill $C$, and
$$
           E_{wx}p=1,\qquad E_{wx}B=1,\qquad
           E_{uy}q=-1,\qquad E_{uy}B=0
$$
at this point. Exchanging the pairs preserves $C$, exchanges $p,q$ and negates $B$. Consequently
$$
       C^{-s}(E_{wx}h_{r,s}-E_{uy}\tau h_{r,s})
                     =(d-s)+(-1)^{r-s}(d-r)
            =
            \begin{cases}
                 2d-r-s,& r-s\ \text{even},\\
                 r-s,& r-s\ \text{odd}.
            \end{cases}                                             \tag{11}
$$
Both values are strictly positive. This proves the lemma. $\square$

Equations (7)–(8) now give $H=0$ for all spectator values. The injectivity of (6) gives $P=0$, finishing Theorem 2.

## 5. Two equal omissions

Work in $a$ letters, with $a$ old covectors $v_j$ and a new one $u$. For a symmetric input $G$ homogeneous of slot degree $a+1$, use
$$
     D=\prod_{j=1}^a E_{u v_j},\qquad
     M G=\operatorname{Av}_{a+1}D G .
$$
This gives (1) provided it is injective on the indicated part. Put $\Delta=\det(v_1,\ldots,v_a)$, with $\Delta^*$ its constant-coefficient differential operator. The [two-column identity](../plane-transfer/Plane.md#2-why-the-two-columns-survive-averaging) is
$$
                    (a+1)(\Delta^*)^2 M G=D(\Delta^*)^2 G .         \tag{12}
$$
Indeed on symmetrized products of powers of forms $\ell_j$, a changed receiver leaves the product of all $\ell_j$ in one old position and powers of all but one of the $\ell_j$ in the others. The first determinant of derivatives must use the missing label in the product or it vanishes by repetition. The second then vanishes. On the original term the derivatives commute with $D$.

For $\lambda_a\ge2$, multiplication by $\Delta^2$ identifies the symmetric component at $\mu=\lambda-(2^a)$ of slot degree $a-1$ with the one at $\lambda$ of degree $a+1$ up to determinant twist. Indeed it shifts both labels of the square matrix Cauchy decomposition and preserves slot symmetry. Its adjoint gives an isomorphism in reverse. On the residual polynomial $D$ is, up to a nonzero scalar, substitution of one linear factor into an input of degree $a$ on degree-$(a-1)$ forms. Its kernel is exactly $\mathcal K_{a-1}(V)$. For even $a\ge4$ this vanishes by (3). For $a=2$ it vanishes because all linear forms already have a linear factor. This proves Theorem 1 for even $a$, since stable multiplicities at $\lambda$ are unchanged in dimension $a$.

**An intermediate estimate.** Irrespective of parity, (2) and (12) bound the possible loss on the multiplicity space at $\lambda$ by
$$
              [\mathbf S_{(d,d,d)} V\otimes S^d(S^{d-2} V)]_\mu,
                      \qquad d=a-1\ge2 .                             \tag{13}
$$
For instance $\lambda_3<a+1$ forces this bound to vanish by diagram containment. This is a separate test from the [plane restriction](../plane-transfer/Plane.md#1-two-statements), which allows the third row to grow quadratically.

## 6. Why a second test is needed

For even $d$ and $\dim V=d+1$ the symmetric polynomial
$$
                   \det(v_1,\ldots,v_{d+1})^d
$$
gives a nonzero element of $\mathcal K_d(V)$ in the polarized model. In applying one transfer from every slot to the same receiver, at least two derivatives hit one determinant factor, which then has repeated columns. This example is detected in (2) by injectivity. Thus removing the parity assumption in (3) in arbitrary dimension is impossible. A kernel in the reduced transfer does not imply a loss in the averaged map, and neither would establish a failure of the ordinary multiplicity comparison.

We next give a second identity on the same input. It supplies the sign needed when $d$ is even.

## 7. Different omissions

Continue with $a=d+1$ and name the old slots $x,y_1,\ldots,y_d$. Put
$$
 \begin{aligned}
   \Delta_x^*&=\det(\partial_x,\partial_{y_1},\ldots,\partial_{y_d}),
    &\Delta_u^*&=\det(\partial_u,\partial_{y_1},\ldots,\partial_{y_d}),\\
   f&=(\Delta_x^*)^2 G,
    & T&=\prod_{i=1}^d E_{u y_i}\, f .
 \end{aligned}
$$
Thus $T$ has degrees $d,d$ at $u,x$ and $d-1$ at the $y_i$. Let $s_{vw}$ exchange two slots and set
$$
                      A_i=E_{u y_i}s_{u y_i}
$$
on these degrees. This map is self-adjoint and invertible by (4), since after the swap a transfer from $d$ into $d-1$ is injective between spaces of equal dimension.

**Lemma 4.** With the indicated order of columns,
$$
        (a+1)\Delta_x^*\Delta_u^* M G
             =\left(I+s_{ux}-\sum_{i=1}^d A_i^{-1}\right)T.           \tag{14}
$$

**Proof.** Take $G$ to be the normalized symmetrization of powers of a list of $a$ linear forms $\ell_j$, each to power $a+1$. Let $L=\prod_j\ell_j$ and $c$ be the determinant of the list. First applying $D$ gives $(a+1)^a$ times $L(u)$ times the normalized average of powers of the forms, now to exponent $a$. Multiplying the final average by $a+1$ gives a sum over the position of $L$. For comparison, $f$ is the normalized symmetrization of the powers to exponent $d$, multiplied by $((a+1)a)^a c^2$.

Index each average by assignments of the labels to $x,y_1,\ldots,y_d$. If $L$ is placed elsewhere than $u$, its position's assigned label goes to $u$. In the term with $L$ at $u$, the derivative determinant with first column $u$ must take the label at $x$ out of $L$. Its orientation is the same as that of the other determinant. The power derivatives contribute $a^{d+1}d^d$. Thus with the initial $(a+1)^a$ and the squared determinant, the resulting term is $T$. Placing $L$ at $x$ gives $s_{ux}T$ by the same rule.

Suppose $L$ is at $y_i$. The determinant starting at $x$ must take the label now at $u$ out of $L$, and the one starting at $u$ must take the label at $x$. The lists in the two determinants differ by the transposition of their first and $y_i$ columns, giving $-c^2$. The power derivatives now contribute $a^{d+1}d^{d-1}$. The remaining powers at $x,u$ have exponent $d$ and the product at $y_i$ omits just their two labels. This is exactly the negative of
$$
       A_i^{-1}T=s_{u y_i}\prod_{j\ne i} E_{u y_j} f,
$$
including the factor $d^{d-1}$ from the $d-1$ transfers. All assignments have the same normalization in these comparisons. This proves (14) on a spanning set. $\square$

## 8. The sign of a compressed inverse

Use three slots $u,x,y$ of degrees $d,d,d-1$. Put $A=E_{uy}s_{uy}$. Write $\Pi$ for orthogonal projection onto the subspace transforming by the determinant to power $d$ in $u,x$. Equivalently, average over the special unitary group on these two slots. Its invariants equal the special linear invariants by complexifying the Lie algebra. The slot action is unitary for the Fischer product.

**Lemma 5.** On the determinant subspace, $\Pi A^{-1}\Pi$ is negative semidefinite if $d$ is even.

**Proof.** Assume at least three letters, which suffices for the application. By Pieri the subspace is
$$
       \mathbf S_{(d,d)} V\otimes S^{d-1}V =
           \bigoplus_{t=0}^{d-1}\mathbf S_{(2d-1-t,d,t)} V .
$$
The compression commutes with the letter group and is therefore scalar on each summand. With $m=d-t$ a highest polynomial for the summand indexed by $t$ is
$$
            J^t [u,x]_{12}^{m}\, y_1^{m-1},\qquad
                     J=\det(u,x,y)_{123},
$$
where the determinant uses the first three coordinates. Both $E_{uy}J=0$ and $s_{uy}J=-J$. Hence if $A_m$ denotes the corresponding operator on degrees $m,m-1$ at $u,y$, then
$$
               A^{-1}(J^t g)=(-1)^t J^t A_m^{-1}g .
$$
The group average also passes through $J^t$ since the special unitary group on $u,x$ fixes $J$. This argument does not require multiplication by $J^t$ to preserve the metric. It remains to compute the compression in two letters on $[u,x]_{12}^m y_1^{m-1}$, then multiply the scalar by $(-1)^t$.

In the binary space put $U=S^m\mathbb C^2$, $Y=S^{m-1}\mathbb C^2$. In the $u,x$ slots the normalized determinant power $[u,x]_{12}^m$ spans the determinant subspace of $U\otimes U$. In orthonormal monomial bases it is the sum of $m+1$ paired basis tensors with coefficients $(-1)^i/\sqrt{m+1}$, by the binomial expansion and factorial norms. Consequently compression of $A_m^{-1}$ on $u,y$ to this line in $u,x$ gives
$$
                \frac{1}{m+1}\operatorname{Tr}_U(A_m^{-1})
$$
on $Y$. The partial trace is scalar by unitary equivariance. Thus the scalar before the sign is $\operatorname{Tr}(A_m^{-1})/(m(m+1))$.

On $U\otimes Y$ the summands of shapes $(2m-1-j,j)$ for $0\le j<m$ have dimensions $2(m-j)$. On their highest polynomials $[u,y]_{12}^j u_1^{m-j}y_1^{m-1-j}$, the swap and transfer give the eigenvalue $(-1)^j(m-j)$ for $A_m$. Therefore the full scalar at index $t$ is
$$
       \boxed{\displaystyle
              \frac{2(-1)^t}{m(m+1)}\sum_{j=0}^{m-1}(-1)^j .}        \tag{15}
$$
If $d$ is even this is zero for even $m$ and strictly negative for odd $m$, since then $t$ is odd. This proves the lemma. $\square$

## 9. Finishing the comparison

Take $a$ odd, so $d$ is even. Suppose $MG=0$ on the component of Theorem 1. By (12), $D f=0$. Therefore $E_{ux}T=0$ and $T$ transforms by determinant power $d$ in $u,x$ by (4). In particular $s_{ux}T=T$. Pair (14) with $T$. Lemma 5 applies separately to each $y_i$, treating all other slots as spectators. We obtain
$$
          0=2\|T\|^2-\sum_{i=1}^d\langle T,A_i^{-1}T\rangle
                                 \ \ge\ 2\|T\|^2 .
$$
Hence $T=0$. The $d$ transfers forming $T$ are injective by (4), so $f=0$. The adjoint determinant isomorphism of Section 5 now gives $G=0$. Together with the even $a$ argument this proves Theorem 1 for every $a\ge2$.

Recovering $G$ from $f$ uses two full columns. The argument leaves open the last part one, fewer than $a$ rows, and the general degree gap. It makes no assertion about the rank of the canonical Foulkes–Howe map. See the [checks](README.md) and [internal review](REVIEW.md).
