# From coalesced factors to a general product

We prove [Theorem 2](Proof.md#2-a-projection-for-the-deficit-hook). Throughout $b\ge18$ is even, $1\le t\le3$, and $N_0=b/2-1\ge8$.

## 1. Separating linear coefficients

If every three of the $\ell_i$ are independent then the spaces $\ell_i^{b-1}U$ in $\operatorname{Sym}^b U$ form a direct sum. Fix $i$, place the other $b-1$ indices on a circle and for every adjacent pair take a linear functional on $U$ vanishing on that pair but nonzero on $\ell_i$. Their product $Q_i$ has degree $b-1$ and vanishes at least twice at each other form. Thus $Q_i(\partial)$ kills every other summand. On $\ell_i^{b-1}v$ it gives
$$
       (b-1)!\bigl(Q_i(\ell_i)v+(dQ_i)_{\ell_i}(v)\ell_i\bigr).
$$
This operator on $v$ is invertible, by the induced scalar on $U/\langle\ell_i\rangle$ and Euler's identity on $\ell_i$. In particular it recovers the linear coefficient of any sum of this kind, also with auxiliary variables present.

We will also use directness of the spaces $\ell_i^{b-1}\operatorname{Sym}^2 U$ for general forms. Use consecutive triples on the circle in place of pairs and assume any four forms independent. The polynomial $Q_i$ now vanishes at least three times at every other form. The full pairing of $\ell_i^{b-1}p$ with $Q_i R$ as $R$ ranges over quadrics is nondegenerate in $p$. Indeed it tests $p$ against the second derivatives of $Q_iR$ at $\ell_i$ up to a fixed nonzero factor. If all second derivatives of a homogeneous polynomial vanish there, its value and first derivatives vanish as well by Euler's identity. Since $Q_i(\ell_i)\ne0$, the only quadric $R$ giving zero second jet of $Q_iR$ there is zero. Equal dimensions prove the assertion.

## 2. A first variation in dimension $N_0$

Take coordinates $x_j$ and
$$
          d=(2^{N_0-2},3,3),\qquad D_0=x^d .
$$
Here exponents on entries in a list denote repetitions. The [coalesced calculation](Words.md) proves that the kernel for $m=b$ at $D_0$ consists of exactly those hook weights $h$ with some $d_j+h_j>b$. The index $j$ is unique, since $|h|=b+t$ and $2(b-2)>b+t$. In such a weight put
$$
           h_j=b-u,\qquad 0\le u<d_j,\qquad
           v=(h_p)_{p\ne j},\qquad |v|=t+u.
$$

Fix a cyclic successor $i=i(j)$ for each $j$ and deform to
$$
                 D(\tau)=\prod_j(x_j^{d_j}+\tau x_{i(j)}^{d_j}).
$$
Each product splits over $\mathbb C$. Write $L_0,L_1$ for the constant and linear coefficients of $P_{D(\tau),b}$. The generic nullity is at most
$$
                 \dim\{f\in\ker L_0:L_1 f\in\operatorname{im}L_0\}.
                                                                    \tag{1}
$$
Indeed one eliminates an invertible block of size $\operatorname{rank}L_0$. The remaining block has linear term induced by $L_1$ from kernel to cokernel. A nonzero minor of that linear term gives the leading coefficient of the corresponding minor of the remaining block.

Write $g_H$ for the scalar coordinates of [the hook tests](Words.md#1-extracting-one-tall-determinant). Knowing $g_{\{j\}\cup J}$ for all $t$-subsets $J$ outside $j$ determines this weight component of $f$. We put $g_H=0$ when an index in $H$ has weight zero. At $u=0$ each $J$ thus allows at most one weight, with $v=\mathbf 1_J$. For $u>0$ we claim
$$
                   g_{\{j\}\cup J}=0
          \quad\text{unless}\quad v=\mathbf 1_J+u\varepsilon_i .       \tag{2}
$$
Here $i$ may belong to $J$.

Read the output at $j$-degree $b-u$ and outside weight $(d_p)_{p\ne j}+v+d_j\varepsilon_i$. A variation centered at a different kernel index contributes degree at most $3+3+t+2\le11<b-u$ at $j$. Varying a different factor at this same center would leave $j$-degree above $b$. Consequently the only possible variation replaces $x_j^{d_j}$ by $x_i^{d_j}$ on this particular weight. The only old input at the same output weight has hook weight $h+d_j(\varepsilon_i-\varepsilon_j)$.

Assume $v\ge\mathbf 1_J$, write $w=v-\mathbf 1_J$, and pick a zero position $k$ of $v$ different from $i,j$. This is possible since at most $t+u+2\le7$ indices are excluded. Use the tall determinant on $\{j,k\}\cup J$. In both inputs its $A$ entry is forced to be at $k$. Put $c=(d_p)_{p\ne j}-\varepsilon_k$. After the determinant is extracted, the two residual binary words have the following first and second exponents.
$$
\begin{array}{c|c|c}
 & j &\text{outside }j\\ \hline
 \text{variation} &(0,b-1-u)& (c+d_j\varepsilon_i,w)\\
 \text{old} &(d_j,b-1-u-d_j)&(c,w+d_j\varepsilon_i)
\end{array}                                                         \tag{3}
$$
The variation scalar is $\pm d_k g_{\{j\}\cup J}$. Membership in (1) forces the projected variation with this scalar to lie in the line spanned by the projected old word.

To see that the variation is nonzero before multiplying by its scalar, divide the outside positions into two groups of size at least two. In each group the first sum is at least $u$, since $c_p\ge1$ and $u\le2$. Multiply within each group and take order $u$ between the groups. All second letters are used, so exactly one term survives by the [binary operations](../bounded-exceptions/Monomials.md#1-columns-and-projections). Pair the pure result with position $j$ by full contraction.

If $w_i<u$, choose $q\ne i,j$ with $w_q>0$. Divide all positions except $i,j,q$ into two nonempty groups. The inputs there agree. Multiply within the groups and apply order $s=u-w_i-w_q\le u-1$. Again all second letters are consumed and each first sum is at least $s$. The pure first result has degree at least $u-s$, since there are $N_0-3\ge5$ positions with positive first entries. Apply order $u-s$ against position $i$. This kills the variation since $w_i<u-s$. It is nonzero on the old input since $w_i+d_j\ge u$. Multiply together all remaining outside factors on the old line. They give exponents $(b-1-d_j-u,d_j)$ complementary to those at $j$. Full contraction finishes the separation. This proves (2).

There are therefore at most $\binom{N_0-1}t$ free coordinates per $j,u$. The bound (1) is at most $b\binom{N_0-1}t$. The forced subspaces of [Theorem 2](Proof.md#2-a-projection-for-the-deficit-hook) are independent for general products by Section 1 and give the matching lower bound. Nonvanishing of a rank minor is open in the tuple of linear forms, so this proves the equality for general tuples in dimension $N_0$.

## 3. Passing to all larger dimensions

Let $\dim U>N_0$, take a fixed three-dimensional subspace $W\subset U^*$ and assume that every triple of forms restricts independently to $W$. Choose the separating operators $Q_i$ of Section 1 using directions in $W$. Assume also that the tuple restricts to a good tuple on a general $N_0$-plane $E$ containing $W$. Both are open dense conditions. For the latter one can first fix one such plane and use surjectivity of restriction of tuples, then vary the plane in the irreducible Grassmannian of planes containing $W$.

Suppose $f\in\ker P_{D,b}$. Form $B_i(Y,Z)$ by applying $Q_i(\partial_Y)$ to $f$ and inverting the operator in Section 1 on the resulting linear coefficient in $Y$. This construction commutes with restriction to $E$, since the differentiating directions are in $W$ and the inverse uses only the scalar $Q_i(\ell_i)$, the form $\ell_i$ and the derivative $(dQ_i)_{\ell_i}\in W$. On a general such $E$ the projection commutes with restriction and Section 2 gives
$$
             f=\sum_i\ell_i(Y)^{b-1} B_i(Y,Z),\qquad
      B_i\ \text{alternating in }Y,Z,\qquad \ell_i\wedge B_i=0 .
$$
These are polynomial identities on the planes, hence hold on all planes containing $W$ by density. Every choice of $t+2$ arguments lies in such a plane since $3+t+2\le8\le N_0$. The identities therefore hold globally. An alternating form killed by wedging with $\ell_i$ has factor $\ell_i$, as is immediate in a basis beginning with this letter. This proves (2) of the main draft in every required dimension.

## 4. Dropping the first hook row by one

Suppose $f\in\ker P_{D,b-1}$. For any $v\in U$, multiplication by $v(Y)$ keeps $f$ highest and gives $v(Y)f\in\ker P_{D,b}$. Indeed by Pieri the only intermediate shape in
$\operatorname{Sym}^b U\otimes\mathbb S_{(b-1,1^t)}U$ contained in $(b,b,1^t)$ is $(b,b-1,1^t)$. The alternative obtained by deleting the bottom box has second row $b$, impossible for that horizontal strip. Equivalently one can decompose the product on the row group before inserting the last letter.

For each coefficient $p(Y)$ of a $Z$ monomial in $f$, Sections 1–3 give unique linear forms $q_i(v)$ depending linearly on $v$, with
$$
               vp=\sum_i\ell_i^{b-1}q_i(v).
$$
Multiplying by $w$ and interchanging $v,w$ gives $wq_i(v)=vq_i(w)$ separately for each $i$, by the quadratic separation in Section 1. Thus $q_i(v)$ is a scalar multiple of $v$ with scalar independent of $v$. Reassembling the coefficients, we have
$$
          f=\sum_i\ell_i(Y)^{b-1}p_i(Z).
$$
For every $v$ the linear coefficient $v(Y)p_i(Z)$ must be alternating in $Y,Z$ by uniqueness and (2) of the main draft. Setting $Y=Z_1$ forces $p_i=0$ since $t\ge1$. This proves the remaining assertion of Theorem 2. $\square$
