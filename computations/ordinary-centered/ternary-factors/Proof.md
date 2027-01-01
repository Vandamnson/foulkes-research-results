# Ternary forms after several linear factors

Research draft, 1 January 2027, developed with OpenAI Codex. Independent review and formal verification are pending.

Work over the complex numbers in dimension at most three. Put $b=a+d\ge a\ge n\ge3$, $q=d+n$. A degree-$a$ equation on degree-$b$ forms is determined by its values on forms having $q$ linear factors if either
$$
                   n=3
          \quad\text{or}\quad
                   b\ge(n+1)^2-3 .
$$
At the square the number of factors tested may grow on the scale $\sqrt a$. [Section 5](#5-propagation-beyond-three-rows) allows additional rows. The [first extension](Several.md) and [second extension](Many.md) give bounds that also apply at the square. These are results on partial products. The full ordinary conjecture remains open.

We may use dimension three, pulling an equation back along a linear surjection in smaller dimensions. Write $[x,y,z]$ for the determinant.

## 1. A polynomial test at several directions

Take integers $p\ge3$, $c\ge2$, $h\ge1$, $p-2>h$, and put
$$
                  b=c+p-2,\qquad r=c+h,\qquad m=r+1 .
$$
Let $G(x;y_1,\ldots,y_p)$ have degree $b$ in $x$ and $r$ in each $y_i$, and be symmetric in the $y_i$. Write $D_i=y_i\cdot\partial_x$. Suppose
$$
                     \prod_{j\ne i}D_j G=0
                         \qquad(1\le i\le p).
   \tag{1}
$$
We prove $G=0$ under either hypothesis
$$
       m\ge3h+2,
         \qquad\text{or}\qquad
       c\ge4\text{ and }p-2\ge (h+1)^2 .
   \tag{2}
$$

For distinct $i,j$ put
$$
              H_{ij}=\prod_{\ell\ne i,j} D_\ell G .
$$
It is killed by $D_i,D_j$ by (1). Over the fraction field in the $y$'s, annihilation by these two independent directional derivatives means
$$
             H_{ij}=[x,y_i,y_j]^c N_{ij}.
   \tag{3}
$$
The determinant polynomial in $x$ is primitive over the coefficient ring, since its three coefficients are the $2$ by $2$ minors of two generic columns, with gcd one. Thus $N_{ij}$ is polynomial in the $y$'s by Gauss's lemma. Its degrees at $i,j$ are $h,h$, with degree $m$ at the other marks.

If $y_i+y_j+y_\ell=0$, then $H_{ij}+H_{j\ell}+H_{\ell i}=0$ by linearity in the remaining derivative after performing those outside the triple. The determinants in (3) agree in cyclic order under this substitution, so
$$
         N_{ij}+N_{j\ell}+N_{\ell i}=0
            \quad\text{whenever }y_i+y_j+y_\ell=0.
  \tag{4}
$$
Keep the other marks arbitrary. On any fixed two-dimensional vector plane write $[v,w]$ for a nonzero alternating form. For the three marks in that plane the quantities
$$
                F_{ij}=[y_i,y_j]^{m-h}N_{ij}
$$
are alternating under interchange of $i,j$, since $m-h=c+1$. They have equal degree $m$ in every mark. Thus
$$
                       F_{ij}+F_{j\ell}+F_{\ell i}=0
  \tag{5}
$$
identically on the plane. This follows first for triples summing to zero, then by rescaling a generic triple to sum to zero.

## 2. Large residual degree

Assume $m\ge3h+2$. Restrict the three marks to any plane and substitute $y_i=sv$, $y_j=tw$, $y_\ell=-sv-tw$ in (4). The second term is divisible by $s^m$ and the third by $t^m$. After dividing the first term by $s^ht^h$ the remaining polynomial
$$
                         N_{ij}(v,w;-sv-tw)
$$
has zero coefficients whenever both exponents in $s,t$ exceed $h$. Indeed they sum to $m$, so before division both exponents were then strictly below $m$. Recovering the free variable $y_\ell$ in this plane by linear combinations of generic $v,w$, we get
$$
     (v\cdot\partial_{y_\ell})^{h+1}
       (w\cdot\partial_{y_\ell})^{h+1} N_{ij}(v,w;y_\ell)=0.
$$
Both transfers are injective. The first has donor degree $m$ and receiver degree $h$, and the second has donor degree $m-h-1\ge2h+1$ and receiver degree $h$. A power of a transfer is injective up to the donor-minus-receiver degree by the two-variable $\mathfrak{sl}_2$ strings.

Thus $N_{ij}$ vanishes whenever $y_i,y_j,y_\ell$ belong to a plane. The determinant $[y_i,y_j,y_\ell]$ divides $N_{ij}$, since this is the irreducible hypersurface of three dependent columns. Taking all $\ell$ gives $p-2$ distinct relatively prime factors.

Their product has degree $p-2>h$ at $i$, forcing $N_{ij}=0$.

## 3. Many marked points

Assume now $c\ge4$ and $p-2\ge(h+1)^2$. If the $N_{ij}$ are nonzero, let $t$ be their common diagonal order in $y_i,y_j$, i.e. the least exponent in the expansion
$$
      N_{ij}(v,v+\epsilon w;\text{others})
          =\epsilon^t T(v,w;\text{others})+O(\epsilon^{t+1})
$$
with $T$ nonzero. By symmetry this $t$ is the same for every pair. It is at most $h$. The polynomial $T$ has degree $2h-t$ in $v$ and $t$ in $w$.

On a plane choose a basis $z,w$ and use coordinates $y_i=z+Xw,\ y_j=z+Yw,\ y_\ell=z$. Normalize the alternating form by $[z,w]=1$. Then $F_{ij}$ is divisible by $(Y-X)^L$, where $L=m-h+t\ge5$. By (5), $F_{ij}$ also belongs to $(X^L,Y^L)$. Write $F_{ij}=(Y-X)^L U(X,Y)$. The constant and linear terms of $U$ are zero. Indeed a constant would give a mixed term of total degree $L$. For $U_1=\alpha X+\beta Y$, the coefficients of $XY^L$ and $X^L Y$ are unconstrained, but $X^2Y^{L-1}$ and $X^3Y^{L-2}$ are forbidden. They force $\alpha=\beta=0$ since the ratios of consecutive binomial coefficients differ.

On setting $Y=X$ in $U$ we obtain $T(z+Xw,w;\text{others})$. Hence for each $\ell$ outside the pair and any $w$ independent of $y_\ell$, the polynomial in $v$ given by $T(v,w;\text{others})$ vanishes at $v=y_\ell$ together with its derivative in the **fixed direction** $w$. This works with all the other marks free, by choosing the plane separately for each $\ell$.

For clarity, a polynomial of degree at most $2h$ on an affine plane is zero if it and its derivative in one fixed nonzero direction vanish at $(h+1)^2$ generic points. To see this choose $2h+1$ distinct lines parallel to that direction. On line $j=0,\ldots,2h$ take $\lceil(2h-j+1)/2\rceil$ distinct points. These counts sum to $(h+1)^2$. The polynomial restricts to zero on the first line by the total root multiplicity. Divide by the equation of that line, preserving both vanishings on the others. Continue, using the decreasing degrees. This proves full rank at one choice of points and therefore at generic points.

Apply this in the affine chart of a linear functional taking value zero at $w$, normalizing each $y_\ell$ to have value one. The tests just proved force $T=0$ for generic marks at that fixed $w$. Since $w\ne0$ was arbitrary this contradicts the definition of $t$.

Under either condition in (2) all $H_{ij}$ therefore vanish. The products of $p-2$ of the $p$ generic directions form a basis of the symmetric power of degree $p-2$ of a three-dimensional space. Indeed evaluation at a covector annihilating precisely the two omitted directions separates that product from all the others, and there are $\binom p2$ products. Hence every derivative of order $p-2$ in $x$ kills $G$, giving $G=0$.

## 4. Successively freeing arguments

Use the polarization $\widetilde P$ of the given equation. Put $h=n-2$ and set $r_*=n+2$, except that $r_*=4$ when $n=3$. At $a\le r_*$ use the canonical injectivity at the end of this section directly. Assume $a>r_*$. We prove for $0\le s\le a-r_*$ that
$$
 \widetilde P\big(x_1^b,\ldots,x_s^b,
                 (y_1\cdots y_{q+s}R)^{a-s}\big)=0
$$
for arbitrary arguments, where the final exponent denotes repetitions. At $s=0$ this is the assumption. For the induction step fix the first $s-1$ arguments and $R$ and use Section 1 with $x=x_s$, $p=q+s$, $r=a-s$, $c=r-h$. The required equation (1) follows from the preceding step. Indeed after the indicated $p-1$ derivatives the new argument is divisible by every $y_j$ except the omitted one. So are all the repeated arguments, and the preceding identity polarizes in their common residual form.

Here $p-2=h+d+s>h$. If $n=3$, then $m=r+1\ge5=3h+2$. Otherwise $c\ge4$. If $m<3h+2$ then $r\le3h$, so
$$
                p-2=b+h-r\ \ge b-2h\ \ge(h+1)^2 .
$$
Thus (2) always applies.

At the last stage take $R$ fully split as well. The remaining polynomial has degree $\min(a,r_*)$ on degree-$b$ forms and vanishes on every fully split form. For $n\ge4$, [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1) applies since $b\ge(n+1)^2-3$. For $n=3$ the needed canonical injectivity through order four, including the square $(4,4)$ and propagation, is also recorded in [the proof of that theorem](https://hexagonmath.org/pdf/2612.00293v2#page=10). Thus all polarizations vanish since pure powers span, and $P=0$.

## 5. Propagation beyond three rows

Set $B(3)=3$ and $B(n)=(n+1)^2-3$ for $n\ge4$. Let $\lambda$ partition $ab$ and put $t=\sum_{i>3}\lambda_i$. Then the same $q=d+n$ factors suffice on type $\lambda$ in arbitrary dimension whenever
$$
                       d\ge t,\qquad b-t\ge B(n).
   \tag{6}
$$
This step adapts [Liu, Proposition 6.2](https://hexagonmath.org/pdf/2612.05491v1#page=19), which uses cubic divisibility and moves the remaining factors to a plane in the canonical problem. We use a space of dimension three containing the direction of differentiation as well as two factors. The base form here can include an arbitrary residual factor.

**Proof.** Induct on $t$, simultaneously for all parameters. Section 4 gives the base. At $a\le n+2$ (at $a\le4$ if $n=3$) use the same canonical endpoint as there, now in arbitrary dimension. Otherwise suppose a nonzero highest vector $P$ belongs to the kernel. Split the space of linear factors as $U\oplus Z$, with $U$ the first three coordinates. The polynomial has total transverse degree $t$, meaning weight $t$ under scaling $Z$. For arbitrary $u\in U$, $z\in Z$ and degree-$(b-1)$ form $G$,
$$
                         P((u+z)G)=P(uG).
  \tag{7}
$$
Indeed each coefficient of a monomial of positive degree $j$ in $z$ in the left hand side, with the multiplier variables extracted, vanishes when $G$ has $q-1$ factors. Its degree in $G$ is $a$ and its transverse weight is $t-j$. Its isotypic projections stay in this kernel, and their tails beyond row three are at most $t-j$ by column strictness. The induction hypothesis applies with $d-1$ and $b-1$, proving (7).

Fix $p=q+1$ and $A=y_1\cdots y_p R$, where $R$ has degree $b-p$. For $I\subset[p]$ use
$$
     J_I(x)=dP_A\left(x^{b-p+|I|}\prod_{j\notin I} y_j\right).
$$
For $|I|\le1$ this is zero by varying the residual form while retaining $q$ factors. For any $I$, (7) differentiated in $G$ shows that $J_I$ is independent of the $Z$-components of the factors outside $I$.

Suppose the assertion is proved for smaller subsets and fix a set $J$ of size $l-2$, $2\le l\le p$. Keep the labels in $J$ fixed. For the $p'=p-l+2$ remaining labels, place all their vectors and $x$ in any common three-space projecting isomorphically onto $U$. On this space take
$$
                            G(x)=dP_A(x^b).
$$
The derivatives of order $p'-1$ omitting one remaining label are zero by the assertion for smaller subsets. The derivatives of order $p'-2$ omitting $i,j$ are nonzero constants times $J_{J\cup\{i,j\}}$. The polynomial $G$ has degree $a-1$ in each of these remaining labels.

Put $c=b-p'+2$ and $h'=a-1-c$. If $h'<0$, formula (3) alone gives zero for every such derivative. For $h'=0$, (3) and the triple identity (4) give the same conclusion, as is also clear from the proof of Section 2, which allows $h'=0$. In applying (4) one needs $p'\ge3$. If $p'=2$ then $c=b$ and $h'<0$.

Otherwise $1\le h'=n-l\le n-2$ and $p'-2=d+h'+1>h'$. If $n=3$, then $a\ge5\ge3h'+2$. If $n\ge4$ then $c\ge4$. Whenever $a<3h'+2$, we have $c\le2h'$ and $p'-2=b-c\ge(h'+1)^2$. Thus Sections 1–3 give $J_{J\cup\{i,j\}}=0$.

For generic $x,y_i,y_j$ their projections to $U$ are independent. Take their three-space and move all the other labels outside $J$ into it without changing their projections. The tested value does not change by the independence just proved, so it is zero in full generality by density. This proves the induction over subsets.

The last subset gives $dP_A=0$ by spanning with pure powers for every form having $q+1$ linear factors. A nonzero partial derivative in a coefficient involving $Z$ exists since $t>0$. Its degree is $a-1$, with gap $d+1$ and transverse degree at most $t-1$. It vanishes on forms with $(d+1)+n$ linear factors. The induction hypothesis applies to every constituent, yielding a contradiction.
