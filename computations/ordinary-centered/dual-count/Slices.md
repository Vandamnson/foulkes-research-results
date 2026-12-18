# Polynomial lifts near the rectangle at arbitrary parameter distance

Ordinary Foulkes research draft. Characteristic zero. Independent mathematical review pending.

Let $a<b$, $d=b-a$, and pad $\lambda\vdash ab$ to $a$ parts (longer labels have zero source). Let $\delta$ list the positive excesses over $b$ and $\rho$ the positive deficits below $b$, both in descending order. Set $c=|\rho|=|\delta|$. This is the number of boxes moved from the rectangle $(b^a)$. Define
\[
      D=\begin{cases}
             1&d=1,\\
             d&d\text{ even},\\
             d+1&d\ge3\text{ odd}.
          \end{cases}
\]

**Theorem 8.** If $b$ is even, assume
\[
                    b-2Dc\ \ge\ \max(d,\lfloor c/2\rfloor).       \tag{36}
\]
Then $[s_\lambda] h_a[h_b]\le [s_\lambda]h_b[h_a]$. If $b$ is odd the source is zero for $c\le a-2$. In particular for each fixed positive gap the comparison holds throughout a linear range of moved boxes, uniformly in the excess and deficit shapes.

The construction is a polynomial lift in a ring of mixed tensors. The basic idea is to let three families of operators act on **individual sites**, then extend those actions as derivations to the symmetric algebra of the site space. An invariant of forms of degree $d$ supplies coordinates in which all three actions can be normalized. Each moved box costs at most $2D$ in the outer degree for clearing denominators.

The older local note [fixed-distance-rectangle-theorem.txt](../../ordinary-1015/fixed-distance-rectangle-theorem.txt) uses generic ranks to treat fixed $c,d$ for large $a$. The argument here uses no asymptotic comparison of Hilbert functions. For gaps one and two, earlier exact calculations use different cutoffs. We include the full operator argument below.

## 1. Two inputs on rectangular labels

Use a complex vector space $U$ of dimension $d$. We need nonzero $\mathrm{SL}(U)$ invariants in $\operatorname{Sym}^m(\operatorname{Sym}^d U)$ for $m=D$ and $m=b-2Dc$. A scalar matrix shows that any such invariant transforms by $\det^m$ for $\mathrm{GL}(U)$.

We recall why they exist for every even $m\ge d$, following the local [rectangles-and-first-row.txt](../../ordinary-1015/rectangles-and-first-row.txt). For $d=1$ all degrees work. For even $d$ use the [even-partition theorem of Bürgisser, Christandl and Ikenmeyer](https://arxiv.org/pdf/1003.4474#page=1) on $(m^d)$, first in dimension at least $m$, then specialize. Induct on $d$ and for fixed $d$ on $m$. For odd $d>1$ and $d<m<2d$ complement in $(m^m)$. The required multiplicity becomes the same rectangular multiplicity for $m-d<d$ and the same $m$. Indeed matrix Cauchy identifies it with the permutation invariants of weight $(d^m)$ in $\mathbf S_{(m^d)}\mathbb C^m$, where the determinant twist by $m$ is trivial on permutations. At $m=2d$, [Bürgisser and Ikenmeyer, Proposition 3.24(2)](https://arxiv.org/pdf/1511.02927#page=15) gives a degree-$2d$ invariant on forms of degree $d$ in $d$ variables. The numerical hypothesis $2d\le\binom{2d}d$ holds. At even $m>2d$ multiply nonzero invariants of degrees $d+1$ and $m-d-1$, both even and at least $d+1$. This proves the assertion.

## 2. Mixed tensors and the three operators

Let $j=a$ or $b$, and put $e=0$ or $d$, respectively. Take $U$ of dimension $e$ in this section, and $X,Y$ of dimensions at least $\ell(\rho),\ell(\delta)$, respectively. Put $V=\mathbb C^j$. In
\[
       \operatorname{Sym}\left((U\oplus X)\otimes V
                                 \oplus Y\otimes V^*\right)        \tag{37}
\]
call $u_i,x_s$ the positive letters and $y_t$ the negative letters, each with $j$ site coordinates. The weight at a site is positive degree minus negative degree. Retain weight $e$ at each site and site permutation character $\operatorname{sgn}^b$. Impose the operators
\[
  A_{is}=u_i\partial_{x_s},\qquad
  B_{it}=\partial_{u_i}\partial_{y_t},\qquad
  C_{st}=\partial_{x_s}\partial_{y_t},                            \tag{38}
\]
where each operator is summed over sites, with its two letters or derivatives taken at the same site. Impose means take the common kernel. For $e=0$ only $C$ occurs. Take type $(\det^b,\rho,\delta)$ for $\mathrm{GL}(U)\times\mathrm{GL}(X)\times\mathrm{GL}(Y)$, omitting the first factor for zero dimension.

**Claim.** These multiplicities are respectively the ordinary source and target.

By matrix Cauchy in the two signs separately and restriction to type $\delta$ on $Y$, the negative slot factor is $\mathbf S_\delta V^*$. In the positive letters, taking the kernel of the $A$ family and the indicated type selects the positive slot factor $\mathbf S_\alpha V$ for $\alpha=(b^e,\rho)$, omitting the rectangle for $e=0$. Indeed a highest vector for the two diagonal blocks killed by the upper-right block is precisely a full highest vector. We have $\rho_1\le b$ and $\ell(\alpha)+\ell(\delta)\le j$.

The remaining contractions select the Cartan summand of $\mathbf S_\alpha V\otimes\mathbf S_\delta V^*$, of highest weight
\[
              \theta=(\alpha,0,\ldots,0,-\delta_{\ell(\delta)},\ldots,-\delta_1).
\]
Here are details to see this directly. With Fischer inner product on (37), the sum of adjoint times operator over the $B,C$ contractions is
\[
        -\sum_{i,h=1}^j E_{ih}^{+} E_{hi}^{-},
\]
where $E^+,E^-$ are the matrix-unit actions on the positive and negative site factors. In fact a negative matrix unit acts by minus the transposed vector field. The displayed sum therefore equals half the sum of the two separate quadratic Casimirs minus half the diagonal Casimir, using $\sum E_{ih}E_{hi}$. Its eigenvalue on a constituent of highest weight $\gamma$ is
\[
    \tfrac12\big(\kappa(\alpha)+\kappa(\delta^*)-\kappa(\gamma)\big),
       \quad \kappa(w)=\sum_i w_i(w_i+j+1-2i)
\]
where $\delta^*$ is the reversed negative weight padded at the front. The formula follows by applying the Casimir to a highest vector and commuting each raising operator to the right. The disjoint supports give $\kappa(\alpha)+\kappa(\delta^*)=\kappa(\theta)$. All other highest weights are strictly below $\theta$ in dominance, hence have smaller Casimir. Indeed the difference pairs $\theta-\gamma$, a nonzero nonnegative sum of simple roots, with the strictly decreasing vector $\theta+\gamma+(j+1-2i)_i$. The top summand occurs once. This proves the kernel assertion by positivity, and it applies simultaneously with the $A$ equations since the Casimir is a site operator.

But $\theta$ is exactly the highest weight of $\det(V)^b\otimes(\mathbf S_\lambda V)^*$ with $\lambda$ padded to $j$ parts. The weight $e$ at each site becomes $b-e$ on $\mathbf S_\lambda V$, and the character $\operatorname{sgn}^b$ becomes trivial. Another application of matrix Cauchy identifies the result with $[s_\lambda]h_j[h_{b-e}]$, proving the claim.

## 3. Independent generators for a site

Define
\[
     M_e=\bigoplus_{\substack{r,s\ge0\\e+s-r\ge0}}
     \operatorname{Sym}^{e+s-r}U\otimes
     \operatorname{Sym}^r X\otimes\operatorname{Sym}^sY .
\]
For $e=0$, $U=0$ means only terms $r=s$ occur. This is the vector space of one-site polynomials of weight $e$. In the symmetric algebra $\mathscr R_e=\operatorname{Sym}(M_e)$ write $[g]$ for the generator supplied by a one-site polynomial $g$, linearly in $g$. **Products inside brackets and products of generators are different operations.** The outer degree counts brackets. We also use the bidegree $(r,s)$ in $X,Y$.

For $b$ even the space on $j$ sites before imposing (38) is precisely $\operatorname{Sym}^j M_e$, by site symmetrization. In this algebra the operators (38) act as derivations, specified by $T[g]=[Tg]$ using the one-site operation on the right. This follows because each summand in the many-site operator acts within just one tensor factor. In particular, the second-order operators do act by derivations on this algebra. For $b$ odd we need only the source, which has $\bigwedge^a M_0$ in place of $\operatorname{Sym}^a M_0$. In bidegree $(c,c)$ at least $a-c$ sites would be scalars. Two scalar sites force zero, proving the odd case.

For even $b$, the source multiplicity is bounded above by the $(\rho,\delta)$ multiplicity in bidegree $(c,c)$ of the ordinary polynomial algebra
\[
     \mathcal H=\operatorname{Sym}
       \left(\bigoplus_{s\ge2}\operatorname{Sym}^s X\otimes\operatorname{Sym}^s Y\right).   \tag{39}
\]
In fact in $\mathscr R_0$ the exponential of the commuting $C_{st}$ translates the generators $[x_s y_t]$ independently by arbitrary multiples of $[1]$, fixing $[1]$. At any evaluation with $[1]\ne0$ we can set all $[x_s y_t]$ to zero by such a translation. Thus restriction to this linear slice is injective on the common kernel, by density. Set $[1]=1$ there, which remains injective in any fixed outer degree by homogeneity. This gives the asserted equivariant upper bound.

We next lift all of (39) at $(c,c)$ to the target in outer degree $b$ under (36).


## 4. Normalizing the three families

Now work in $\mathscr R_d$, with $U$ again of dimension $d$. Write $F$ for the array of pure generators $[f]$ with $f\in\operatorname{Sym}^d U$. Fix a nonzero invariant $P=P(F)$ of outer degree $D$ from Section 1. For a linear rule $Z:f\mapsto Z(f)$ write
\[
                P'[Z]=\left.\frac{d}{dt}\right|_{t=0}
                       P\big(F+t Z\big).
\]
This means that one pure generator is replaced at a time. In taking the derivative, the entries of $Z$ are held fixed, even when polynomials in the same generators.

Use the following arrays in $\mathscr R_d$:
\[
 \begin{split}
    L_{is}&= D^{-1} P'[f\mapsto [x_s\partial_{u_i}f]],\\
    M_{it}&=(2D)^{-1}P'[f\mapsto [y_t u_i f]],\\
    H_{st}&=D^{-1}P'[f\mapsto [x_s y_t f]] .
 \end{split}                                                     \tag{40}
\]
All three have outer degree $D$. On the pure generators all of (38) act by zero. Direct differentiation gives
\[
 \begin{array}{ll}
 A_{jh} L_{is}=\delta_{ji}\delta_{hs}P,&
 B_{jh} M_{it}=\delta_{ji}\delta_{ht}P,\\
 C_{hv} H_{st}=\delta_{hs}\delta_{vt}P.&
 \end{array}                                                     \tag{41}
\]
In addition $B,C$ kill $L$, and $A,C$ kill $M$. For the first identity use
$P'[f\mapsto[u_j\partial_{u_i}f]]=D\delta_{ij}P$ from the determinant character. For the second use $\partial_{u_j}(u_i f)=\delta_{ij}f+u_i\partial_{u_j}f$ and $P'[F]=DP$. The two summands each give $D\delta_{ij}P$, for a total of $2D\delta_{ij}P$.

At a numerical evaluation of the generators, with $P\ne0$, act on the evaluation by the exponentials of (38). More precisely the new value of $g$ is the evaluation of the exponential applied to $g$, using constant parameters. All such exponentials are finite on each polynomial since the derivations decrease the sum of the bidegrees. The only potentially nonzero cross commutators are
\[
                     [B_{it},A_{js}]=\delta_{ij}C_{st}.           \tag{42}
\]
Thus each group element can be written in the order $A$, then $B$, then $C$ on points, using a single parameter array for each family. This follows by commuting exponentials with central commutator, or directly from their finite series.

There is a unique representative of each such orbit with $L=M=H=0$. Indeed first translate the $A$ and $B$ families by $-L/P$ and $-M/P$ respectively. Then translate the $C$ family by $-H_{\rm new}/P$, using the value of $H$ after the first two operations. Formula (41) gives existence. A transformation between two normalized points must have zero parameters in this order by the same equations. In particular the normalized value $\widehat g$ of a generator at a point is constant on its orbit. These rational functions are in the common kernel of (38). The normalization is equivariant for $\mathrm{GL}(U)\times\mathrm{GL}(X)\times\mathrm{GL}(Y)$: the three operator spaces are stable by changes of letters, and (40) transforms by the corresponding changes of basis and the same determinant twist from $P$. Hence the normalization locus is stable, and uniqueness gives equivariance.

Here and below the point argument is polynomial in finitely many coordinates for any fixed input. One can truncate to bidegrees with $r,s\le\max(c,1)$, which contain all needed lower degrees.

**Denominator bound.** For a generator $[g]$ of bidegree $(r,s)$ the expression
\[
                         P^{r+s}\widehat{[g]}                   \tag{43}
\]
is polynomial. Indeed the $A,B$ parameters have denominators $P$ and outer degree zero. The changed $H$ is a sum of the original $H$, terms linear in these parameters with coefficients of outer degree $D$, and a mixed term with coefficient a scalar multiple of $P$. For the last statement, $A$ and $B$ each lower a different component of $(1,1)$, and their composition on $[x_s y_t f]$ gives a linear combination of $[f]$ and $[u_j\partial_{u_i} f]$ with the corresponding Kronecker factors. Applying $P'$ makes these multiples of $P$. Consequently $-H_{\rm new}/P$ has denominator dividing $P^2$ and outer degree zero. In the expansion of the transformed generator, one power of an $A$ or $B$ parameter uses one letter of $X$ or $Y$, and a power of a $C$ parameter uses one of each. Thus the total denominator divides $P^{r+s}$. The normalized generator has outer degree one and its original bidegree, since the parameters supply the replaced degrees. This proves (43). The operations on points avoid differentiating an already substituted parameter.

## 5. An injective polynomial lift

Put $m=b-2Dc$ and choose a nonzero $\mathrm{SL}(U)$ invariant $R(F)$ of degree $m$ from Section 1. Every product of generators of (39) in bidegree $(c,c)$ has some number $\ell\le\lfloor c/2\rfloor$ of factors. Write the product $h_1\cdots h_\ell$, where $h_i$ is a polynomial of bidegree $(s_i,s_i)$ on one site, $s_i\ge2$. For such a factor use the direction
\[
                   Z_i(f)=\widehat{[h_i f]} .
\]
Define its lift by
\[
      h_1\cdots h_\ell\longmapsto
              P^{2c}\,
                 [t_1\cdots t_\ell]\,
                    R\left(F+\sum_{i=1}^{\ell}t_i Z_i\right).     \tag{44}
\]
The expression is symmetric multilinear in the factors and thus extends to the required linear map. It is a polynomial by (43), since $2\sum_i s_i=2c$. Its outer degree is $2Dc+m=b$, its bidegree $(c,c)$, and it is killed by (38) by invariance on the dense set $P\ne0$. It is equivariant in $X,Y$. The simultaneous replacement of generators commutes with $\mathrm{GL}(U)$, so (44) has character $\det^{2Dc+m}=\det^b$ on that group. This also follows from special-linear invariance and the scalar degree. It is therefore a target vector in the model of Section 2.

To check injectivity, specialize the pure generators at any common nonzero point of $P$ and $R$. Set the arrays of generators of bidegrees $(1,0),(0,1),(1,1)$ equal to zero. For each $s\ge2$ let $Z_s^0$ be an arbitrary linear functional on $\operatorname{Sym}^s X\otimes\operatorname{Sym}^sY$. Set
\[
                       [h f]=Z_s^0(h)\,[f]
                  \qquad(h\text{ of bidegree }(s,s)).
\]
This is a legitimate specification on the tensor product of generators in $M_d$. Other generators can be zero. The point is already normalized, so (44) evaluates to
\[
         P(F)^{2c} R(F)\,\frac{m!}{(m-\ell)!}
                                 \prod_i Z_{s_i}^0(h_i).
\]
The scalar is nonzero by (36). Different lengths $\ell$ are separated by the total polynomial degree in the independent $Z_s^0$, and at each length the usual evaluation of a symmetric algebra is faithful. This proves injectivity, including the empty product when $c=0$. Section 3 now proves Theorem 8.

**Additional multiplicity.** One may use the whole vector space of degree-$m$ invariants in place of the one fixed $R$. The map on its tensor product with (39) in bidegree $(c,c)$ remains injective. Vary $F$ over $P\ne0$ in the last argument and use polynomial independence of a basis of invariants. Thus the lower bound for the target is multiplied by
$[s_{(m^d)}] h_m[h_d]$.

The cost of clearing denominators is the principal constraint in (36). The argument gives no upper bound on $c$ for arbitrary counterexamples. Even the adjacent case can have $c$ of order $a^2$.


## Checks and scope

[slices.py](slices.py) verifies the shifts on independent generator evaluations over the field of order $1\,000\,000\,007$. It uses one $x$ and one $y$ letter, truncating both degrees at three. For $d=1,2,4$ it takes a determinant raised to the power $d$ in the polarization, and for $d=3$ the product of the four determinants on the faces of four slots. It checks orbit independence after 15 shifts, the outer scaling law and specialization in (44) for a single factor at $s=2,3$ with $R=P$. These are finite tests, separate from the general proof. The divisor $2D$ in (40) is important. An earlier calculation used $(d+1)D$, which already failed normalization at $d=2$.

[rectangle.py](rectangle.py) independently computes the bound with the residual multiplicity for $\lambda=(b+c,b^{a-2},b-c)$ at the 25 parameter choices in [rectangle.txt](rectangle.txt). In this family (26) of [Corrections.md](Corrections.md) at $w=b$ gives the source as the number of partitions of $c$ with all parts at least two when $b$ is even and $a\ge c$. Indeed the complementary shape is $(c)$ and the scalar site removes the outer cutoff through degree $c$. The target uses shape $(b^d,c)$ and minimum degree $d$. The test enumerates the latter character by monomials, with the last coordinate truncated only beyond the largest value used in the Weyl extraction. It uses the same routine at $c=0$ and outer degree $m$ for the residual rectangular multiplicity. For example at $(a,b,c)=(33,36,3)$ the source is one, the residual multiplier is two and the target is 3,352.

