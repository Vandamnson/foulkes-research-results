# Small third rows at a subquadratic second row

This note completes the [growing-height comparison](Theorem.md) in the range
\[
 \begin{gathered}
   3a/2<m\le a^{2-\delta},\qquad
      2\le k\le\sqrt m\,a^{o(1)},\qquad t=a^{o(1)},\qquad b>a .
 \end{gathered}                                                       \tag{1}
\]
Here $\delta>0$ is fixed. We prove strict comparison. All estimates concern sequences with $a\to\infty$. Use $\mu=(m,\nu)$ with $\nu_1=k$ and $t=\ell(\mu)$. In particular $|\nu|=o(a)$ and the first rows are legal throughout. We combine the singleton shift from [the earlier count argument](../singleton-count/Pole.md) with the Schur-positive cancellation in [the finite calculation](../binary-asymptotics/Growing-tails.md). The point is to estimate errors **after** removing the common large power of the first variable.

## 1. A positive comparison series

Distinguish the first letter $u$ from $Y=(Y_1,\ldots,Y_{t-1})$. Write $X=(u,Y)$,
\[
 \begin{aligned}
 W(X)&=\prod_i(1-X_i),\qquad
 D=\prod_i(1-Y_i/u),\\
 Q_f(z,X)&=\prod_{1\le|\alpha|\le f}(1-zX^\alpha)^{-1},
       \qquad Q_f^\circ=(1-zu)Q_f,\\
 P(1,X)&=W(X)Q_\infty(1,X).
 \end{aligned}
\]
Write $[z^{\le l}]$ for a sum of coefficients through $l$. By first-row Weyl extraction and the empty mode, for $a\le h,f$,
\[
 M_{h,f}=[u^m s_\nu(Y)]\, DW\,[z^{\le h}] Q_f(z,X).
\]
Thus $T-S$ is the coefficient of $u^m s_\nu$ in $DW$ times the sum over $a<j\le b$ of
\[
 \begin{aligned}
   A_j&=[z^j]Q_a(z,X)
          =u^j\sum_{l=0}^j u^{-l}[z^l]Q_a^\circ(z,X),\\
   \text{minus}\qquad
   B_j&=[z^{\le a}]\,(Q_j(z,X)-Q_{j-1}(z,X)).
 \end{aligned}                                                       \tag{2}
\]
For the moment make two replacements
\[
             A_j\ \longmapsto\ u^j Q_\infty^\circ(u^{-1},X),\qquad
             B_j\ \longmapsto\ u^j Q_\infty(1,X)D^{-1}.
\]
Every mode of positive $u$-degree except $u$ itself in the first replacement gives a nonempty mode after division by $u$. The modes with zero $u$-degree give an additional product. Therefore
\[
 \frac{Q_\infty^\circ(u^{-1},X)}{Q_\infty(1,X)}
        =\prod_{\gamma\ne0}(1-Y^\gamma/u)^{-1}.
\]
Multiplication by $D$ removes exactly the factors with $|\gamma|=1$. The difference with these replacements, including $DW$, has coefficient
\[
 L=\sum_{j=a+1}^b [u^{m-j}s_\nu(Y)] P(1,X)
                 \left\{\prod_{|\gamma|\ge2}(1-Y^\gamma/u)^{-1}-1\right\}.      \tag{3}
\]
The identities are valid degree by degree in $Y$ as Laurent series in $u$, or on the convergent tori below. Each term is nonnegative by Schur positivity in $Y$, since the products are symmetric algebras of direct sums of symmetric powers with $u$ recording degrees.

Select $j=a+1$ and the term $u^{-1}h_2(Y)$ in braces. Choose any horizontal strip $\nu/\eta$ of size two, which exists since $\nu_1\ge2$. Put $r=m-a$ and $\omega=(r,\eta)$ omitting zeros. This is a partition since $r>m/3$ and $k=o(m)$. Pieri, then branching from the full alphabet by the horizontal strip $\omega/\eta$ of size $r$, give
\[
      L\ \ge\ [u^r s_\eta(Y)]P(1,X)
                        \ \ge\ [s_\omega]P(1,X).                  \tag{4}
\]
For branching, $\omega_1\ge\eta_1=\omega_2\ge\eta_2=\omega_3\ge\cdots$. The lower bound only spends two boxes of the entire secondary shape.

## 2. A lower bound with the same radii as the error

Take the spatial solution of [Prices](Prices.md) for $P(z_*,X)$ in $\ell(\omega)$ letters at $z_*=\exp(-a^{-3})$, with shifted slopes $\omega_i+\ell(\omega)-i$. There is no count equation. Write $x$ for the first radius, $y$ for the other radii and $M=z_*\prod(1-X_i)^{-1}$ at this point. Use $Y_i^*=X_i/(1-X_i)$ for the corresponding means. We claim
\[
 \begin{aligned}
 M&=\sqrt m\,a^{o(1)},\qquad
 -\log x=m^{-1/2} a^{o(1)},\qquad
 \prod_{i\ge2}(1+Y_i^*)=a^{o(1)}.                                 \tag{5}
 \end{aligned}
\]
Indeed the first slope is comparable to $m$, so $1+Y_1^*\le M/z_*$ and (1) of Prices imply $M\gtrsim\sqrt m$. Thus $Y_i^*\asymp(\omega_i+\ell(\omega)-i)/M$. If $M/\sqrt m$ exceeded any fixed positive power of $a$ on a subsequence, the sum of the means except the first would be $o(1)$, by (1) here and the height bound. Then $M\lesssim1+m/M$, a contradiction. The first two estimates follow and the last is their quotient. Here and below a subpower factor in an equality is two-sided.

We use the following spatial specialization of [Alternation](Alternation.md),
\[
      [s_\omega]P(z_*,X)\ \ge\
       \exp(-a^{o(1)})\, P(z_*,x,y)x^{-r}y^{-\eta}.                 \tag{6}
\]
For precision, take $\tau=\min(\delta,1/10)/50$. The spatial bounds (2)–(5) of Prices apply with no count variable in the Hessian or in the complex chart. In the proof of (5) there, discard only spatial frequency tails using the reserved spatial exponent. The count cutoff $1+a^3\log^2 a$ is still available and all surviving spatial frequencies have the required bound. The hypothesis on $V\min(1,\xi)$ there was used only for a scaled count frequency. The estimates $a^{1/6}\le M\le a^3$ and $Y_{\max}\le a^3$ hold by (5) here.

Use [Short](Short.md) with no cap and with both $W$ factors omitted. In (2) there delete the factors $1-\beta_j/B$, and in the proof delete the corresponding linear factors in $R(L)$. All remaining factors obey the same separation estimates, and the proof of (3) there is unchanged. In (3) of Alternation omit the count angle and its residual, with $z=z_*$ fixed. The Hessian is the main spatial block only. The complex displacement and maximum principle use just those spatial coordinates, preserving order and the positive real prefactor. The complement estimate (5) there already suffices since a spatial phase must be outside. This proves (6), including the case of a single main variable.

The ratio $P(1,x,y)/P(z_*,x,y)$ is $1+o(1)$. Integrate the count derivative from $0$ to $a^{-3}$ in negative log radius. The bound from $A_l-1\le(A-1)/l$ in Prices is $C M(1+\log(1/s))$ at $0<s\le a^{-3}$. If $\eta$ has fewer positive parts than $\nu$, pad it with zeros and append radii $a^{-6}$ in $y$ to restore all the variables. The extra log cost in $P(1)$ is $O(tM a^{-6})$, by summing the powers involving at least one new letter. All radii are bounded below by an inverse power of $a$. The Schur coefficient is stable on adjoining zero parts, and Schur positivity in the count series bounds the coefficient at $1$ below by that at $z_*$. Thus with the full torus,
\[
             L\ge\exp(-a^{o(1)})\,\mathcal E,\qquad
 \mathcal E=P(1,x,y)x^{-(m-a)} y^{-\nu}.                            \tag{7}
\]
Replacing $\eta$ by $\nu$ in this normalization costs only an inverse polynomial by the two-box choice.

## 3. Controlling the two replacements

Put $c=-\log x$. By (5), $ac\ge a^{\delta/2-o(1)}$. Each secondary price $-\log y_i$ is at least $a^{-o(1)}$, and $\prod_i(1-y_i)^{-1}=a^{o(1)}$. Several useful estimates follow. In the next displays comparison of absolute values is on the **whole torus** $|u|=x$, $|Y_i|=y_i$.

* For any fixed $C>0$, increasing all secondary log radii by $Cc$ changes their product of geometric sums by $1+o(1)$ in ratio. This follows by adding the log changes, bounded by $O(c\sum_i(1-y_i)^{-1})=o(1)$. In particular $D^{-1}$ at positive radii has size $a^{o(1)}$. Also $\log\prod_{\gamma\ne0}(1-y^\gamma/x)^{-1}\le a^{o(1)}$, since the sum of arguments and the largest reciprocal distance from one are both subpower.
* For the nonempty product at these spatial radii, the count derivative of $\log Q_\infty$ for count log radius from $0$ to $c/2$ is bounded by $\sqrt m\, a^{o(1)}$. The same holds for $\log Q_\infty^\circ$ from $c$ to $3c/2$. For the pure first axis sum the means $1/(\exp(jc-s)-1)$ at log radius $s$, starting at $j=1$ or $j=2$ respectively. The cost is $O(c^{-1}\log(2/c))$ by harmonic summation up to $2/c$ and a geometric tail. For modes with secondary letters, the maximum reciprocal distance is subpower and the sum of the arguments is at most $\sqrt m\,a^{o(1)}$ by geometric summation. Consequently increasing the count radius within either interval costs at most $a^{o(1)}$ in log. The latter interval starts with $Q_\infty^\circ(x^{-1},x,y)\le Q_\infty(1,x,y)\exp(a^{o(1)})$ by the shift identity.
* The sum of arguments at spatial degrees $>a$ for either product at its initial count radius is $\le\exp(-ac/3)$ eventually. Increase every spatial log radius by $c/2$. The full geometric sum is still at most $\sqrt m\,a^{o(1)}$, and the reserved exponent gives $e^{-ac/2}$. Thus deleting such modes costs at most $O(\exp(-ac/3))$ in log.

For $A_j$ in (2), the discarded terms with $l>j$ at the shifted radius cost a factor $e^{-jc/2}$ by increasing the count log radius from $c$ to $3c/2$. The degree truncation costs the third estimate. With the factor $x^j$ retained this gives
\[
       |A_j-u^j Q_\infty^\circ(u^{-1},X)|
                 \le x^j Q_\infty(1,x,y)\exp(-ac/4).               \tag{8}
\]
Use positivity of the series before Weyl extraction to majorize each difference.

For $B_j$ put $H_j(z,X)=\prod_{|\alpha|=j}(1-zX^\alpha)^{-1}$. The count tail in $Q_{j-1}(H_j-1)$ above $a$ has size at most
\[
 e^{-ac/2}Q_\infty(e^{c/2},x,y)(H_j(e^{c/2},x,y)-1)
           \le x^j Q_\infty(1,x,y)\exp(-ac/2+a^{o(1)}).
\]
Indeed the total argument on this layer is at most $e^{c/2}x^j\prod_i(1-y_i/x)^{-1}$. At count radius one we may replace $Q_{j-1}$ by $Q_\infty$ with the third estimate. The terms of degree two or more in the layer expansion cost at most the square of the total argument times a bounded constant by the geometric series. The linear term is $u^j\sum_{|\gamma|\le j}(Y/u)^\gamma$. Extending to all $\gamma$ has cost at most $x^j e^{-jc}\prod_i(1-e^{2c}y_i)^{-1}$. These bounds give
\[
            |B_j-u^j Q_\infty(1,X) D^{-1}|
                 \le x^j Q_\infty(1,x,y)\exp(-ac/4).               \tag{9}
\]

Sum (8)–(9), using $\sum_{j>a} x^j\le x^a/(1-x)$ regardless of $b$. The Weyl product on $Y$, $D$, $W$, and $1/W(x,y)$ together cost at most $\exp(a^{o(1)})$ in modulus, using the polynomial bounds on the radii and inverse distances. Extraction by integration and the inverse monomial $x^{-m}y^{-\nu}$ now give
\[
                  |T-S-L|\le \mathcal E\, e^{-ac/5}=o(L).
\]
This proves $T>S$ in (1). Comparing errors without the factor $x^j$ in **both** (8) and (9) would fail at a large shift.

