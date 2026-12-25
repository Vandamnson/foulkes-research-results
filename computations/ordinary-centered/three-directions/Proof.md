# Testing a determinant lift on two equal arguments

Research draft of 24 December 2026, developed with OpenAI Codex. Work over the complex numbers, sufficient for the characteristic-zero comparison. The proof and its checks await independent review and formal verification.

## 1. A collision test

Write $V_c=\operatorname{Sym}^c V$. Realize $\bigwedge^a V_a$ by alternating polynomials $F$ on $a$ covectors of degree $a$ in each. Take an independent argument $u$ and set
$$
 D F(u;v_1,\ldots,v_a)=\prod_{i=1}^a(u\cdot\partial_{v_i})F(v_1,\ldots,v_a),
 \qquad
 C F(u;v_2,\ldots,v_a)=D F(u;u,v_2,\ldots,v_a).
$$
Up to a nonzero scalar the second expression is the multilinear evaluation of $F$ on $u^a,u v_2^{a-1},\ldots,u v_a^{a-1}$. In particular it takes values in
$V_{2a-1}\otimes\bigwedge^{a-1} V_{a-1}$ in the polynomial model.

**Theorem 1.** Let $a\ge6$ be even. Split the letters as $V=U\oplus W$ with $\dim U=2$. The test $C$ is injective on the entire subspace of outside degree
$$
                       p=\deg_W F\ \le\ 3a/2-5 .                    \tag{1}
$$
The dimension of $W$ is unrestricted.

**Corollary 2.** Let $b=a+1$ with $a$ as above. For a partition $\lambda$ of $ab$ of length $a$ with $\lambda_a=1$, we have
$$
 \boxed{\qquad\sum_{i=3}^a(\lambda_i-1)\le 3a/2-5
       \quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\qquad}            \tag{2}
$$
Here $s_\lambda$ denotes a Schur function and $h_c$ a complete symmetric function. The expression $h_a[h_b]$ is a plethysm.

To see this, work first in dimension $a$. By matrix Cauchy every highest polynomial in the source at this weight is $\det(v_1,\ldots,v_a)F$. Indeed each highest bideterminant contains a complete column. Dividing leaves an alternating polynomial of degree $a$ in every slot, of weight $\mu=\lambda-(1^a)$. The outside degree for the first two letters is the left side of (2).

For $a+1$ slots $w_i$ take the symmetric polynomial
$$
                    \sum_{i=0}^{a}
       \det(w_0,\ldots,\widehat w_i,\ldots,w_a)
                        DF(w_i;w_0,\ldots,\widehat w_i,\ldots,w_a).    \tag{3}
$$
Both factors change sign on reordering the retained slots. The result has degree $a$ at every slot and restores the determinant character, giving the required target weight. At $w_0=w_1=u$ only two terms can survive. They give twice the same determinant times $CF$. Theorem 1 proves injectivity on the indicated highest spaces, and stability of the multiplicities gives (2).

The [earlier binary argument](../empty-directions/Directions.md#1-a-common-bound-for-both-parities) gives an injective lift for $2p<a$ at either parity. Here a three-direction argument at even $a$ and the equations obtained by replacing one or two outside letters give (1). The proof uses only the evaluation at a repeated argument. Section 8 gives positive sources at the endpoint. Sections 9 and 10 treat a different family close to a square. Every test at two equal arguments loses those vectors, but another evaluation detects an entire subspace in (3). This is a finite result about (3). It does not prove injectivity of the canonical Foulkes–Howe map or of the averaged transfer applied before dividing by the determinant. The unrestricted ordinary comparison remains open.

## 2. Outside letters and binary slots

Suppose Theorem 1 fails. For this $a$ minimize $p$ across all alphabets and take a nonzero element $F$ of the kernel of outside degree $p$. The test commutes with letter maps. Polarize in the outside letters, so that each of $p$ distinct letters occurs just once. Indeed we can first choose a nonzero multihomogeneous component. Splitting each letter into as many copies as its degree and keeping the multilinear part is reversible up to factorials. Replacing any nonempty subset of these $p$ letters by binary letters now gives zero, by minimality.

Group the outside letters by the slots in which they occur. A partition of their labels into $m$ nonempty blocks will be called a profile. Order the blocks, put those slots last, and strip off the indicated outside monomials. Write $b_i$ for the block sizes. The remaining tensor of this profile is
$$
 A\in \bigwedge^r U_a\otimes\bigotimes_{i=1}^m U_{d_i},
 \qquad U_c=\operatorname{Sym}^c U,\quad r=a-m,\quad
            d_i=a-b_i,\quad \sum_i b_i=p.                           \tag{4}
$$
There are $r$ binary slots and $m$ labelled slots, with binary arguments $X_q$ and $v_i$ respectively. Changing the placement of the blocks determines the coefficients by alternation. We include $m=0$. A block of size greater than $a$ gives zero throughout.

For binary covectors $s,x$ put $[s,x]=s_1 x_2-s_2 x_1$, $\tau_s(x)=[s,x]^a$. Write $\iota_s$ for evaluating the first exterior position at $s$. Put
$$
 E_i(s)=s\cdot\partial_{v_i},\qquad D_I(s)=\prod_{i\in I} E_i(s),
                   \qquad D_s=D_{\{1,\ldots,m\}}(s).
$$
At a binary $u=s$ the repeated slot can contain no outside letter. Directional differentiation leaves all outside letters in the other slots in place. At the repeated slot itself Euler's identity gives a factor $a$. On each of the other binary slots the derivative has kernel precisely the line $\mathbb C\tau_s$ for fixed $s\ne0$. The kernel on an exterior power consists of the wedges with this factor. Hence $CF=0$ implies, for each profile with $r\ge1$,
$$
                    \tau_s\wedge\iota_s D_s A=0.                     \tag{5}
$$
For $r=1$ this says $\iota_s D_s A=0$ directly.

We use the following degree criterion. If the labelled degrees in some order satisfy $d_i\ge i$ for $1\le i\le m$, then $D_s$ with a fresh variable $s$ is injective. The receiver has degree $i-1$ before step $i$. In the inner product with orthogonal monomials of squared norm their multi-index factorial, the adjoint of $E_i(s)$ is $v_i\cdot\partial_s$ and
$$
 \|E_i(s)G\|^2-\|(v_i\cdot\partial_s)G\|^2
                     =(\deg_{v_i}G-\deg_s G)\|G\|^2 .
$$
The same criterion holds after taking any subset in the induced order. We distinguish this use with a fresh variable from a derivative at a fixed $s$.

## 3. Three directions

We first record an interpolation observation. Suppose $z(t)$ lies in a fixed vector space $B$ of dimension $N$ and $N$ generic values form a basis. Let a polynomial $P(t)\in\bigwedge^l B$ of degree $d$ on an affine line satisfy $z(t)\wedge P(t)=0$. Then
$$
                       d<N-l\quad\Longrightarrow\quad P=0.          \tag{6}
$$
In the basis at $N$ chosen points, each exterior coefficient vanishes at every point whose index is absent from it. The proof works with arbitrary spectator coefficients.

**Lemma 3.** For any profile with $r\ge2$, (5) gives the polynomial identity
$$
                      \iota_s D_z D_t D_s A=0                       \tag{7}
$$
with three independent binary directions. In particular, if the degrees in some order satisfy $d_i\ge i+2$ then $\iota_s D_s A=0$.

**Proof.** Set $\Gamma=D_zD_tD_s A$ and first take distinct projective directions. Each operator $\tau_v\wedge\iota_v$ for $v=s,t,z$ kills $\Gamma$ by (5) and commutation of the derivatives. They act as derivations induced by the rank-one operators $f\mapsto f(v)\tau_v$. On the span $B$ of the three powers, take the symmetric pairing with matrix $([v,w]^a)_{v,w=s,t,z}$. It is nondegenerate since it has zero diagonal and determinant twice the product of the three off-diagonal entries above that diagonal. This is where we use even $a$. A complement $B_0$ in $U_a$ is given by the forms vanishing at all three points.

The commutators of the three operators give the derivations induced by
$$
                  [v,w]^a\big(\tau_v\,\mathrm{ev}_w-
                                         \tau_w\,\mathrm{ev}_v\big).
$$
They span all skew operators on $B$, acting by zero on $B_0$. In an orthonormal basis a rotation generator on two indices sends the wedges containing just one index bijectively up to sign to wedges of the same kind, killing the others. Thus $\Gamma$ has only exterior degrees zero and three in $B$.

Fix $s,t$ and vary $z$. If $r=2$ then $\iota_s\Gamma=0$ already. Otherwise its only possible term has the factors
$$
                    \tau_s\wedge\left(\tau_z-
                        \frac{[s,z]^a}{[s,t]^a}\tau_t\right)
$$
from contracting the volume of $B$. Remove the fixed factor $\tau_s$ by passing from its exterior ideal in degree $r-1$ to $\bigwedge^{r-2}(U_a/\mathbb C\tau_s)$. This is a fixed linear operation. The resulting polynomial in $z$ has degree at most $m$. It is divisible in the exterior algebra by the displayed moving vector modulo $\tau_s$.

This vector lies in the hyperplane of classes vanishing at $s$ in that quotient, of dimension $a-1$. Any $a-1$ generic such vectors form a basis of the hyperplane, since further projection modulo $\tau_t$ identifies them with the classes of $\tau_z$ modulo $\tau_s,\tau_t$. Independence follows by the binary Vandermonde determinant. Split off a fixed complement to the hyperplane. With or without the complementary factor each coefficient has exterior degree at most $r-2$ in the hyperplane. Apply (6) with
$$
                     (a-1)-(r-2)=m+1>m .
$$
This proves (7) by polynomial continuation. The last assertion follows by undoing the derivatives into $z$ and then $t$ with the degree criterion of Section 2. $\square$

## 4. The first range of profiles

Order each list by decreasing block size. Suppose $m\le a-3$ and $b_1\le a-3$ when $m>0$. Then $d_i\ge i+2$. Indeed failure at $i\ge2$ would give
$$
             p\ge i(a-i-1)+(m-i)\ge i(a-i)\ge 2a-6 ,
$$
using $2\le i\le a-3$. This contradicts (1). Lemma 3 now gives
$$
                         \iota_s D_s A=0 .                           \tag{8}
$$
This forces $A=0$ whenever $r>m$. Indeed $D_s A$ of degree $m$ in $s$ vanishes at $X_q=s$ for every one of the $r$ binary arguments by alternation. It is divisible as a polynomial by $\prod_q [s,X_q]$, by bihomogeneity and relative primality. Now use injectivity of $D_s$.

There are no nonzero profiles with a block of size at least $a-2$. Otherwise choose such a profile minimizing the largest size $B$. Its largest block is unique because $2(a-2)>p$. We have
$$
             m\le p-B+1\le a/2-2 .
$$
Replace a single letter of that block by a nonzero binary form $L$. Extract the remaining profile with the shortened block. This coefficient is zero by the choice of $p$. The original term contributes $L(v_i)A$ up to sign for the position $i$ of that block. Every other contributing profile inserts the letter into a different block or into a new singleton. Its number of blocks is at most $m+1<a/2$, and its largest size is strictly less than $B$ since the other blocks in total originally used at most $p-B$ letters, with $p-B+1<B$. By minimality of $B$ or the preceding paragraph all these coefficients vanish. Thus $A=0$, a contradiction.

In particular all profiles with $m<a/2$ vanish and (8) holds at every $m\le a-3$, with no further block condition.

## 5. Removing derivatives by replacing letters

We record the argument in detail because profiles of different sizes can cancel under a replacement. Write $N_j=\{i:b_i>j\}$ so $D_{N_0}(s)=D_s$.

**Lemma 4.** For all profiles with $r\ge3$,
$$
             \iota_s D_{N_1}(s) A=0 .                              \tag{9}
$$
For $r\ge4$ we also have
$$
             \iota_s D_{N_2}(s) A=0 .                              \tag{10}
$$

**Proof.** Start with (8). For a single block $j$ of size $b=1$ or $2$, let $W_{j,L}$ move that factor to the front of the binary exterior power after multiplying it by $L^b$, for a linear form $L$. On a simple tensor with exterior part $H$ and $j$th factor $f$, this part becomes $(L^b f)\wedge H$. Other labelled slots are unchanged. Use $L(x)=[s,x]$.

We claim, for $b=1$ when $r\ge3$ and subsequently $b=2$ when $r\ge4$, that
$$
          W_{j,L}\,\iota_s D_{\widehat j}(s)A=0,                    \tag{11}
$$
where $\widehat j$ denotes all labelled slots except $j$. To see this replace the $b$ letters of that block by $L$ and take the profile consisting of the other $m-1$ blocks. It is zero by minimality of $p$. Apply one derivative in direction $s$ at each surviving labelled slot and insert $s$ in the binary wedge. A derivative cannot use any new factor $L$, and insertion cannot use a slot made binary by the replacement, since $L(s)=0$.

Here are all possible contributions before summation, with the ordering signs left implicit.

* If no block disappears, the original profile has $m-1$ blocks. We obtain (8) times the new factors.
* If all replaced letters form a single disappearing block, this is the given profile. The contribution is (11) up to a nonzero factor. Indeed in the exterior product model moving a formerly labelled slot into the binary wedge alternates it with the other binary slots. For example with unnormalized determinant wedges it gives the exterior multiplication above up to the ordering sign.
* The only other possibilities occur at $b=2$. One or two singleton blocks disappear and any remaining replaced letter is attached to a surviving block. The original number of blocks is $m$ or $m+1$, hence at most $a-3$. By (9), already proved at that stage, we can omit all singleton derivatives. Restoring the derivatives at any surviving singletons by further differentiation gives zero for every such term.

Thus the size-one step uses only (8), and after completing that step the size-two argument gives (11) as claimed.

For either step (8) puts $\iota_s D_{\widehat j}(s)A$ in the kernel at $j$. Hence
$$
         \iota_s D_{\widehat j}(s)A=[s,v_j]^{d_j}\,H(s),
               \qquad \deg_s H=m+b-1 .                             \tag{12}
$$
This is polynomial division. The assertion holds first over the field of rational functions of $s$, and the bracket power has relatively prime coefficients. Now (11) gives $\tau_s\wedge H(s)=0$. In exterior degree $r-1$, (6) applies since
$$
                    m+b-1<m+2=(a+1)-(r-1).
$$
Thus (12) is zero. This omits one derivative.

For clarity we justify simultaneous omission. Let $I$ consist of all indices of the sizes to be omitted, first size one, then sizes one and two. For fixed $s\ne0$ use a basis in each slot containing $[s,v_i]^{d_i}$. On the remaining basis elements $E_i(s)$ has independent images. Consequently in
$$
                       \iota_s D_{I^c}(s)A
$$
every surviving tensor word uses at least two indicated powers in $I$, by (8) and the one-omission identities. If $|I|<2$ this already gives zero.

Suppose at least $h\ge2$ powers are required. For $J\subseteq I$ with $|J|=h$ apply the transfers on $I\setminus J$. Every surviving word has the powers throughout $J$. This means polynomial divisibility by their product, again by primitivity. But the degree in $s$ is $a+m-h$ and
$$
                          a+m-h<h(a-2)\le\sum_{j\in J} d_j
$$
since $m\le a-3$. Thus all those images vanish, forcing at least $h+1$ powers in the original words. This proves simultaneous omission and completes the two steps in order. $\square$

## 6. Counting the factors at a minimal profile

Take a nonzero profile with the least possible $m$, so $m\ge a/2$. Let $k$ of its blocks be singletons. For each such $j$,
$$
                    W_{j,L}A=0\qquad\text{for every binary }L .       \tag{13}
$$
In fact replacing its letter by $L$ and extracting the remaining profile could otherwise involve only profiles with $m-1$ blocks. Those are zero. This argument also works when $r=0$.

If $I$ contains no singletons and $\iota_s D_I(s)A=0$, apply (13) to $D_I(s)A$ and then insert $s$ in the enlarged wedge. Taking $L(s)\ne0$ shows that $D_I(s)A$ vanishes at $v_j=s$. As in Section 4 it also vanishes at $X_q=s$ in every binary slot. In particular, provided the transfers into $s$ are injective, we obtain
$$
                            r+k\le |I| .                            \tag{14}
$$

Suppose $r\ge3$. Apply (14) to $I=N_1$ using (9). Section 4 gives injectivity. Since $r+k=a-|N_1|$ this gives $|N_1|\ge a/2$. Thus $p\ge m+a/2$, giving $m\le a-5$ by (1). We may now apply (10) and (14) to $I=N_2$. Write $n=|N_1|$ and $t=|N_2|$. We find
$$
                 n+t\ge a,\qquad p\ge 2n+t\ge 2a-t,
                         \qquad t\le p/3 .
$$
These imply $p\ge3a/2$, impossible.

For $r=0,1$ we have $k\ge 2m-p>0$. When $r=0$, (13) just multiplies one factor by $L$ and is injective for $L\ne0$. When $r=1$, evaluation at two binary arguments $X,Y$ gives up to sign
$$
               L(X)A(Y;v_j=X)-L(Y)A(X;v_j=Y)=0 .
$$
Other variables remain free. Take $L$ vanishing at $Y$ and nonzero at $X$ for any independent $X,Y$. This forces $A=0$ as well.

## 7. Two binary slots

Only $r=2$ remains for the minimal profile. Here
$$
          m=a-2,\qquad k\ge 2m-p\ge a/2+1,\qquad
                    h=\lceil k/2\rceil .
$$
Lemma 3 gives (7). We must undo the transfers into $z$ and $t$. The singleton degrees before the last transfer are just $m-1$, so Section 2 alone cannot undo that step.

**A symmetry restriction.** The alternating projection of $A$ in any three singleton positions is zero. To prove this take $L\ne0$ fixed. Identify the singleton space $U_{a-1}$ with the subspace $B=L U_{a-1}$ of $U_a$ by multiplication by $L$. The projection still satisfies (13) on those three slots since (13) holds at each one. We are moving one factor from $\bigwedge^3 B$ into $\bigwedge^2 U_a$ by exterior multiplication. On these alternating tensors the map is, up to a nonzero scalar,
$$
      H\otimes (b_1\wedge b_2\wedge b_3)
       \longmapsto \sum_{i=1}^3 (-1)^{i-1}
       (b_i\wedge H)\otimes(b_1\wedge\cdots\widehat{b_i}\cdots\wedge b_3).
$$
It is injective. Split off a complement to $B$ in $U_a$ and use the two copies of $B$ in the exterior algebra of $B\oplus B$. The operator induced by sending the second copy identically to the first is the displayed operator up to sign on each summand. The commutator with its adjoint gives the difference of the two counts, as can be checked on basis wedges. With three factors in the second copy and at most two in the first, the squared norm of the forward map exceeds that of the reverse map on every nonzero vector.

The same three-position alternations kill $Y=\iota_s D_tD_s A$ since these operations treat the singleton variables alike. Consequently it suffices to test $Y$ against identical functionals in any $h$ singleton positions and arbitrary functionals elsewhere, allowing all choices of the $h$ positions. Indeed in the permutation action on these $k$ positions, vanishing of every three-position alternation leaves only partitions of at most two rows by symmetric group branching. Each has first row at least $h$, so averaging on some $h$ positions detects every such irreducible. More precisely the common kernel of the conjugate averages is invariant and the average is nonzero on each such irreducible by branching to the trivial representation of the smaller group. Repeated functionals test these averages by polarization.

**The last transfer.** Each labelled degree of $Y$ is $e_i=d_i-2$, equal to $m-1$ at singletons. All are at least $m-h$. Indeed a nonsingleton has
$$
                b_i\le p-k-2(m-k-1)=p-2m+k+2 .
$$
Hence $e_i-(m-h)\ge 2a-p-\lfloor k/2\rfloor-6\ge0$ by (1) and $k\le a-2$. For singletons the inequality is immediate.

By (7), $D_zY=0$. In dual homogeneous binary polynomials, a test at a fixed nonzero $z$ allows arbitrary arguments divisible by the linear factor $z$ in every position. This follows by transposing the directional derivative. Test $h$ singleton positions on the same generic form $f$ of degree $m-1$. It has $m-1$ distinct projective linear factors, each available as $z$. Choose $m-h+1$ of them, possible since $h\ge2$.

For each chosen $z$ the tensor left on the $m-h$ other positions vanishes against all tests divisible by $z$ in each position. In slot $i$ the annihilator of these tests is the line of $[z,v_i]^{e_i}$. For our list these powers are independent in every remaining slot, by Vandermonde and $e_i\ge m-h$. Extend them to a basis at each slot. Every nonzero tensor word would have to use a power from each of $m-h+1$ distinct directions in only $m-h$ slots. Thus the tested tensor vanishes. Varying $f$ and the chosen positions proves $Y=0$.

**Finishing the proof.** With block sizes in decreasing order, $d_i\ge i+1$. For the first index this follows from Section 4. A failure at $i\ge2$ gives $p\ge i(a-i)\ge2a-4$ since $i\le a-2$. Thus we can undo the transfers into $t$ and obtain (8) on this profile. For singleton blocks (13) directly gives (11) after contraction and differentiation, since the factor $L(x)=[s,x]$ vanishes at $x=s$. The size-one argument of Section 5 gives (9) here too. In simultaneous omission the required strict inequality is $a+m-h'<h'(a-1)$ for $h'\ge2$, which holds for $m=a-2$. Formula (14) again gives $|N_1|\ge a/2$, contradicting $p\le3a/2-5$ since $p\ge m+|N_1|$. This finishes Theorem 1. $\square$

## 8. Endpoint examples and scope

Take $t=9n+1$ for $n\ge3$ and put
$$
           p=\binom{t+2}3,\qquad a=2(p+5)/3,\qquad M=\binom{t+1}2 .
$$
Here $p\equiv1\bmod 3$ by the product formula, so $a$ is even and $p=3a/2-5$. In $\bigwedge^a V_a$ on letters $x,y,z$ wedge the monomials
$$
    x^{a-i}y^i\quad(0\le i<a-M),\qquad
    x^{a-i-j}y^i z^j\quad(j\ge1,\ i\ge0,\ i+j\le t).
$$
There are $a$ distinct factors. Since $M/a<9/(2(t+2))<1/4$, the binary list includes all indices through $t$. Every elementary raising gives zero or repeats a factor. Thus the wedge is a nonzero highest vector. Its second and third parts are $\binom{a-M}2+\binom{t+1}3$ and $p$. Multiplication by a determinant gives a positive ordinary source at the endpoint of (2).

The rank statement on the collision test is the extra information here. The earlier [quadratic second-row theorem](../quadratic-second/Second.md#1-result-and-outline) gives the ordinary inequality for all sufficiently large $a$ with $\lambda_2\ge a^2/8$. In the rest of (2) the total below row one is $\lambda_2+p+a-2$, so the [area criterion](../alternating-recovery/Recovery.md#1-a-bound-from-any-initial-group-of-rows) already gives the ordinary inequality for sufficiently large $a$. Thus (2) does not further constrain sequences of counterexamples as $a\to\infty$. The proof here gives a specific lift with a numerical range and a test that uses a single repeated argument.

At odd $a$ the pair matrix in Section 3 is skew and singular. In fact the binary two-form $[X_1,X_2]^a$ is alternating and belongs to the common kernel of all $\tau_s\wedge\iota_s$. This prevents the argument for (7) with two exterior positions. It does not exhibit a kernel of the full lift. The range of Theorem 1 leaves the problem of one complete column with large outside degree unresolved.

## 9. How many derivatives can a repeated argument miss?

There is a separate limitation even at even $a$. It concerns the whole ordinary target and therefore every equivariant construction taking values in that target.

**Proposition 5.** On a type $\lambda$ in the target, the expansion at $w_0=u,w_1=u+tz$ vanishes in all powers below
$$
                          2a-\lambda_1 .                            \tag{15}
$$
For every even $a\ge8$ there is a partition of $a(a+1)$ with $\lambda_a=\lambda_{a-1}=1$ and strictly positive source multiplicity for which this bound is at least $a-\lceil\sqrt{2a}\rceil-2$.

**Proof.** The coefficient of $t^j$ has degree $2a-j$ in $u$. The operation is equivariant, and by Pieri every type in the resulting space has first row at least $2a-j$. This proves (15). The same argument kills the residual test $C$ whenever $\mu_1<2a-1$.

For the family use an $(a-2)$ by $a$ matrix with columns $v_i$. For a pair $\{i,j\}$ let $\Delta_{ij}$ be the maximal minor omitting that pair. Form
$$
          Q=\sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}
                            \Delta_{ij}^{\,2}
$$
over perfect matchings of the column indices. This polynomial is symmetric in the columns and nonzero, since a real Vandermonde matrix at distinct points makes every summand positive. Each column has degree $a-2$ and the highest weight on the letters is $(a^{a-2})$.

List the quadratic monomials $x_i x_j$, $i\le j$, in order of increasing $j$ and then increasing $i$. Take the first $a$, denoted by $q_1,\ldots,q_a$, and let $\alpha$ be their combined weight. They use
$$
        l=\min\{d:d(d+1)/2\ge a\}\le\lceil\sqrt{2a}\rceil\le a-2
$$
letters, and $\alpha_1\le l+1$. The alternating determinant $\det(q_j(v_i))_{i,j=1}^a$ is nonzero by linear independence of the monomials. Every elementary raising gives zero or repeats a column of this determinant, by the order of the list. The product with $Q$ is a nonzero highest vector in $\bigwedge^a V_a$ with $\mu=(a^{a-2})+\alpha$, padding by zeros. In $a$ letters multiply once more by the full determinant. This gives a nonzero source vector of weight
$$
       \lambda=(a+1+\alpha_1,\ldots,a+1+\alpha_{a-2},1,1).
$$
Its first part is at most $a+l+2$. This proves the bound. $\square$

In particular, in these examples even a test retaining a fixed number of derivatives at coincidence is identically zero for large $a$. This is an obstruction to detection by that test. It does not imply any failure of (2) outside its hypotheses, or any kernel in (3) before the specialization.

**Two finite checks that distinguish the maps.** For the displayed vectors at $a=8,10$, respectively, the lower bound (15) is attained by (3). The [calculation](square.py) evaluates the expansion over the field of order $10009$ on one line in each case. For fixed receiver $u$, compute $DF$ as the coefficient of the product of all $\varepsilon_i$ after replacing each old argument by $v_i+\varepsilon_i u$, with $\varepsilon_i^2=0$. Each minor is affine linear in these variables because two replaced rows of the transposed minor coincide. For the determinant of quadratics, every row is affine in its own variable. Multiply and sum as in (3) and interpolate on $a+1$ points, sufficient since only one argument varies. The [first nonzero coefficients](square.txt) are $5991$ in degree two and $8846$ in degree four. Nonzero reductions certify nonzero integer coefficients. This checks the images of the specified vectors only.

## 10. Detecting the near-square vectors off the diagonal

We can in fact recover the lifted vectors in Proposition 5 for every indicated $a$. The following result applies to a subspace of the residual source. It is independent of the bound (1).

**Theorem 6.** For every even $a\ge8$ put $r=a-2$ and take $Q$ from Section 9 on the first $r$ rows. Let $H$ be an arbitrary alternating polynomial of degree two at each of the $a$ sites, using only the first $r-1$ rows. Then (3) on $F=QH$ is injective as a function of $H$.

Consequently the specific source vectors of Proposition 5 all have nonzero images under this lift, despite (15). Indeed $l\le a-3$ for $a\ge8$ by $(a-3)(a-2)/2\ge a$. This proves target occurrence for the whole example family. The theorem gives no assertion that these products account for the entire source multiplicity.

**An evaluation retaining one summand.** Set $w_0=e_r$, the coordinate covector in direction $r$. If $i\ne0$ in (3), this is a donor slot. It supplies a zero of order at least two in $H$ and is differentiated only once. Thus only $i=0$ can contribute. Write $Z$ for the first $a-3$ rows of the other columns and $t$ for their row $r$. The result of the evaluation is
$$
       \det(w_1,\ldots,w_a)\ H(Z)\ R(Z),\qquad
                 R(Z)=[t_1\cdots t_a] Q\begin{pmatrix}Z\\t\end{pmatrix}.       \tag{16}
$$
Indeed $H$ is independent of row $r$ and the total degree of $Q$ there is exactly $a$. We will show $R\ne0$. This proves the theorem by cancellation in the polynomial ring.

**Complementary minors.** Write $a=2k$. For $Z$ of rank $a-3$ take a three by $a$ matrix with rows a basis of its nullspace, and call its columns $c_1,\ldots,c_a$. With $z=\sum_i t_i c_i$, each minor $\Delta_{ij}$ in (16) equals $\det(c_i,c_j,z)$ up to a sign and a common nonzero scalar. To see this, the signed complementary minors of $Z$ are coordinates of a nonzero three-vector in its nullspace. Indeed contracting with a row of $Z$ gives determinants with a repeated row, hence zero. They are therefore proportional to the three-row minors of the basis matrix. Expanding along row $t$ now gives the asserted formula, with a fixed sign per omitted pair.

It suffices to prove that the following polynomial in arbitrary ternary columns is nonzero. Set
$$
 \mathcal B(c_1,\ldots,c_a)=
    \left.\prod_{i=1}^a(c_i\cdot\partial_z)
       \sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}
                                  \det(c_i,c_j,z)^2\right|_{z=0}.      \tag{17}
$$
The coefficient in (16) gives exactly these derivatives up to the common scalar. Every full-rank three by $a$ matrix can be used by taking $Z$ with the complementary row space, meaning the annihilator of its rows under the coordinate pairing. Such matrices are dense.

**A cubic calculation.** In (17) each column occurs twice in the determinant factors and once in a derivative. The polynomial is separately cubic, so it is a multilinear form on the $a$ symmetric cubes evaluated on $c_i^{\otimes3}$. It suffices to show a nonzero value of the multilinear form on arbitrary symmetric tensors since the pure cubes span. Replace every cube by the same tensor $P$ with $P_{ijk}=1$ when $i,j,k$ are distinct and $0$ otherwise.

Represent the derivatives temporarily by commuting symbols $y_i$ for $\partial_{z_i}$. Put $A(y)_{ij}=\sum_l P_{ijl}y_l$. One matched pair of columns now gives
$$
 \begin{aligned}
  \sum_{i,j,h,l,p,q=1}^3
          \varepsilon_{ihp}\varepsilon_{jlq} A(y)_{ij} A(y)_{hl}z_p z_q
      &=2 z^{\mathsf T}\operatorname{adj}(A(y))z\\
      &=2\left((X_1+X_2+X_3)^2-2\sum_i X_i^2\right),
                              \qquad X_i=y_i z_i ,
 \end{aligned}                                                         \tag{18}
$$
where $\varepsilon$ is the alternating symbol with $\varepsilon_{123}=1$. The first equality is the cofactor formula. The matrix has zero diagonal and off-diagonal entries $A_{12}=y_3$, $A_{13}=y_2$, $A_{23}=y_1$. This gives the second equality.

Write $q(X)$ for the quadratic inside the last parentheses. Every matching gives the same contribution. After multiplying the symbols we apply the derivatives to the total polynomial in $z$, so $X^\nu$ gives $\nu_1!\nu_2!\nu_3!$. Thus the value of the multilinear form is
$$
          \frac{(2k)!}{k!}\sum_{|\nu|=2k}
                         \nu_1!\nu_2!\nu_3!\,[X^\nu]q(X)^k .             \tag{19}
$$
The prefactor uses $(2k)!/(2^k k!)$ matchings. In particular we have not applied the derivative for a pair just to its own determinant.

**Sign on a triangle.** By integrating monomials on the simplex $x_i\ge0$, $\sum_i x_i=1$ in coordinates $x_1,x_2$, the sum in (19) is
$$
              (2k+2)!\int q(x)^k\,dx_1\,dx_2 .                         \tag{20}
$$
Indeed two beta integrals give $\int x^\nu\,dx_1dx_2=\nu_1!\nu_2!\nu_3!/(|\nu|+2)!$. For even $k$ the integral is positive.

For odd $k>1$ use uniform probability on the triangle. We have $\mathbb E q=0$ because $\mathbb E x_i^2=1/6$. With the Euclidean metric of the plane in three-space,
$$
                    q(x)=1/3-2\|x-(1/3,1/3,1/3)\|^2 .
$$
The circle where $q=0$ is the incircle, since the squared distance to each side is $1/6$. The density $f$ of $q$ is constant on $(0,1/3)$ by the area formula for a disk. On $(-1,0)$ it is at most that constant, since only part of a circular annulus lies inside the triangle. The coordinate area and the Euclidean area differ by a fixed factor. Extend $f$ by zero outside $[-1,1/3]$. Then
$$
 \mathbb E q^k
   =\int_0^1 t\left(t^{k-1}-(1/3)^{k-1}\right)
                                    \big(f(t)-f(-t)\big)\,dt<0 .
$$
The subtracted term integrates to zero by the mean. Both intervals cut at $1/3$ give nonpositive integrands, with strict negativity on the second since neighborhoods of the vertices reach values below $-1/3$. This proves nonvanishing in (19), hence (17) and (16). $\square$
