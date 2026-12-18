# A direct injection near the full rectangle

Local research draft, 15 December 2026. This argument is independent of the limiting integrals. Let $b=a+q$, $q\ge1$, $b$ even, and let $\lambda\vdash ab$ have at most $a$ rows. Put
\[
            M=\sum_{i=1}^a(\lambda_i-b)_+
                         =\sum_{i=1}^a(b-\lambda_i)_+ ,
\]
padding with zeros. Let $e$ be the least even integer at least $q$. Then
\[
           b\ge (3M+1)e
              \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].           \tag{1}
\]
The proof gives an injection of highest vector spaces. The construction does not identify it with the canonical map. For odd $b$, if $M<a-1$, the source is zero.

## 1. The two algebras

Let $\alpha,\beta$ be the positive differences above $b$ and the absolute differences below $b$ in decreasing order. They both have size $M$. Write $X,Y$ for alphabets of lengths $\ell(\alpha),\ell(\beta)$, respectively. For the sign $(-1)^b$ the source is the mixed coefficient at site degree zero on these alphabets by [Mixed](../mixed-center/Mixed.md). In the exterior case there is only one site monomial at deficit zero, so $a$ distinct modes require $M\ge a-1$.

Now assume $b$ even. In the target the site degree relative to base $b$ is $-q$. Interchange the two alphabets. The positive alphabet is now $A\oplus Y$ with $\dim A=q$, the deficit alphabet is $X$ and the positive and deficit labels are $((b^q,\beta),\alpha)$. The site degree is $q$. To justify the interchange, the rational Cauchy proof in Mixed takes the fixed site weight $(a-b)^b$ in the polynomial ring on the two sets of letters with opposite site weights. At weight $-q$ the number of negative letters is $q$ plus the number of positive ones. Reversal of the alphabets gives exactly the asserted formula, since the contraction polynomial is symmetric under reversal. The rectangle label is ordered since $\beta_1\le b$. The lengths sum to at most $b$.

Use [the joint kernel description](../harmonic-products/Algebra.md). Denote by $[f]$ the generator indexed linearly by the one-site polynomial $f$ in the symmetric algebra of the appropriate site space. Thus $[f_1 f_2]$ is a single generator when defined, whereas $[f_1][f_2]$ uses two sites. On the source each generator has the same number of $Y$ and $X$ letters. On the target the $A,Y$ degree minus the $X$ degree equals $q$. All one-site linear operators below act on this symmetric algebra as derivations.

A source highest vector $P$ is homogeneous of site degree $a$ and bidegree $(M,M)$ in $Y,X$, harmonic for every
\[
                         J_{ji}=\partial_{Y_j}\partial_{X_i}.
\]
We seek a target polynomial of site degree $b$ of the same $Y,X$ degrees and highest weights, transforming by $\det^b$ on $A$. In addition to the $J_{ji}$ it must be killed by the following derivations for $u\in A$, $\xi\in A^*$,
\[
             R_j(u)=u\partial_{Y_j},\qquad
                       L_i(\xi)=\partial_\xi\partial_{X_i}.
\]
Here $\partial_\xi$ differentiates the $A$ variables. The first family is raising from $Y$ to the initial $A$ block, and the second supplies the remaining contractions. Their only possibly nonzero brackets are
\[
                        [L_i(\xi),R_j(u)]=\xi(u)J_{ji}.
\]
The $J$ are central in this algebra of operators.

## 2. Ground letters and projections

Write $g$ for the generic linear functional on $\operatorname{Sym}^q A$ with $g(f)=[f]$. The letters with no $X,Y$ entries are free polynomial variables. By [the ground invariant lemma](Ground.md), there is a nonzero polynomial $D(g)$ of degree $e$ and $GL(A)$ weight $\det^e$ in those variables. The same result will be used for any even degree at least $q$. Its statement is precisely $[s_{(m^q)}]h_m[h_q]>0$ at even $m\ge q$. No general Foulkes inequality is being assumed.

In the localization at $D$ let
\[
                      v(g)=\frac{dD_g}{eD(g)}\in\operatorname{Sym}^q A .
\]
The differential here is in the space of linear functionals, so it gives a vector in the dual of that space. It is homogeneous of site degree $-1$. We have
\[
              g(v)=1,\qquad g(u\,\partial_\xi v)=\xi(u) .         \tag{2}
\]
The first follows from Euler homogeneity. For the second, differentiate $D$ under the rank-one endomorphism $u\otimes\xi$ acting on the generators by $[f]\mapsto[u\partial_\xi f]$ infinitesimally. The resulting derivative equals $e\,\xi(u)D$, so division by $eD$ gives the stated identity. Its trace is $qg(v)=q$, as required in dimension $q$.

Define coefficient functionals
\[
              B_j(f)=[Y_j f]\quad(f\in\operatorname{Sym}^{q-1} A),\qquad
              C_i(f)=[X_i f]\quad(f\in\operatorname{Sym}^{q+1} A).
\]
Use them linearly over the localized ground ring. Define $s_j\in A$ and $t_i\in A^*$ by
\[
                  \xi(s_j)=B_j(\partial_\xi v),\qquad
                  t_i(u)=C_i(u v)/2 .                             \tag{3}
\]
These are of site degree zero and have denominators dividing $D$. Under the substitution $\exp R_j(u)$ the parameter $s_j$ increases by $u$, by (2). All the other parameters are fixed. Under $\exp L_i(\xi)$ the parameter $t_i$ increases by $\xi$ since
\[
                g(\partial_\xi(u v))=\xi(u)g(v)+g(u\partial_\xi v)
                                   =2\xi(u).
\]
Again all other parameters are fixed. Every $J$ fixes all these parameters, and the ground variables are fixed by all three families.

## 3. Substitution and removal of the two families

Define a homomorphism from the source symmetric algebra by
\[
                  [Y^\mu X^\nu]\longmapsto [v(g)Y^\mu X^\nu],
                      \qquad |\mu|=|\nu|.
\]
The notation on the right means linear extension of brackets in the $A$ polynomial with coefficients in the ground localization. This map sends $[1]$ to $1$, preserves $Y,X$ degrees, and commutes with the $J$ since $v(g)$ is fixed by them. Denote the image of $P$ by $P_0$. It has site degree zero, is killed by all $J$ and is $GL(A)$ invariant. Indeed for $T\in GL(A)$ and the induced action $\mathcal S(T)$ on $\operatorname{Sym}^q A$, the ground functional is changed to $g\circ\mathcal S(T)$. Differentiating the relative invariance of $D$ gives
\[
                   v(g\circ\mathcal S(T))=\mathcal S(T)^{-1}v(g).
\]
This cancels the change on the bracket generators. The map is equivariant in $Y,X$.

For numerical vectors $u=(u_j)$ and covectors $\xi=(\xi_i)$ form
\[
        F(u,\xi)=\exp\!\left(\sum_j R_j(u_j)\right)
                    \exp\!\left(\sum_i L_i(\xi_i)\right)P_0 .
\]
The series are finite because $R$ lowers the $Y$ degree and $L$ lowers the $X$ degree. Only **after** forming this polynomial in independent parameters substitute $u_j=-s_j$, $\xi_i=-t_i$, obtaining $P_1$. On the joint kernel of $J$ the two families commute and the kernel is preserved. Thus translating the bracket variables by an arbitrary fixed pair of parameters translates the arguments of $F$ by that same pair. The substituted negatives change by the opposite amounts by (3). Consequently $P_1$ is fixed under both translations and killed by all $R,L$. The $J$ equations persist because $J$ fixes the substituted parameters.

The operation is equivariant in $A,Y,X$. Explicitly, after a change $T$ on $A$, formula (3) transforms the coefficient arrays $s_j,t_i$ to $T^{-1}s_j,t_i\circ T$, respectively, since their defining functionals act on the transformed brackets and $v$ transforms by the inverse. These changes cancel the transformations of $R,L$ in the substitution. In the $Y$ and $X$ alphabets the arrays transform like their indexed generators, canceling the inverse transformations of the differentiations. Thus $P_1$ is $GL(A)$ invariant, retains the two highest weights and still has site degree zero.

This construction is injective on the specified source space. Fix a numerical $g$ with $D(g)\ne0$, set all $B_j,C_i$ generators to zero, and allow the balanced letters $[fY^\mu X^\nu]$, $|\mu|=|\nu|\ge1$, to vary freely. The parameters vanish. For distinct nonconstant source modes the resulting $[v(g)Y^\mu X^\nu]$ are independent linear coordinates on disjoint blocks of variables since $g(v(g))=1$. Specialization $[1]\mapsto1$ was injective on the original homogeneous site degree $a$, since the missing exponent of $[1]$ is determined by the remaining site count. Hence the restriction recovers the dehomogenized source polynomial on independent coordinates.

## 4. Clearing the denominators

In $P_0$ each nonconstant mode uses at most one factor of $D$ in its denominator. There are at most $M$ such modes per monomial. The exponentials leave the ground ring fixed, and use at most $M$ translations of each kind. Formulas (3) add at most $2M$ factors in the denominator. Thus $D^{3M}P_1$ is polynomial of site degree $3Me$ and determinant exponent $3Me$ on $A$. Choose a nonzero invariant of determinant exponent and site degree $b-3Me$, even and at least $q$ by (1), in the same ground variables. Multiplication by this invariant is injective and preserves all the equations. This gives the promised linear injection at degree $b$. The case $M=0$ is included. When $b=3Me>0$ no last multiplier is needed and the same proof applies. At $q=1$ one can instead take $D$ to be the single ground generator of degree one. Every nonnegative remaining degree is then allowed and $b\ge3M$ suffices for even $b$.
