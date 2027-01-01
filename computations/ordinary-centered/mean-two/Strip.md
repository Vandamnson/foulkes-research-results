# A restriction on the first two rows of a centered type

Suppose $\rho=(\delta,1^h)$ occurs in
$$
                \operatorname{Sym}\left(\bigoplus_{j\ge2}\operatorname{Sym}^j V\right),
$$
where all $d$ parts of $\delta$ are at least two. Put
$$
            \Delta=|\rho|-2(d+h)-h,\qquad C=\sum_{i>2}(\delta_i-2)
$$
with the sum taken over the existing parts. Then
$$
                 \Delta\ge0,\qquad h\le 3+C+2\Delta .                        \tag{1}
$$

To see this, use a product with $j$ quadratic factors and $k$ factors of higher degree. The quadratic part has an even-row shape $2\zeta$ and the higher part a shape $\eta$ with $c_{2\zeta,\eta}^{\rho}>0$. Since $2\zeta\subseteq\delta$, we have $\ell(2\zeta)\le d$. In particular $k\ge h$ by the length bound and $j+k\ge d+h$. Write $u=k-h$. The total degree exceeding two per quadratic and three per higher factor is
$$
           |\rho|-2j-3k\le \Delta-u,
$$
so $0\le u\le\Delta$.

Read a Littlewood–Richardson tableau of shape $\rho/(2\zeta)$ and content $\eta$ through its first $d$ rows. This part is a Littlewood–Richardson tableau of content $\eta'$ and shape $\delta/(2\zeta)$. The remaining column has distinct entries, so $\eta/\eta'$ is a vertical strip of size $h$. Also $\ell(\eta')\le d$, and the number of entries larger than two in the first $d$ rows satisfies
$$
             \sum_{i>2}\eta'_i\le\sum_{i>2}(\delta_i-2\zeta_i)
                                      \le C+2u .
$$
Indeed the first two rows use only ones and twos, and $\ell(2\zeta)\ge d-u$ by the length bound for the original product.

Restrict the higher part to $V=X\oplus Y$, $\dim X=d$, $\dim Y=h$, taking the occurrence of $\mathbf S_{\eta'}X\otimes\bigwedge^h Y$ in $\mathbf S_\eta V$. No one factor can contribute two $Y$ letters. The $h$ factors using one letter each have, after exterior extraction on $Y$, the form
$$
                  \bigwedge^h\left(\bigoplus_{j\ge2}\operatorname{Sym}^j X\right)
$$
by Cauchy. Consequently a monomial contributing to the $X$ weight $\eta'$ needs $h$ distinct monomials of degree at least two in $X$. At most $C+2u$ use a letter past the first two, at most $\Delta-u$ have degree above two, and at most three remaining monomials are possible. This proves (1), including the case of fewer than two available letters.
