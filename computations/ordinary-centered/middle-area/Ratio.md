# A transition formula with linear third row

This note uses the [coefficient and sign calculation](Proof.md) and the [small-area argument](Small.md). Both are research drafts. We state the size assumptions explicitly. For this calculation they are hypotheses, so no reduction from a hypothetical failure is needed.

## 1. Direct comparison and ratios

Let $a\to\infty$, $b=a+g$, $1\le g=o(a)$, and $\lambda\vdash ab$ with
$$
   B=\lambda_2,\quad R=a^2/B\to\infty,\quad R\lesssim(\log a)^2,\quad
          \frac{a}{1+\log R}\lesssim\lambda_3\lesssim aR^2,\qquad
                             \sum_{i\ge3}\lambda_i\lesssim aR^3 .             \tag{1}
$$
Suppose either of the size tests (1) or (2) of [the main proof](Proof.md#1-statements) holds. In particular we may take any fixed number of leading rows and both height and next row at most $a^{1-\epsilon}$ for fixed $\epsilon>0$. As before $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

**Theorem 3.** Under (1) and the indicated size test, $0<S<T$ eventually. If also $\lambda_3=O(a)$ then
$$
     \boxed{\displaystyle \log(T/S)=
         \sum_{n=a+1}^b\left(\log\frac B{n^2}
                        +\sum_{i\ge3}\log(1+\lambda_i/n)\right)_+ + o(g) .}    \tag{2}
$$
For fixed $g\ge1$ this gives
$$
          \boxed{\displaystyle \frac TS\sim
             \left(\max\left\{1,\frac B{a^2}
                           \prod_{i\ge3}(1+\lambda_i/a)\right\}\right)^g .}   \tag{3}
$$
The strict inequality when the prediction tends to one uses the sign comparison. It does not follow just from the asymptotic equivalent.

The [earlier formula for short third rows](../third-row/Third.md#1-results) allows different size tests, in particular much larger lower sides in some ranges. It requires a negligible third row relative to its fixed-point scale. Here row three and several further lengths can be proportional to $a$. For diagrams in our size range, replacing the denominator $n$ for row $i$ by $n-(i-2)$ in the product changes its logarithm by $O((H/a)R^3)=o(1)$, by the derivative bound for each log. Thus the two product expressions agree up to the stated precision on their overlap.

### 1.1. Proof of the direct assertion

We have $\lambda_1\sim a^2$. The reduction to a choice of $t$ in Section 1.1 of the main proof uses only the lower bound on $\lambda_3$ after the size hypotheses. All the bounds in (3) of that proof hold by hypothesis.

Apply the strictly increasing steps (5) of the main proof, in either area range. The objective at the first row and all subsequent labels stays legal. Pure outer increases at the end preserve the inequality. This gives $S<T$. Positivity of $S$ will follow along with a formula valid for both area ranges, without requiring the extra hypothesis for (2).

## 2. Ratio of consecutive multiplicities

Now use **all** unit steps $(n-1,f+1)\to(n,f)$ with $n+f=a+b$, starting at $(a,b)$. Keep every length after the first unchanged. For each $n$ let $z_n$ be the $z$ radius at $p_0$ in [Section 3](Proof.md#3-the-real-point) at $(n,f)$, or in [the small-area calculation](Small.md#1-the-exact-coefficient-and-the-point) when $D\le a^{1-\delta}$. We claim, uniformly in $n$,
$$
                \frac{\text{old multiplicity}}{\text{new multiplicity}}
                                      = z_n(1+o(1)).                         \tag{4}
$$
Both multiplicities are eventually positive.

Indeed $n,f\sim a$ suffices for the real point, the cycle estimates, the angle bounds and the localization of the new product. The condition $n-a=o(a/R)$ in the sign proof was needed to save a cap error after dividing by $x^r$. For a ratio, compare the same scalar count $r$ on the two sides. For $r=n$ the old term has zero coefficient, by its count exponent. Relative to $H_r$ in [the paired integral](Proof.md#5-pairing-the-counts) the two multipliers are one and
$$
                        z\,\frac{g_r(f+1)}{g_r(f)}
                                      \frac{Z_{f+1}}{Z_f}.
$$
By the uniform cap estimates and the product in (17) there, the latter is $z_n(1+o(1))$ on the same complex balls about every close point. Here $z/z_n=1+o(1)$ since the log coordinates moved by $o(1)$. After dividing the old product by $z_n$ its real comparison is bounded uniformly, even on the displaced tori for nonclose indices. Use the two modulus bounds separately as in Section 5.1 there.

Thus the alternating integral (19) gives the same positive leading term for each close index after normalizing the old side by $z_n$. The only change is the multiplier, now one or $1+o(1)$ analytically with the same symmetry. There is no close $r=n$ by the count lower bound (15). The rounded index from Section 6.1 there gives the same lower bound on the scale of the sum. This proves (4), including positivity. The estimates are uniform since they hold along every sequence of selected steps. Hence
$$
                            \log(T/S)=\sum_{n=a+1}^b-\log z_n+o(g).             \tag{5}
$$

## 3. Determining the count radius

Assume $\lambda_3\le C_0 a$ and work at $p_0$. Suppress the subscript $n$ on $z_n$. Use $y=0$ in the small-area calculation. With the real notation of the main proof set
$$
       m_i=\frac{x_i}{1-x_i}\quad(i\ge3),\qquad
       P=e^y Y=e^y\prod_{i=3}^t(1+m_i),\qquad
                        P_{\rm obs}=\prod_{i\ge3}(1+\lambda_i/n).
$$
Under (1), uniformly,
$$
          \log P_{\rm obs}
               =D/n+\sum_{i=3}^t\log(1+M'_i/n)+o(1).                          \tag{6}
$$
Indeed the staircase differences cost $O(t^2/a)$. Beyond the retained rows the log expansion costs $O(\lambda_{t+1}D/a^2)=o(1)$ by (2) of the main proof. In the small-area range $D/n=o(1)$ as well.

Conditioning on each scalar direction gives $M'_i/n\le m_i$ for $i\ge3$ and $B/n\le x/(1-x)\le X$. In the large-area range $D/n\le y$, by deletion of one mark. By (10) of the main proof,
$$
           \frac{B}{n^2}P_{\rm obs}
               \le(1+o(1))\frac{XP}{n}
               =(1+o(1))\frac L{z n}\le\frac{1+o(1)}z .                     \tag{7}
$$
When $z\to1$ the positive log in (2) and $-\log z$ both tend to zero.

### 3.1. Away from the pole

It remains by subsequences to assume $z\le 1-\zeta$ for fixed $\zeta>0$. Then $L\ge\zeta n$, $X\asymp a/R$, and $P\gtrsim R$ by (10) and Section 3.1 of the main proof. Moreover $m_i$ are uniformly bounded. For the largest, $m_3$, use the first-weight conditional lower bound there, $q+t\gtrsim L\min(a,1/\beta_3)$ when $\beta_3\le1$, now with $q=O(a)$.

Extend the first weights to all degrees. Their mass is
$$
                        L_\infty=\frac z{1-x} P.
$$
Under their normalized law the exponents are independent geometric variables and the mark number is Poisson of mean $y$, or zero. The removal of total degrees above $f$ costs $O(\exp(-cR))$ relatively in the mass and each nonzero first moment. Indeed tilt total degree by $\alpha/2$. The axis-two ratio of geometric sums stays bounded, and the ratio on the remaining variables has log $O(\alpha(t+y))=o(1)$ by the bounded $m_i$. The tilted means divided by the original positive ones stay bounded, even for a small $x_i$ or $y$. Apply the exponential bound at degree $f$ using $\alpha f\gtrsim R$.

Only unmarked sites contribute weights above these first powers. The excess over the first weight at a site $w'=z x^u$ is at most $(w')^2/\zeta$. Extending also this upper bound gives, relative to $L_\infty$, at most
$$
           C_\zeta e^{-y}\prod_{i=3}^t(1+x_i)^{-1}
                             \le C_\zeta P^{-c_1}                              \tag{8}
$$
for some $c_1>0$. Indeed $\log(1+x_i)\ge c_1\log(1+m_i)$ on the bounded range, including at zero. For the same bound on each scalar first moment, the geometric means at squared parameters are no larger. There is no extra mark moment.

Put $\mathcal E=\exp(-cR)+P^{-c_1}$. Thus
$$
 \begin{aligned}
        n&=L_\infty(1+O(\mathcal E)),&
          B/n&=\frac{x}{1-x}(1+O(\mathcal E)),\\
        M'_i/n&=m_i(1+O(\mathcal E)),&
          D/n&=y(1+O(\mathcal E))
 \end{aligned}
$$
with the last identity omitted at small area. In particular $y+\sum m_i=O(R^3)$ by (1), and is also $O(\log P)$ by boundedness of the $m_i$. Therefore the total log error in (6) is $O(\exp(-cR)R^3+P^{-c_1}\log P)+o(1)=o(1)$. We have $P_{\rm obs}\sim P$, and
$$
                    \frac{B}{n^2}P_{\rm obs}
                      =(1+o(1))\frac{xP}{(1-x)n}
                      =\frac{1+o(1)}{z}.
$$
Together with (7) this proves the summand formula uniformly in (5), giving (2). For fixed $g$, replacing $n$ by $a$ in the summands costs $O(g(1+R^3)/a)$ each by (1), proving (3). $\square$

## 4. A family at the transition

Take fixed $g\ge1$, $c>0$, $\tau$ real, $b=a+g$,
$$
       B=\lfloor a^2/\log a\rfloor,\qquad
       \lambda_3=\lfloor ca\rfloor,\qquad
       D=\lfloor a(\log\log a+\tau)\rfloor .
$$
For the part below row three use rows of length $\lceil\sqrt D\rceil$ and one final remainder if needed, of total size $D$. Fill the first row to make size $ab$. Eventually the height and fourth row are at most $a^{2/3}$, so all hypotheses hold. Equation (3) gives
$$
                     \lim_{a\to\infty}T/S=
                                   \max\{1,(1+c)e^\tau\}^{g}.
$$
The transition occurs at $\tau=-\log(1+c)$. In particular a row of length $ca+O(1)$ changes the factor by $1+c$ before taking the positive part in logarithms. Replacing this row by small rows of the same total area would give a different expression.

For a comparison at exactly the same total area, leave rows one and two unchanged and redistribute **all** $D+\lfloor ca\rfloor$ subsequent boxes into a nearly square diagram by the same rule. The [formula for short third rows](../third-row/Third.md#1-results) applies to this second family. Its two lower sides are $O(\sqrt{a\log\log a})$, its area divided by $a$ is $\log R+O(1)$ and the fixed-point scale in that result is asymptotic to $a$. The log of its product below row two is $\log\log a+\tau+c+o(1)$ by expansion, including the row shifts. Its limit is therefore $\max\{1,e^{\tau+c}\}^{g}$. For
$$
                        -c<\tau<-\log(1+c)
$$
the first ratio tends to one and the second tends to a value strictly above one. The endpoint sizes, gap and area below the second row agree for each $a$.
