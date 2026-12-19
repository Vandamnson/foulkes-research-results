# Commuting raising operators and growth in the Foulkes comparison

Research draft of 19 December 2026. Independent mathematical review is pending.

## 1. Three gaps at even outer degree

Let $a$ be even, $b=a+q$ with $q\in\{1,2,3\}$, and $\lambda\vdash ab$. Over $\mathbb C$ put
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We may assume $\ell(\lambda)\le a$, since otherwise $S=0$. Pad to $b$ entries and put $c=a+2$. Read the positive deficits from $c$ in reverse row order and the positive excesses in row order, writing
$$
 \gamma=(c-\lambda_b,\ldots,c-\lambda_1)_+=(c,g,h,\beta),\qquad
 \theta=(\lambda_1-c,\ldots,\lambda_b-c)_+=(v-t,\tau).
$$
Assume at least three positive deficits and one excess. Write
$$
  v=|\theta|,\qquad t=|\tau|,\qquad B=|\beta|,\qquad u=B+t,\qquad
  e=c-g,\qquad m=g-h.
$$
Thus $u$ counts the boxes outside the first three deficits and the first excess. The first deficit is forced by padding. For $q=2$ also $g=c$, and for $q=3$ also $h=c$. By size,
$$
        |\gamma|-v=2b,\qquad h=v+e+2q-4-B .                         \tag{1}
$$

**Theorem 1.** Suppose
$$
                          v\ge10^{48},\qquad u\le 10^{-8}v .
$$
Then
$$
                \boxed{\quad T\ \ge\ \exp(v^{3/4}/10000)\, S .\quad}       \tag{2}
$$
Both the lengths of $\beta,\tau$ and their entries may grow. The explicit onset is very large. In particular the conclusion holds eventually for $v\to\infty$ and $u=o(v)$.

There is also a statement about differences. At $q=1,2$ hold $e,h,\beta,\theta$ fixed as $c$ increases by two. In passing to $c-2$, decrease both $a,b$ by two, replace $c,g$ in $\gamma$ by $c-2,g-2$ and reconstruct the partition from the new deficits, excesses and number of rows. Write $S_-,T_-$ for the smaller coefficients.

**Theorem 2.** Under the hypotheses of Theorem 1, if $q=1,2$ and $m\ge2$, the smaller label fits and
$$
          T-T_-\ \ge\ \exp(v^{3/4}/10000)\,(S-S_-)\ \ge\ 0 .         \tag{3}
$$

The proof compares the spaces of highest polynomials. We retain the representations carried by the small rows, including all their multiplicities. For the other variables the source has at most a linear number of choices at each degree. A three-dimensional orthogonal space on the target gives quadratically many. The main task is to keep these choices independent after imposing the raising and contraction equations and the prescribed degrees.

The [earlier fixed-exception result](../reverse-growth/README.md) allows any fixed gap and a bounded number of rows off a common width. [The previous lifting paper](../rank-one-ground/Comparison.md) gives exact differences between widths. Here we use that calculation to prove (2) and (3) in a range allowing linearly many exceptions. The unrestricted ordinary conjecture remains open in this work.

## 2. The two restrictions

We recall the [mixed model](../mixed-center/Mixed.md) and the [polynomial realization](../harmonic-products/Algebra.md#1-harmonic-realization). Use positive letters $Y$ and negative letters $X$. A bracket
$$
                [Y^\alpha X^\nu],\qquad |\alpha|=D+|\nu|             \tag{4}
$$
is one variable in a polynomial ring. Its $X$ degree is $|\nu|$. A ground bracket has $X$ degree zero. Letter operations act inside one bracket at a time and extend by the product rule. The same convention applies to a mixed contraction $\partial_{Y_i}\partial_{X_j}$, which acts on just one bracket in each summand. Call the joint kernel of the contractions harmonic.

Write $H_D(n;\gamma,\theta)$ for the dimension of the harmonic highest space of bracket count $n$ with letter types $\gamma,\theta$. Highest means killed by the substitutions of one letter by its immediate predecessor, infinitesimally, in the two separate alphabets. The size equation is $|\gamma|-|\theta|=Dn$. The dimension counts ordinary multiplicities when the reference width is even, the two lengths add to at most $n$, and the site degree is the reference width minus $D$. This uses the dual convention for the site representation. In particular $T=H_2(b;\gamma,\theta)$.

Use the same reference $c$ on the source and remove the $q$ padding zeros. The data for $S$ are
$$
 \begin{array}{c|c|c|c}
 q&D&\text{positive type}&\text{negative type}\\ \hline
 1&1&(g,h,\beta)&\theta\\
 2&0&(h,\beta)&\theta\\
 3&1&\theta&\beta
 \end{array}                                                       \tag{5}
$$
The last line uses the original convention since $b=c+1$. We keep the name $X$ for the alphabet of $\theta$ even in that line.

Use positive letters $x,y,z,W_1,W_2,\ldots$ for the target, with $z$ corresponding to $h$. For the first source line omit $y$. Enough $W$ letters are used for $\beta$, with at least one. Appending a letter of weight zero changes no highest space. In the two cases $D=1,2$ set
$$
          \Delta_1=[x]^2,\qquad
          \Delta_2=[x^2][y^2]-[xy]^2 .
$$
Let $K_D$ be the corresponding highest harmonic dimension in the quotient by $\Delta_D$. We will also use $K_2$ for general data
$$
      (P,g,h,\beta),\ \theta,\qquad e=P-g,\quad m=g-h,\quad
                 P+g+h+B-v=2n.                                    \tag{6}
$$
Here $P$ may be odd. This bracket calculation can always be interpreted at an even reference width at least $P$ by adjusting the inner degree.

We record the consequences of [Theorem 3 of the lifting paper](../rank-one-ground/Comparison.md#4-a-restriction-of-degree-two) that we need. Let the number of brackets exceed the two lengths combined by at least two, with $g\ge3$.

* At $m\ge2$, subtracting two from $g$ on the source in the first line of (5), or from $P,g$ on the target, and subtracting two brackets gives an old space. Multiplication by $\Delta_D$ injects this space. The dimension of the quotient is $K_D$.
* At $m=0,1$ and $P=g$, the full dimension for (6) equals $K_2$. Indeed the only possible tie correction at $m=0$ would require $(P-2,g-1,g-1,\beta)$ to be decreasing.

In the range of Theorem 1 the number of positive and negative rows together is at most $4+u$, and $c\ge h\ge v-2-u$. These bounds leave the required room, also at the smaller width of Theorem 2. We will check the counts again after removing some further factors.

## 3. Two commuting operators

Here is a linear test for $K_2$. Use (6) and write $w=W_1$, $d_0=h-\beta_1+1$, with missing parts zero. Put the ground matrix on $x,y,z,W$ equal to
$$
     \begin{pmatrix}
       0&0&1&0\\
       0&1&0&0\\
       1&0&0&0\\
       0&0&0&G
     \end{pmatrix},\qquad G_{ij}=[W_i W_j].                         \tag{7}
$$
In particular the entries of $G$ remain variables. In the polynomial ring on $G$ and the positive $X$ degrees use the contractions with these ground values. Take highest types $\beta,\theta$ on $W,X$. Give a letter $x$ weight one, $z$ weight minus one and the other letters weight zero. Consider
$$
        R=x\partial_y-y\partial_z,\qquad
        L=w\partial_z-\sum_i G_{1i}x\partial_{W_i}.                  \tag{8}
$$
Both fix the ground entries, respect the contraction equations and raise the weight by one. They commute, as is seen on the letters. They act linearly on the positive brackets over the polynomial ring in $G$.

**Theorem 3.** In (7) take weight $m$ in the harmonic highest space just specified. Then
$$
               K_2=\dim\bigl(\ker R^{e+1}\cap\ker L^{d_0}\bigr).     \tag{9}
$$
For example, $L$ sends a $z$ to $w$ and a $W_i$ to $-G_{1i}x$. On a monomial the number of possible applications is at most twice the number of $z$ letters plus the number of $W$ letters inside positive brackets. Ground entries cost zero in this count. In particular on weight $j\ge0$ at $X$ degree $v$ one has
$$
                            L^{3v+1}=0 .                             \tag{10}
$$
Indeed the indicated sum is at most the total positive-letter degree inside those brackets minus $j$, and at most $v$ brackets have positive $X$ degree.

**Proof.** We give the changes of coordinates since the issue is extension of a polynomial across a divisor. First use the rank one binary matrix of the [previous argument](../rank-one-ground/Comparison.md#6-one-operator-on-a-rank-one-matrix). Keep all positive brackets and all contractions. Set $[y^2]=1$, $[x^2]=[xy]=0$. Tensor with an auxiliary $\operatorname{Sym}^e\langle x,y\rangle$ to replace binary type $(P,g)$ by $\det^P$. Require weight $P$ for $x$, the shear $x\partial_y$ on both factors, and the cross-block raisings replacing any $z,W_i$ by $x,y$. The $z,W$ type is $(h,\beta)$. The sign under negating $y$ is automatic from parity. This description is exact since the binary ground cone is the even polynomial algebra of a vector, and regular functions on the punctured vector plane extend over zero.

Let $u_0=[xz]$. On $u_0\ne0$ normalize to (7). First scale $z$ by $1/u_0$, then add multiples of $y,x$ to clear its pairings with $y$ and itself, in that order. Subtract from each $W_i$ its projection onto the resulting nondegenerate three-dimensional space. Each substitution is allowed by the cross-block and highest equations. They are uniquely determined. Conversely a polynomial at (7) extends to this chart by these substitutions and the factor $u_0^h$. The binary shear preserving the normalized matrix is accompanied by the compensating change in $z$, so its infinitesimal action becomes $R$ on the polynomial factor and $x\partial_y$ on the auxiliary one. Scaling $x$ is accompanied by inverse scaling of $z$, giving total weight $P-h$. All mixed equations transport because their span is preserved and they fix the ground variables.

Write the resulting tensor as $\sum_{i=0}^e x^{e-i}y^i f_i$, displaying only the auxiliary letters outside $f_i$. The conditions give
$$
           \operatorname{wt}(f_0)=m,\qquad
           f_i=\frac{(-R)^i}{i!}f_0,\qquad R^{e+1}f_0=0 .           \tag{11}
$$
The $y$ sign follows because the total $x,y,z$ degree, including the auxiliary factor, has parity $v-B+e\equiv h$ by (6).

It remains to test the pole at $u_0=0$. We can work where $[xw]$ is a unit, since $u_0$ is an independent variable. Use $w$ temporarily as the pivot in place of $z$. Normalize $[xw]=1$, $[yw]=[w^2]=0$, and make the $W_i$ for $i>1$ orthogonal to $x,y,w$. Clear $[yz]$ and $[wz]$ by adding multiples of $y,x$ to $z$. All these operations are regular at the generic point of the divisor. Write $z=t_0+u_0 w$ in this frame. Thus $t_0,W_2,\ldots$ have a free Gram matrix, denoted here by $G$, and are orthogonal to $x,y,w$. This last writing of $z$ is just a choice of independent variables.

The original normalization, now with pivot $z$, gives the substitutions
$$
 \begin{aligned}
 z'&=w+t_0/u_0-G_{11}x/(2u_0^2),\\
 W'_1&=-u_0^{-1}(t_0-G_{11}x/u_0),\\
 W'_i&=W_i-G_{1i}x/u_0\qquad(i>1).
 \end{aligned}                                                       \tag{12}
$$
After interchanging the names of the pivot and first tail letter these are precisely $\exp(L/u_0)$ followed in evaluation by the first tail weight factor $(-1/u_0)^{\beta_1}$. This includes the transformation of $G$ by the tail scaling. Together with $u_0^h$ the orders are $h-\beta_1-j$ on the coefficients $L^j f_i/j!$, up to a common sign. The variables in these coefficients are independent of $u_0$. Thus there is no pole exactly when $L^{d_0}f_i=0$ for every $i$. By commutation and (11) it suffices to impose this on $f_0$. No other denominators occur in the original chart. This proves (9).

## 4. The source and the spin counts

There is a parallel description for $D=1$. With the data in the first line of (5), put $[x]=0$, $[z]=1$, $[W_i]=0$. For $j=g,g-1$, let $J_j$ be the space of harmonic polynomials in the positive brackets of weight $j$ for $x$, highest of types $\beta,\theta$ on $W,X$, satisfying
$$
       x\partial_z f=x\partial_{W_i}f=0,\qquad
                        (w\partial_z)^{d_0}f=0 .                   \tag{13}
$$
In the interior range of Theorem 2,
$$
                         K_1=\dim J_g+\dim J_{g-1}.                 \tag{14}
$$

Indeed first reduce modulo $[x]$. Setting $[z]=1$ and clearing the remaining ground entries gives the indicated chart. To check the missing divisor set $[w]=1$, write $z=t_0+[z]w$, and normalize $z$ again. The normalized pivot and first tail are $w+t_0/[z]$ and $-t_0/[z]$. Thus the same pole test gives (13). The number of brackets on extension is forced by the degree difference.

Reduction modulo $[x]$ on the full highest space is onto. In the [cohomology calculation for lifting](../rank-one-ground/Comparison.md#4-a-restriction-of-degree-two) use multiplication by $[x]$ in place of $[x]^2$. There is one fewer site, still enough for regularity of the contractions, and the shifted positive list $(g-1,h,\beta)$ is dominant. Hence the first obstruction group vanishes. The reduction from the square-zero quotient onto $J_g$ is consequently onto as well. Its kernel consists of $[x]$ times the solutions modulo $[x]$ at weight $g-1$, since the operators preserve $[x]$. This proves (14). In particular if $g-1>2v$ the source gain vanishes, because a positive bracket of degree $j$ in $X$ has only $j+1\le2j$ positive letters.

On the target one can compute the dimension before the last equation of (9). Write $a_j(\beta)$ for the spin multiplicities of the [three-letter representation](../orthogonal-flags/Comparison.md#5-the-three-coordinate-representation) at the fixed $\theta$. The weight $m$ kernel of $R^{e+1}$ has dimension
$$
                         U(\beta,m)=\sum_{i=0}^e a_{m+i}(\beta).     \tag{15}
$$
Indeed $R$ is the raising operator of the three-dimensional orthogonal action on $x,y,z$, and each spin contributes its weights from minus its spin up to its spin. The variable matrix $G$ and the highest conditions on $W,X$ preserve this action. Formula (7) is a change of orthogonal frame from the identity on the three letters. Since $L$ is the first component of a vector transforming as $W$, its indicated power maps this kernel to the corresponding space for $(h+1,\beta_2,\ldots)$ and $m+d_0$. Its kernel is exactly (9).

For example put $e=0$, $h=3$, $\beta=\varnothing$, $\theta=(5)$ in the adjacent case. The [exact matrices](https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/commuting-raises/checks.py) give
$$
 \begin{array}{c|rr|rrr}
 c &\dim J_g&\dim J_{g-1}&U(\beta,m)&\operatorname{rank} L^{4}&K_2\\ \hline
 8 &2&2&51&34&17\\
 10&1&0&36&12&24\\
 12&0&0&18& 3&15
 \end{array}
$$
At $c=6$ the same target construction takes 54 candidates to a kernel of dimension three, agreeing with the earlier calculation of a rank 102 in dimension 105.

## 5. What must be carried from the source

We now prove the comparison. Use $X=(X_1,X')$ and call a source bracket colored if it uses at least one $W$ or $X'$ letter. Record the exponents of the other letters and the total degrees $p,r$ in $W,X'$ in each bracket. One such specification gives the module
$$
                 \operatorname{Sym}^p W\otimes\operatorname{Sym}^r X'.
$$
At total $X$ degree $j$ and fixed $p,r$ there are at most $j+2$ specifications. In the first line of (5) one divides the remaining $j+1-p$ letters between $x,z$. In the next two lines there is at most one choice since only $z$, or no further deficit letter, is available. In the third line $p=j-1$. These counts include all brackets of $X$ degree zero.

In the symmetric algebra on the colored brackets, retain the highest spaces of types $\beta,\tau$ with total $X$ degree at most $v$. Sum their dimensions over all multidegrees in the specifications, and denote the result by $D_*$. There are at most $u$ colored factors in any monomial here. This definition ignores the exact large row weights and the site count.

**Lemma 4.** We have
$$
                        S\le \exp(5v^{2/3})D_* .                    \tag{16}
$$

**Proof.** Keep just the two smaller highest conditions. They act only on the colored brackets. Once the colored multidegree and the uncolored positive $X$ degrees with their specifications are fixed, the uncolored brackets of $X$ degree zero are forced by the weights and the count. In the three lines of (5) these are respectively $[x],[z]$, then the one empty bracket, then no brackets. The remaining scalar monomials have at most $j+2$ variables at degree $j\ge1$. At $s>0$ the logarithm of their generating series evaluated at $\exp(-s)$ satisfies
$$
 \sum_{j,k\ge1}\frac{j+2}{k}\exp(-sjk)
 \le 3\sum_{k\ge1}\frac{\exp(-sk)}{k(1-\exp(-sk))^2}
 \le 3s^{-2}\sum_{k\ge1}k^{-3}<4s^{-2}.
$$
For total degree at most $v$ include the factor $\exp(sv)$ and take $s=v^{-1/3}$. This proves (16).

## 6. Independent variables on the target

Work on the ground (7). We construct a supply of harmonic polynomials killed by $R$. Put
$$
                         Q=y^2+2xz .
$$
For each letter $Y_i$ in $x,y,z,W$, use the positive bracket $[QY_iX_j]$, for every $j$. Contraction by $\partial_{Y_k}\partial_{X_l}$ on this bracket gives $\delta_{ki}\delta_{lj}$ times five for a core letter and times three for a tail letter. This follows from $[Q]=3$ and (7).

The commuting contraction derivations therefore admit a simultaneous polynomial normalization. On points act by their exponentials with parameters equal to the negatives of these coordinates divided by five or three, making all the selected coordinates zero. All exponential series are finite on each generator since the operators decrease $X$ degree. The normalized value of any polynomial is harmonic, agrees with that polynomial on the slice, and depends polynomially on the original coordinates. Write a hat for this operation. As the selected spaces and the translation pairing are equivariant, normalization respects the orthogonal action on the three core letters and the general linear actions on $W,X$. In particular all normalized brackets of $X$ degree at least two are algebraically independent, also over the other free slice coordinates. These claims can be checked after any finite truncation in $X$ degree.

**A frame.** For $j=3,5,7$ take the vector of normalized variables
$$
              A_j(U)=\widehat{[Q^{(j+1)/2}U X_1^j]},
                         \qquad U=x,y,z.
$$
Use the inverse of the form in (7) on the core to pair such a vector of variables with a core slot of another normalized bracket. In coordinates, insert
$$
                A_j(z)x+A_j(y)y+A_j(x)z
$$
in that slot, treating the $A_j$ as polynomial coefficients outside the bracket. These pairings are orthogonally invariant. The three vectors are independent at a general point, since each uses three independent linear coordinates at its own $X$ degree on the slice.

For $X_i$ in $X'$ use the substitution, again with coefficients outside the normalized bracket,
$$
 \widetilde X_i=F X_i-F_iX_1,\qquad
 F_i=\widehat{[Q^2X_1 X_i]},\quad F=\widehat{[Q^2X_1^2]}.            \tag{17}
$$
It is fixed by adding a multiple of $X_1$ to $X_i$ and transforms naturally under $GL(X')$. Here $F$ is nonzero. Each such slot adds two to the total $X$ degree relative to an ordinary slot.

**Independent evaluations.** At $X$ degree $n_0\ge11$ take a normalized bracket with $p$ letters in $W$, $r$ letters in $\widetilde X'$ and $n_0-r$ copies of $X_1$. Fill the remaining $n_0+2-p$ positive slots by the three frame vectors in multiplicities $\alpha_3,\alpha_5,\alpha_7$. This gives a copy of $\operatorname{Sym}^p W\otimes\operatorname{Sym}^r X'$ of total $X$ degree
$$
                     n_0+2r+3\alpha_3+5\alpha_5+7\alpha_7 .          \tag{18}
$$
It is killed by $R$ and all $X_1\partial_{X_i}$ for $i>1$.

Every coordinate of every such copy, using distinct choices of $(n_0,p,r,\alpha)$, is algebraically independent over the fraction field of the free slice variables through $X$ degree ten, including $G$. Indeed over that field the frame and (17) are invertible changes of basis. On each higher bracket space their symmetric powers are invertible. This is why the evaluations use normalized brackets first and insert polynomial coefficients afterwards.

**Encoding the colored factors.** For each pair $p,r$ with $p+r>0$, list the source specifications in increasing $j$ and match them in order to distinct choices
$$
                n_0=p+r+11+i,\qquad i\ge0,\qquad
                      |\alpha|=n_0+2-p .
$$
At level $i$ there are $\binom{r+15+i}{2}$ choices. By degree $j$ the source needs at most $(j+1)(j+4)/2$ choices. Through level $I$ there are at least $(I+1)^3/6$ slots, so $i\le3(j+1)^{2/3}$ suffices. Equation (18) is consequently at most
$$
                   112(p+r)+24(j+1)^{2/3}.                           \tag{19}
$$
This defines an injective map of polynomial algebras respecting $GL(W)\times GL(X')$. On a multidegree contributing to $D_*$, the total $X$ degree after substitution is at most
$$
       112u+24u^{1/3}(v+u)^{2/3}<0.053v,                             \tag{20}
$$
by concavity and $u\le10^{-8}v$. In particular we keep the full dimension of each small highest space. In the larger $X$ alphabet the image is already highest. A vector of total $X$ degree $J$ and small type $\tau$ has first weight $J-t$.

**Free scalar choices.** Put $A=\lfloor v^{1/4}/5\rfloor$. Use any subset of the scalar evaluations with $p=r=0$ and $11\le n_0\le A$, each at most once. There are
$$
       N=\sum_{j=11}^A\binom{j+4}{2}
                    =\binom{A+5}{3}-\binom{15}{3}\ge v^{3/4}/1000   \tag{21}
$$
variables for $v\ge10^{48}$. For instance $A\ge0.199v^{1/4}$ suffices. The total degree even of the full product is at most $10A^4$, since each level has at most $j^2$ variables of degree at most $10j$. Together with (20), any resulting product has $X$ degree $J\le v/10$. Its weight for the difference of $x,z$ degrees is zero. By (10) its order under $L$, the largest power with nonzero result, is at most $3J$.

We now have $2^N D_*$ independent vectors with prescribed small types, separated by multidegrees in the high bracket coordinates. Their remaining degrees vary. We next make the degrees agree without identifying any two vectors.

## 7. Reaching the required weight and degree

We will use (9) on target data of the form (6) with $h$ replaced by $h'$ and $\theta$ by $(v'-t,\tau)$, where
$$
     h'\ge v-6-u,\quad v-3\le v'\le v,\quad 0\le m\le2v.
$$
Here $m$ refers to the new difference of the second and third deficits. The values of $P,g$ can vary subject to (6). We claim
$$
                           K_2\ge 2^N D_* .                          \tag{22}
$$

Use the following nonzero polynomials, all harmonic, killed by $R$, and supported on $x,y,z,X_1$ with no $W$ letters. The last column bounds the order under $L$.
$$
 \begin{array}{c|rrr}
       & X\text{ degree} &\text{weight}& L\text{ order}\\ \hline
      [x^3X_1]                         &1&3&0\\
      A_3(x)                           &3&1&9\\
      \det(A_3,A_5,A_7)                &15&0&45\\
      \widehat{[Q^3X_1^4]}             &4&0&12\\
      P_{10}                           &10&0&6
 \end{array}                                                        \tag{23}
$$
The first is harmonic because $[x^2]=0$. For the middle three lines use the frame construction and (10). The determinant is nonzero by independence of the frame, and $R$ acts on its three coordinates with trace zero. All entries of (23) use only free slice variables through degree ten, including the determinant of total degree fifteen.

For the last line apply (9) at target data
$$
              n=4,\qquad (P,g,h)=(6,6,6),\qquad \theta=(10).
$$
The original multiplicity is $[s_{(16)}]h_4[h_4]=1$. A highest polynomial here cannot be divisible by $\Delta_2$, since division would give a highest harmonic polynomial of weight $(4,4,6)$, which is not dominant. Its nonzero restriction supplies $P_{10}$ by (9), with $L^7P_{10}=0$. A single dummy $W$ letter suffices for this calculation. The same polynomial works for any number of $W$ letters since starting without them the operator uses only $w$ and $G_{11}$.

For each multidegree and subset in Section 6 write $m=3a_0+b_0$ with $0\le b_0\le2$. Use powers $a_0,b_0$ of the first two lines of (23), then zero or one determinant to leave an even $X$ degree to fill. This remaining degree is at least
$$
                    v-3-v/10-2v/3-6-15>16 .
$$
Write it as $4i+10j$, with $0\le i\le4$ and $j\ge0$, by choosing $i$ modulo five. Use the last two factors with these powers. We obtain the required $X$ degree $v'$ and weight $m$. The order under a derivation is subadditive on products, so the final $L$ order is bounded by
$$
       3J+18+45+48+6v/10\le0.9v+111<h'-\beta_1+1 .                  \tag{24}
$$
This suffices for (9), since being killed by $R$ suffices for every $e\ge0$.

Every multiplier is nonzero in the low degree coefficient field of Section 6. Within a multidegree and subset the same multiplier is used on a whole basis. Across different multidegrees or subsets the high independent variables separate the spaces, even over this field. Hence the adjusted vectors remain independent, proving (22).

## 8. Returning to the ordinary multiplicities

First prove (3). Since $m\ge2$, Section 2 gives $T-T_-=K_2$ for the original data. If $m\le2v$ use (22) directly. For $q=1$ the source difference is nonnegative by multiplication by $[x]^2$. For $q=2$ the same conclusion follows by multiplication by two empty brackets. Therefore
$$
    0\le S-S_-\le S\le\exp(5v^{2/3})D_*,\qquad T-T_-\ge 2^N D_* .
$$
By (21) and $v^{1/12}\ge10^4$ we have
$$
              N\log 2-5v^{2/3}\ge v^{3/4}/10000.                  \tag{25}
$$
If $m>2v$ the first source difference is zero by (13), (14) since $g=h+m$ and $h\ge v-2-u$. For $q=2$ the smaller bracket count $c-4$ already exceeds $v$. At that count all solutions have stabilized. Indeed there are at most $v$ nonempty brackets in any term. Every larger homogeneous polynomial at these weights is divisible by the appropriate power of the empty bracket, and division preserves all the equations. This proves Theorem 2.

For (2) we want a lower bound on the full target even at $m=0$ where the tie correction might be present. We use multiplication in the original harmonic polynomial algebra, which is an integral domain. All the operators imposing harmonicity and highest weight are derivations.

Put $k=\lfloor m/2\rfloor$ and subtract $2k$ from $c,g$ in the positive label, reserving $\Delta_2^k$ to restore these degrees. The new second part is $h+(m\bmod 2)$. Reduce the first part further by $2\lfloor e/2\rfloor$, reserving the corresponding power of $[x^2]$. The first part now exceeds the second by zero or one. In the latter case reserve also one highest harmonic polynomial of types
$$
                    (5,4,4),\qquad (3),\qquad D=2,\quad n=5 .
$$
Its existence is the small identity $[s_{(9,6,2,2,1)}]h_5[h_4]=1$. Subtract a full column in the site description. This replaces the permutation invariants by the sign type and gives the coefficient of $(8,5,1,1)$ in the fifth exterior power of the cubic forms. In four letters there are twenty cubic monomials. Count the $\binom{20}{5}$ subsets by their total exponent lists. The Weyl sum reads the counts at $(8,5,1,1)+(\pi(i)-i)_{i=1}^4$ for $\pi\in S_4$. The [subset calculation](https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/commuting-raises/witness.py) gives seven for even permutations and six for odd, also checked by direct and mixed extraction at the original label.

Writing $\epsilon=e\bmod2$, the residual data are
$$
 \begin{aligned}
  h'&=h-4\epsilon,             & v'&=v-3\epsilon,\\
  P'=g'&=h'+(m\bmod2),         & n'&=b-2k-\lfloor e/2\rfloor-5\epsilon .
 \end{aligned}
$$
The small tails $\beta,\tau$ are unchanged. All lists remain partitions. In fact $h'\ge v-u-6$ and $v'\ge v-3$, so their leading entries dominate the tails. From the size identity,
$$
         n'\ge(3h'-v')/2\ge v-3u/2-9>6+u .
$$
Thus the second restriction rule of Section 2 applies, with no tie correction. The full residual dimension equals its $K_2$, bounded below by (22). Multiplying back the reserved factors injects this space into the original target. Together with (16) and (25) this proves Theorem 1.

## 9. An example with linearly many exceptional rows

Let $v\ge10^{48}$, put $k=2\lfloor v/(2\cdot10^9)\rfloor$, and choose
$$
    a=2v-k,\quad b=a+1,\quad c=a+2,\quad e=2,\qquad
                  \sigma=\theta=(v-k,1^k).
$$
The positive target label is $(c,c-2,\sigma)$ and the negative label is $\theta$. Reconstruct $\lambda$ at width $c$ and remove the final padding zero. These data fit since there are $4+2k$ exceptional entries in the padded target. Here $u=2k$ and $m=v$, so both theorems apply.

Even the source increment is positive. In the chart of (13) put $U=(x,W_1,\ldots,W_k)$ and form
$$
               M_{ij}=[x U_i X_j],\qquad 1\le i,j\le k+1 .
$$
Its entries are independent. The determinant times $M_{11}^{v-k-1}$ has $x$ degree $2v-k=g$ and highest types $(1^k),(v-k,1^k)$ on $W,X$. Replacing a $W_i$ by $x$ repeats the first row. The equations involving a $z$ derivative vanish, and every contraction takes an entry to zero because $[x]=[W_i]=0$. This is a nonzero vector of $J_g$. By (14) the gain is at least one. Consequently both (2) and (3) give strict comparisons.

The proof allows many small rows because it preserves the entire highest spaces of their letters. The expense that remains in (20) comes from converting the colored brackets into independent target coordinates. Controlling this expense for arbitrary tail mass and extending the method outside the three gaps are open problems.
