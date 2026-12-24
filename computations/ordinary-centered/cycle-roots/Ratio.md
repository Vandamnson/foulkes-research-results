# A transition formula in terms of the entire diagram below row two

This proposed asymptotic formula uses [the simultaneous comparison](Proof.md) at the level of individual steps. It allows the number of long rows and long columns to grow. The two correction sums start at quadratic order, so a long list of lengths can affect the limit even if each length divided by $a$ tends to zero.

## 1. Statement

Write $S,T$ as in [the main proof](Proof.md#1-statement), $b=a+g$ with $1\le g=o(a)$, $B=\lambda_2$, $R=a^2/B$ and $\mu=(\lambda_3,\lambda_4,\ldots)$ of area $D_0$. Suppose
$$
 \begin{gathered}
 R\to\infty,\qquad R=O((\log a)^2),\qquad
           \frac{D_0}{a\log R}\longrightarrow\delta\in[1,\infty),\qquad
           \mu_1\gtrsim \frac{a}{1+\log R},\\
 \ell(\lambda)\le(1-\varepsilon_0)a,\qquad
        \sum_i(\mu_i/a)^2+\sum_j(\mu'_j/a)^2=O(1)                              \tag{1}
 \end{gathered}
$$
for fixed $\varepsilon_0>0$ and finite $\delta$. For some fixed $0<\epsilon<1$ and $k=\lfloor a^{\epsilon/10^{31}}\rfloor$, assume also
$$
 \max(\lambda_{k+1},\lambda'_{k+1})\le a^{1-\epsilon},\qquad
               \sum_{i>k}(\lambda_i-k)_+\gtrsim a\log R .                     \tag{2}
$$
The latter sum is the area outside the union of the first $k$ rows and columns.

For $a<n\le b$ use
$$
 \begin{gathered}
   c_i=\mu_i/n,\qquad h_j^0=\mu'_j/n,\qquad
   \psi(x)=x-\log(1+x),\quad \phi(x)=-\log(1-x)-x,\\
   B_n^*=\frac{D_0}n-\log\frac{n^2}B-\sum_i\psi(c_i)+\sum_j\phi(h_j^0),\\
   V(h)=\log\max_{|I|\ {\rm even}}\prod_{j\in I}\frac{h_j}{1-h_j}.
 \end{gathered}
$$
The maximum uses finite subsets, including the empty one.

**Theorem 3.** Under (1)–(2), eventually $0<S<T$ and
$$
           \boxed{\qquad \frac{\log(T/S)}g
                =\frac1g\sum_{n=a+1}^b\max\{V(h^0),B_n^*\}+o(1).\qquad}       \tag{3}
$$
For fixed $g$ one may set $n=a$ in both arguments on the right. Indeed the total area term then changes by $O((\log R)/a)$, the two sums by $O(1/a)$ by (1) and their derivatives, and the maximum by $o(1)$ as justified in Section 4.

If only finitely many nonzero row and column fractions survive with the remaining square sums tending to zero, this includes [the previous transition at $\delta\ge1$](../middle-columns/Ratio.md#1-setup-and-limit-laws) under its fixed-list hypotheses. In that case the previous area was the area away from those long parts. Moving to $D_0$ adds their linear contributions. For each row the correction then leaves $\log(1+c_i)$, and to each column $-\log(1-h_j^0)$.

## 2. Reduction to the count radius

Use the cutoff in [Section 3 of the main proof](Proof.md#3-a-single-cutoff-at-that-step) for (1) of that proof. There are no absorbed columns since the height is at most $(1-\varepsilon_0)a$. This use needs no hypothetical failure. The first row is asymptotic to $a^2$ by (1) above, and $q=\lambda_3$ lies between a constant times $a/(1+\log R)$ and $O(a)$. The simultaneous cutoff can be chosen using only the bounds on row $k+1$ and column $k+1$. Thus $t,m\le k$, the retained row lengths and column heights satisfy (5) there, and the remaining diagram $\gamma$ has area
$$
            D=D_0-\sum_{i=3}^t\lambda_i-\sum_{j=1}^m h_j\asymp a\log R,
                    \qquad h_j=\lambda'_j-t.                                 \tag{4}
$$
The lower bound follows from (2). There is one large sign, positive, with mark $p=p_+$. The first inequality of (8) of the main proof holds directly since $D\gg a$, and the second uses only the leading sizes. This gives [the real estimates](Proof.md#4-the-real-minimum) and all the local and global coefficient estimates.

Grouped steps (4) of the main proof therefore give strict increase, followed by weak increases at fixed inner degree. To compute the ratio instead take all unit steps $(n-1,f+1)\to(n,f)$ with $n+f=a+b$, adjusting only the first row. At each step let $z_n$ be $z$ at $P_0$ for the new endpoint. We have
$$
          \frac{\text{old multiplicity}}{\text{new multiplicity}}
                                 =z_n(1+o(1))                                \tag{5}
$$
with both multiplicities positive. This is the [unchanged-list calculation](../middle-columns/Ratio.md#2-reduction-to-a-single-radius) with the present estimates. More explicitly, keep the same list including the empty-subset row for both integrands of [the sign proof](Sign.md#2-lists-and-their-stationary-points), giving zero old coefficient at $l=n$. Compare the new coefficient to the old divided by $z_n$. The two multipliers for a close list are one and $(z/z_n) Z_{f+1}/Z_f=1+o(1)$ on the complex neighborhoods used in (3) there, by the displacement estimates and $\mathcal E=o(1)$ from (10) of the main proof at $r_0=0$. Also $l<n$ for close lists by the count derivative. The same real ratio stays bounded on the crossing and nonclose displacements. Thus [the relative integral (4)](Sign.md#3-the-relative-estimate) and its positive lower bound after summation apply independently, with the same leading values. This argument never divides an error by $x^{r_0}$, so it does not require $n-a=o(a/R)$. All uses of the cap bounds need only $f\sim a,\ f\ge a$ and $e=1$. The estimates are uniform along every sequence of steps.

## 3. Counting the unmarked sites

Work at $P_0$ and omit the index on $z_n$. Define
$$
   A=\sum_I z_I,\qquad Y=\prod_{i=3}^t(1-x_i)^{-1},\qquad
   \ell=\frac{L_\infty}n=\frac{A Y e^p}{n(1-x)},\qquad
   r_j=\frac{y_j}{1+y_j},\quad P_I=z_I/A .
$$
Thus $P_I$ is the product probability with success parameters $r_j$. Write $q_I$ for the unmarked count at $I$ divided by $n$. Set $E=\exp(-c_0\sqrt R)$ for a small fixed $c_0>0$, and $\Delta=e^{-p}+E$.

The following first-moment estimates extend [the fixed-list calculation](../middle-columns/Ratio.md#3-first-weights-and-the-residual-count). We give the dependence on the number of coordinates. The mean number of marks conditioned on a positive count at a single site is at most $1+p$ by the truncated exponential series, so $p\ge D/n-1$. The cap removes an $O(E)$ fraction of the unrestricted first weights and of each nonzero first moment within each subset. Tilt degree by $\alpha/2$. The second-axis factor increases by at most two, all others together by $\exp(O(\alpha(tR^3+p)))=1+o(1)$ by (9) of the main proof, with individual tilted means within constant factors. Use $\alpha(f-m)\gtrsim\sqrt R$. Consequently
$$
       D/n=p\ell(1+O(E)),\qquad 1\ge\ell(1-O(\Delta)),\qquad
             \ell\asymp 1,\quad p\asymp\log R,\quad \Delta\log R=o(1).          \tag{6}
$$
For the lower bound on $\ell$, when all $z_I<1/2$ compare occupations with first weights directly. Otherwise $A\ge e^W/2$ and $X\gtrsim a/((1+W)R)$ give $p+W-\log(1+W)\le\log R+O(1)$ since $Y\ge1$. Then use (4).

The marked terms alone supply at least $1-O(\Delta)$ of the unrestricted scalar first moments. For $i\ge3$ put $C_i=M'_i/n$. Thus $x_i/(1-x_i)=O(1)$ uniformly by (1). At a positive later exponent the unmarked symmetric occupation is at most a constant times its first weight since the starting weight is at most one and $x_i$ stays away from one. For the second exponent the line moment is bounded by $O(X)$ times the unrestricted first weight sum by [the geometric estimate](../middle-columns/Radii.md#3-sizes-and-comparison-of-the-caps). Exterior occupations are at most their first weights. Hence
$$
       X\sim B/(n\ell),\qquad
            \frac{x_i}{1-x_i}=\frac{C_i}{\ell}(1+O(\Delta)),\qquad
            \log Y=\sum_{i=3}^t\log(1+C_i/\ell)+o(1).                         \tag{7}
$$
Here $\sum C_i=O(\log R)$ absorbs the relative errors. Put $H_j=h_j/n$ and $q_j^*=\sum_{I\ni j}q_I$. The count equations give
$$
 \begin{gathered}
       \sum_I q_I=1-\ell+O(\Delta),\qquad
             H_j=\ell r_j(1+O(\Delta))+q_j^*,\\
        q_I\le\ell P_I e^{-p}\quad(I\text{ odd}),\qquad
        q_I\le\ell P_I e^{-p}/(1-z_I)\quad(I\text{ even}).                    \tag{8}
 \end{gathered}
$$
In particular $\sum r_j=O(\log R)$, $\sum r_j^2=O(1)$ by (1) and (6).

An important point for growing lists is that
$$
                    U_q:=\sum_j q_j^*=\sum_I |I|q_I
                               \le C\sum_I q_I+o(1).                          \tag{9}
$$
For odd subsets and even subsets of weight at most $1/2$, sum the product probability in (8) with $|I|$, at cost $O(e^{-p}\sum r_j)=o(1)$. Every remaining subset has bounded cardinality. Indeed if $W\le1$, each included bit with negative log odds must have $y_j\ge1/(2\exp(1))$, since all other factors together give weight at most $e^W$. There are boundedly many such or larger bits by $\sum r_j^2=O(1)$. If $W>1$, its maximizing subset is odd, and each bit change reduces weight by a factor below $e^{-W}$ by the even constraints. Subsets at distance two or more have weight at most $e^{-W}<1/2$. The maximizing subset has bounded cardinality by the same square sum. This proves (9).

## 4. The transition

Since $z=A\prod(1-r_j)$, (6)–(8) give the identity up to additive $o(1)$
$$
 \begin{aligned}
 -\log z={}& \frac{D_0}n-\log\frac{n^2}B+
     (1/\ell-1)\frac{D_0}n - 2\log\ell-\frac{U_q}{\ell}\\
             &\qquad -\sum_{i=3}^t\psi(C_i/\ell)+\sum_{j=1}^m\phi(r_j)+o(1).
 \end{aligned}                                                               \tag{10}
$$
Indeed the expression before isolating the linear terms is
$p-\log(n^2/B)-2\log\ell+\log Y-\sum_j\log(1-r_j)+o(1)$.
Equation (4) and $\sum C_i+\sum H_j=(D_0-D)/n+O(t^2/n)$ give (10). The errors in summing the bit equations cost $O(\Delta\sum r_j)=o(1)$.

Write $V(r)$ for the even maximum in Section 1 using these $m$ bits. The constraint $\max_{I\ {\rm even}} z_I<1$ gives $-\log z\ge V(r)$. Work along subsequences. If that maximum stays bounded away from one, (8) gives $\ell=1+O(\Delta)$. If it approaches one then $-\log z=V(r)+o(1)$ and
$$
            V(r)\le\sum_{r_j>1/2}\log\frac{r_j}{1-r_j}
                    \le \sum_j\phi(r_j)+O(1)
$$
since there are boundedly many positive log odds. In (10) the row correction is bounded by $\sum C_i^2/(2\ell^2)=O(1)$ and $U_q=O(1)$ by (9). It follows that
$$
                    D_0/(n\ell)-\log(n^2/B)\le O(1).
$$
As $\delta\ge1$ this forces $\ell\to1$ in the latter case too, by (6). These two alternatives cover all subsequences after extraction.

We now have $U_q=o(1)$ and the vectors $H$ and $r$ differ by $o(1)$ in Euclidean norm by (8), since $\|r\|=O(1)$ and $\|q^*\|\le U_q$. In particular $r_j\le 1-\varepsilon_0/2$ eventually. The correction $\sum\phi(r_j)$ changes by $o(1)$ on replacing $r$ by $H$, by the derivative bound $|\phi'(u)|\le C u$ on this interval and Cauchy–Schwarz. The row correction changes by $o(1)$ on removing $1/\ell$ by $|\psi'(u)|\le u$. The same reasoning permits replacement of $C_i$ by $\mu_{i-2}/n$, and $H_j$ by $\mu'_j/n$, since each entry changes by $O(t/n)$. Beyond these lists the omitted square sums are $O(a^{-\sigma}\log R)=o(1)$ by the cutoff and the total area. This gives the sums in Section 1.

The even maximum also changes by $o(1)$ through all these replacements. On vectors with bounded square sum and entries in $[0,1-\varepsilon_0/2]$ there are boundedly many positive log odds, all bounded above. An optimizer may be chosen using at most these indices and one further index, by dropping pairs with nonpositive log odds. An index with log odds below minus the sum of all positive log odds cannot improve on the empty set. Thus nonempty optimizing lists of interest have all entries bounded below by a fixed positive constant. Perturbing in sup norm by $o(1)$ changes the objective on either chosen list by $o(1)$, comparing in both directions and padding by zeros. This also proves the continuity assertion for fixed $g$.

Consequently (10) reads
$$
              -\log z=B_n^*+(1/\ell-1)D_0/n+o(1).
$$
The second term is at least $-o(1)$ by (6). Away from the even poles it is $o(1)$ by $\ell=1+O(\Delta)$, and in the other alternative $-\log z=V(h^0)+o(1)$. As $-\log z\ge V(h^0)-o(1)$ throughout, the maximum in (3) follows in both cases. Summing (5) proves Theorem 3. $\square$

## 5. Two different limits with all fractions tending to zero

Take $g=1$, $B=\lfloor a^2/\log a\rfloor$, $L=\log R$, $u=\lfloor a/L\rfloor$, $m=\lfloor L^2/4\rfloor$ and $D_0=\lfloor a(L+\beta)\rfloor$ with fixed real $\beta$. In each example fill the first row to total size. For any residual area $A$ use a partition of that area with rows of length $\lceil\sqrt A\rceil$ and at most one shorter row.

* For the first $\mu$, take $m$ rows of length $u$ followed by this filling for $A=D_0-mu$.
* For the second $\mu$, take a first row of length $u$. Below it take the transpose of the construction with $m$ rows of length $u$ and filling area $A=D_0-(m+1)u$.

These are partitions eventually. Both have $D_0/a-\log R\to\beta$, and every row and column fraction of $\mu$ tends to zero. Taking $\epsilon=1/4$, $m+3=o(k)$ and $k=o(\sqrt a)$, so the first bound in (2) holds. Outside the first $k$ rows and columns the remaining area is $(3/4+o(1))aL$ since removing $O(k)$ rows and columns of the filling costs $O(k\sqrt{aL})$. In the first example the row square sum tends to $1/4$ and the column square sum to zero. The filling contributes $O((aL)^{3/2}/a^2)=o(1)$ to each, and the $m$ added rows alone have column square sum $um^2/a^2=o(1)$, so their cross term with the filling is negligible by Cauchy–Schwarz. Transposition exchanges these limits in the second example, where the extra first row has negligible effect. Now $V=0$ and both correction functions are $x^2/2+O(x^3)$ as $x\to0$. Therefore
$$
          \boxed{\qquad
           \lim T/S=\begin{cases}
               \max(1,\exp(\beta-1/8))&\text{first family},\\
               \max(1,\exp(\beta+1/8))&\text{second family}.
           \end{cases} \qquad}
$$
In particular at $\beta=0$ the limits are $1$ and $\exp(1/8)$. The strict comparison in the first family uses the separate sign estimate.
