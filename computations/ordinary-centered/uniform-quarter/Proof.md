# Beyond five quarters at both parities and all gaps

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The argument and the project results used here await independent review and formal verification.

## 1. Result

For a partition $\lambda\vdash ab$ write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
               M=\sum_i(\lambda_i-b)_+ .
$$

**Theorem.** Uniformly in $1\le a\le b$, for all sufficiently large $b$ of either parity,
$$
       \boxed{\quad M\le\left(\frac54+\frac1{20000}\right)b
                                     \quad\Longrightarrow\quad S\le T .\quad}   \tag{1}
$$
There is also an explicit gap-dependent version. Put $d=b-a+1$. For $a<b$ one can take
$$
             b\ge10^{12}d^4\quad(b\text{ odd}),\qquad
             b\ge10^{17}d^6\quad(b\text{ even}).                              \tag{2}
$$
These are sufficient bounds and are large even for adjacent widths. The passage to sufficiently large $b$ independently of $d$ still uses an asymptotic interpolation theorem. The [even-width estimate](../even-saving/Proof.md) gives the larger limiting coefficient $94/75$ there. The unrestricted ordinary Foulkes conjecture remains open in this work.

### Why the gap matters

At odd width the [earlier construction](../beyond-quarter/Proof.md) near two long columns had a cost per remaining factor depending on $d=b-a+1$. We make three changes.

* Use symmetric groups of core positions of the same degree, and handle their remainders by a differential. A second grouping handles the two row indices.
* Impose the even equations in stages on separate sets of commuting factors. All the added factors have small degree in at least one of two alphabets. This separates the corrections from the data after imposing the odd equations.
* Supply the large remaining first-letter degrees by two polynomials. Their polarizations also impose the two first-letter raising conditions. One polynomial comes from a pencil of forms. We construct the other by projection with $8d$ negative letters on $4d$ sites.

The two [list estimates](Counts.md) and the construction below give finite criteria. The [numerical deduction](#7-numerical-deduction) is separate.

## 2. Reduction and source counts

Assume $1\le a<b$. By Pieri take length at most $a$ and pad by zeros. Put
$$
 q=b-a,\quad d=q+1,\quad e=\lambda_a,\quad
 g=\sum_{i<a}(b-\lambda_i)_+,\qquad M=b-e+g .
$$
Take $e<13q$ by [disjoint transfer](../disjoint-transfer/Surplus.md). In Sections 2 through 6 take $b$ odd and put $c=b+1$. Among the first $a-1$ parts record the strictly positive deficits and excesses from $c$ in decreasing order as $\sigma,\theta$ respectively. Put
$$
  \ell=\ell(\sigma),\quad r=\ell(\theta),\quad
  D=2g+d-e-\ell,\quad f=b-d-\ell-r,\quad J=D+\ell-r,\quad \Delta=4g-b .
$$
We have $f\ge0$. The [source bound](../pencil-lift/Proof.md#2-the-spaces-and-the-counts) implies $D\ge0$ at positive source. In addition to [criteria (A) and (B)](Counts.md) we prove the following.

**Finite criterion.** Suppose $D\ge0$. Set
$$
                   E=20000d^4+224d\sqrt{2D}.
$$
Then $S\le T$ follows from
$$
 \begin{aligned}
       g&\ge 123J+28D+11f+E+13d,\\
       b&\ge 3g+9J+13d+6 .
 \end{aligned}                                                                  \tag{3}
$$
The construction works in this region without another size condition. For $S>0$, writing $\mathsf p$ for the partition function with $\mathsf p(0)=1$, the [negative-letter factors](Equations.md#4-independent-negative-factors) give the stronger estimate
$$
 \begin{aligned}
 Q&=g-121J-28D-11f-E-13d,\\
 T&\ge\mathsf p\left(\left\lceil Q/(4d)\right\rceil\right)S .                   \tag{4a}
 \end{aligned}
$$
Here $Q\ge2J\ge0$ when the source is positive.

### Keeping the exceptions

Remove the first column on each side and write
$$
   \tau=\sigma-(1^\ell)=(G,\alpha),\qquad
   \chi=\theta-(1^r)=(P,\beta),\qquad
   G+|\alpha|=g,\qquad P+|\beta|=g+\ell-r+d-e .
$$
We use $U=\mathbb Cw\oplus W$, $V=\mathbb Cx\oplus Y$ with
$$
       u=\dim U=1+\ell(\alpha),\qquad v=\dim V=1+\ell(\beta).
$$
Recall the [upper bound after removing the columns](../beyond-quarter/Proof.md#2-removing-two-columns-in-the-source). On a contributing list the generators have the form
$$
           z^i\xi^j\, w^h W^\mu x^k Y^\nu,\qquad i,j=0,1,\qquad
           s=i+h+|\mu|,\qquad t=j+k+|\nu|,                                     \tag{4}
$$
where $(s,t)=(2,1)$ or $t\ge2$, $0\le s\le t+1$. The parity is $i+j$ modulo two. We take the free supercommutative algebra, with odd generators exterior, total degrees $\ell,r$ in the two designated letters $z,\xi$ and highest types $\tau,\chi$ on $U,V$. Indeed sign on the designated positions and the remaining types include the original types by vertical Pieri. We may then drop raising to $w,x$ while retaining their degrees $G,P$ and highest types $\alpha,\beta$ on $W,Y$. Both steps are upper bounds.

Write $k_0$ for the list length, $n$ for the number of low sites $(2,1)$ and put $m=k_0-\ell$, $y=g-n$, $B=\sum(t-2)_+$. We have
$$
             D=2m+y+B,\qquad m,y,B\ge0,\qquad r\le k_0,\qquad J\ge D/2 .
$$
At most $L=2m+\ell-r$ sites miss one of the designated letters. In the remaining sites let $n_1,n_2$ count the two types $(2,1),(1,2)$ respectively. There are at most $y$ nonlow sites with $s\ge2$, since there are at least $\ell$ positive sites and the lows already use $n$ extra positions. There are at most $B$ sites with $t\ge3$. Pure negative sites necessarily miss the first designated letter. Thus
$$
        c_1=n-n_1\le L,\qquad c_2=k_0-n-n_2,\qquad
                        c_1+c_2\le L+y+B=J .
$$
Write $H_1=g-n_1=y+c_1$ and $H_2=g+\ell-r+d-e-n_2=k_0-r+B+c_2$. Then $H_1\le J$ and $H_1+H_2\le 2J-m$. In a fixed contributing pattern the $n_1,n_2$ sites give symmetric powers of $U,V$ respectively since their generators commute. Hence before dropping the first-letter conditions Pieri gives
$$
             |\alpha|\le H_1,\qquad |\beta|\le H_2,\qquad
                           |\alpha|+|\beta|\le 2J .                             \tag{5}
$$
After the conditions are dropped keep these same tail labels and consider the full space on the retained patterns.

Strip off the powers of the commuting generators $z\xi w$ and $z\xi x$, writing their exponents as $l_1,l_2$. Besides the $c_1+c_2$ possible exceptions every site left uses a tail letter. Thus the residual list has length $k_1$ with
$$
        k_1\le3J,\qquad g-l_1\le H_1+|\alpha|\le2J,\qquad
            g+\ell-r+d-e-l_2\le H_2+|\beta|\le4J .                              \tag{6}
$$
In particular at most $2J$ residual sites have $s=t+1$, since each uses at least one positive letter besides the designated one.

The residual monomial determines the stripped powers from $G,P$ by subtracting its $w,x$ degrees. It also determines the original list. Consequently distinct summands may be separated by the residual monomials. We work separately on each multiset of residual tuples $(i,j,h,k,|\mu|,|\nu|)$, using the entire $W,Y$ highest space on it. This splitting respects both tail groups.

## 3. Target equations and the order of the construction

We recall the [two-row model and odd product](../beyond-quarter/Proof.md#3-the-target-at-the-next-width). At reference width $b+2$ the target has exterior site symmetry. Transposing the first two positive columns after the core gives two odd letters $Z=\langle z_1,z_2\rangle$ and leaves shape $\tau$ on $U$. The excess shape is now $\chi$. The core $H$ has dimension $d$ and an external $\operatorname{Sym}^e H$ is included. The generators are brackets
$$
     [F\,\omega\,a\,b'],\quad
        \omega\in\bigwedge^j Z,\quad a\in\operatorname{Sym}^s U,\quad
        b'\in\operatorname{Sym}^t V,\quad
        F\in\operatorname{Sym}^{d+1+t-s-j}H .                                  \tag{7}
$$
The indices $s,t,j$ in (7) are local to the target. Site parity is $1+j$ modulo two. We call sites with $j=1$ singles. They commute. The bidegree in this part of the proof is $(s,t)$ in $U,V$ only.

At $b$ sites require combined $H$ character $\det^{b+2}$ with the external factor, highest $Z$ label $(\ell+f,\ell)$ and highest labels $\tau,\chi$ on $U,V$. The equations on brackets are
$$
\begin{array}{c|l}
 \text{even}& C=U\partial V,\quad B_H=H\partial V,\quad A=U\to H,
                           \quad W\to w,\quad Y\to x\\
 \text{odd}& Z\to H,\quad Z\partial V,\quad U\to Z .
\end{array}                                                                    \tag{8}
$$
Here arrows replace one letter and a pair with $\partial$ contracts the two letters by one derivative each. Odd removal uses interior multiplication and odd insertion uses exterior multiplication on the left. The operations act inside one bracket, extended by the parity product rule. None acts on the external factor. With the last two even arrows included it remains to impose $W,Y$ highest types and the two scalar degrees on $w,x$. These conditions count $T$ by the [mixed model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models) and [partial transposition](../odd-dual/Proof.md#3-two-transpositions).

The ordered product $\mathcal O$ of every odd operator in bases, once each, maps the even kernel to the joint kernel. Its character there is
$$
              \det_H^2\det_Z^{u-d-v}\det_U^{-2}\det_V^{-2}.                     \tag{9}
$$
Indeed the odd anticommutators are combinations of $A,C$ which commute with all odd operators. The commutator action of any even equation on the odd directions has trace zero, so it acts trivially on their top exterior product. See [the odd calculation](../beyond-quarter/Proof.md#4-applying-all-odd-operators).

Call a site **mixed** here if $s,t\ge2$. We will first use only sites with $s,t\ge3$, called the initial sites. Write $n_0,R,S_0$ for their number and their total $U,V$ degrees respectively. The following steps specify the construction.

1. Form the initial polynomials in Section 4. These have determinant character on $H$, highest difference $f$ on $Z$ and the required tail labels with two determinant powers added on each tail. They include factors for the odd operators and the external factor.
2. Adjust the residue classes of $n_0,R,S_0$ in Section 5, keeping these properties. Use the [even equations lemma](Equations.md) to impose all the even equations and pad to the prescribed degrees. All new sites are singles and none is mixed.
3. Apply $\mathcal O$. The component with the least possible number of odd factors uses every operation on a distinct initial odd site. In this component the greatest possible total of $s+t$ on mixed sites is $R+S_0-2u-2v$. The greatest possible number of tail letters there is $|\alpha|+|\beta|$. We prove in Section 6 that the component selected by these three counts recovers the original products.

## 4. The initial polynomials

The constructions below are multilinear in their prescribed slots before substitution into the free algebra. Use scalar degrees $h,k$ in (4) and put $\zeta=z_1z_2$. For a residual site insert
$$
                [F\,\omega_{ij}\, w^{h+13} W^\mu x^{k+13} Y^\nu] ,
                  \qquad \deg_H F=d+t-s                                      \tag{10}
$$
where $s,t$ here are from (4). The indicator pair $(i,j)$ in (4) specifies the exterior exponents $(1-j,i)$. Use $1$ for degree zero and $\zeta$ for degree two. In the single cases $(0,0),(1,1)$ use one $Z$ position in groups numbered one and two respectively. Section 4 below fills these positions by determinant contractions. Indeed (7) gives the asserted core degree. Parity is preserved since $1+(1-j)+i\equiv i+j\bmod2$.

### Factors for the odd operations

Use a letter basis $p_1,\ldots,p_d$ of $H$. For occurrences of a common vector $v_*$ below use the following polynomial coefficients. Write
$$
      L_t(z)=[z\,w^{d+t}x^t],\qquad M_t(z,p)=[z\,p\,w^{d+t-1}x^t] .
$$
Pair an $M_t$ row with a separate $L$ by the two-dimensional determinant on $Z$. The resulting row of $d$ entries transforms as $H$ times $\det_Z$. Use $d-1$ such rows and let $v_*$ denote their signed vector of maximal minors. Thus inserting $v_*$ in a slot amounts to adjoining the values of that slot on $p_1,\ldots,p_d$ as the last row and taking the determinant. This adds only determinant characters. The rows can be freely specified at suitable values of their entries, hence $v_*\ne0$ generically.

Use $t=3$ for the first $M$ row and $t=13+i$ for rows $2\le i\le d-1$. Take the $L$ entries for these pairs at distinct fresh degrees. Here and below fresh $L$ degrees can always be taken in a fixed interval of size $O(d)$ above $100d$. Each uses $H$ degree zero. All $M$ entries use $H$ degree one, so for $d\ge3$ they are disjoint from (10), whose core degree is at least $d-1$. At $d=2$ the one $M$ degree is below the shift in (10).

Take the following products in a fixed order, using full bases of $U,V$ where indicated.

* For $2d$ distinct $t=100+4i$, $1\le i\le2d$, take $[v_*^{d+t-4}\zeta w^3 x^t]$.
* For $j=5,6$ take $[F\zeta w^j x^j n]$ for every basis letter $n$ of $V$. Each $F$ has degree $d$.
* For $j=7,8$ take $[F w^j p x^j]$ for every basis letter $p$ of $U$. Each $F$ has degree $d$.
* For $t=100+4i$, $2d<i\le3d$, take $[v_*^{d+t-3}w^4 x^t]$.

The first three groups have $2d+2v+2u$ odd factors. The fourth has $d$. The second and third products are alternating in each basis because their coefficient tensors will be symmetric in their $H$ slots within each group. They contribute the two determinant powers on each tail, also giving two extra first letters per alphabet. Only the diagonal first letters and the tail actions are required at this stage. The use of $v_*$ costs $O(d^3)$ sites and $O(d^4)$ letters, since there are $O(d^2)$ positions, each using $2(d-1)$ singles of degrees $O(d)$.

### Core coefficients for the remaining slots

Use the following simultaneous construction for the $F$ slots in (10) and in the second and third groups. We require symmetry among identical slots, including every repeated basis group. Let $p_i$ be their core degrees. They are at least $d-1$ and
$$
      \sum_i(p_i-d-2)_+\le B .
$$
The $p_i$ in (10) give this inequality by $p_i-d=t-s$ and the other slots have degree $d$. The number of distinct degrees is $O(1+\sqrt{B})$, by summing distinct positive excesses over $d+2$.

In each degree take as many sets of $2d$ slots as possible. On each use a nonzero invariant in $\operatorname{Sym}^{2d}(\operatorname{Sym}^{p_i} H)$ by the [complementary word construction](../even-quarter/Core.md#2-a-supply-of-invariant-factors). For $d\ge4$ we have $2^{d-2}\ge d$. For $d=3,p_i=2$ use two squared determinants. At $d=2$, skip the grouping in degree one, retaining all those slots. In this dimension the remaining argument uses the **quadratic** determinant on binary quadrics for the differential, with the cost specified below.

At $d=2$ there are at most $2J$ degree-one slots by (6). Apart from these at most $2d(4+\sqrt{2B})$ slots remain. Indeed there are at most four degrees up to $d+2$ and the sum of the distinct higher excesses over $d+2$ is at most $B$. Include the external degree $e$. Adjoin one single with $Z$ position in group one, $V$ factor $x^{12}$ and $U$ factor $w^{d+12-r_0}$, choosing $0\le r_0<d$ for its core degree to make the new total divisible by $d$. Add fewer than $d$ extra slots of degree $d$ to make the number of remaining ordinary slots a multiple of $d$, excluding the external and $r_0$ slots. Use singles of bidegree $(4,4)$ with letters $w,x$ and $Z$ position in group one for the extra slots.

Group the remaining ordinary slots in sets of $d$, and take the determinant on each to the largest even exponent at most $d-1$. This uses at most $p_i$ positions in each slot. The leftover positions, including $e,r_0$, total a multiple
$$
              dR_0\le B+2J\mathbf1_{d=2}+50d+8d\sqrt{2B}.
$$
Indeed each degree-one slot has one left and each other ordinary slot has at most $4+(p_i-d-2)_+$ left. The two excluded degrees total less than $14d$. Fill these positions by the full symmetric polarization of $\Psi(G_0)^{R_0}$ where $\Psi$ is the differential of the degree-$2d$ ground invariant on forms of degree $d$ for $d\ge3$, or the indicated quadratic determinant at $d=2$. Use $G_0$ singles at $(3,3)$ with letters $w,x$ and $Z$ position in group one. The [differential identity](../even-quarter/Core.md#2-a-supply-of-invariant-factors) gives a determinant character, and at the Fermat functional $\Psi$ is a positive multiple of $\sum p_j^d$. At $d=2$ the differential is the adjugate of the binary matrix.

Symmetrize within each required slot type. For nonvanishing first regard the degree-$p_i$ slots as arguments paired with functionals. For the sets of $2d$ take identical functionals of each degree, using the same variables in the remaining slots of that degree. In the remaining product alone take $G_0$ at Fermat and strictly positive generic real covectors in all ordinary slots, the external and the residue slot. The even determinant powers are positive and the remaining polarization is positive. Symmetrizing before setting identical functionals therefore gives a nonzero tensor by polarization, including the added degree-$d$ slots. The factors for the full sets multiply this nonzero polynomial in a domain. This proves nonvanishing after the required symmetries without requiring the test covectors to be equal.

The number $N_G$ of $G_0$ slots is $(2d-1)R_0$ for $d\ge3$ and $R_0$ at $d=2$. Thus
$$
                  N_G\le 2B+J+100d+16d\sqrt{2B}.
$$

### Filling the two row indices

There are at most $k_1+N_G+d$ unfilled single positions in groups one and two together. For each group separately divide them into sets of $2d$ positions and fewer than $2d$ leftovers. At $(9,9)$ for group one and $(10,10)$ for group two use the degree-$2d$ invariant on core degree $d$ in the pencil $[p\,z\,w^i x^i]$, $p\in\operatorname{Sym}^d H$, $z\in Z$. This gives a binary form of degree $2d$. Polarize it to pair its $2d$ indices by the two-dimensional alternating pairing with the $2d$ open positions. Use a fresh $L_t$ paired in the same way for each leftover.

At either of these bidegrees the two arrays may be specialized to the same Fermat functional times arbitrary scalar components of a two-vector. Thus the binary form specializes to a nonzero constant times the corresponding pure power. We may make every group-one position use $z_1$ and every group-two position use $z_2$, up to nonzero scalars, by these independent choices and the leftover $L$ entries. This works in particular for the single positions on the added core factors. Equal-type symmetries can be imposed throughout, since the specialization gives the same chosen letter at every position of its group.

Supply highest difference $f$ on $Z$ by powers of this binary form at $(11,11)$ evaluated on $z_1$, taking $\lfloor f/(2d)\rfloor$ copies, then one fresh $L_t(z_1)$ per leftover position. The other $Z$ factors are determinant characters. All the $L$ factors for remainders together cost $O(d)$ sites and $O(d^2)$ letters.

### Costs

Even including the adjustments in Section 5, the two initial degrees $R,S_0$ satisfy
$$
                         \max(R,S_0)\le120J+28B+11f+E.                          \tag{11}
$$
Here are upper bounds per alphabet, on each input tuple multiset separately.

* The shifted residual sites cost at most $13k_1+4J\le43J$ by (6). The second and third odd groups cost at most $13v+17u\le30J+30$ by (5).
* The core factors and the row-index pairings, including the highest difference, cost at most
$$
             3N_G+7d^2+11(3J+N_G+d+f)+648d^2 .
$$
The residue and extra degree-$d$ slots together number at most $d$ and cost at most $d(d+12)$. The three remainders for pairing and highest difference use fewer than $6d$ entries of cost at most $108d$ apiece with the choices in Section 6.
* The first and fourth groups themselves cost at most $171d^2$ by summing $100+4i$. The number of $v_*$ positions is $21d^2+295d\le169d^2$. Each uses $d-1$ pairs of total cost at most $110d$ per pair. Thus the latter cost at most $18590d^4$.
* The Section 5 adjustments use at most $16d$ entries of cost at most $131d$ each with the choices in Section 6.

Substitution of the bound on $N_G$ gives (11), using $B\le D$ and
$$
            18590d^4+2922d^2+1411d+30\le20000d^4\qquad(d\ge2).
$$
We use the symmetric coefficient tensors on each multiset. The construction is linear on its formal products using the ordinary symmetry for commuting sites and the alternating convention for odd ones.

## 5. Padding and the even equations

The target site deficit, meaning site count minus $Z$ degree, is $d+r-\ell$. Indeed (10) contributes $\sum(j-i)=r-\ell$, since the two stripped generators used both letters. The first three odd groups contribute $-2d-2v+2u$, which is cancelled by (9). The fourth contributes $d$. All other sites, including the padding, are singles. This also shows $b-n_0$ is even, since (9) shifts $Z$ degree by an even number and the final difference of its two entries must be $f$.

The remaining $w,x$ degrees to be supplied, allowing for (9), are
$$
             a_0=g-R+2u,\qquad b_0=g+\ell-r+d-e-S_0+2v .                       \tag{12}
$$
They agree modulo $d$. To see this, after (9) the formal core degree including the external factor at the initial counts is
$$
      (d+1)n_0-(n_0-d-r+\ell)-(R-2u)+(S_0-2v)+e .
$$
It is divisible by $d$ by the core character. The same expression at the desired totals is $d(b+2)$. Adding a single changes the site and $Z$ counts equally.

### Exact residues

Make bounded adjustments relative to the main scale before applying the equations. In this paragraph update $n_0,R,S_0,a_0,b_0$ with the extra sites. Use fresh $L_t$ entries of degrees $O(d)$ and the following determinant factors.

1. Use between one and $2d$ pairs of $L$ entries contracted by the two-dimensional determinant to make $b-n_0$ divisible by $4d$. Reserve the choice of the two degrees in one pair until step 3. Each pair adds $2d$ to $R-S_0$.
2. Use a product on $4d$ singles with $d$ entries $M_t$ and the rest $L_t$. Pair the $M$ rows with $L$ entries by two-dimensional determinants, then take the $d$-row core determinant. Pair the remaining $L$ entries among themselves. This gives a nonzero polynomial of $H$ exponent one, and adds $4d^2-d$ to $R-S_0$. Use from zero to three copies to make $a_0-b_0$ divisible by $4d$. The same product can be used repeatedly. For $d\ge3$ use $d$ fresh $M$ indices above $20d$ and below $30d$. At $d=2$ use $M_5,M_6$. These two singles have bidegrees $(6,5),(7,6)$, disjoint from all the single outputs used in Section 6.
3. Choose two distinct fresh $L$ degrees in the reserved pair with sum prescribed modulo $8d$, giving $8d\mid b_0$. Then $4d\mid a_0$ as well. All fresh $L$ indices fit above $100d$ and below $300d$, since the number needed is at most $20d$ and the last pair has free choice within the interval subject only to the sum residue.

In fact step 2 takes one or three copies. Before these adjustments the formal $H$ exponent including (9) is even. For the first and fourth groups each $v_*$ position contributes one to the exponent, and their total is even since the fourth contributes $d$ terms of parity $d-3$. The other determinants have even exponents, including the differential construction and (9). The $L$ pairs do not change this parity. With $4d\mid b-n_0$ the difference from the target exponent $b+2$ is $(b-n_0)-(a_0-b_0)/d$, hence the quotient determining the correction is odd.

The adjustment is included in (11). All these extra entries are mixed. Their independent-variable specializations give nonzero polynomials. They are disjoint from the residual entries and from the other auxiliary families used to test nonvanishing.

### Available degrees

By (3), (11) and $B\le D$ we have $g-\max(R,S_0)\ge3J+13d$. Since $|\ell-r|\le J$ by $D\le2J$, $e<13d$, $|\alpha|\le J$ and $|\beta|\le2J$, this gives $a_0\ge|\alpha|$ and $b_0\ge|\beta|$.

Apply the [even equations lemma](Equations.md) to this initial polynomial. The first three operations need a multiple of $4d$ at most $2R+12d$ sites. The two first-letter operations need $2a_0+b_0/2$ more, a multiple of $4d$. Using the weaker upper bound $2a_0+b_0$ suffices for the count. The total is at most
$$
 \begin{aligned}
       n_0+2R+12d+2a_0+b_0
         &\le 3g+\ell-r+4u+2v+13d\\
         &\le 3g+9J+13d+6\le b
 \end{aligned}                                                                  \tag{13}
$$
by $S_0\ge n_0$, (5) and (3). The difference is divisible by $4d$ and can be filled with the ground polynomial of that degree. Equivariance preserves the required tail types, with the two determinant factors still present. There are $|\alpha|$ and $|\beta|$ tail positions to handle by the first-letter operations **after subtracting the determinant factors**. Indeed replacing a tail letter by its first letter on a full basis wedge kills that wedge. The first three operations intertwine the $U,V$ actions, so this same bound holds after them.

Applying (9) now gives the desired site and scalar degrees and tail highest types. Highest difference and total on $Z$ give $(\ell+f,\ell)$, and the core degree forces $\det^{b+2}$.

## 6. Recovery

We prove independence simultaneously for all the retained tuple multisets. Suppose there is a relation with nonzero inputs.

### Three successive counts

Let $a$ in this paragraph denote the number of odd sites in (10). First take the **least** such $a$ in the relation. Keep the component of odd count $a+d$. Each of the $2d+2u+2v$ odd operations changes odd count by one in absolute value. Only inputs with the chosen $a$ can contribute, with all operations changing different initial odd factors to singles. No operation can act on a new site from the even equations or on a coefficient made of singles.

Next take the **greatest** $R+S_0$ among those inputs and keep total degree $R+S_0-2u-2v$ on mixed sites, counting $U,V$ letters there. By the [even equations lemma](Equations.md#3-reading-the-terms), added sites contribute nothing to this count. On the initial sites the odd operations in this component remove exactly $2u+2v$ letters of $U,V$ together. Any positive-order term from the central, core contraction or core raising steps has also removed at least one such letter from the initial sites. Falling below the mixed thresholds only decreases the measured total further. In the zero orders the initial sites all remain mixed since they started with both degrees at least three. Thus only the selected inputs and these zero orders survive.

Finally keep $|\alpha|+|\beta|$ letters of $W,Y$ on mixed sites. Initially there are that many plus $2(u-1)+2(v-1)$ from the basis products. The odd operations in the extracted component remove precisely the latter numbers by their operator indices. Each positive-order first-letter correction has moved another tail position off the initial sites. This leaves only the initial products times nonzero polynomials on nonmixed singles. The three counts apply in the order given, without assuming a common padding for the different inputs.

### Reading the odd factors

Kill unconverted odd entries of the first three odd groups at their respective exterior degrees and bidegrees. This affects no residual entry in (10) or fourth-group entry. Now the odd operations must have acted once on each of the first three groups' factors. The result on those factors is the determinant of single outputs by the odd product rule. We describe the test on this determinant and the remaining factors.

* At each first-group degree $t$ discard the singles at $(3,t-1)$ so that the contraction rows vanish on these columns. The $Z\to H$ rows give the evaluations of $p_j v_*^{d+t-4}$ with either single letter. At generic nonzero $v_*$ these $d$ symmetric products are independent. The $2d$ columns may therefore be prescribed freely to give an invertible matrix.
* On the second group keep outputs at $(j,j)$ with negative letters only $x$. On $Z\partial V$ rows each basis letter has its own two-by-two block in the two degrees $j=5,6$. Removing $x$ while leaving a basis letter in $Y$ was discarded. At $n=x$ the two columns acquire factors $j+1$. At each $j$ specialize the array to a common core functional times a two-vector on the single letters. The two-vectors can be chosen independent. Thus every block is invertible up to its core factors.
* On the third group the only possible rows are $U\to Z$. Use the same two-vector test on the outputs at $(j,j)$, $j=7,8$, keeping only $w$ on the positive side. The basis letter $w$ yields the additional factors $j+1$. The fourth group remains a nonzero exterior product at distinct degrees.

In particular the second and third groups read one freely variable core functional per group degree on all its slots, times a fixed nonzero scalar after choosing the two-vectors. These are tests on linear coefficients and hence apply to the polarized tensors. The independent arrays required for the first group, the fourth group and $v_*$ involve no residual coordinates. For instance the first and fourth groups have bounded $w$ degree and their core degrees exceed one, whereas the rows constructing $v_*$ have core degree zero or one.

### Recovering the source variables

Use the specializations of the two single-position groups in Section 4. Make them simultaneously across all the tuple multisets. In particular use disjoint pools of $L_t$ entries for the different purposes. In units of $d$ take the left-open, right-closed intervals $(100,101]$ for $v_*$, $(101,103]$ and $(103,105]$ for the two groups, $(105,107]$ for the highest difference, $(107,111]$ for the unreserved pairs and $(111,114]$ for the core determinant adjustment. In the reserved pair take the first degree $120d+1$ and the second among the next $8d$. Within a pool use the same order for every input. Thus no oriented choice on a leftover entry interferes with another choice or a determinant test. In (10) the two single choices then use distinct basis letters, while the other two choices are distinguished by exterior degree. For every residual tuple use an independent arbitrary core functional on its degree times its formal variable from (4), with the same functional across the $W,Y$ monomials of that tuple. The substitution is well defined since the $13$-shifts leave all these entries separate from the lower degrees and the only auxiliary singles at both large degrees have core degree zero or one, with the binary exception already separated. It respects parity.

The core coefficient reads as a nonzero polynomial by Section 4. Indeed each set of slots required to be symmetric is read against an arbitrary common functional. The independent arrays in the determinant test do not constrain those functionals. The remaining auxiliary coefficients, including the first-letter and ground factors, are nonzero polynomials on commuting variables. They can be cancelled on each tuple multiset. For the exterior factors of the fourth group one can first take a nonzero coefficient in their own variables.

We have thus recovered each residual input times a common nonzero coefficient for that input multiset. Distinct multisets use disjoint sets of formal monomials, since the residual variables determine the stripped powers as well. Within each, the formal monomials, with odd factors in a fixed order, are independent over the coefficient ring. This contradicts the choice of the relation, proving the comparison in (3).

### Multiplicity gain

By (11) and (12), $b_0\ge Q$. In the negative first-letter step take any of the $\mathsf p(b_0/(4d))$ polynomials of [the independent family](Equations.md#4-independent-negative-factors). They use $b_0$ sites instead of $b_0/2$. This was already allowed in (13). For each input multiset use the same number $\mathsf p(\lceil Q/(4d)\rceil)$ of choices, possible by monotonicity of the partition function. These choices leave every count in Section 6 unchanged and are the only factors that vary among copies of that multiset. After extracting the mixed variables and taking a nonzero coefficient on the fourth group, all other polynomial multipliers within this multiset are common and can be cancelled. The distinct negative polynomials are independent over the scalars. The coefficient of each formal source monomial therefore vanishes separately in each copy. This proves (3a). $\square$

## 7. Numerical deduction

Suppose $M\le (5/4+1/20000)b$. Equality of the multiplicities holds for $a=b$. As in Section 2 assume $a<b$, $e<13q$ and positive source. Then $g\le0.25005b+13d$.

**Odd width.** Take $b\ge10^{12}d^4$. If [either list estimate](Counts.md) applies we are done. Otherwise, using $d\ge2$,
$$
     d/b\le10^{-12},\quad g<0.251b,\quad
     \sqrt{dg}/b\le2\cdot10^{-7},\quad
                       \Delta\le0.0002b+52d .
$$
Failure of (A) gives
$$
        0\le D< 2\Delta+40\sqrt{dg}+60d<0.00041b,\qquad
                              g>0.2499b .
$$
If $r\le g$, failure of (B) implies $b<3g+(7/2)D+24\sqrt{dg}+91d$, impossible. Thus $r>g$. Since $J=\Delta-D+f+3d-2e$, failure of (B) now gives
$$
 \begin{aligned}
     f&<(9/2)D+24\sqrt{dg}+89d<0.0019b,\\
     J&<\Delta+(7/2)D+24\sqrt{dg}+92d<0.0017b.
 \end{aligned}
$$
Also $E/b<0.00001$ since $d/\sqrt b\le 10^{-6}/d$ and $2D/b<0.001$. Consequently
$$
 \begin{aligned}
        (123J+28D+11f+E+13d)/b &<0.242,\\
                          (3g+9J+13d+6)/b &<0.769 .
 \end{aligned}
$$
This gives (3) and proves the odd case of (2). Moreover in this last branch $Q/b>0.2499-0.242>1/128$, so $T\ge\mathsf p(\lceil b/(512d)\rceil)S$. This gain is only asserted here when the list estimates fail and the other reductions in this paragraph apply.

**Even width.** Take $b\ge10^{17}d^6$. In [Theorem 2 of the even estimate](../even-saving/Proof.md#1-results) we have $U=\lceil8M^{2/3}\rceil\le11 b^{2/3}$ and $b^{1/3}\ge400000d^2$. Hence
$$
            \frac{(75/19)g+256d^2U+13q}{b}
                   \le (75/19)\,0.2501+2816/400000+13\cdot10^{-12}<1 .
$$
This gives the even case.

**Uniformity.** If $q<b^{1/8}$, both bounds in (2) hold for all sufficiently large $b$ independently of $a$. For larger gaps use the [large-gap argument](../even-quarter/Proof.md#passage-to-all-gaps), since $M\le2b$. In detail one can take $a>\sqrt b$ by quadratic stabilization and equality at $a=1$. Then $q(ab-M)/b^2\ge b^{1/8}/4$ eventually, since $ab-M\ge(a-2)b$ and $\max(q,a)\ge b/2$. This suffices for [Theorem A of the interpolation draft](../slot-interpolation/main.tex). This proves (1). $\square$

## 8. A family with positive source outside (1)

Let $d\ge2$, $k\ge2300d^4$ integers. Put
$$
 \begin{aligned}
 b&=2000k+1,\qquad a=b-d+1,\qquad c=b+1,\qquad e=0,\qquad g=501k,\\
 p&=g+d,\qquad \ell=g+p,\qquad J=4k+3d-1,\qquad r=\ell-J .
 \end{aligned}
$$
For **every** partition $\mu\vdash J$, set
$$
 \tau=(g-J,\mu),\qquad \sigma=(1^\ell)+\tau,\qquad
                \theta=(p+1,1^{p-1})\ \cup\ \tau^{\mathsf T},
$$
where the union merges and sorts the two lists of parts. The first part of $\tau$ is legal since $2J\le g$. Form $\lambda$ from the parts $c+\theta_i$, then the $c-\sigma_i$ with $i$ decreasing, and a final zero. Indeed $\ell+r=b-d=a-1$ and $|\theta|-|\sigma|=d$, so this gives a partition of $ab$.

Here $D=f=0$ and the parameter of Section 2 is exactly $J$. The [maximal length formula](../shared-columns/Proof.md#1-statements) gives
$$
          S=[\mathbf S_\theta X]\left(
            \mathbf S_{\tau^{\mathsf T}}X\otimes
                  \bigwedge^p(\operatorname{Sym}^2 X)\right),\qquad \dim X=r .
$$
The exterior power contains the hook $(p+1,1^{p-1})$ by the highest vector $\bigwedge_{j=1}^p(x_1 x_j)$. The union of the hook and $\tau^{\mathsf T}$ has multiplicity one in the product of those two Schur modules by transposing the Cartan component identity. In fact $S=1$. A constituent of the exterior power contributing to this product must have length at least $p$, since the first factor has length $g-J$ and $\theta$ has length $p+g-J$. Length is at most $p$ by Pieri. In the quadratic slots an alternating column of length $p$ must use each slot once. It accounts for the entire sign of the slots, leaving a symmetric power of degree $p$ in the other positions. Equivalently in the polynomial model with $p$ letters the highest vector is divisible by the full determinant, and after division the multilinear quotient is symmetric in the slots. Only the hook occurs at length $p$, once. The two inequalities of (3) hold since
$$
      g-123J-13d=9k-382d+123\ge20000d^4,\qquad
                   b-3g-9J-13d-6=461k-40d+4>0 .
$$
Consequently $T\ge S=1$ with no rows equal to $c$ among the first $a-1$ parts. Moreover $Q=17k-376d+121-20000d^4\ge8k$ for these parameters. Hence $T\ge\mathsf p(\lceil 2k/d\rceil)$ by (3a). The moved fraction $M/b=1+501k/(2000k+1)$ tends to $1.2505$. This is a shape-specific application of (3).
