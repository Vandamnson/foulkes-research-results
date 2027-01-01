# Two local isometries

Use the notation of the [main proof](Proof.md#1-the-source-test). We work in the orthonormal monomial basis for the factorial inner product. In particular if $|t\rangle$ denotes the normalized monomial with exponent $t$ in a given letter, its derivative is $\sqrt t\,|t-1\rangle$ and multiplication is the adjoint.

Throughout this supplement we add **one** letter $z$. The extension to $g$ letters and the dimension gain are in [Tags](Tags.md). The original site character is preserved by taking the same isometry at every site.

## 1. Compression and a useful norm identity

For a product $U=\bigotimes_l U_l$ of site isometries and $T=\sum_l T_l$ a sum of single-site operators, orthogonality gives
$$
   \|TUf\|^2=\|U^*TU f\|^2+
       \sum_l\left\|(1-U_lU_l^*)T_l U_l f\right\|^2 .                  \tag{1}
$$
In a term indexed by $l$ the other factors are unchanged in the norm on the right. The remainder belongs outside the range in exactly one factor. We use (1) also for a list of operators by summing their squared norms.

A useful bound for a matrix of annihilation operators $(\partial_{i l})_{i,l}$, from a column indexed by sites to one indexed by letters, is $\sqrt{a+M}$ on total degree at most $M$. Multiply by its adjoint. Commuting derivatives past multiplications gives $aI$ plus the block matrix with $i,j$ entry $E_{ji}$. On tensor powers each position contributes a swap of norm one. The same bound holds for one row. A row of multiplication operators in one letter indexed by the sites has norm at most $\sqrt{M+1}$ by the same adjoint test. A column of all derivatives applied to a single polynomial costs the square root of the corresponding total degree. These facts bound the norms of collective operators with diagonal factors inserted between the two single-site operations. They prevent a loss proportional to the number of low rows.

## 2. Lowering the selected excess letter

Set $T_0=\lceil B\rceil+3,\ \theta=1-r/2$. Use a sufficiently large absolute constant $K$ and $C_0^2=1-Kr^2T_0^2$. For $0\le t\le T_0$ define an isometry of the $y$-letter space into the space of $y,z$ by
$$
 V|t\rangle=\sum_{b'\in\{0,1,4,6\}}u_{b'}(t)|t+b'-1,b'\rangle,
 \qquad u_1(t)=C_0\theta^t,\quad u_0(t)=\sqrt{rt}/u_1(t).
$$
Omit the zero-amplitude term at $t=0,b'=0$. The two spare amplitudes are chosen with squared norm $P_t=1-u_1(t)^2-u_0(t)^2$. The original exponent is read from the two output exponents. Each term adds one to the signed site degree. Outside this range take the unchanged term $|t,1\rangle$. The same letter $V$ will denote the product of these maps.

For large $a$ one can arrange the following compressions on the stated range, where $z$ denotes multiplication.
$$
            V^*\partial_y V=C_0^2\theta\,\partial_y,\qquad
            V^* z V=\sqrt r\,\theta^{-1}\partial_y .                    \tag{2}
$$
These are single-site formulas. Indeed
$$
         P_t=Kr^2T_0^2+O(r^2T_0^2)+O(Kr^3T_0^3)
$$
uniformly by expanding $\theta^{2t}=1-rt+O(r^2t^2)$, with absolute constants for $Kr^2 T_0^2\le1/2$. At zero choose any spare pair of the prescribed length. Given its predecessor, the initial two amplitudes for the derivative compression at $t\ge1$ contribute $\sqrt t$ times
$$
   C_0^2\theta^{2t-1}+ r(t-1)C_0^{-2}\theta^{1-2t}
       = C_0^2\theta+O(r^2T_0^2)+O(Kr^3T_0^3).
$$
The remaining contribution is a linear functional on the current spare pair of norm at least $\sqrt{t P_{t-1}}$. On its sphere we can realize every real value of magnitude at most $\sqrt{t P_tP_{t-1}}$, sufficient for large fixed $K$. Use real amplitudes. The second compression follows from $u_1(t-1)u_0(t)$, the only adjacent transition.

The discarded squared norm of the $y$ derivative at input $t$ is
$$
 t-u_0(t)^2+3u_4(t)^2+5u_6(t)^2-C_0^4\theta^2t
                      =O(r^2T_0^2(t+1)).                              \tag{3}
$$
This is diagonal in $t$. Thus on the original capped input, (1) for the raises from $y$ into earlier excess rows gives total squared norm
$$
       O(r^2 T_0^3)\sum_{i<j}(a+\nu_i)\le a^{.812+o(1)}=o(D).           \tag{4}
$$
Here and below an original annihilation equation on a capped vector is understood up to the error discussed at the end of this supplement. For raises from $W$ into $y$, the adjoint of (2) and the crude bound $O(T_0)$ for the local squared norm of multiplication give total squared norm $O(T_0|\nu|)$. For the raises from $X,Z$ into $z$, (2) gives multiples of the original contractions, with discarded squared norms summing to $O(|\omega|)$ since the new occupation is at most six. The reverse raises within the leading alphabet have the same bound up to $O(a^{1+o(1)})$ by the commutator identity. All old deficit roots commute with $V$.

## 3. Lowering the leading deficit letters

Write $c'$ for the current $z$ exponent in $\{0,1,4,6\}$, $l$ for the current $y$ exponent and $\alpha$ for the $X$ exponents at a site. Put $x=|\alpha|$. Choose distinct odd integers $q_{i,c',\pm}$ at least nine and $O(h+1)$, in pairs differing by two, for each $i\le h,c'$. Set
$\Delta_{i,c',\pm}=q_{i,c',\pm}-c'-1$.
For $x\le B+2$ define the next isometry $U$ on this normalized monomial by the following terms.
* Its unchanged term has amplitude $\sqrt{1-px}$.
* For each $i,\pm$ with $\alpha_i>0$, lower $X_i$ by one, raise $z$ to $q_{i,c',\pm}$, and raise $y$ by $\Delta_{i,c',\pm}$. Use amplitude $\sqrt{p\alpha_i/2}\exp(\mathrm i\phi_{i,c',\pm}(l))$.

Outside the range use the unchanged term. All terms keep the signed degree. The output determines the branch and the full input. Choose the phases recursively in each pair so that for $l\ge1$
$$
  \tfrac12\sum_{\pm}
       e^{\mathrm i(\phi_\pm(l)-\phi_\pm(l-1))}
                               \sqrt{l+\Delta_\pm}=\sqrt l .            \tag{5}
$$
The two lengths differ by at most two and their sum is at least $2\sqrt l$, so such phases exist. Consequently $U^*\partial_y U=\partial_y$. The discarded squared norm of that derivative is the diagonal form $p\sum_i\alpha_i(\Delta_{i,c',+}+\Delta_{i,c',-})/2$. The adjoint multiplication has the same discarded bound. Thus the further contribution to (4) is at most
$$
             O(pBh)\sum_{i<j}(a+\nu_i)\le a^{.866+o(1)}=o(D).           \tag{6}
$$
The raises from $W$ into $y$ still have total squared norm at most $a^{1.01+o(1)}$.

For the deficit operators denote the $X_i$ derivatives by $a_i$. In the capped range
$$
 U^*a_i^*a_lU=(1-p)a_i^*a_l,\qquad
 U^*a_iU=a_i\left(\sqrt{(1-px)(1-p(x-1))}+p(x-1)\right).
$$
In the second equality the expression on the right acts with $x$ the input number operator. The first identity follows because the changed branches contribute $p\sum_b a_b^* a_i^*a_l a_b=p(x-1)a_i^*a_l$. In the second the multiplier is $1-p/2+O(p^2)$, by comparing the geometric and arithmetic means of two numbers differing by $p$. All phases cancel since $y,c'$ agree in the paired inputs. Thus internal $X$ roots still have small total squared norm. On the original highest vectors the ordered off-diagonal sum of their squared norms is at most $O(h|\omega|)$ by adjunction and commutators. For the raises from $Z$ the constant part of the compressed operator kills the input, and by Section 1 the $O(p^2)$ part has norm at most $a^{1+o(1)}p^2$ in the sum-of-squares norm.

For an operator $z\partial_i$, $i$ in $X,Z$, the changed branches have no adjacent $z$ occupations, either with one another or with the unchanged branches. Thus compression has just the unchanged multiplier $1+O(pB)$ depending on $x$ and on whether $i$ belongs to $X$. This depends on neither $c'$ nor $y$. On further compression through $V$, formula (2) gives the old contraction times $\sqrt r/\theta$, with a multiplier error $O(pB)$. The error has sum-of-squares norm at most $a^{1+o(1)}\sqrt r\,pB$ by Section 1. The single-site terms discarded in (1) for these deficit roots at both steps have total squared norm bounded by $a^{1+o(1)}(B+1)^2$. For a low input index, sum the derivative squares over that index to obtain the total low degree. For an internal leading root the local occupations are at most $B+O(h+1)$, and there are only $a^{o(1)}$ such pairs. Reverse internal roots again follow by commutators. We have therefore proved, on unit vectors of $UVF_0$,
$$
     \mathbb E\left[M_{\{z,X\}}+M_{\{z,X\},Z}\right]
       \le a^{2+o(1)}(p^4+rp^2B^2)+a^{1+o(1)}(B+1)^2
       \le a^{1.64}                                                     \tag{7}
$$
eventually. The expectation denotes the quadratic form at the vector.

## 4. Weight and occupation counts

The images of distinct input monomials have disjoint supports at both steps. Squared norms of diagonal events are thus computed by first taking the input monomial with its squared probability, then making independent site choices conditional on the preceding step. On the capped part, after $V$ the number of sites with $z=0$ has mean $D+O(ar^2T_0^2)$ and variance at most $a$, since $u_0(t)^2=rt+O(r^2 T_0^2)$. The expected number of spare choices $4,6$ is $O(ar^2 T_0^2)=o(D)$. After $U$ the number of changes involving $X_i$ has conditional mean $p\omega_i$ and variance at most $p\omega_i$. The expected total increase in $z,y$ from this step is $O(ph|\omega|)=o(D)$. By Chebyshev's and Markov's inequalities, with probability $1-o(1)$ simultaneously,
$$
 \begin{split}
   .5ap&\le\omega_i-w(X_i)\le1.5ap\quad(i\le h),\\
   \#\{z=0\}&=D+o(D),\qquad
       \sum_{l:\,z_l>1} z_l=o(D),\qquad
   \nu_j-w(y)=D+o(D).
 \end{split}                                                         \tag{8}
$$
Here $z_l$ denotes an exponent at a site. For the next calculation we use the stronger bounds that the errors in the second line, including the weighted exceptional sum, are $o(D/g)$. The estimates just given have fixed power slack for these bounds, since $g,h=a^{o(1)}$.

The use of the input cap in these estimates is legitimate under (3) of the main proof. On the retained part each original annihilation equation has error at most the operator norm on the discarded part times its norm, at most $a^{-50}$ before applying the operator. All operators used here have norm $O(a^{1+o(1)})$ individually on the bounded total degrees and there are at most $a^{2+o(1)}$ of them. The isometries on the whole input increase total degrees by at most $a^{1+o(1)}$. Equivalently, for the next construction **use the projection to the capped input first**. It retains dimension and has least singular value at least $\sqrt{1-a^{-100}}$ on $F_0$. This cap depends only on $X,y$. It preserves the low highest and low-low harmonic equations, the earlier excess highest and $W$-to-earlier equations, and the site character exactly. We adopt this convention in [the next step](Tags.md).
