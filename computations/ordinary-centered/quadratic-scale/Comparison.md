# Comparing many degree levels

Use [the homogeneous notation](Homogeneous.md). Assume $a<b=a^{1+o(1)}$ and $d+1=a^{o(1)}$. This note proves $T>S$ on sequences with $z\to0$. Write $q=b-a$, and let
\[
             u=\#\{i\ge1:y_i\ge\sqrt a\}.
\]
Along these sequences (1) of Homogeneous is automatic. We have
\[
                       1+u=o(\log(1/z)).                            \tag{1}
\]
Indeed in $A_a(x)$ allow each of these $u$ exponents to range from zero to $\lfloor a/(d+1)\rfloor$ and set the other positive indices to zero. Complete the degree using index zero. Each independent sum is at least $c\sqrt a$ by the geometric formula. Thus $u\log a/3\le\log A_a(x)\le\log(n_*/z)$, giving (1).

For all $j\ge1$ and $a<f\le b$ we have
\[
                   \frac{A_f(x^j)}{A_{f-1}(x^j)}
                         \le 1+\frac{3(1+u)}f .                    \tag{2}
\]
Under the normalized degree-$f$ measure at $x^j$, each of the small letters has conditional tail at exponent $N$ at most $x_i^N\le e^{-cN/\sqrt a}$ by the truncated geometric argument. The probability of total small degree above $f/2$ is smaller than every inverse power by a union bound. For each choice of small indices of remaining total at most $f/2$, compare the large-letter sums at degrees $f'$ and $f'-1$ where $f'\ge f/2$. The zero-index letter is retained, so (3) of Homogeneous bounds the ratio by $1+2u/f$. The omitted mass is absorbed in (2).

For $q\le a^{\tau/8}$, at the same radii,
\[
       \log(P_b(z,x)/P_a(z,x))
        =\sum_{j\ge1}\frac{z^j}j(A_b(x^j)-A_a(x^j))
        \le C_1 q(1+u)n_*/a .
\]
Use (2) and $(1+u)q/a=o(1)$. Since $n_*/a\to1$, (1) and [Coefficient, (2)](Coefficient.md) prove $S/T\to0$.

For $q>a^{\tau/8}$ put $z_S=z(a/b)^{3(1+u)}$. By multiplying (2) and using $\sum_{a<f\le b}1/f\le\log(b/a)$,
\[
                   z_S^j A_b(x^j)\le z^j A_a(x^j)
\]
for each $j\ge1$, hence $P_b(z_S,x)\le P_a(z,x)$. By Schur positivity $S\le z_S^{-a}x^{-\lambda}P_b(z_S,x)$. Comparing with [Coefficient, (1)](Coefficient.md) gives
\[
       S/T\le\exp\{-q\log(1/z)+3(1+u)a\log(b/a)+a^{o(1)}\}=o(1).
\]
Here $a\log(b/a)\le q$. A dimension loss of order $d$ per layer would not suffice for this comparison when most letters are small.

## A useful implication

Suppose $m=\lambda_2=a^{2+o(1)}$ and $k=\lambda_3\ge a^{1+\epsilon}$ for fixed $\epsilon>0$. The upper bound of (2) in Homogeneous, which needs no assumption on $z$, gives $y_1\ge a^{1-o(1)}$ and $y_2\ge a^{\epsilon-o(1)}$. Restricting $A_a(x)$ to the first two positive indices up to $a/2$ gives $A_a(x)\ge a^{1+\epsilon-o(1)}$. Since $z A_a(x)\le n_*$ we have $z\le a^{-\epsilon+o(1)}$. The preceding argument applies and
\[
                      \log T\ge (\epsilon-o(1)) b\log a             \tag{3}
\]
by the target estimate and $x_i\le1$.

