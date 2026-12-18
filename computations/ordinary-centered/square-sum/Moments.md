# A deterministic estimate for the signed moments

In this note a list $k_1,\ldots,k_M$ of nonnegative contents is fixed. We only average over tableaux later. Take the parameters of [Concentration](Concentration.md), $M\asymp n$, $F=M+r$, $u_i=|k_i-\mu|/D$, $S=\sum_i\phi(u_i)$.

Use the signed alphabet of logs $Y$ of [Translation](../linear-tails/Translation.md), with $F$ positive formal letters $y_i$ and $r$ subtracted constants $b_i$. Apply identical independent linear functionals $L$ to the positive letters, using
\[
       L(1)=1,\quad L(y)=0,\quad V=L(y^2),\qquad
       |L(y^j)|\le(C/D)^j\quad(j\ge1),\quad |b_i|\le C/D .
\]
Define $P(k)$ as follows. On $M$ ordinary variables symmetrize the exponential
\[
                   \prod_{i=1}^M e^{x(k_i-\mu)y_i}.
\]
Through degree $M$ in $x$ this gives unique symmetric functions in the log letters, evaluated on $Y$ by signed power sums. Take their sum at $x=1$ and apply $L$ on each positive letter. Equivalently use [Translation, (2)](../linear-tails/Translation.md) for the symmetrized monomials.

**Lemma.** Uniformly in the list,
\[
       |P(k)|\le e^{C(1+S)}.
\]
If $\max u_i\le n^{-1/4}$ and $S\le n^{1/16}$, then
\[
        \left|P(k)-e^{D^2 V S/2}\right|\le n^{-1/8}e^{C(1+S)}.     \tag{1}
\]
For the upper bound alone, allowing $|L(1)|\le1$ and nonzero first moment costs an extra factor $e^{C\sum_i u_i}$.

## Proof

Use the assignment count of [Translation, (3)](../linear-tails/Translation.md). For a monomial with $l$ used indices, $h$ specified indices assigned to the subtracted letters cost at most $C^l h! M^{-h}$ for the symmetrized count. The moment and factorial factors at exponent $j_i>0$ cost at most $(C u_i)^{j_i}/j_i!$ with enlarged $C$. If sent to a positive letter the exponent must be at least two in the centered case. The product, over any subset of indices, of the bounds for unused or positive assignments is thus at most
\[
          \prod_i (e^{C u_i}-C u_i)\le e^{C' S}
\]
by taking logs at $u_i\le1$ and $u_i>1$ separately. The same argument for the uncentered case gives $e^{C\sum u_i}$.

For subtracted assignments use $e^{C u_i}-1$ and divide the indices into $u_i>1$ and $u_i\le1$. If $h=h_1+h_2$ are the respective counts then
$h!\le 2^h h_1!h_2!$. Use $h_1!\le M^{h_1}$ and sum over the large indices at cost at most
$\prod_{u_i>1}(1+2(e^{C u_i}-1))\le e^{C' S}$.
For the small indices use $e^{C u_i}-1\le C' u_i$ and cancel $h_2!$ by the subset sum. The cost is at most
\[
              \sum_{h_2=0}^M (C'\sqrt{S/M})^{h_2}
                           \le C'' e^{C'' S}
\]
as in Translation (4). This proves the first assertion, also if one weights degree $j$ by $2^j$ throughout, since this only changes fixed constants.

On the event in (1) there are no large indices, and the contribution with any subtracted assignment is at most $C\sqrt{S/M}\,e^{C(1+S)}$. For no subtracted assignments the exact multiplier at $l$ used indices is $F^{\underline l}/M^{\underline l}$, which is $1+O(n^{-3/4})$ for $l\le n^{1/8}$ by fixed $r$. The tail of degrees above $n^{1/8}$ costs at most $2^{-n^{1/8}}e^{C(1+S)}$ by the doubled bound, both for the transferred terms and for the unrestricted ordinary product. The remaining ordinary product is
\[
                 \prod_i L(e^{(k_i-\mu)y})
                          =\exp\left(D^2 V S/2+O(\sum_i u_i^3)\right)
\]
by the first two moments. The error in the exponent is $O(n^{-1/4} S)=O(n^{-3/16})$. These bounds imply (1).

For a weight $\rho$ on the fixed group of $M$ letters, the low terms through degree $M$ of the twisted Schur function in [Translation](../linear-tails/Translation.md) equal $J_M(\rho)$ times the ordinary tableau expectation of $P(K)$, by exchangeability. When $\ell(\rho)>M$ those terms vanish. This is an algebraic identity. We need no concentration statement at rank $M$ conditional on a particular $\rho$.

