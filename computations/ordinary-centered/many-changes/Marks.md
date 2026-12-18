# Estimates independent of the number of smaller letters

Use [the theorem notation](Theorem.md) and [the main integral](Integral.md). Write $Z$ for the positive letters of the smaller partition $\sigma$ and $Y$ for the deficit letters of $\xi=\eta$ or $\beta$ on the target or source. Put $v=|\xi|$, $m_0=p+v$, $F=f$ on the target and $F=f+q$ on the source. Keep the real sizes $g_{F,\pm}=E_{F\pm1}(x)$ intact. Their equivalence to $G$ will only be used for a number of factors proportional to a loss index $r$.

## 1. The expansion

The exact coefficient on $n_0$ sites is the sum for $0\le r\le m_0$ of
\[
        [z^{n_0-m_0+r} X^\mu]\,\mathcal P_F(z,X)D(X) B_r(X).
\]
As in [the bounded expansion](../exterior-boundary/Theorem.md), $B_r$ is the coefficient of $s_\sigma(Z)s_\xi(Y)$ in
\[
 \begin{split}
  &\prod(1-Z_i)\prod(1-Y_j)\prod(1-Z_iY_j)
             \prod(1-X_i Y_j)\prod(1-Z_j/X_i)\\
 &\hspace{6mm}\times
   F_{m_0-r}^\epsilon\left[
       \bigoplus_{i+j>0} E_{F-i+j}
                    \otimes\operatorname{Sym}^i Z\otimes\operatorname{Sym}^jY
                   \right] .
 \end{split}
\]
All products range over the indicated pairs. The power $F_k^\epsilon$ is symmetric at $\epsilon=1$ and exterior at $\epsilon=-1$. Take $E_i=0$ for negative $i$. The dimension condition for the original mixed identity holds by padding to $a$ or $b$. No small-alphabet Weyl factor will be estimated by its absolute monomial expansion.

Call a site in the displayed power a singleton when $i+j=1$. At $r=0$ all sites there are singletons, and Cauchy gives
\[
                   B_0=s_{\sigma^*}[E_{F-1}]s_{\xi^*}[E_{F+1}],
\]
with star denoting the label itself for even $c$ and its transpose for odd $c$.

## 2. Uniform singleton estimates

For any partition $\delta$ of $k\le m$, and $E=E_{F\pm1}$, write $g=E(x)$. The fixed-degree power sum identity, now used with variable $k$, gives
\[
 \left|\frac{s_\delta[E(X)]}{D_\delta\,g^k}
                           -\left(\frac{E(X)}{g}\right)^k\right|
                  \le \prod_{i=0}^{k-1}(1+i/g)-1=o(1).             \tag{1}
\]
Indeed in the permutation sum the character has modulus at most $f^\delta$ and each cycle contributes a power sum of modulus at most $g$, since all real monomial weights are at most one. The identity permutation gives the subtracted term. The bound for the rest follows by inserting successive letters either as a new cycle or after an existing one in its cycle. It is uniform by $m^2/G\to0$. Transposition does not change $D_\delta$.

In particular $B_0/(D_\sigma D_\xi g_{F,-}^p g_{F,+}^v)$ is uniformly bounded and tends to one on compact scaled angular sets by the last estimate of Integral and $m/\sqrt N\to0$. This proves the leading target estimate and the corresponding source upper bound.

## 3. Nonsingletons and prefactors

Uniformly on the torus, for $1\le r\le m_0$ we claim
\[
       |B_r|\le C D_\sigma D_\xi g_{F,-}^p g_{F,+}^v
                           \left(\frac{C m^2 e^{\max_i\bar w_i}}G\right)^r.
                                                                    \tag{2}
\]
Fix the degrees of the five prefactors and the multiplicities $b_{ij}$ of sites with $i+j\ge2$. Let $B=\sum b_{ij}$, and let $x_0,y_0$ count the $Z,Y$ degrees in the prefactors. Write
\[
 \begin{split}
       x'&=x_0+\sum i b_{ij},\quad y'=y_0+\sum j b_{ij},\\
       r&=x_0+y_0+\sum(i+j-1)b_{ij},\qquad
       x'+y'=r+B\le2r .
 \end{split}
\]
There are at most $C^r$ such choices. Indeed encode all nonsingletons as an ordered list with sizes $i+j-1$ summing to at most $r$, with $i+j+1$ choices at a given size. The five degrees also have at most $(r+1)^5$ choices. Singleton counts must be $p-x',v-y'$.

Ignore the signs of the chosen homogeneous prefactors; the remaining representations are genuine. The prefactors and the nonsingleton sites together embed into the tensor powers
\[
                          Z^{\otimes x'}\otimes Y^{\otimes y'}
\]
times a representation on $X$ of character at $x$ at most $C^r e^{r\max\bar w_i}G^B$. Indeed each exterior or symmetric power embeds into a tensor power and each $E_{F-i+j}$ has real value at most $G$. A prefactor involving the dual of $X$ costs at most $d e^{\max\bar w_i}$ per letter, and there are at most $r$ such letters. This reasoning bounds the real character **after** any small-alphabet multiplicity extraction by semisimplicity; the absolute value of the extracted genuine character at the phases is bounded by its real value.

For the singleton sites use Cauchy and (1) at the real radii. The resulting sum over smaller labels in $Z$ after tensoring with the indicated $x'$ factors is bounded, apart from the common power $g_{F,-}^{p-x'}$ and a constant, by
\[
     \sum_{\lambda\vdash p-x'} f^{\sigma/\lambda}D_\lambda
                      =\frac{f^\sigma}{(p-x')!}\le m^{x'}D_\sigma .
\]
Here $f^{\sigma/\lambda}$ counts standard skew tableaux, zero unless the smaller partition fits. The multiplicity is successive Pieri, and the identity follows by recording the initial segment of a standard tableau of $\sigma$. Exactly the same bound in $Y$ gives $m^{y'}D_\xi$. This sums over the paths through tied or very long small partitions without a dimension factor depending on their lengths.

Finally $G^B/(g_{F,-}^{x'}g_{F,+}^{y'})\le C^{2r}G^{-r}$. Summing the choices gives (2). Each step of $r$ increases the pure site count by one, hence adds $e^{-\tau}$ in the coefficient bound. By [Integral, (2)](Integral.md) the resulting geometric ratio tends to zero. This completes the estimate.
