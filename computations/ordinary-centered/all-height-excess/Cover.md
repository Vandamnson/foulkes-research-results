# Choosing the columns that cover the sites

Research note of 14 December 2026, included here with the argument of 30 December. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. This is the covering criterion used in [Section 4](Proof.md).

Let $2\le a<b$ and $\lambda=(L,\rho)\vdash ab$ have at most $a$ rows. Put $w=\lambda_2=a+k$ with $k\ge1$. Use the column heights $c_1\ge\cdots\ge c_w$ of $\rho$ and the numbers
$
 H=c_1=\ell(\lambda)-1,\qquad D=\sum_{j=a+1}^{a+k} c_j
                =\sum_{i=2}^{a}(\lambda_i-a)_+ .
$
Here $k$ measures second-row excess and may differ from $b-a$.

**Proposition.** The ordinary Foulkes inequality
$
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$
holds under either hypothesis
$
 \begin{array}{ll}
 H>D+k & (b=a+1),\\
 H>D   & (b\ge a+2).
 \end{array}                                                     \tag{1}
$
More precisely, centered restriction is surjective onto the entire unrestricted space in this range. For example when $b\ge a+2$ and $\lambda_2=a+2,\lambda_3=a+1,\lambda_4\le a$, only $H\le3$ remains by this test. For $\lambda_2=\lambda_3=a+2$ and $\lambda_4\le a$ the remaining heights are $H\le4$.

The proof combines a choice of the covering columns by determinant exchange with an exact spanning test for the other columns. Both steps matter. Fixing arbitrary columns to cover the labels could use up the shortest ones. The earlier [height argument](../dual-count/Height.md) relied on a different bound for the columns left over.

## 1. Two vanishing conditions

We recall the setup to make the proof self-contained. Use a complex vector of letter variables at each of $j$ sites, with at least $H$ letters. Let $U_j$ be the space of highest polynomials of type $\rho$ in these letters which are symmetric under permutations of the sites and invariant under simultaneous translations. Let $F_{j,d}$ impose degree at most $d$ separately at each site. For $jd-|\rho|\ge w$,
$
 \dim F_{j,d}=[s_{(jd-|\rho|,\rho)}] h_j[h_d].
$
Indeed one adds a new initial letter and homogenizes each site to degree $d$. The highest equations raising to the new letter are exactly infinitesimal translation invariance after setting this letter to one. The other equations are unchanged. The specialization is injective in the given multidegrees, including the shifted degrees of the equations, and homogenization reverses it.

Centering the input sites by subtracting their mean identifies $U_j$ with the corresponding highest space of symmetric polynomials on configurations whose sum is zero. Appending $b-a$ zeros on these configurations induces a surjection $\pi:U_b\to U_a$. For this, an invariant on centered sites extends by centering. Symmetric polynomials on arbitrary sites are spanned by products of sums of single-site monomials of positive degree and constants. Products expand into sums with distinct site indices and terms with fewer indices, proving the assertion inductively. These sums extend from $a$ to $b$ sites compatibly with appending zeros. Semisimplicity for the letter action gives surjectivity on highest spaces.

It suffices to show $\pi(F_{b,a})=U_a$. Otherwise take a nonzero functional on $U_a$ vanishing on that image. Put $\Omega=\{1,\ldots,b\}$ and let $V$ be the sum-zero space in $\mathbb C^\Omega$. Use
$
 v_i=e_i-\mathbf1/b,\quad v_I=\bigwedge_{i\in I}v_i,\quad
 \Delta_A=\bigwedge_{i\in A\setminus\{z\}}(e_i-e_z),\quad z\in A .
$
Orders and the choice of base affect only signs. Map $\bigotimes_{j=1}^w\bigwedge^{c_j}V$ onto $U_b$ by taking the product of minors on the initial $c_j$ letters evaluated on the wedge arguments, then averaging over site permutations. Before averaging, the image is the full highest space of type $\rho$ on centered sites. In fact that space is irreducible under $\mathrm{GL}(V)$ by Cauchy decomposition, and the equivariant map is nonzero by using initial basis wedges. Averaging takes its invariant part.

Pullback through $\pi$ and this map gives a nonzero multilinear functional $G$. We have
$
 \begin{array}{ll}
 G((v_{I_j})_j)=0 &\text{if }|\bigcup_j I_j|>a,\\
 G((\Delta_{A_j})_j)=0 &\text{if each label is omitted from at least } k
                              \text{ of the } A_j .
 \end{array}                                                     \tag{2}
$
In the first case some column in each product evaluates at an appended zero. In the second, differences are unchanged by centering and every minor has degree at most one in each of its $c_j+1$ labels. This follows also by writing it as an affine determinant with a row of ones. Thus the product has degree at most $w-k=a$ at each site. Either test holds with other slots arbitrary if the specified slots alone force it, since both types of wedge span.

## 2. A prescribed cover

Choose a nonzero coordinate evaluation of $G$ with the largest possible union $U$, of size $u\le a$. Necessarily $u\ge H$. Put
$
                         f=u-H+1 .
$
Among such evaluations choose one maximizing the size of the union of the first $f$ columns. **These first $f$ columns cover $U$.**

Indeed, if some label $x$ is missed, one of the first $f$ columns $J$ has no label private to it within that group. Otherwise there would be at least $H+f-1=u$ labels, counting the first column and a private label of every other column. Pick a later column $I$ containing $x$. The following exchange holds, with replacements made in place and the other slots suppressed,
$
 G(J,I)=\sum_{t\in J}G(J[t\leftarrow x],I[x\leftarrow t]).         \tag{3}
$
Here a displayed list means a wedge of the corresponding $v_i$. For each product of minors, expand the vector indexed by $x$ in the basis given by $J$ on its first $|J|$ rows, and apply Cramer's rule. Restriction to the first $|I|\le |J|$ rows gives (3). This is a polynomial identity on arbitrary vector columns by density and therefore holds also at dependent inputs, after averaging and applying the functional. A nonzero summand preserves the whole union and enlarges the first union, a contradiction.

Fix the first $f$ arguments. In the remaining slots any use of $v_i$ for $i\notin U$ now gives zero, by maximality of $u$ and multilinearity. Hence the remaining functional is nonzero on exterior powers of
$
 V/\langle v_i:i\notin U\rangle \ \simeq\ V_U,
 \qquad v_i\mapsto u_i=e_i-\mathbf1_U/u\quad(i\in U),
$
where $V_U$ is the sum-zero space on $U$. The description follows from the unique relation $\sum_i v_i=0$. In particular each remaining height is at most $u-1$. There are
$
                 g=w-f=a-u+H+k-1                                \tag{4}
$
remaining slots, including the $k$ shortest since $f\le a$.

## 3. An exact spanning criterion

Let $g\ge k\ge1$, $0\le h_1\le\cdots\le h_g\le u-1$, $u\ge1$. In $\bigotimes_{j=1}^g\bigwedge^{h_j} V_U$ take all tensors of coordinate wedges $u_{I_j}$ in which each label of $U$ is omitted at least $k$ times. These span if and only if
$
                       g\ge\sum_{j=1}^k(1+h_j).                  \tag{5}
$

To prove sufficiency take an arbitrary nonzero functional. Choose a nonzero coordinate evaluation maximizing $\sum_{i\in U}\min(k,d_i)$, where $d_i$ counts omissions of $i$. If $d_x<k$, put $P=\{i:d_i\le k\}$ and $p=|P|$. Each column misses a member of $P$. Indeed in any column containing all of $P$, expand $u_x=-\sum_{t\ne x}u_t$. Duplicates give zero, while every replacement by a formerly omitted $t$ increases the score since $d_t>k$. Hence
$
 kp-1\ \ge\sum_{i\in P}d_i
        \ \ge\sum_{j=1}^g\max(1,p-h_j)
        \ \ge\sum_{j=1}^k(p-h_j)+(g-k)\ \ge kp .
$
This contradiction proves the claim.

Conversely if (5) fails, put $p=1+h_k$ and take any $P$ of that size. The bound $\sum_j\max(1,p-h_j)\ge\sum_{j=1}^k(p-h_j)+(g-k)$ is an equality at this $p$, so $\sum_j\max(1,p-h_j)<kp$. In slot $j$ take a decomposable alternating form using $\min(h_j,p-1)$ independent differences of coordinate covectors on $P$, and extend the list to $h_j$ independent covectors on $V_U$. For a nonzero evaluation the set $I_j$ must contain at least $\min(h_j,p-1)$ labels of $P$, because the prescribed covectors vanish on all other $u_i$. Thus the slot omits at most $\max(1,p-h_j)$ members of $P$.
The product of the forms is nonzero but kills every proposed tensor by the strict bound on the total omissions in $P$. This establishes necessity for this spanning problem alone.

## 4. Returning to the difference test

When $b-u\ge2$, (1) and (4) give $g\ge D+k\ge2k$. By (5) we have a nonzero evaluation of the remaining functional omitting each inside label at least $k$ times. Lift each $u_I$ to $\Delta_{I\cup\{z\}}$ with $z\notin U$. Use one outside base on $k$ slots and a different outside base on all others. Each outside label is omitted at least $k$ times as well. This contradicts (2).

When $b-u=1$ we have $u=a$, $b=a+1$ and $g\ge D+2k$. First fix the $k$ tallest remaining slots to differences entirely on $U$ preserving a nonzero functional. This is possible by spanning in $V_U$. The $g-k$ others still include a choice of the $k$ shortest. Apply (5) to these $g-k$ slots and lift using the unique outside base. It is omitted by the slots just fixed. Again (2) gives a contradiction, proving (1).

## 5. Implications and limits

The new bound replaces $H\le (k+1)(D+k)+k-2$ of the earlier height argument by $H\le D+k$ in the adjacent case and $H\le D$ for the other gaps. In particular a counterexample would need
$
      \#\{i\ge2:\lambda_i>a\}\ \ge\
         \lceil H/k\rceil-\mathbf1_{\{b=a+1\}},
$
since $D\le k\#\{i\ge2:\lambda_i>a\}$. No condition on the intervening row lengths is used.

The bound can be vacuous for shapes with many tied long rows. For instance when $k=2$ and every tail row equals $a+2$, $D=2H$. The necessity in Section 3 does not establish a necessary condition for surjectivity. Moreover surjectivity onto the whole unrestricted space can fail even when the ordinary coefficients agree, as in [the adjacent even example](../dual-count/Corrections.md).
