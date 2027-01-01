# One discarded column and a product of two translation kernels

Work in characteristic zero. Use the notation of [the site differential](../site-differentiation/Proof.md) and [the shear filtration](../missing-scalar/Proof.md). These are proposed arguments pending independent review.

## 1. A sharpened count at one discarded column

In the shear filtration take $k=q-1$, $s=x+q$, $c=s+1$, $e=s+x$, and $l=\ell(\nu)$. Then the spanning claim of Section 2 there holds provided
$$
                          (q-4)s+2>ql.                          \tag{1}
$$
This replaces both inequalities of the criterion at that particular graded piece. To conclude surjectivity one still needs the centered lift and the spanning statement at $k=q$.

Indeed consider a highest product of initial minors at the graded piece of shape $(A_0,e+k,\tau)$. Let $A$ be the sole unmarked minor among the first $q$, of height $m=2+\nu'_j$. Each marked minor $B_i$ has height $h_i=1+\nu'_i$ for $i\ne j$. For a site $z$ let $d_z$ be the number of nonsingleton columns using it. Take $L=\{z:d_z\le k\}$. A member of $L$ absent from $A$ suffices, by the binary exchange of Section 3 of the shear filtration.

Suppose $L\subseteq A$, writing a minor also for its set of sites. If
$$
          |L\setminus B_i|>(m-h_i)_+
$$
for some marked $B_i$, we can expand the product into terms with a suitable site. For $m\ge h_i$ use
$$
 [A]_m[B_i]_{h_i}=
       \sum_{\substack{J\subset A\\|J|=h_i}}\pm
                  [(A\setminus J)\cup B_i]_m[J]_{h_i},
$$
with repeated sites within a column giving zero. This follows by expanding the $B_i$ columns in the basis of $A$ on the first $m$ letters, then taking the exterior power of order $h_i$. The identity extends from a dense set to all inputs. The $m-h_i$ remaining positions of $A$ cannot retain every member of $L\setminus B_i$. For $m<h_i$ reverse the two factors in the identity. The new unmarked column is then a subset of $B_i$. All these exchanges preserve each $d_z$.

Otherwise each member of $L$ belongs to $A$ and is absent from at least $k+1-d_z$ marked columns. Thus
$$
 sq-\sum_z d_z
      \le \sum_{i\ne j}(m-h_i)_+
      \le \sum_{i\ne j}(l+1-\nu'_i)
      \le ql+q-1-p .
$$
But $\sum_z d_z=(s+x+p)+(e+k)=4s+p-q-1$, contradicting (1).

## 2. A product construction, transverse width at most four

Use the alphabet $(y,Z)$ and denote by $K_{n,c}$ the joint translation kernel on $n$ positive sites capped at $c$. Write $P=[y]$, with brackets denoting generators of the positive-site symmetric algebra. Omit the cap for unrestricted sites. We use $K_d[\eta]$ over the alphabet $Z$ alone, of type $\eta$. Its elements are taken transverse highest.

**Lemma.** Let $\eta_1\le4$, $\beta\ge10$, and $N\le\beta$. For any set of integers $d$ such that $t=N-d\ge3$, choose scalar elements
$$
                  F_t\in K_{t,c},\qquad
           \deg_y F_t=\beta,\qquad F_t\not\equiv0\pmod P .
$$
Assume $c\ge4$. Then there is an injection
$$
        \bigoplus_d K_d[\eta]\ \longrightarrow\
                 K_{N,c}[(\beta,\eta)]\pmod P .
$$
Here the target means the image of the highest space in the bracket algebra modulo $P$. In fact one may also discard every bracket containing both $y$ and $Z$ after the construction. If an input has monomials with at most $r$ linear brackets, the output is detected among monomials with at most $r$ linear brackets. This last statement applies to any nonzero sum of inputs having some such monomial.

**Proof.** For $h\in K_d[\eta]$ introduce a separate donor $(Y,U)$ of letters of the same kinds as $(y,Z)$. Form
$$
                  Y^\beta h(Z-yU/Y)
$$
and replace the degree-$\beta$ donor by the polarization of $F_t$. Explicitly the letter-equivariant map takes $Y^\beta$ to $F_t(y)$ and takes $(Y+\sum v_i U_i)^\beta$ to $F_t(y+\sum v_i Z_i)$. Multiply the resulting bracket products. The horizontal-strip bound gives degree at most $\eta_1$ in $U$, so the expression is polynomial. All the letters within $h$ undergo a linear substitution before the donor is replaced. Each factor is therefore in the derivative kernel. The simultaneous shear $Z\mapsto Z+yw,\ U\mapsto U+Yw$ fixes the donor expression, so the result is highest of type $(\beta,\eta)$. All brackets from $h$ have degree at most $\eta_1\le c$.

Set $P$ and the mixed brackets to zero. To see the remaining coefficients, regard the $\beta$ positions of a scalar monomial as distinct temporarily. For degree $e$ in $U$ choose $e$ positions of a monomial in $h$ and replace their transverse letters by $y$. Transfer the chosen letters to a uniformly chosen $e$-subset of the scalar positions, averaging over bijections. The sign is $(-1)^e$. This is exactly the substitution followed by polarization. By the degree bound one only needs $0\le e\le4$.

Every surviving transfer moves whole brackets in both directions, since otherwise mixed brackets result. A linear transverse bracket cannot move because it would become $P$. Every occurrence of $P$ in the scalar input must move and increases the number of linear transverse brackets. Thus take the smallest number of linear brackets among all monomials of the nonzero inputs $h$, and restrict to that count in the output. Only the reductions $F_t\bmod P$ occur, and the linear brackets of $h$ stay fixed. Before the transfers the polynomial at this count is nonzero. Indeed each $F_t\bmod P$ is nonzero, and the distinct $t$ give distinct numbers of pure scalar brackets.

On these monomials the exchange operator is
$$
                    1+T_2-T_3+T_4.
$$
There is no exchange of one position. For $e=2,3$ the two exchanged brackets must each have degree $e$, so the operators $T_e$ are diagonal with entries $n_e(F)n_e(h)/\binom{\beta}e$, where $n_e$ counts brackets of degree $e$ in the monomial. In particular $1+T_2$ has diagonal entries at least one.

For the norm that sums the absolute values of coefficients, the norm of $T_4$ on the input subspace is bounded by the largest absolute column sum there. With $t$ scalar brackets and $m$ nonlinear transverse brackets first suppose $m\ge3$. We have $t\ge3$ and $t+m\le N\le\beta$. Among $r\ge3$ nonlinear brackets there are at most $\binom r2$ choices of whole brackets of total degree four. Indeed one can use one quartic or two quadratics, and $n_4+\binom{n_2}2\le\binom r2$. Each chosen pair of subsets contributes a convex average of monomials divided by $\binom\beta4$. Consequently
$$
 \|T_4\|_1
  \le\max_{t,m}\frac{\binom t2\binom m2}{\binom\beta4}
  \le \frac{3\beta(\beta-2)}{8(\beta-1)(\beta-3)},\qquad
 \|T_3\|_1\le\frac{\beta^2}{4\binom\beta3}.
$$
If $m\le2$, at most two transverse choices occur for $T_4$, giving the bound $2\binom{\beta}2/\binom{\beta}4=24/((\beta-2)(\beta-3))$. The $T_3$ bound is unchanged. In either case the sum is less than one for $\beta\ge10$, by evaluation at ten and monotonicity. Thus no nonzero input polynomial at the selected count is annihilated. This proves the lemma. $\square$

For unlimited scalar sites $t\ge3$ there exists such an $F_t$ of degree $\beta$ precisely when $\beta-2t$ is zero or at least two. Indeed the assignment
$$
                  z_1^{u_1}\cdots z_t^{u_t}\longmapsto
                  \prod_i\frac{[y^{u_i+1}]}{u_i+1}
$$
on symmetric polynomials intertwines the simultaneous derivatives. The centered scalar ring on $t$ sites is polynomial on the elementary symmetric functions of degrees $2$ through $t$, evaluated after subtracting the mean. Thus the dimension at degree $\beta$ of the scalar kernel modulo $P$ is
$$
 [z^{\beta-t}]\left(\prod_{j=2}^t(1-z^j)^{-1}
      -\prod_{j=2}^{t-1}(1-z^j)^{-1}\right)
           =[z^{\beta-2t}]\prod_{j=2}^t(1-z^j)^{-1}.
$$
Here division by $P$ preserves the derivative equation. The cap $\beta-t+1$ is automatic by positivity.

## 3. Application to the fourth transverse width at large height

**Proposition.** Let $s\ge9$, $a=s+1$, $b=s+2$, $B=2s-2$, $\nu_1=4$, $l=\ell(\nu)$, and
$$
                          s+1\le 2l\le s+4.
$$
Then $J^T\ge I_s(s-4,\nu)\ge J^S$ in the notation of the site differential. In particular the ordinary inequality holds when $B+2\nu_1=2a+4$, $\nu_1=4$, $a\ge10$, and $2l\ge a$ for every $b\ge a$.

**Proof.** Write $x=s-4$, $\eta=(\nu_2,\ldots)$, $\mu=(B,\nu)$, $\alpha=s+1=b-1$, and $p=|\nu|\le 2s+8$. We have $l\le s-3$. By the site differential, Section 1, $J^T=[K_{b,s+1}]_\mu$ and $J^S\le I_s(x,\nu)$. Split the cost on the right into three terms:
$$
 I_s(x,\nu)\le
    \dim K_s(x,\nu)
       +\dim\mathcal I_{s-1,s-1}(x,\nu)
       + I_{s-2}(0,\eta).                                       \tag{2}
$$
The first summand is the ordinary difference of centered spaces. For the last one, on $s-1$ sites the cap $s$ is automatic. At degree exactly $s=x+4$ one site uses all the scalar letters and four transverse letters. Its leading coefficient is centered on the remaining sites. By removing a horizontal strip of size four from $\nu$ its remaining type is $\eta$ alone, once. The kernel of this extraction is the middle summand by symmetry, proving (2).

### 3.1. The middle summand

Use the centered differential on $n=s-1$ sites, with cap $s$ before differentiation. It is onto the middle summand, since $Y=x+n=2s-5$ and $2Y+p\le(n-1)s+1$. The shear can have degree at most four, and we claim that the fourth degree can be eliminated in the kernel of differentiation. This is the argument at $j=0$ of [the shear filtration](../missing-scalar/Proof.md), with a different number of sites. Here are the numerical checks.

The fourth graded piece has second and later rows $\rho=(Y+4,\eta)$, of size $D=Y+p$. Its dehomogenized monomials have some site of degree at most four since $D<5n$ by $p<3s$. For $2\le r\le n$ the needed cohomology conditions are
$$
                 D+\rho_{r-1}\le ns-r(s-4)+r-1.
$$
For $r=2$ this is $p\le s^2-7s+15$, true for $s\ge9$. For $3\le r\le n-1$ use $\rho_{r-1}\le4$ and the smallest right side in this range, $6s-11$. The requirement $p\le4s-10$ follows. For $r=n$, $\rho_{n-1}=0$ because $l\le s-3$, and the right side is $5s-6\ge D$. Thus the ordered-site resolution splits the highest products into terms with a site in at most four nonsingleton columns. All the taller columns are marked, so binary exchange and row replacement eliminate degree four exactly as there. This reasoning uses the cap $s-1$ on the differential target directly.

The remaining shear degree is at most three. Padding with $b-n=3$ linear brackets and using the recovering differential gives the required middle summand inside $K_{b,s}[\mu]$. Every monomial of its image has at least three linear brackets.

### 3.2. The degree $s+1$ contribution

Use the unique largest bracket of degree $s+1$ as in [the site differential, Lemma 3](../site-differentiation/Proof.md). The whole highest space of
$$
                   W_{s+1}\otimes K_{\alpha,s}
$$
at $\mu$ lifts at that degree, with independence modulo $K_{b,s}$, by the vanishing of $H^1(Q_{b,s})$ in that type. Here $W_j=\operatorname{Sym}^j(y,Z)$.

The multiplicity $\dim K_s(x,\nu)$ is a sum over types $\rho$ obtained by adding a horizontal $x$-strip to $\nu$. For each such $\rho$, the type $\sigma=\rho+(1)$, with one box added to the first row, occurs on the allowed Pieri path $\mu/\sigma$ of size $s+1$. Indeed $\rho_1\le s$, and the interlacing with $\nu$ is preserved on adding one to $\rho_1$. Multiplication by $P=[y]$ on $K_s[\rho]$ gives this cost inside $K_{\alpha,s}[\sigma]$. The initial cap is automatic. This pays for the first summand of (2) and leaves the quotient modulo $P$ available at every such path.

Now
$$
                  I_{s-2}(0,\eta)=\sum_{d=l}^{s-2}\dim K_d[\eta],
$$
since $\ell(\eta)=l-1$. Use the path $\mu/(\alpha,\eta)$ of size $s+1$ and the lemma with $N=\beta=\alpha$ and $t=\alpha-d\ge3$. Since $2d\ge s+1=\alpha$, take all these $d$ except $2d=\alpha+1$. The required scalar factors exist by Section 2, with cap at most $d+1\le s-1$. Their images in $K_{\alpha,s}[(\alpha,\eta)]$ are independent modulo $P$, as required.

### 3.3. The exceptional index

An index with $2d=\alpha+1$ requires even $s\ge10$, and $l=d=s/2+1$. Use the unique largest bracket of degree $s-2$ in $K_{b,s-2}$, so the remaining space is $K_{\alpha,s-3}$. The lifting conditions in type $\mu$ are
$$
           2B+p\le b(s-3)+1,\qquad B+p+4\le(b-1)(s-3)+2.
$$
Both follow from $p\le2s+8$, $s\ge10$. Take the Pieri path $\mu/(\alpha+3,\eta)$, and use Section 2 with $N=\alpha$, $\beta=\alpha+3$, $t=s/2$. Now $\beta-2t=4$. A scalar factor of cap at most seven exists. In the scalar correspondence of Section 2 use one pair with the sixth power of the difference, giving degree eight in brackets and nonzero reduction modulo $P$. Use pairs with squared differences for the remaining $t-2\ge3$ sites, together with one triple if needed. For a triple take the product of the three centered variables, giving degree six in brackets. The coefficient of the product of the three variables in that centered product is the permanent of the three-by-three centering matrix, equal to $4/9$. The factors have nonzero reductions modulo $P$, hence so does their product.

Every input on $d$ sites has at most two linear brackets by $\ell(\eta)=d-1$ and horizontal Pieri. The lemma therefore detects its output on at most two linear brackets. In the degree-$(s-2)$ marker quotient, taking the part with at most two linear brackets commutes with the letter action. The independence in that quotient therefore persists upon tensoring with $W_{s-2}$ and taking the indicated highest path. This separates all the exceptional contributions from the middle summand of (2), which has at least three linear brackets. The degree-$(s+1)$ contributions are independent of both by construction. This proves the first-difference claim.

For the ordinary assertion, if $2l\ge s+5$ use [the three-row-sum comparison](../three-row-sum/Proof.md) directly, since $B+4+\nu_2\le2s+6\le a+2l$. Otherwise apply the proposition at the adjacent step. All later steps up to $B$ satisfy the criterion of [the site differential](../site-differentiation/Proof.md) since $B-i+8\le i$ for $i\ge s+3$. Above $B$ the source is constant and the target nondecreasing. $\square$

## 4. Small heights at the fourth transverse width

We retain $s\ge9$, $a=s+1$, $b=s+2$, $B=2s-2$, $\nu_1=4$, $\alpha=s+1$.

**Proposition.** The same first-difference bound as in Section 3 holds for $4\le l\le s/2$. Consequently the ordinary comparison at $B+2\nu_1=2a+4$ and $\nu_1=4$ holds for every height when $a\ge14$.

The differential argument and primary degree-$(s+1)$ assignment in Sections 3.1–3.2 remain valid. They leave exactly the spaces
$$
                K_d[\eta],\qquad l\le d,\quad
                2d<\alpha\quad\text{or}\quad 2d=\alpha+1,         \tag{3}
$$
where both alternatives require $l\le d$. We produce the additional vectors inside $K_{b,s}[\mu]$ and distinguish them from the differential construction by using at most two linear brackets at their largest degree.

### 4.1. A lifting statement at small numbers of linear brackets

Let $J_m(N,C)$ be the subspace in $Q_{N,C}$ spanned by monomials with at least $m$ linear brackets, with $J_0=Q$. Derivatives can only increase this count on the surviving terms. Suppose $\sigma=(\beta,\eta)$, $\ell(\sigma)=l$, $\eta_1\le4$, and $C\ge3$. We have
$$
 \begin{split}
  2\beta+|\eta|-3&\le (N-3)C+1,\\
  \beta+|\eta|+3-2l&\le(N-l-2)C
 \end{split}
 \qquad\Longrightarrow\qquad [H^1(J_3(N,C))]_\sigma=0 .            \tag{4}
$$
We only use this when $N\ge l+3$.

For $m>0$ resolve $J_m(N,C)$ by the alternating multiplication complex whose term of index $i\ge1$ is
$$
              \bigwedge^i W\otimes J_{\max(0,m-i)}(N-i,C).
$$
This is the Koszul complex for multiplication by the variables $[W]$ of linear brackets, restricted to total number of linear brackets at least $m$, including the exterior positions. It is exact. Indeed in each monomial degree it is the augmented simplex on the set of linear variables with nonzero multiplicity, which is nonempty. All maps commute with the derivatives.

Successive long exact sequences reduce the required vanishing to that for the terms of index $i$ in cohomology $i$. Resolving the smaller positive $J$ indices in turn leads to $H^t(Q_{N-r,C})$ with the tensor factors from the exterior powers retained, of total exterior degree $r\ge3$. The cohomology degree satisfies $t\ge r-2$, because every resolution step of index $i$ increases it by $i-1$, and there are at most three steps. For a type $\theta$ on the $Q$ cohomology we have $\theta\subseteq\sigma$ and $|\theta|=|\sigma|-r$.

Use the constant-bracket resolution of $Q$ from the site differential. The ordered-site cohomology bound of Section 3 of the shear filtration applies to symmetric sites by taking invariants under finite permutations. It suffices to consider $H^u(P_{N-i,C})$ with $(i,u)=(r,t)$ or $(r+1,t+1)$. When $i=3$, necessarily $r=3$, and $|\theta|+\theta_u\le2\beta+|\eta|-3$, so the first inequality in (4) suffices. If $i\ge4$, then $u\ge i-2\ge2$. There is nothing to check when $u>l$ by exterior Pieri. Otherwise $i\le l+2$ and
$$
             |\theta|+\theta_u\le\beta+|\eta|-i+5
                                      \le(N-i)C+i-2 .
$$
The second inequality here is strongest at $i=l+2$ since $C\ge3$, and is guaranteed by (4). This proves (4).

Thus on this type any derivative-invariant class with at most two linear brackets, meaning a class modulo $J_3$, lifts to the derivative kernel without the restriction. Highest vectors lift by complete reducibility.

### 4.2. The construction

Filter each space (3) by its minimum number $m$ of linear brackets. Every monomial has at most four by $\eta_1\le4$ and at most $d-l+2$ by $\ell(\eta)=l-1$, since the linear brackets merge to a single row. Choose representatives of successive quotient bases. Their parts with exactly $m$ linear brackets are independent for each $(d,m)$.

First let $m\le2$. For $2d=\alpha+1$ use Section 3.3, with the detection at at most two linear brackets now following from the chosen quotient. For $2d<\alpha$ take a largest bracket of degree $j=2d\le s$ in the target. The Pieri path left by removing this bracket from $\mu$ is
$$
                        \sigma=(2\alpha-j,\eta).
$$
It is allowed since $4\le j\le s$. Use the product lemma with $N=\alpha$, $t=\alpha-d$ and $\beta=2t=2\alpha-j$. A scalar factor with cap four and reduction $[y^2]^t$ up to scaling comes from pairs with squared differences and, if needed, one triple with the product of centered variables. Thus the cap $C=j-1$ suffices. This produces the required independent vectors on the path, detected at linear count $m\le2$ by the lemma.

Now take $m=3,4$. Put
$$
       r=m-2,\quad t=\alpha-d-r,\quad
       j=2d-3r,\quad C=j-1,\quad \beta=2t+5r=2\alpha-j .
$$
Since $d\ge l+r$ and $2d\le s+2$ we have $2l-2\le j\le s-1$, hence $j\ge6$, and $t\ge3$. The required path is again $\sigma=(\beta,\eta)$ after removing a $j$-strip from $\mu$.

Form the product construction of Section 2 with a scalar factor of degree $2t$ and $t$ brackets as in the preceding paragraph. The initial highest vector has type $(2t,\eta)$, cap four and $\alpha-r$ brackets. The substitution and polarization make sense since $2t\ge6$. We verify independence below without needing $2t\ge10$ or $\alpha-r\le 2t$.

Use a derivation $U$ of the positive bracket algebra defined on a generator by
$$
             U[f]=(y(z)-y(z'))^5\big(f(z)-f(z')\big).
$$
Here a two-site polynomial denotes its bracket product, dropping terms constant in either site. Constants are killed by the formula. A simultaneous translation fixes the first factor and translates both arguments of the second, so the operation commutes with simultaneous derivatives. It also commutes with all transverse raises and the shears to $y$. Hence $U^r$ gives a highest vector of type $\sigma$ on $\alpha$ brackets, at first without a cap.

One application can reduce the linear count by at most one, and this requires acting on a linear bracket. The product before applying $U^r$ has at least $m$ linear brackets because all substitutions preserve bracket degrees, and scalar terms with linear brackets have additional ones. At linear count $m-r=2$, therefore, every application acts on a linear bracket and produces two nonlinear brackets, of degrees between two and four. In particular this whole component has cap four. The class modulo $J_3$ is defined with cap $C\ge5$ and is derivative-invariant there. Indeed the omitted terms cannot contribute to the derivative at two or fewer linear brackets. The class lifts by (4), whose inequalities we check below.

### 4.3. Detection

At the two-linear part discard $P$, all pure scalar brackets except $[y^2]$, and all mixed brackets except the vector $[y^3Z]$. Read off the component with exactly $r$ mixed brackets. For linear inputs, the only surviving operation that lowers the count is
$$
                    [Z_i]\ \longmapsto\ 20[y^2][y^3Z_i] .
$$
This follows by expanding the fifth power. In particular an input $P$ in this operation gives zero. Each of the $r$ applications must supply one mixed bracket, so before the operations there were none. Up to the nonzero multiplier $20^r[y^2]^r$, the readout is the $r$-fold polarization of the $m$ linear transverse brackets into the independent variables $[y^3 Z_i]$. This is injective, as one sees by setting these variables equal to $[Z_i]$ in the polarized part.

Before that polarization the readout uses only scalar brackets $[y^2]$, no mixed brackets and no $P$. In the complete-exchange calculation of Section 2 only $e=0,2,4$ can occur. Only quadratic brackets can be exchanged, on either side. The term $1+T_2$ is positive diagonal as before. The number of nonlinear transverse brackets is $d-m=d-r-2\le t-1$. Hence
$$
         \|T_4\|_1\le
        \frac{\binom t2\binom{t-1}2}{\binom{2t}4}<1\qquad(t\ge3).
$$
The input part with $m$ linears is therefore recovered injectively.

At a fixed marker $j$, the cases $r=1,2$ cannot coincide by parity, and $j,r$ recover $d,m$ when $r>0$. The exceptional assignment for $m\le2$ uses $j=s-2$ at even $s$, hence cannot coincide with $r=1$ or with $r=2$ (for which $j\le s-4$). If it coincides with another assignment having $m\le2$, the product lemma applies to these $d$ together, with the same $N,\beta$.

The only other possible coincidence between $m\le2$ and $r>0$ has $r=2$ and an ordinary $m\le2$ assignment at $j=2d'$ with $2d'<\alpha$. First read off the terms with at most two linears, no $P$, no mixed brackets and no scalar brackets except $[y^2]$. This kills the $r=2$ assignment, since at count two each action must lower the linear count, which after those specializations either produces a mixed bracket or vanishes. It is injective on the other assignment by the same $1+T_2+T_4$ argument, now using $d'\le\alpha-d'-1$. Thus those inputs are separated before detecting $r=2$.

The projection to the part with at most two linears is equivariant for the letter group. The further specializations only witness independence in this projection on the residual highest spaces. Tensor with the degree-$j$ bracket and use Pieri. The resulting classes remain independent at that linear count in the degree-$j$ quotient. Lift with that largest bracket, using the vanishing checked next. Taking $j$ in descending order in any dependence proves joint independence modulo the differential construction, whose monomials all have at least three linears.

### 4.4. Numerical bounds

For $r>0$ we have $j\ge2l-2\ge6$, $C=j-1\ge2l-3$, $\beta=2s+2-j\le2s+4-2l$, and $|\eta|\le4l-4$. The first margin in (4) at $N=s+1$ is at least
$$
          (s-2)(2l-3)+1-(4s+4-3)
                   =(s-2)(2l-3)-4s .
$$
This is nonnegative for $l\ge4$, $s\ge10$. At $s=9$, $l=4$ and $2d\le11$ force $d\le5$, so $r=1$ and $j\ge7$, which suffices. The second margin is at least
$$
            (s-l-1)(2l-3)-(2s+3).
$$
It is increasing for $4\le l\le s/2$, by differentiating in $l$, so it is at least $3s-28$. This is nonnegative at $s\ge10$, and $s=9$ again has $C\ge6$, which suffices.

For every assignment the lift at marker $j$ uses $2B+p\le bC+1$ and $B+p+4\le(b-1)C+2$. The first margin is at least
$$
             (s+2)(2l-3)+1-4s+4-4l=s(2l-7)-1>0.
$$
The second follows by the same substitutions. This completes the first-difference assertion.

Finally for $l\le3$ and $s\ge13$, the first inequality of the shear criterion at $k=3$ reads $2s>p+3l+3$, which follows from $p\le4l$. The second inequality there follows as well. The previous section handles the higher range of $l$, and the subsequent steps are unchanged. This proves the ordinary assertion. $\square$

## 5. Finite endpoints

**Corollary.** The ordinary comparison holds for all $b\ge a\ge4$ when $\nu_1=4$ and $B+2\nu_1=2a+4$.

Indeed $a=4$ gives $B=4$ and no steps at or below $B$ after the square. Otherwise set $s=a-1\ge4$. The only step required is $b=s+2$ as explained in Section 3. At $l\ge s-1$ the general marker argument in Section 1 of the shear filtration applies. The preceding propositions leave only $4\le s\le8$ and $9\le s\le12$ with $l\le3$ in this latter range. Omit the labels covered by the three-row-sum result or by the two inequalities of the shear criterion at $k=3$. The script [exchange_small.py](exchange_small.py) checks each remaining label by the [Newton recurrence](../linear-output/characters.py) in the Schur basis. It gives the following totals.
$$
\begin{array}{r|r|r|r}
a&\text{labels}&\sum S_b&\sum T_b\\ \hline
5&5&34&61\\
6&15&457&990\\
7&33&5059&12158\\
8&64&48597&122759\\
9&101&410840&1048000\\
10&10&147151&179746\\
11&8&393403&453123\\
12&4&675192&755910\\
13&1&445418&491603
\end{array}
$$
All comparisons hold individually. $\square$
