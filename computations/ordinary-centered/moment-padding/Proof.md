# A comparison at the preceding odd width by adding one variable

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed argument and the project results it uses await independent mathematical review and formal verification. Work over $\mathbb C$.

## 1. Result

Let $b>a$, $g=b-a$ and $\lambda\vdash ab$. Write
$$
                   S=[s_\lambda]h_a[h_b],\qquad
                   T=[s_\lambda]h_b[h_a].
$$
If $\ell(\lambda)>a$ then $S=0$. Otherwise pad to $a$ rows.

**Theorem 1.** Fix $r\ge5$. For some $\eta_r>0$ and all sufficiently large $a$ the following holds for every $b>a$ with $p=b+r-1$ odd.
$$
                \boxed{\qquad\sum_{i\le a-r}|\lambda_i-p|
                       \le(1+\eta_r)a\quad\Longrightarrow\quad S\le T.\qquad}       \tag{1}
$$
There is no condition on the bottom $r$ rows. The constants are nonexplicit.

For comparison, [the previous two-sided argument](../odd-dual/Proof.md) used $p=b+r$ at odd parity. Here $p$ itself can be left unchanged and **one more bottom row can be omitted**. The [one-sided comparison](../rotation-sites/Proof.md) at this width applies when the deficit is small. In (1) both the excess and deficit can be linear, or nearly all the deviation can be deficit. The unrestricted Foulkes conjecture remains open in this work.

There is a version with a larger number of bottom rows. For fixed $4\le m<r$ put $p=b+m$ odd and
$$
       I=\sum_{i\le a-r}(\lambda_i-p)_+,\qquad
       D=\sum_{i\le a-r}(p-\lambda_i)_+,\qquad
       D^-=\sum_{i\le a-r}(p-1-\lambda_i)_+ .
$$

**Theorem 2.** For every fixed $\kappa>0$, some $\eta>0$ and all sufficiently large $a$ depending only on $m,r,\kappa$, for every indicated gap,
$$
             I+D\le(1+\eta)a,\qquad D^-\ge\kappa a
                          \quad\Longrightarrow\quad S\le T .                       \tag{2}
$$

The geometry used at a fixed gap is the [padding lemma](Padding.md#1-statement). Multiplying a tuple of forms by a new variable preserves its old moments. The additional assertion is that one can realize every sufficiently small change in those moments compatible with the trace relation. This gives room to impose the exact labels. At growing gaps we give an explicit allocation that does not require a uniform radius in the lemma.

## 2. Reduction to two matrices

It suffices to prove Theorem 2. In fact any sequence contradicting Theorem 1 with $a\to\infty$ and $I+D\le a+o(a)$ must have $D^-\ge\kappa a$ for some $\kappa>0$ eventually, by [the lower even comparison](../bottom-weights/Proof.md#1-a-one-sided-bound) at $p-1=b+r-2$.

Suppose Theorem 2 fails. Choose a sequence by negating uniformity, with $a\to\infty$, $I+D\le a+o(a)$ and $D^-\ge\kappa a$ but $S>T$. Since $p\ge b$ and $D\le 2a$ eventually, the [large-gap argument](../odd-dual/Proof.md#2-choosing-the-bottom-rows) applies unchanged. It uses only the first $a-r$ rows having total deficit from $b$ at most $2a$. We may assume $b\sim a$, $g=O(\log a)$, and [disjoint transfer](../disjoint-transfer/Surplus.md) gives $\lambda_a<13g$. Pass to fixed $g$ or $g\to\infty$, with limits for all normalized bottom parts. The first bottom row is below $p$ by $D^->0$.

Move any leading bottom rows of length $a+o(a)$ into the counted rows, stopping if only $m$ bottom rows remain. This adds $o(a)$ to the absolute deviation. With $m$ remaining the [previous comparison](../odd-dual/Proof.md#1-statement) applies at this same $p$, since $m+g\ge5$. Thus we have $t>m$ remaining, with
$$
 \begin{gathered}
   f=t+g,\qquad d=m+g,\qquad s=d-1,\qquad
   \delta=(\lambda_{a-t+1},\ldots,\lambda_a),\quad B=|\delta|,\\
                      \delta_1\le(1-c)a,\qquad\delta_t=o(a)
 \end{gathered}
$$
for some fixed $c>0$. From now on let $I,D$ include the moved rows. The area equations are
$$
             ma+I-D+B=tp,\qquad db+I-D+B=fp.                       \tag{3}
$$

Let $\alpha,\beta$ list the positive excesses and deficits in the counted rows in decreasing order. Use the following dimensions in source and target, with $(v,n)=(t,m),(f,d)$ respectively.
$$
       (G_v,P_v,A_v,Q_v)=
       \left(\dim\operatorname{Sym}^{n+j}\mathbb C^v\right)_{j=-2,-1,0,1}.
$$
The [finite odd-width inequality](../odd-boundary/Proof.md#2-a-finite-inequality-at-any-odd-width) gives
$$
        I+D=a+o(a),\qquad
        \sum_{i>P_t}\beta'_i+\sum_{i>Q_t}\alpha'_i
                                      \le 2(I+D-a+A_t)=o(a).
$$
Pass to limits of the indicated initial parts divided by $a$. Split after their positive limits,
$$
       \beta'=(\gamma,\omega'),\quad \alpha'=(\nu,\sigma),\quad
       2\le k=\ell(\gamma)\le P_t,\quad 0\le h=\ell(\nu)\le Q_t,
       \qquad L=|\omega|=o(a),\quad H=|\sigma|=o(a).
$$
Here $k\ge2$ since the sum after the first part of $\beta'$ is at least $\kappa a$.

Use exactly [the two transpositions and equations](../odd-dual/Proof.md#3-two-transpositions). In that notation the offset $e$ is now $m-t$, so $v+e=n$. For clarity the generators are
$$
  \operatorname{Sym}^{n+i-j-l}\mathbb C^v\otimes
    \bigwedge^i(U\oplus V)\otimes\bigwedge^j Z\otimes\operatorname{Sym}^l W,
       \qquad\text{parity }1+i+j\bmod2,\qquad
       \text{defect }i+j+l-1.                                      \tag{4}
$$
Omit negative degrees. The labels on $Z,U,V,W$ are $\gamma,\nu,\sigma,\omega$, respectively, with alphabet dimensions their lengths. Impose all replacements $A_Z,A_W$ by core letters, contractions $B_Y,C_{Z,Y},C_{W,Y}$ with $Y=U\oplus V$, additions $D_V,D_W$, highest conditions and core special linear invariance including $\mathbb S_\delta\mathbb C^v$. This computes the two ordinary multiplicities at $a,b$ sites since (3) forces the determinant degrees, the shift remains odd and the length conditions hold. All operator formulas there use $n$ through the nonnegative core degrees only.

The single $Z,U$ sites are two polynomial matrices. In the target they generate
$$
 R=\operatorname{Sym}(\operatorname{Sym}^s F\otimes Z),\qquad
 P=\operatorname{Sym}(\operatorname{Sym}^{s+2}F\otimes U),\qquad F=\mathbb C^f.
$$
Omit the second when $h=0$. Record the pure empty count $p_0$ and, in growing dimension or at $(k,h)=(2,0)$, the pure initial pair count $p_2$ on $Z,U$. Otherwise leave such pairs in the residual and set $p_2=0$. These counts are bounded in the source by exteriority. Omitting the recorded factors, the two matrices and the auxiliary, take the maximum free residual dimension $N$ over occurring residual counts and total $Z,U$ degrees with defect $I+D-a+p_0-p_2$, retaining highest types on $V,W$. As in [the source estimate](../odd-dual/Proof.md#4-free-factors-and-the-bottom), the residual cost $M$ in sites and letters, including the old core, is $o(a)$ and
$$
              S\le C N a^{3+\binom t2+k(P_t-1)+h(Q_t-1)}.           \tag{5}
$$
Indeed the excess of letter count over site count on higher sites is $I+D-a+p_0=o(a)$ and bounds half their letter cost. Residual singles require later letters. Once exterior factors and residual weights are specified, matrix row degrees are fixed. Counting residual choices costs $O(a^3)$ and Weyl dimension on the auxiliary costs $O(a^{\binom t2})$.

## 3. Paying for the bottom in fixed dimension

We seek a nonzero core special linear invariant in $R\otimes P\otimes\mathbb S_{\delta^0} F$ of highest row types $\rho,\pi$ such that
$$
 \begin{gathered}
      \xi=\delta-\delta^0,\qquad \chi=\gamma-\rho,\qquad \theta=\nu-\pi
                            \quad\text{are partitions},\\
       |\xi|=o(a),\qquad \chi_k\asymp a,\qquad
                        \theta_h\asymp a\quad(h>0).
 \end{gathered}                                                      \tag{6}
$$
In particular $f\mid s|\rho|+(s+2)|\pi|+|\delta^0|$. We first do this for fixed $g$.

Write bars for limits after division by $a$. In the source consider
$$
       \mathcal V=(\operatorname{Sym}^{m-1}\mathbb C^t\otimes Z)
                 \oplus(\operatorname{Sym}^{m+1}\mathbb C^t\otimes U).
$$
There exists a unit vector in $\mathcal V$ with row spectra $\bar\gamma,\bar\nu$ and core spectrum
$$
                        (1-\bar\delta_t,\ldots,1-\bar\delta_1) .    \tag{7}
$$
To see this, forget the site equations in a positive source and retain the core and row types, before maximizing to define $N$. The auxiliary forces core highest weight $(p-\delta_t,\ldots,p-\delta_1)$. Project to a nonzero choice of site counts. The matrices have $a+o(a)$ sites and the other factors apart from the auxiliary have total degree $o(a)$ in all three groups. Some joint constituent of the matrix algebra contributes. By Littlewood–Richardson containment its three labels differ from the desired ones by only $o(a)$ boxes. Apply [the highest weight correspondence](Padding.md#5-passage-to-highest-weights) and compactness of the unit sphere. This gives (7).

Apply the [padding lemma](Padding.md#1-statement) $g$ times, using the neighborhood assertion at the last step. All old degrees are at least three, there are at least two rows, and all moment matrices used at each step are positive definite by (7), the choice of the row blocks and $\bar\delta_1<1$. In the target this gives a relative neighborhood of
$$
         \left((1^g,1-\bar\delta_t,\ldots,1-\bar\delta_1),
                                      \bar\gamma,\bar\nu\right)     \tag{8}
$$
among diagonal moments satisfying the trace identity. The assertion uses unnormalized moments. Thus for small fixed $\epsilon>0$ we can replace both row spectra by $(1-\epsilon)$ times themselves while keeping every core difference. Subtract
$$
                  \epsilon(s|\bar\gamma|+(s+2)|\bar\nu|)/f
$$
from every core entry. This still leaves a relative neighborhood.

Use as parameters the successive differences of both reduced row spectra, including their last parts, and of $\bar\delta$, including its last part. The core is the reversed complement of the bottom padded to $f$ rows, with the rectangle width determined by the trace identity. This is a rational linear parametrization. Fix the zero differences and take a sufficiently small box of rational endpoints around the positive parameters, contained in the neighborhood with all spectra positive. Its vertices give rational moment lists. By normalization and [the same correspondence](Padding.md#5-passage-to-highest-weights) each vertex has a positive integral multiple occurring in the symmetric algebra of the target matrices. Enlarge each multiple so the indicated bottom and rectangle width are integral too. Pairing with the bottom gives the desired invariant at that multiple.

Express the center parameters (the chosen real parameters inside the box) as a convex combination of its vertices with coefficients $c_i$. For vertex multiple $l_i$ take
$$
                      \left\lfloor (1-\epsilon_a)a c_i/l_i\right\rfloor
$$
copies, where $\epsilon_a\downarrow0$ sufficiently slowly that every positive limiting difference of the bottom times $(1-\epsilon_a)a$ is at most its current difference. The same can be done for both row lists before their fixed reduction. Zero limiting differences are unused. Products are nonzero by Cartan multiplication in the polynomial ring of the two matrices and an auxiliary matrix, as in [the bottom construction](../all-pairs/Bottom.md#2-carrying-a-subpartition-on-the-empty-sites). Rounding is downward in every difference, all bottom losses total $o(a)$, and at least a fixed fraction of both last row parts remains. This proves (6).

## 4. Paying for the bottom in growing dimension

Here $g\to\infty$ and $f=O(\log a)$. Use $q=s,s+2$ on the two matrices. For either original row list $\lambda^*=\gamma,\nu$, each height $l$ up to its length and each $1\le j<t$, use a rectangular row multiplier of width $w$ on forms on the first $f-j$ letters. It has core highest weight $(u^{f-j},0^j)$ with $u=qlw/(f-j)$ integral. These choices have polynomial size in $f$ by [growing interpolation](../odd-bottom/Interpolation.md#2-growing-dimensions), since $q-(f-j)$ is fixed. They remain highest on the full alphabet.

Put $C=s|\gamma|+(s+2)|\nu|$. For the bottom difference $z_j=\delta_j-\delta_{j+1}$ use
$$
                \left\lfloor\frac{z_j}{u}\,
                       \frac{ql(\lambda_l^*-\lambda_{l+1}^*)}{C}\right\rfloor
$$
copies of the corresponding multiplier for each matrix and height, with last difference to zero. The fractions used for each $j$ sum to one before rounding. The fraction of any positive row difference consumed is at most
$$
                     \frac{\sum_{j<t}(f-j)z_j}{C}
                     \ \le\ \frac{f\delta_1}{C}\le 1-c/2
$$
eventually, because $C/(fa)\to1$ by $I+D=a+o(a)$ and $s/f\to1$. The polynomial rounding loss and last bottom part are $o(a)$. This proves (6) in growing dimension too.

## 5. Finishing the comparison

The [matrix construction](Matrices.md) provides the free factors with the site equations imposed. We specify the arithmetic for completing their labels. At defect $I+D-b$, row degrees $x,y$ on $Z,U$ and auxiliary $\xi$, the site count and core degree are
$$
 \begin{aligned}
       n(x,y)&=b+x+y+H+L-I-D,\\
       e_F(x,y)&=d n(x,y)+y+H-x-L+|\xi|,\\
       e_F(x,y)+s(|\chi|-x)+(s+2)(|\theta|-y)
             &=fp-s|\rho|-(s+2)|\pi|-|\delta^0|\equiv0\bmod f .
 \end{aligned}                                                       \tag{9}
$$
This uses (3) and (6). At the end, multiplication by the invariant in (6) restores the original row labels and bottom injectively. Indeed the leading module or full empty component used in the construction embeds in a free space over the two matrix rings. Realize the auxiliary in a further matrix ring with Cartan multiplication. A nonzero multiplier in these polynomial variables is injective on the ambient free space. In the leading case take equivariant lifts after multiplication. The block additions then give the original labels after undoing the transpositions. The restored degrees force exactly $b$ sites by (9).

At fixed $g$ the construction and interpolation give
$$
             T\ge c' N a^{k(P_f-k)-(f^2-1)+h(Q_f-h)} .             \tag{10}
$$
This exceeds (5) eventually, as checked in [the fixed argument](Matrices.md#3-completing-the-fixed-labels). At growing $g$ the construction gives a torsion-free leading module with a subrepresentation containing $N$ vectors independent over the two matrix fields jointly. The initial row degrees $x_0,y_0$ and core spread are $o(a)$, including $\mathbb S_\xi F$. Use the [two interpolations](../odd-dual/Proof.md#5-completing-the-comparison), with the following details to handle the change of form degree.

Take the product with $R_z$, for $z=\epsilon a/f+O(f)$ with small fixed $\epsilon>0$, giving dimension at least $N\dim R_z$. Core spread is at most $sz+o(a)$. When $h>0$ choose
$$
                              x_0+z\equiv|\chi|\pmod f .
$$
By (9) this gives $f\mid e_F(x_0+z,|\theta|)$, without any coprimality requirement on $s$. Complete $\theta$ using the second matrix, leaving core invariants with the first row degree $x_0+z=o(a)$. Then complete $\chi$ on the first matrix by (9). If $h=0$ just complete $\chi$ directly. In each interpolation the last part is linear, all current row degrees on the matrix being completed are $o(a)$, and the core spread is sufficiently small by taking $\epsilon$ small. The form degrees have fixed offsets from $f$. Thus the [module estimate (I4)](../odd-bottom/Interpolation.md#2-growing-dimensions) with the proper-height invariant powers and bounded row remainders used in the cited two interpolations loses at most $a^{O_{m,r}(f^2)}$ over both steps. In the second step the module of the already prescribed second row type is torsion-free over $R$. Since $P_f\ge f^5$ eventually, we get
$$
                    T\ge N a^{(f^5-1)/2-O_{m,r}(f^2)}
$$
by $\dim R_z\ge(z/f^5)^{f^5-1}$ and $f=O(\log a)$. This again contradicts (5), proving both theorems. $\square$

## 6. An adjacent family on the two deficit columns

Take $n\ge1$ and
$$
 \begin{gathered}
  r=5,\quad m=4,\quad a=134+18n,\quad b=a+1,\quad p=a+5,\quad l=34+9n,\\
       \lambda=(p^{a-5-l},(p-2)^l,77+12n,75+12n,75+12n,0,0).
 \end{gathered}
$$
This has size $ab$, $I=0$, $D=2l=a-66$ and $D^-=l$. With only four bottom rows omitted at the same width, the absolute deviation is $D+p-(77+12n)=a-4+6n$. Its ratio to $a$ tends to $4/3$. Thus the limiting hypotheses with cost at most $a+o(a)$ on four rows do not describe this family.

We give a positive source for every $n$. Use (4) with five core letters, $Z$ of dimension two and no other alphabet. Use the exterior product of all $70$ empty quartics and the exterior product of the $14$ pair quadrics other than the square of the last letter. Both are highest. In the second product every raising of a chosen monomial gives a repeated monomial or zero. Their combined core weight is $(62,62,62,62,60)$ and their row weight $(14,14)$.

Multiply by powers of the following polynomials on the two rows of cubic singles.

* Use a determinant of row width one and core weight $(3,3)$ on the first two letters to power $4n+25$. This is the alternating pairing of binary cubics.
* Use a row rectangle of width five and core weight $(6^5)$ to power $n$.

Both multiplicities are one. For the second, the [integer computation](family.py) uses
$$
       H_i=[t^i]\prod_{|\alpha|=3,\ \alpha\in\mathbb N^5}
                                    (1-t X^\alpha)^{-1},\qquad
       \sum_{\pi\in S_5}\operatorname{sgn}(\pi)
            [X^{(6-i+\pi(i))_{i=1}^5}]\,(H_5^2-H_4 H_6)
$$
by Jacobi–Trudi and Weyl alternation.

Finally apply the product of all ten $A_Z$ replacements. They anticommute, so all required replacements kill the result. Its component with four pairs takes all ten derivatives on the pair list. Its coefficient over the polynomial ring of singles is nonzero because the derivative matrix has rank ten. For example the [exact minor](family.py) uses the two cubics
$$
      \sum_{i=1}^4 X_i^3+X_1 X_2 X_5,\qquad
                         \sum_{i=1}^5 X_i X_{i+1} X_{i+2}
$$
with cyclic indices. Discard the last square among quadratic monomials and use both sets of five first derivatives. Nonzero polynomial multipliers on the singles preserve this component.

The replacement product has constant core weight two and row weight minus five. Hence the row weight is $(l,l)$ and the site count $70+14+2(4n+25)+10n=a$. Core weight is
$$
      (64,64,64,64,62)+(12n+75,12n+75,0,0,0)+(6n)^5
                  =(p,p,64+6n,64+6n,62+6n),
$$
where the last summand denotes a constant five-tuple. This is the complement of the indicated bottom in the $p$ rectangle. Thus $S>0$ for every $n$, and Theorem 1 gives $T\ge S>0$ for all sufficiently large $n$.
