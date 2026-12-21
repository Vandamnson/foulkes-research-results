# Marked interpolation in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument is finite and has not been independently reviewed or formally verified. The unrestricted comparison remains open.

Suppose a partition of $ab$ has exactly $a$ rows. We use $a$ of the target sites to evaluate polynomials on each of the other $b-a$ sites. Repetition of points in the determinant formula recovers all these evaluations. A bound on the dimension of the interpolation space then gives a lower bound for the target multiplicity. Under additional size conditions we transfer every source contribution into this bound and retain explicit summands for the difference. Section 6 gives a family with both caps active and a gap at least exponential in $\sqrt a$.

## 1. Two finite bounds

Over the complex numbers put
$$
       b=a+g,\qquad a\ge2,\qquad g\ge1,\qquad
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Take $1\le c\le a$, $1\le d<a$, and write
$$
       \lambda=(ab-(a-1)c-N,c+\rho_1,\ldots,c+\rho_d,c^{a-1-d}),
       \qquad N=|\rho|,\qquad D=a-c .                                          \tag{1}
$$
Allow zeros in $\rho$ and assume $\lambda$ is a partition. Thus there are at most $d$ changes from width $c$ below the first row. Write $V=\mathbb C^d$ and use $GL(V)$ characters, with $h_j=\operatorname{Sym}^j V$ and $h_0=1$. Set
$$
 \begin{gathered}
       U_m=\bigoplus_{i=0}^m h_i,\qquad
       F_n=\begin{cases}\bigwedge^n& c\ {\rm odd},\\
                          \operatorname{Sym}^n&c\ {\rm even},\end{cases}\\
       \mathcal D(X)=\prod_{i=1}^d(1-X_i),\qquad
       A_{n,k}=\mathcal D(X)\operatorname{ch} F_n(U_k),\qquad
       M_m=\operatorname{Sym}^g(U_m).
 \end{gathered}
$$
Here $X$ is the alphabet of $V$. We identify modules with their characters in products. The $A_{n,k}$ are virtual characters. We will specify where their coefficients are nonnegative.

**Theorem 1.** Take $m\ge1$ satisfying
$$
                 \binom{m+d}{d}\le a,\qquad N+\rho_1\le aD .
$$
Then
$$
                         \boxed{\quad T\ge [s_\rho] A_{a,D} M_m .\quad}        \tag{2}
$$
One can use any submodule of $M_m$ on the right. In particular summands of distinct marked degrees are available simultaneously.

For the comparison let $E_n$ denote the least total degree of $n$ distinct monomials in $d$ variables if $c$ is odd, and zero if $c$ is even. Include the constant monomial, so $E_0=0$. It is computed by taking $\binom{i+d-1}{d-1}$ monomials at each successive degree $i$ until $n$ have been taken, with a partial last degree if needed. Put
$$
      L=D-mg,\quad P_{m+1}=\sum_{i=1}^{m+1}\rho_i,\qquad
                    Q=(m+1)(D+1)-g\binom{m+1}2 .                             \tag{3}
$$
Use zero padding in the sum.

**Theorem 2.** Take $m\ge1$ and suppose
$$
     \binom{m+d}{d}\le a,\qquad L\ge m-1,\qquad N+\rho_1\le a L,
     \qquad \min\{P_{m+1},N-E_{a-m-1}\}< Q .                                  \tag{4}
$$
Then the following lower bound holds at the given integers, with no asymptotic threshold.
$$
            \boxed{\qquad T-S\ \ge\
                    [s_\rho] A_{a,D-g}\,(M_m-1)\ \ge\ 0 .\qquad}              \tag{5}
$$
The last bound retains all nonconstant marked degrees on configurations whose original $a$ sites stay below the indicated cap. The test works also for $d$ growing, including $d=a-1$ at $m=1$. The examples in Section 6 use $d=2$ and $m$ of order $\sqrt a$.

The proof uses the [determinant transfer](../alternating-recovery/Matchings.md#2-a-test-for-relations-among-the-minors) in a different subspace of its domain. The earlier [finite test at an odd width](../odd-cap/Cap.md#1-statement) can certify absence of a target cap loss. Our example has a positive loss. The estimates here do not claim a wider region of non-strict comparison than all other methods.

## 2. Separating the leading coordinate

Let $W=\mathbb C e_0\oplus V$. Regard symmetric tensors as polynomials on covectors. On the chart where a covector has first coordinate one, write it as $(1,x)$ with $x\in V^*$. A homogeneous polynomial of degree $k$ becomes an arbitrary polynomial of degree at most $k$ in $x$. Raising from $V$ to the first coordinate means simultaneous translation invariance in these coordinates. Write $\mathcal H(R)$ for the space killed by all $e_0\partial_{e_i}$, $1\le i\le d$, on a polynomial $GL(W)$ representation $R$. If $R$ is irreducible of highest weight $\sigma=(\sigma_0,\bar\sigma)$, then
$$
          \mathcal H(R)=\mathbf S_{\bar\sigma}V
                   \quad\text{in transverse degree }|\bar\sigma|.             \tag{6}
$$
Indeed the space is stable under $GL(V)$ and any of its $GL(V)$ highest vectors is a highest vector of $GL(W)$. The transverse degree is the total degree outside $e_0$.

For a character $R$ evaluated at $(1,X)$, multiplication by $\mathcal D$ gives the correct coefficient of $\mathcal H(R)$ at a partition $\tau$ whenever $R$ has homogeneous degree $r$ and $r-|\tau|\ge\tau_1$. We need a version after multiplying by an additional polynomial character. By the Weyl formula, for one irreducible,
$$
       \mathcal D\,s_\sigma(1,X)
                    =s_{\bar\sigma}(X)+
                      \sum_{i=1}^d(-1)^i
             s_{(\sigma_0+1,\ldots,\sigma_{i-1}+1,\sigma_{i+1},\ldots,\sigma_d)}(X).
                                                                                \tag{7}
$$
Expand the alternant in the first variable. Every error partition has first part $\sigma_0+1$ and size at least $|\bar\sigma|+1$. Multiplication by a polynomial character preserves these lower bounds by the Littlewood–Richardson rule. Thus whenever $|\tau|+\tau_1\le r$, the $s_\tau$ coefficient in $\mathcal D\, R(1,X)B(X)$ equals that of $\mathcal H(R)B(X)$ for any polynomial character $B$. More generally if every term of $B$ has degree at least $q$, the same conclusion holds for $|\tau|+\tau_1\le r+q$. Indeed a contributing error would have $|\bar\sigma|\le|\tau|-q$ and $\sigma_0+1=r-|\bar\sigma|+1>\tau_1$.

At height $a$ the source highest vectors are divisible by the determinant of the $a$ slots to power $c$. This follows from matrix Cauchy since removing $(c^a)$ shifts both highest weights by a determinant. Division gives polynomials symmetric or alternating according to the parity of $c$, of degree $b-c$ per slot. The highest vectors after division use only the first $d+1$ coordinates by their weights. Restoring the determinant recovers all of them. Consequently
$$
                        S=[s_\rho]A_{a,D+g}.                                  \tag{8}
$$
Here $a(D+g)-N\ge\rho_1$ holds by (1).

## 3. Interpolation on repeated points

Use $a$ original covectors $v_i$ and $g$ marked covectors $u_j$, now with $a$ coordinates. Denote by $\mathcal E$ the space with the parity $F_a$ on the originals, degree $D$ in each original, symmetric of degree $a$ in each mark. For $G\in\mathcal E$ put
$$
 \mathcal L_cG(w_1,\ldots,w_b)=
              \sum_{\substack{I\subseteq[b]\\|I|=a}}
                \det(w_I)^c G(w_I;w_{I^c}).                                   \tag{9}
$$
Each order of the lists gives the same term. The output is symmetric of degree $a$ at every site. A highest vector with nonzero image has its weight shifted by $(c^a)$.

**Interpolation lemma.** Restrict $G$ to the first $d+1$ coordinates of all its arguments. Here and below this means that the polynomial depends only on those coordinates, while the determinant in (9) still uses all $a$. Suppose in the affine chart its degree in the transverse coordinates of each mark is at most $m$. If $\binom{m+d}d\le a$, the map (9) is injective on this subspace.

To prove this, choose $a$ covectors $v_i$ with first coordinate one and nonzero determinant. Append $g$ repetitions of any of the $v_i$ in any pattern. Every nonzero determinant in (9) must choose one copy of each $v_i$. The remaining list consists of precisely the appended marks, including multiplicities. Each contributing summand is the same and the number of choices is a positive integer. If the image vanishes, $G$ vanishes at every such ordered list of marks.

For generic $v_i$ the projected points $x_i$ give an injective evaluation map on polynomials of degree at most $m$. Indeed independent polynomials have evaluation vectors spanning the dual, so this is a nonempty open condition on at least $\dim U_m$ points. The nonzero determinant condition is another nonempty open condition in the full affine chart. Both hold together by irreducibility. The tensor product of the evaluation maps is injective on polynomials of separate marked degrees at most $m$. Hence $G$ vanishes identically in the marked arguments for generic originals. Homogeneity in each site proves the assertion.

**Lifting all retained marked terms.** Take the original module $R=F_a(\operatorname{Sym}^D W)$ and the full marked module $B=\operatorname{Sym}^g(\operatorname{Sym}^a W)$. Decompose $R$ into irreducibles, including separate copies. In $\mathcal H(\mathbf S_\sigma W\otimes B)$ at transverse degree $N$, project to the component of largest possible marked degree $j=N-|\bar\sigma|$. The projection is an injection into
$$
                     \mathbf S_{\bar\sigma}V\otimes B_j,                       \tag{10}
$$
where $B_j$ denotes the degree-$j$ part of $B(1,X)=\operatorname{Sym}^g U_a$. Indeed at the largest nonzero marked degree of any vector, the pure raising operators must annihilate its coefficient since marked raising lowers marked degree. Equation (6) forces this degree to be exactly $j$.

At type $\rho$ the projection is onto in (10). For the whole tensor product (7) extracts its highest vectors since $N+\rho_1\le aD\le aD+ag$. Applying (7) to $\mathbf S_\sigma W$ alone with the additional character $B(1,X)$ and $N+\rho_1\le aD$ gives exactly the multiplicity in (10). Thus every chosen top term of type $\rho$ lifts uniquely.

If the chosen top term has each marked degree at most $m$, all lower terms do also. To see this, pass to the quotient of the marked module by the subspace with that separate degree bound. This subspace is stable under $GL(V)$ and the raising operators from $V$ to $e_0$, since each such operator lowers degree at one mark. A nonzero image of the lifted vector in the quotient would again have highest marked degree exactly $j$ by (6), whereas its degree-$j$ term vanishes. This proves the assertion.

Now $m\le a$ and the bounded marked space has character $M_m$. Extend the highest vectors to $a$ letters by ignoring the extra coordinates. Applying the interpolation lemma to their entire span and restoring the determinant gives (2) by (7). No degree bound is required on the sum over all marks beyond the separate degree constraints.

## 4. A common cutoff

Assume (4). Split $U_K=U_L\oplus\bigoplus_{r=L+1}^K h_r$ for $K=D+g$ or $D$. For a list $r_1\ge\cdots\ge r_s>L$ of the high degrees, write $n_r$ for the multiplicity of $r$. Its contribution to $A_{a,K}$ is
$$
                A_{a-s,L}\prod_{r>L} F_{n_r}(h_r).                            \tag{11}
$$
This is the direct-sum rule for an exterior or symmetric power. All these terms, also after multiplication by a polynomial character, give nonnegative contributions at $\rho$. Use (7) with $r$ there equal to $(a-s)L$ and with $q\ge sL$ supplied by the high degrees. In particular one may keep only selected lists in a lower bound. For the same reason one can replace each displayed high product by an actual submodule. The low factor always has the same cutoff $L$.

In a nonzero source contribution at $\rho$, the sum of the first $i$ high degrees is at most $\sum_{j=1}^i \rho_j$. Indeed the high product embeds in the tensor product of all its individual symmetric powers. The product of the first $i$ such powers has at most $i$ rows by Pieri and every constituent used must fit in $\rho$. Also at least $E_{a-i}$ units of degree remain for the other $a-i$ original sites. For alternating sites their monomials must be distinct. More precisely (11) uses distinct monomials separately at each high degree, and its actual low module from (7) occurs inside $F_{a-s}(U_L)$ on the affine chart. After taking out $i$ high positions all remaining degrees together are therefore at least $E_{a-i}$.

Consider a high list with $r_1>D$. Starting at the top, include successive degrees as long as the drop to the next is at most $g$. Stop before a drop larger than $g$, or at the end of the high list. There can be at most $m$ entries in this initial group, since its first $m+1$ entries would satisfy
$$
               r_i\ge D+1-(i-1)g,\qquad
               \sum_{i=1}^{m+1}r_i\ge Q,
$$
contradicting (4) by the preceding paragraph. Write $j$ for the group size. Then
$$
          1\le j\le m,\qquad r_j-g\ge D+1-jg\ge L+1\ge m .                  \tag{12}
$$
In particular reducing the group by $g$ leaves it strictly above any other degrees, including all the low degrees. The result is a high list for $K=D$ with the same $s$ and the same low factor.

## 5. Transfer and what remains

Introduce $g$ fresh vector arguments $u_h$ and, on the $j$ selected original arguments $v_i$, apply
$$
                   \prod_{h=1}^g\prod_{i=1}^j u_h\cdot\partial_{v_i}.           \tag{13}
$$
Here the polynomials use just the $d$ transverse letters. This transfers one unit from each selected degree to each fresh position. At every operation the donor degree is at least $r_j-g+1\ge m+1$, and the receiver degree is at most $j-1$. This is the injective direction of the two-letter $\mathfrak{sl}_2$ action. Indeed with squared monomial norms equal to products of factorials the adjoint of $E=u\cdot\partial_v$ is $E^{\ast}=v\cdot\partial_u$, and $E^{\ast} E-EE^{\ast}$ is donor degree minus receiver degree. Hence $\|EF\|^2\ge\|F\|^2$ at every such step. Extra variables are coefficients. The operators commute, and the result is symmetric in the $g$ fresh positions. Inside an equal-degree group it preserves the prescribed symmetry or alternation. All equal degrees lie entirely on one side of the cut by the strict gap in Section 4.

Thus (13) embeds the high product in the new high product times $\operatorname{Sym}^g(h_j)$, a summand of $M_m$. This operation is used for character comparison before forming the highest vectors of Section 3. In the target list the first $j$ degrees are precisely the changed entries by (12). Knowing $j$ from the marked summand, one recovers the old list by adding $g$ back to them. Consequently no two assignments spend the same list and marked summand. Source lists with no degree above $D$ use the unchanged list and the constant marked summand.

All assignments are covered by (2), using the nonnegativity after (11). For $j\ge1$ the largest new high degree is at least $D+1-g$. Hence every target list supported through $D-g$ still has **all** nonconstant marked summands available. Summing (11) for just these lists proves (5), since $D-g\ge L$. This completes the comparison.

## 6. Strict comparison with two active caps

Take any $m\ge16$ and $1\le g\le m/4$. Put
$$
  a=\binom{m+2}2,\quad b=a+g,\quad B=\binom{m+2}3=am/3,\quad
       H=2\lceil a/2\rceil,\quad \rho=(B+H,B).
$$
Take (1) with $c=1,d=2$. Thus
$$
      \lambda=(ab-a+1-2B-H,\ B+H+1,\ B+1,\ 1^{a-3}).
$$
The second row grows like a constant times $a^{3/2}$, and the gap may grow with $m$. Write $p(j)$ for the ordinary partition number and put $K=H/2$, $r=\lfloor m/2\rfloor$. We claim
$$
 \boxed{\begin{aligned}
        S&\ge p(K)-p(K-1)-\mathbf1_{a\ {\rm odd}},\\
        T-S&\ge p(K-1)-p(K-r-1)\ \ge\ 2^{r-2}.
 \end{aligned}}                                                               \tag{14}
$$
In addition, removing the cap on the degree at each site strictly increases **both** multiplicities in the centered invariant model.

Indeed $L=a-1-mg\ge a/2-1\ge m+3$. Thus $N+\rho_1=am+2H\le aL$, which also verifies the first row condition. We have
$$
         Q=(m+1)(a-gm/2)\ge 3a(m+1)/4>2B+H=N .
$$
This verifies (4) without using the distinct-monomial correction.

**A set of independent vectors.** In the affine plane write the $a$ points as $(x_i,y_i)$. Let $V_0$ be the determinant of evaluations on all monomials of degree at most $m$. This is the [simplex determinant](../odd-cap/Family.md#2-an-explicit-positive-source). The monomials are independent, so it is nonzero. Translation acts triangularly with ones on the diagonal and the $GL_2$ weight is $\det^B$, by summing the exponents in either coordinate. The degree at each point is at most $m$.

**Matching polynomials.** For $1\le j\le\lfloor a/2\rfloor$ let
$$
             P_{2j}=\sum_{\mathcal M}\prod_{\{i,k\}\in\mathcal M}(x_i-x_k)^2,
                                                                                \tag{15}
$$
where the sum runs over matchings of size $j$ on the $a$ points. These forms are symmetric, translation invariant and of degree at most two in any one point. We claim they are algebraically independent.

Indeed, writing $p_i=\sum_{\ell=1}^a x_\ell^i$ for power sums, the coefficient of $p_{2j}$ in (15) is
$$
                        \frac{(-1)^{j-1}}{j}\,(a)_{\downarrow j}.              \tag{16}
$$
Evaluate at $s$ ones and $a-s$ zeros. Every positive power sum becomes $s$. The polynomial in $s$ has degree at most $2j$, and its linear coefficient is precisely the coefficient of $p_{2j}$ by homogeneity. A matching contributes one exactly when each edge joins a one to a zero. Hence for $s=0,\ldots,a$ the value is
$$
                      \binom{s}{j}(a-s)_{\downarrow j}.
$$
There are at least $2j+1$ values, so this identifies the polynomial. Its linear coefficient gives (16). All other terms are polynomials in lower power sums. Since $p_1,\ldots,p_a$ are algebraically independent by Newton's identities, the triangular expressions with nonzero coefficients prove the claim.

**Counting highest vectors.** For $0\le l\le r$ take any partition $\beta$ of $K-l$ into parts from two through $\lfloor a/2\rfloor$. Form
$$
                         V_0\prod_{j\in\beta}P_{2j},                           \tag{17}
$$
including repetitions. These polynomials are alternating and translation invariant. They are highest vectors of weight $(B+H-2l,B)$ since the symmetric factors use just the first coordinate. At fixed $l$ the products are independent by (16) and $V_0\ne0$. The degree at any one point is bounded by
$$
                  m+2\ell(\beta)\le m+K\le a-1-g=D-g .
$$
The last step follows from $g\le m/4$ and $a=(m+1)(m+2)/2$.

At $l=0$ the admissible partitions are all those without a part one, except the one-part partition of $K$ if $a$ is odd. By (8) this gives the first line of (14). For each $1\le l\le r$ take the summand $h_{2l}$ of $M_m-1$ obtained by symmetrizing one mark of degree $2l$ and $g-1$ of degree zero. By Pieri add $2l$ boxes to the first row of the weight in (17). All partitions of $K-l$ without a part one now qualify. Equation (5) gives the sum
$$
                   \sum_{l=1}^r\big(p(K-l)-p(K-l-1)\big)
                        =p(K-1)-p(K-r-1).
$$
The difference counts partitions of $K-1$ without a part $r$. Take any subset of $2,\ldots,r-1$ and fill the remaining weight with ones. This works since $\binom r2\le K$ and proves the exponential bound.

**Actual loss at each cap.** A polynomial on $n$ sites with common homogeneous degree $f$ dehomogenizes to a polynomial of degree at most $f$ at each point. Highest vectors are translation invariant and highest in the transverse coordinates, with symmetry in the sites. Dropping the individual degree bound gives the [uncapped centered model](../odd-cap/Cap.md#2-centered-invariants) at the same transverse weight.

Use the transverse coordinates in $a-1$ variables per point, the first two denoted $x,y$. For every set $I$ of $a$ points let $p_I$ be the determinant of the rows formed by adjoining an initial one to these coordinates. On $n=a$ or $n=b$ sites use
$$
               \sum_{|I|=a}p_I V_0(I)P_2(I)^{H/2}.                            \tag{18}
$$
Each pair of determinants is symmetric in its chosen sites. This is a centered highest vector of weight $(B+H+1,B+1,1^{a-3})$. For $n=b$ specialize the extra points to copies of the second point. All surviving terms give the same polynomial with a positive integer multiplier, since a repeated row kills $p_I$. As a polynomial in the first point's $x$ coordinate this specialization has degree $1+m+H$. The two leading determinant coefficients are nonzero polynomials in the remaining points. For $V_0$ remove the unique monomial $x^m$ and use independence of the remaining evaluation functions. For $p_I$ use the analogous linear minor. The leading coefficient of $P_2$ is $a-1$. The same degree is attained at $n=a$ directly.

Since $1+m+H>b>a$, this vector lies outside each capped subspace. Thus even with a full column and a substantial excess in (14), identifying the capped multiplicities with their uncapped counterparts would give incorrect values.

**A numerical instance.** At $m=16$ and $g=4$ take $(a,b)=(153,157)$ and $\lambda=(22083,971,817,1^{150})$. Here $K=77$ and $r=8$. From $p(77)=10619863$, $p(76)=9289091$ and $p(68)=3087735$, (14) gives
$$
                     S\ge1\,330\,771,\qquad T-S\ge6\,201\,356 .
$$
These are lower bounds obtained by constructing independent vectors. Computing the full plethysms at this size is unnecessary.
