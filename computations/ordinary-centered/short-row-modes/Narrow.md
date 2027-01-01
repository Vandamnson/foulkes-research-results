# Keeping the short types over the ground algebra

Assume the hypotheses and notation of [the main proof](Proof.md), with $N(s,d)=a^{o(1)}$, and restrict to $S>0$. This argument allows an arbitrary number of small parts subject to $H=a^{o(1)}$. We will keep a whole space of short highest vectors independent over the polynomial ring on ground atoms.

## 1. Choosing two cuts

Put $A=\log a$. Since $s\ge d$ and $N(s,d)\ge(s/d)^d,\ N(d,d)\ge2^{d-1}$, we have
$$
                      d(1+\log(s/d))=o(A).                         \tag{1}
$$
There are $\varepsilon=\varepsilon(a)\to0$ and $x\in[0.55A,0.65A]$ with
$$
       \sum_{\substack{d\le i\le s\\|\log\beta_i-x|\le y}}\frac1i
                        \le \frac{\varepsilon y}{d}
                                \qquad(y>0).                        \tag{2}
$$
Indeed the measure with these masses at $\log\beta_i$ has total $V\le 1+\log(s/d)$. Take $\varepsilon=(d V/A)^{1/2}$. If every point of the interval violated the bound, cover it by open violating intervals, enlarging radii slightly if necessary. In a finite subcover select disjoint intervals greedily in order of decreasing length. Their triples cover the whole interval and their lengths sum to at most $2d V/\varepsilon=o(A)$, a contradiction.

Take $B=e^x$, $h=\#\{i:\beta_i>B\}$, and $\theta=\beta_{>h}$. We have $d\le h\le s$ and no part equals $B$. We will use
$$
 \begin{aligned}
       \beta_i&\ge B\exp\left(\frac{d(h-i+1)}{\varepsilon h}\right)
                                   &&(d\le i\le h),\\
       |\theta|&\le 4\varepsilon h B/d,\qquad
       \beta_h-\theta_1\ge a^{0.54}.                               \tag{3}
 \end{aligned}
$$
The first estimate follows from the mass at indices $i,\ldots,h$, the last from $e^u-1\ge u$ and $h=a^{o(1)}$. For the middle estimate, among $h<i\le s$ there are at most $(h+1)(e^{\varepsilon y/d}-1)$ entries at least $B e^{-y}$, by the integral lower bound on the harmonic sum. Integrating against $B e^{-y}\,dy$ gives $(h+1)B\varepsilon/(d-\varepsilon)$. The remaining at most $H$ entries below $a^{0.4}$ cost $o(\varepsilon hB/d)$, since $\varepsilon\ge A^{-1/2}$.

Put $R=100(h+d)$, $F=R^{150}$. Within $[FB,2FB]$ choose a largest interval free of parts in its interior, and take $t$ to be the number above its midpoint. Then
$$
    d\le t\le h,\qquad \beta_t\ge FB,\qquad
    \beta_t-\beta_{t+1}\ge FB/(h+1),\qquad
    \log(h/t)=o((\log h)/d).                                         \tag{4}
$$
The last assertion follows from $\sum_{i=t+1}^h1/i\le \varepsilon\log(2F)/d$ by (2), and $\log(h/t)\le(1+1/t)\sum_{i=t+1}^h1/i$. The lower bound $t\ge d$ uses $\beta_d\ge a^{1-o(1)}$.

Split the target core $K=I\oplus J$ into these $t$ leading letters and $q=h-t$ intermediate ones. Either $J$ or the remaining alphabet $Z$ can be empty. We will pay all costs of polynomial normalization on $I$, except for the determinant of $J$ raised to the power $\theta_1$. The separation of $\beta_h$ from $\theta_1$ in (3) is used at this precision.

## 2. Normalization and its cost

Use the target polynomial ring $\operatorname{Sym} E_d$ on $K\oplus Z,Y$ from [Section 2](Proof.md#2-the-two-symmetric-algebras). Write $x_i,z_l,y_j$ for the letters. Work on the dual of the generators, with ground point $G\in(\operatorname{Sym}^dK)^*$. One can truncate to modes with $u+v\le|\theta|+M+2$. This space is stable under all the operations below. As in [the short-row construction](Tail.md#5-clearing-the-equations-at-polynomial-cost), apply to a point the substitutions given by exponentials on generators. Use the operators
$$
       x_i\partial_{z_l},\qquad
       \partial_{x_i}\partial_{y_j},\qquad
       \partial_{z_l}\partial_{y_j}
$$
denoted by $A_{il},B_{ij},C_{lj}$, along with the operations $x_i\partial_{x_m}$ for $i\le t<m\le h$, denoted by $U$. The $U$ group normalizes the group of the first three families. Inside that group the only nonzero brackets up to reversal are $[B_{ij},A_{ml}]=\delta_{im} C_{lj}$. Thus the order $U,B,C,A$ suffices to express all their products, with arbitrary simultaneous parameters in each family.

Choose $h$ distinct monomials $p_i$ of degree $d-1$ on $I$, using $p_i=x_i^{d-1}$ for $i\le t$. This is possible by (4), since $t=h^{1-o(1)}$ and $d\to\infty$. Let
$$
          P=(G(p_i x_m))_{i,m\le h},\qquad
          D=\det P,\qquad D_0=\det P_{[t],[t]},\qquad L=G(x_1^d).
$$
Here $[t]$ is the first $t$ indices. All three denominators are nonzero on a common open set. On $I$ take the functional which is one on pure powers and zero elsewhere. The first $t$ columns then have an identity in the first $t$ rows and zeros below. The other columns can be specified arbitrarily, since the products $p_i x_m$ for $m>t$ are distinct monomials with a $J$ letter.

Normalize a point on this open set by the following successive operations.

1. Use $U$ to set $G(p_i x_m)=0$ for $i\le t<m$. The translation matrix is the leading $t$-square submatrix of $P$. This is column elimination, preserving $D,D_0,L$.
2. For each $j$ use the $B$ operations to set the coordinates $x_1^d x_m y_j$ to zero for every $m\le h$. The translation matrix has entries
$$
                   L\delta_{mi}+d\,\delta_{i1}G(x_1^{d-1}x_m).
$$
Its determinant is $(d+1)L^h$. Here and below evaluate the displayed expressions at the point reached so far.
3. For every $l,j$ use $C_{lj}$ to set $x_1^d z_l y_j$ to zero, with translation coefficient $L$.
4. For every $l$ use $A$ to set all $p_i z_l$ to zero. The translation matrix is $P$. This preserves step 3 because all the $x_1^d x_m y_j$ coordinates already vanish.

The effective parameters are unique in the indicated order. Later actions preserve the preceding zeros, so normalization is constant on each orbit. The open set is invariant, and the procedure is equivariant under $\operatorname{GL}(J),\operatorname{GL}(Z),\operatorname{GL}(Y)$ since all zero subspaces are stable. At a fixed generic ground point the remaining nonground coordinates are free. In fact after the invertible step 1 on the other coordinates, one can start with any nonground values on the indicated slice.

In particular the free nonground variables are all the modes with the following core monomials removed,
$$
 \begin{array}{c|c}
  (u,v)&\text{removed core monomials}\\ \hline
   (1,0)&p_1,\ldots,p_h\\
   (0,1)&x_1^d x_m,\quad m\le h\\
   (1,1)&x_1^d .
 \end{array}                                                       \tag{5}
$$
Let $f$ be a polynomial in these free variables, homogeneous in site count and highest of types $(\theta,\alpha)$ on $Z,Y$. Its site count is at most $W=|\theta|+M$ because every free variable has $u+v>0$. Its pullback by normalization is invariant under $U,A,B,C$. We claim one can clear denominators by multiplying by
$$
               D^{\theta_1}(D_0 L)^{R^{10}(1+W)}.                 \tag{6}
$$
The price on $J$ is precisely the factor $\det(J)^{\theta_1}$ in the character. The other two polynomials involve only $I$ letters.

To see the exponent on $D$, view $f$ before the last substitution as a tensor polynomial in the $Z$ positions. A highest tensor of type $\theta$ is a sum of tensors alternating within each column of $\theta$, by the column construction of a Schur module and permutations of positions. One may first embed the symmetric site factors and the symmetric letters in tensor powers, carry out the substitutions there and then symmetrize. On the letters the last substitution fixes $K$ and sends $Z$ to $Z$ plus a linear combination of $K$ with coefficient matrix $-P^{-1}V$, where $V$ is the array of coordinates $p_i z_l$ before this step. Each alternating column therefore uses minors of this matrix, with minors of order zero allowed. By Cauchy–Binet and complementary minors of the inverse, each minor has denominator at most one $D$. There are $\theta_1$ columns. This argument applies before substituting any rational expressions for $P,V$.

For clarity about the other powers, after $U$ every coordinate of total letter degree $e$ has denominator dividing $D_0^e$. Throughout this calculation treat the entries after $U$ as new variables until the end. The $B$ parameters have denominator $L^h$, with numerators of degree $h$ in these variables by Cramer's rule, up to nonzero constants. The $C$ parameters have denominator $L^{h+1}$ and numerators of degree $h+1$, since their selected coordinates have only one $Y$ letter. The two substitutions together use at most $M$ such parameters on any term, since they each consume a $Y$ letter. In the $A$ calculation neither $P$ nor $V$ changed during $B,C$, as they involve no $Y$. Thus multiplying by $D^{\theta_1} L^{(h+1)M}$ leaves a polynomial in the coordinates after $U$, homogeneous of degree at most $W+h\theta_1+(h+1)M$. In its terms the total number of $Y$ letters remains $M$, by equivariance. Consequently the sum of the letter degrees is at most $d(W+h\theta_1+(h+1)M)+2M$, which bounds the required power of $D_0$. Since $L$ and $D$ are unchanged by $U$, (6) suffices.

All factors of (6) are invariant under $U,A,B,C$. The resulting polynomials have total core degree at most $R^{16}B$ by (3), $M=a^{o(1)}$, and the site degree of (6). A linearly independent collection of $f$'s remains independent over the field of ground variables, by freedom of the normalized nonground coordinates at each generic ground point. In particular multiplication gives an injection of the tensor product of their span with the full ground polynomial ring. This will allow us to use tensor product multiplicities.

## 3. A supply of free modes with controlled intermediate weights

Write $D_*$ for the dimension of the space of highest vectors of type $(\theta,\alpha)$ for $Z,Y$ in the polynomial ring on the source nonground modes, ignoring the core weights and site count. This space is finite since each nonground variable uses a $Z$ or $Y$ letter. Expanding in the ground variables gives
$$
                      S\le (a+1)^{N(h-g,k)}D_* .                    \tag{7}
$$
Indeed each ground variable can occur with exponent at most $a$, and the short highest conditions hold separately on every coefficient.

For each $(u,v)$ occurring on the source side there are $N(h-g,k+v-u)$ copies. We choose at least this many free target copies in (5), keeping $Z,Y$ unchanged. When $v>0$ use any free copies. There are enough by the dimension argument in [Section 4 of the tail construction](Tail.md#4-recovering-the-short-types-with-few-modes). The number removed there and here is the same. The total core degree from all these $v>0$ sites is at most $(d+1)M$.

When $v=0$ write $l=d-u$, so $g\le l\le d-1$. The full target has a surplus since
$$
             N(h-g,l-g)\le N(h,l-1)
                      =N(h,l)\frac{l}{h+l-1}.                      \tag{8}
$$
We will avoid the last $m$ letters of $J$ in these modes. Choose $m$ as follows.

* For $h\ge d^2$, take $m=q$. In fact $N(t,l)/N(h,l)\ge(t/h)^l\ge h^{-o(1)}$ by (4), whereas $l/(h+l-1)\le h^{-1/2}$.
* For $h<d^2$, put
$$
           m=\min\left(q,\left\lfloor
                        \frac{h}{20d}\log(1+h/d)\right\rfloor\right).
$$
Here $m/h=o(1)$. We have
$$
           \frac{N(h-m,l)}{N(h,l)}
                 \ge (1-m/h)^l\ge(1+h/d)^{-1/10}.
$$
Among the core monomials on these $h-m$ letters retain just those of degree at most $20qd/h$ in the $q-m$ allowed letters of $J$. This discards at most a tenth by the mean $l(q-m)/(h-m)$, with no discard when $q=0$. The retained fraction $0.9(1+h/d)^{-1/10}$ exceeds $d/(h+d-1)$ by a factor bounded away from one, uniformly for $h\ge d$ and $d$ large.

In either case the removal of the $h$ pivots if $u=1$ still leaves the required count, because then $l=d-1$ and $N(h,l)$ grows faster than every fixed power of $h$. This last growth follows for each fixed $j$ from $l\ge j$ eventually and $N(h,j)\ge h^j/j!$.

We now have an embedding of the source polynomial ring on nonground modes into the free target ring, equivariant under $\operatorname{GL}(Z)\times\operatorname{GL}(Y)$. Keep a homogeneous site count carrying dimension at least $D_* /(W+1)$ in the transferred space. Take its span under $\operatorname{GL}(J)$ in the free ring. Every type $\xi$ in this span obeys
$$
       \xi_i\le (d+1)M+
           \begin{cases}
                20 q d |\theta|/(h i),&1\le i\le q-m,\\
                0,&q-m<i\le q.
           \end{cases}                                             \tag{9}
$$
Indeed before taking the span, the $v=0$ factors in every term use only $q-m$ letters of $J$, with total degree there at most $20 q d|\theta|/h$. Their full types have length at most $q-m$ by dominance, and the $i$-th part is bounded by the total degree divided by $i$. The $v>0$ factors are on disjoint generators and can increase any part by at most their total degree by the Littlewood–Richardson rule. This use of the span requires (5) to be $\operatorname{GL}(J)$-stable, which holds by the pivot choices.

There are at most $\exp(O(h\log a))$ types, of dimension at most $\exp(O(h^2\log a))$ by the Weyl dimension formula. Thus a single $\xi$ occurs with multiplicity at least
$$
                         D_*\exp(-O(h^2\log a)).
$$
For $q=0$ simply take the empty type. Apply the normalized pullback and (6) to all these copies. They remain independent over the ground algebra and their $J$ type becomes
$$
                               \zeta=(\theta_1^q)+\xi .
$$

For each intermediate index we claim
$$
                              \beta_{t+i}-\zeta_i\ge a^{0.53}.      \tag{10}
$$
For $i>q-m$ this follows from (3) and $M+d=a^{o(1)}$. For $i\le q-m$ we are in the second choice of $m$, with the floor strictly below $q$. Put $z=q-i+1,\ w=zd/h$. Then $w>\log(1+h/d)/20$, and
$$
         \log(q/i)\le\log z=\log(h/d)+\log w\le21 w .
$$
Using (3) and (9),
$$
       \beta_{t+i}\ge B e^{w/\varepsilon},\qquad
       \zeta_i\le B+80\varepsilon B e^{21w}+(d+1)M .
$$
Since $w\ge(\log 2)/20$ and $\varepsilon\to0$, the second bound is $o(\beta_{t+i})$ uniformly. This proves (10).

## 4. The product and the final correction

Let $\beta_J=(\beta_{t+1},\ldots,\beta_h)$. For the skew shape $\beta_J/\zeta$ let $\eta$ be its sorted row lengths. Then
$$
                       c^{\beta_J}_{\eta,\zeta}>0,
$$
by the sorted-row construction in [the tail argument](Tail.md#3-filling-rows-of-width-at-least-two). Take $\eta$ empty at $q=0$. Define a partition $\gamma$ on $h$ rows by taking
$$
      \gamma_i=\beta_i-Q\quad(i\le t),\qquad
      \gamma_{>t}=\eta,\qquad Q=\lfloor R^{60}B\rfloor ,
$$
and increasing the first part by a residue between zero and $d-1$ to make $d\mid|\gamma|$. By (4), $\gamma_t\ge\beta_{t+1}$ if $q>0$. By (10) every part is at least $a^{0.53}$ eventually. Also $\gamma_1\le2a$.

Use [the ground estimate (3)](Proof.md#3-ground-multiplicities-with-a-prescribed-minimum-row) with $L_*=N(h,d)-h,\ \rho=0.05,\ \tau=0.4$, possible since $N(h,d)\le N(s,d)=a^{o(1)}$. Thus
$$
                 \log m_d(\gamma)
                    \ge 0.4 N(h,d)\log a-O(h^3\log a).             \tag{11}
$$
On the entire highest space counted in (11), take the span under $\operatorname{GL}(J)$. This supplies one full copy of $\eta$ per highest vector of a basis. The vectors are all highest on $I$ with type $\gamma_{\le t}$ and are killed by $U$, since these conditions are stable under $\operatorname{GL}(J)$.

Multiply this space by the normalized space from Section 3. The multiplication is injective on their tensor product by the independence over ground variables. It is equivariant on $J$, so select the highest lines of type $\beta_J$ given by the displayed Littlewood–Richardson coefficient. These products are harmonic, highest on $Z,Y$ of types $\theta,\alpha$, and killed by all cross raisings from $Z$ to $K$ and from $J$ to $I$. We have obtained a space of dimension at least
$$
                         m_d(\gamma)D_*\exp(-O(h^2\log a)).         \tag{12}
$$
Only the leading $I$ conditions remain.

Take the span under $\operatorname{GL}(I)$, which preserves all the conditions just listed. Each type $\sigma$ here contains $\gamma_{\le t}$, with at most $R^{16}B$ additional boxes. Indeed the span lies in the image of multiplication of the two separate spans, the first of type $\gamma_{\le t}$, the second polynomial of total core degree at most $R^{16}B$. This proves the assertion by the Littlewood–Richardson rule. We need no equivariance of the normalization under $\operatorname{GL}(I)$. By the same dimension estimates as before, we can select one $\sigma$ with multiplicity at least (12) times $\exp(-O(h^2\log a))$.

Apply [the evaluation inequality](../symmetric-tensor-evaluation/Proof.md#4-from-generic-evaluation-to-multiplicities) to the first $t$ letters. The module with the fixed remaining highest conditions and cross equations, including harmonicity, is torsion-free over the ground ring on $I$. Each of those equations is a derivation killing that ring, and their joint kernel with the given later weights is stable under $\operatorname{GL}(I)$. The needed increases on the first $t$ rows lie in
$$
                         [Q-R^{16}B-d,\ Q].
$$
Their sum is divisible by $d$ by the total degree condition in (2) of the main proof, since all other labels are already fixed. Thus the degree of the multiplier is at least $Q/(2d)$, and the tensor order after subtracting the least increase from each row is at most $t(R^{16}B+d)$. This is within the evaluation theorem's range since $Q=\lfloor R^{60}B\rfloor$ and the threshold there uses $(16(t+d))^{16}$. The loss is at most another factor $\exp(O(h^2\log a))$.

Finally
$$
         \frac{N(h,d)}{N(h-g,k)}
          \ge \frac{N(h,d)}{N(h-1,d-1)}
          =\frac{(h+d-1)(h+d-2)}{d(h-1)}\ge 4-o(1).
$$
Here $g\ge1,\ k=d-g,\ d\le h$ and $d\to\infty$. Combining (7), (11) and (12) gives
$$
             \log(T/S)\ge (0.15-o(1))N(h,d)\log a ,
$$
since $N(h,d)$ eventually exceeds every fixed power of $h$. This proves the first case of [the proposition](Proof.md#1-result). $\square$
