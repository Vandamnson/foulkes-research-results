# Projection against a product of odd degree

Companion to [the comparison](Proof.md). Let $a\ge11$ be odd and $\dim U=N\le a$ with
$$
           N\ge a/2\qquad\text{or}\qquad N\ge256M,\qquad M=\lceil a/N\rceil .
$$
For a product $D=\ell_1\cdots\ell_a$ of general elements of $U$, let
$$
   L_{D,m}:\operatorname{Sym}^m U\longrightarrow \mathbb S_{(a,m)}U
$$
be multiplication into the indicated Pieri component of $D\otimes f$ for $0\le m\le a$. Equivalently take binary row type $(a,m)$ in $D(Y)f(X)$ by matrix Cauchy.

**Theorem.**
$$
            \ker L_{D,m}=
            \begin{cases}
               0 & m<a,\\
               \langle D,\ell_1^a,\ldots,\ell_a^a\rangle &m=a .
            \end{cases}                                               \tag{1}
$$
The displayed generators are independent. The extra $D$ is essential for odd $a$.

At $m=a$ we can evaluate the map by sending elements of $U$ to two-component columns and summing the products of determinants over all matchings of the $a$ first factors to the $a$ second factors. This is the [Pieri realization](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms) by symmetry and multiplicity one. The determinants vanish in every matching against $\ell_i^a$, and interchange of the two lists negates the answer. This proves inclusion in the kernel. Independence follows by restriction to one hyperplane as in [the comparison](Proof.md#4-the-exact-loss).

## 1. A coalesced product

Use a basis $x_1,\ldots,x_N$, and choose positive $d_i$ summing to $a$, differing by at most one. Put $D_0=x^d$. By the [binary monomial lemma](Monomials.md), for $|h|=a$,
$$
     L_{D_0,a}(x^h)=0 \quad\Longleftrightarrow\quad
             h=d\quad\text{or}\quad d_j+h_j>a\text{ for some }j .
$$
Distinct $h$ have distinct output weights. Thus the kernel has basis $D_0$ together with
$$
            x_j^{a-t}x^v,\qquad 0\le t<d_j,\quad |v|=t,\quad v_j=0 .      \tag{2}
$$
The index $j$ in (2) is unique, and $2M<a$. Use a one-parameter family
$$
 D(\tau)=\prod_{j:d_j=1}x_j\ \prod_{j:d_j\ge2}(x_j^{d_j}+\tau g_j^{d_j}),
                    \qquad g_j=\sum_{i\ne j} x_i .
$$
Over $\mathbb C$ each product splits into $a$ linear factors. Denote the constant and linear coefficients of $L_{D(\tau),a}$ by $L_0,L_1$. The generic nullity is at most
$$
                 \dim\{f_0\in\ker L_0:L_1f_0\in\operatorname{im} L_0\}.   \tag{3}
$$
Indeed eliminate a maximal invertible block of $L_0$ in the family. The remaining block starts with $\tau$ times the induced map from kernel to cokernel, so any nonzero minor of this induced map gives a nonzero leading coefficient. This is the same first variation as in [the double-factor calculation](../one-deficit/Comparison.md#5-separating-the-double-factors). We allow all multiplicities through $M$.

## 2. A coefficient at distance t from the top

Fix $j$ and $1\le t<d_j$. Abbreviate $d_j$ by $d$ in the rest of this section and put $c=(d_i)_{i\ne j}$. Write the corresponding part of $f_0$ as
$$
                     x_j^{a-t}\sum_{|v|=t} u_v x^v
$$
in the outside variables. Read weights of $L_1f_0$ with $j$th entry $a-t$. Only the first variation replacing $x_j^d$ by $g_j^d$ on this part contributes. Indeed the other variations on a term centered at $j$ leave its entry above $a$. Terms centered elsewhere have $j$th entry at most $3M-1$, and the term $D_0$ gives at most $3M$. We have $3M<a-M+1$ in both ranges.

For an outside vector $w$ of size $d+t$ read outside weight $c+w$. The old image at that weight is spanned by the single projection using
$$
        D_0=x_j^d x^c,\qquad f=x_j^{a-t-d}x^w .
$$
The first variation at the weight is the sum of projections using
$$
       x^{c+w-v},\qquad f=x_j^{a-t}x^v,\qquad
           b_v=u_v\binom{d}{w-v}\quad (v\le w,\ |v|=t)                 \tag{4}
$$
as first input, second input and coefficient, respectively.

We compare these projections for $w$ supported on at most $t+1$ letters. Choose a set $J$ of outside letters disjoint from this support with $C=\sum_{i\in J}c_i\ge t$. This is possible since $N-1-(t+1)\ge t$ in both ranges. Evaluate $x_j$ at $(0,1)$ and each outside $x_i$ at $(1,z_i)$. For a fixed $i$ in the support of $w$, set $z_i=z$, set $z_h=y$ on $J$ and set all other $z$ values to zero.

In general at this weight write $s$ for the first input's $j$th exponent, $A$ for its outside exponents, and $B$ for those of the second input. Then $|A|=a-s$, $|B|=s+t$, $A(J)=C$, $B(J)=0$. Ignore a nonzero scalar depending only on $a,s,t$. The determinant sum is the average of the product of $t$ differences
$$
                                z_{\rm second}-z_{\rm first}
$$
for independent ordered samples of $t$ occurrences without replacement from $A,B$. Indeed there must be no pair $jj$. Exactly $t$ pairs avoid $j$ altogether, with all remaining determinants giving a fixed sign. Normalizing each sum to have coefficient one at $y^t$ is possible since that coefficient in the average is $(-1)^t C_{\underline t}/(a-s)_{\underline t}$, with falling factorials. After this normalization the coefficient of $z y^{t-1}$ is
$$
                   \frac{t}{C-t+1}
                       \left(A_i-\frac{a-s-t+1}{s+t}B_i\right).          \tag{5}
$$
In fact the other $t-1$ pairs must have first occurrence in $J$, then the last factor uses a first occurrence at $i$ or a second occurrence there with opposite sign. This formula includes both contributions when both occur, giving cancellation.

Within (4) the normalization is common since $s=0$ throughout. Membership in the old image forces equality of (5) summed with coefficients $b_v$ to the old value multiplied by $\sum b_v$, by comparison at $y^t$. Substituting $(A,B)=(c+w-v,v)$ and $(c,w)$ gives
$$
                \sum_{v\le w} b_v v_i =
                         \frac{t}{d+t}w_i\sum_{v\le w} b_v .             \tag{6}
$$
No division by the sum of the $b_v$ is used.

## 3. Solving the coefficient conditions

Fix one outside index $i$. For any $v$ of size $t$ use $w=v+d\varepsilon_i$ in (6). The support condition holds. Among the contributing indices $v'$ the unique one with smallest $i$th entry is $v$ itself. If $v_i<t$, its coefficient in the difference in (6), as a multiple of $u_v$, is
$$
                       v_i-\frac{t}{d+t}(v_i+d)
                           =\frac{d(v_i-t)}{d+t}\ne0 .
$$
Descending in $v_i$ shows that the whole list is determined by $u_{t\varepsilon_i}$. Thus at most one dimension remains for each $j,t$ in (2), also true at $t=0$. Together with $D_0$ this gives at most $1+\sum_j d_j=a+1$ in (3). The generic rank over all tuples is at least this family's generic rank, proving the upper bound in (1) at $m=a$.

## 4. Lower degrees

If $f\in\ker L_{D,m}$, then every multiple of $f$ in degree $a$ lies in $\ker L_{D,a}$ by Pieri. Only $(a,m)$ among the shapes in the first product can be contained in $(a,a)$. At $m=a-1$, take the kernel in $U$ of the coefficient of $D$ in $u f$ as $u$ varies. Its dimension is at least $N-1>2$. Choose $u$ there outside the finitely many spans of pairs of the $\ell_i$. The identity $u f=\sum c_i\ell_i^a$ restricted to $u=0$ forces all $c_i=0$ by interpolation since the restricted forms are nonzero and pairwise nonproportional. Thus $f=0$. Multiplication up to degree $a-1$ finishes all lower degrees. $\square$
