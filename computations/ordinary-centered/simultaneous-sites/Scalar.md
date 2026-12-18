# Checking an actual projection at gap one

Local calculation, 15 December 2026. These checks concern [the simultaneous map](Injection.md), beyond testing a pair of multiplicities separately. Use $q=1$ and one row in each of the old alphabets $X,Y$. The initial positive row is $A$. Write $n=b$ and use the symmetric polynomial $\prod_i A_i$ for $D$. The input coefficients after removing the singleton generator are spanned by orbit sums of
\[
                             \prod_{i=1}^t (Y_i X_i)^{k_i}
\]
with $k_i\ge2$, $\sum k_i=M$. It suffices in these tests to check injectivity on the entire span, even if the specialized source uses only part of it.

Let $E=\sum A_i\partial_{Y_i}$ and $F=\sum Y_i\partial_{A_i}$, mutual adjoints. On bidegree $(n,M)$ with $n\ge M$, the raising projection is
\[
       R=\sum_{j=0}^M\frac{(-1)^j}{j!\,(n-M+2)^{\overline j}} F^j E^j .
\]
Here the last denominator uses the rising factorial. Indeed $E F^j E^j$ on this bidegree is $F^j E^{j+1}+j(n-M+j+1)F^{j-1}E^j$ by the commutator. Therefore $E R=0$ by cancellation. The sum is self-adjoint and equals the identity on the kernel, proving the formula.

Set every $A_i=1$ after projection and write $Y_i=y_i$, $X_i=x_i$. If $f(y,x)$ is the orbit sum, write $f(y+z\mathbf1,x)=\sum_k f_k z^k$. Applying $\exp(vF)\exp(uE)$ to $D f$ and then evaluating gives
\[
                        \prod_i(1+v y_i)\sum_k f_k u^k(1+uv)^{M-k}.
\]
Its $u^jv^j$ coefficient gives $F^j E^j/(j!)^2$. Thus the projected polynomial evaluates to
\[
                 \frac{n-M+1}{n+1}\sum_{k=0}^M
                        \frac{(-1)^k}{\binom nk} e_k(y)\,f_k .
\]
Indeed the coefficient of $e_k f_k$ is
\[
         \sum_{j=k}^M\frac{(-1)^j\binom{M-k}{j-k}}{\binom{n-M+1+j}j}
               =(n-M+1)(-1)^k\int_0^1 t^k(1-t)^{n-k}\,dt .
\]
This follows by integrating the finite binomial sum.

[projection.py](projection.py) checks the coefficients as rational numbers, then drops the common nonzero scalar and evaluates on points satisfying $\sum x_i=\sum x_i y_i=0$ modulo the prime $1{,}000{,}003$. At those points the harmonic projection has the same evaluation, since its difference from the original lies in the contraction ideal. The chosen points lift to rational points by solving the last two linear equations over $\mathbb Q$ from the same free entries. The pivot difference of the last two $y_i$ is a unit modulo the prime. A nonzero maximal minor modulo the prime therefore certifies a nonzero rational minor. The tests prove injectivity on the seven finite spans in the [record](projection.txt). They are independent of the uniform argument about general $A,Y$ in the restriction lemma.
