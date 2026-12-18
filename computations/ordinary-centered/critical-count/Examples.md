# Two checks at the count transition

## 1. Equal transverse rows

Take $q=1,c=2,r=3,l=0$ and
\[
        \alpha=(a(a-1)-2m,m,m),\qquad
        m=\left\lfloor\zeta(3)(a/\zeta(2))^{3/2}+\tfrac12\right\rfloor .
\]
Here $\zeta(j)=\sum_{h\ge1}h^{-j}$. The two main transverse scales are each asymptotic to $m^{1/3}$ and $N\sim m^{2/3}$. For negative spatial parameters $-u_1,-u_2$ the limiting pressure is
\[
      \Psi_z=\sum_{h\ge1}\frac{z^h}{h^3 u_1u_2}
\]
by integrating each term of the log series. At $z=1$ the two slopes are one for $u_1=u_2=\zeta(3)^{1/3}$. Thus
\[
       \lim N/a=\zeta(3)^{2/3}/\zeta(2),\quad
       v(1)=\zeta(2)/\zeta(3)^{2/3},\quad C(1)=\zeta(3)^{-2/3}.
\]
This is precisely the critical equation $\rho v(1)=1$. Formula (1) of [Comparison](Comparison.md) predicts
\[
                          T/S\sim a^2/(2\zeta(2)^2).
\]

[critical.py](critical.py) computes the finite coefficients with their actual caps, contractions and Weyl signs. For $k$ sites the symmetric power recurrence is $k H_k=\sum_{h=1}^k P_h H_{k-h}$ with $P_h$ the sum of mode monomials raised to the $h$th power. At one-site deficit $j$ the two transverse positive exponents lie in a triangle of width $f+j$. The script stores the second exponent in binary fields, retaining the first explicitly, and sums horizontal rows of these triangles. A field is larger than $n\binom{n+M-1}{n}$ where $M$ counts all available modes through the prescribed deficit. This bounds every intermediate nonnegative coefficient before division. The Euler recurrence and mixed checks verify small outputs independently. All cases in [the record](critical.txt) have a nonnegative gap. At $a=30$ the ratio relative to the equivalent is about $1.454$. These are small parameters for the asymptotic.

To isolate a finite correction, [diagnostic.py](diagnostic.py) uses the infinite nonempty positive product with equal unshifted spatial radii $e^{-u}$. It solves the exact spatial mean equations numerically, lowering $z$ from one only if the expected count exceeds $b$. Its diagnostic is the scale factor $z/(2(1-e^{-u})^4)$ from the derivative in [Extraction](Extraction.md) and the site ratio. It omits centered shifts and other finite corrections. At $a=30$ this factor is about $1.410$ times the equivalent. At $a=10^6$ it is about $1.00232$ times the equivalent. The latter is a tilt computation only. There is no exact multiplicity reported at that size.

## 2. Two different types of count fluctuation

Independently take nonempty two-coordinate modes at radii $e^{-1/A},e^{-1/B}$ with $z=1$, $A\ge B$. The $j$th cumulant of the count is
\[
       \sum_{h\ge1} h^{j-1}
         \left(\frac1{(1-e^{-h/A})(1-e^{-h/B})}-1\right)
\]
by repeated logarithmic differentiation. At $A=B\to\infty$ the variance is at least of order $A^2\log A$ by summing through $h=A$. The largest standard deviation of any one mode is $O(A)$, so the normalized count limit in [Limit](Limit.md) is Gaussian.

At $A=t^3,B=t$ the modes with second exponent zero alone give variance asymptotic to $A^2\zeta(2)$, by dominated convergence applied to $\sum_{i\ge1} e^{-i/A}/(1-e^{-i/A})^2$ divided by $A^2$. The other modes have variance $O(B^2+AB\log(2B))$. Indeed sum $h(1-e^{-h/A})^{-1}/(e^{h/B}-1)$, using $(1-e^{-h/A})^{-1}\le1+A/h$ and splitting at $B$. Thus the standardized count has limiting distribution
\[
            \frac{1}{\sqrt{\zeta(2)}}\sum_{i\ge1}\frac{E_i-1}{i}
\]
with independent unit exponentials. Its skewness and excess kurtosis are $2\zeta(3)/\zeta(2)^{3/2}$ and $6\zeta(4)/\zeta(2)^2$. The log series with the same bounds for higher powers of $h$ verifies convergence of these cumulants as well. The terms with nonzero second exponent cost $O(B^j+AB^{j-1})$ for $j>2$.

The [diagnostic](diagnostic.txt) truncates the real series at $48A$ for this test. Even at $A=B=4096$ the excess kurtosis is about $0.103$, decreasing to $0.082$ at $16384$. The unequal case at $t=64$ gives $2.397$ against the prediction $2.4$. These double-precision diagnostics do not give certified error bounds.

