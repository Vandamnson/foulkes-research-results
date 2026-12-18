# Two long rows with a small base and arbitrary deficits

Local research draft, 15 December 2026. Assume $r=2$, $c=o(a)$, fixed $q\ge1,l\ge0$, $b=a+q$ and the labels of [Harmonic products](../harmonic-products/README.md), allowing any $0\le\beta_l\le\cdots\le\beta_1\le c$. We retain $\alpha_2\ge\delta|\alpha|$ at even $c>0$. We prove $T\ge S$ eventually. At $c=0$ use binary equality.

Write $M=|\beta|$, $P=M+qc$, $d=a-c$, $Z=\alpha_1-\alpha_2$ and $\gamma=(c^q,\beta)$. Then $M\le lc$, $P=O(c)$ and $|\alpha|=a(d+q)+M=bd+P$. Work on $SL_2$ with the notation $U_f$ of [Binary](../harmonic-products/Binary.md).

## 1. Positive even base

If $M$ is odd, the type $Z$ has the opposite parity to the pure source $\operatorname{Sym}^a U_{d+q}$. Choose $Z_0=Z$ for even $M$ and $Z_0=Z+1$ for odd $M$. Put
\[
                    B=[U_{Z_0}]\operatorname{Sym}^a U_{d+q}.
\]
Both binary proportions remain bounded below, since $M=O(c)$ and $d\sim a$. By [Binary, Section 1](../harmonic-products/Binary.md), $B>0$ eventually. We use its two-sided estimate in the following form. For $n=a$ or $b$, $f=d+q$ or $d$ respectively, and $0\le m\le P$, put $G=\operatorname{Sym}^{n-m} U_f$. If the summands $U_y$ of $V$ have $y=O(ac)$ and the correct parity for $G\otimes V$ to contribute at $Z$, then
\[
                        [U_Z] (G\otimes V)=e^{O(c)} B\,\dim V      \tag{1}
\]
with both bounds. The proof of the binary estimate compares all degrees differing by $O(1)$, counts of sites differing by $O(c)$ and weights differing by $O(ac)$. Summing over the Clebsch–Gordan interval gives the additional factor $(Z+1)/(Z_0+1)$, between $1/2$ and one.

For the source, before taking the quotient and the deficit type, split by the number $m$ of positive-deficit sites. At each such site the binary dimension is at most $C a$ since its deficit degree is at most $M$. We need to count the multisets of occupied modes, including all possible deficit monomials. For a fixed nonzero deficit exponent list of site degree $k$ repeated $j$ times, the dimension is bounded by $(C'a)^j/j!$ since $j\le M=o(a)$. Summing over distributions and ordering the lists gives the bound
\[
                   \frac{(C'a)^m}{m!}\binom{M+lm-1}{lm-1}
\]
for $m>0$, since allowing empty lists in the ordered count only increases it. At $m=0$ only $M=0$ is possible, with dimension one. Each list contributes binary degree at most $md+mq+M$ in total. The binomial is $e^{O(c)}$, and $(C'a)^m/m!\le (a/c)^M e^{O(c)}$ by $m\le M$ and the exponential series at $C'c$. Thus (1) gives
\[
                              S\le e^{O(c)}(a/c)^M B.             \tag{2}
\]

When $c$ stays fixed, pass to a fixed deficit partition. The argument of [Binary, Section 2](../harmonic-products/Binary.md) gives at least a positive constant times $a^P B$ in the target before the quotient using the profile with $P$ sites of deficit one. The Schur factor is now $\mathbf S_\gamma U_{d+1}$ of dimension at least $\binom{d+2}P$. The contraction loss is $O(a^{P-1}B)$ by the same argument with (1). This dominates (2) since $P>M$.

If $c\to\infty$, use [Binary, Section 3](../harmonic-products/Binary.md) with $q+l$ deficit letters and $P\ge q+l+2$ eventually. For its multilinear polynomial take a product of determinants on disjoint groups of columns with sizes the column heights of $\gamma$, each determinant using the initial rows of the indicated height. The proof by substitution still separates all ordered multiples of three, regardless of the heights. Restriction of the remaining $b-P$ deficit columns to zero gives the lower bound
\[
           T\ge e^{-O(c)} B \binom{\lfloor(d+1)/3\rfloor+1}P
                            \ge e^{-O(c)}(a/c)^P B .
\]
The factor $(a/c)^{qc}$ pays for all losses as $a/c\to\infty$.

## 2. Base one

Here $\beta=(1^M)$ after dropping zeros. Use the exterior character identity of [Mixed](../mixed-center/Mixed.md) for site count $n$, inner degree $f$ and deficit partition $(1^k)$. In the product of contraction factors the part contributing a column of length $i$ in the deficit letters has binary character $(-1)^i U_i$ by exterior Cauchy. Only degree-one positive deficits can occur in the remaining sites contributing a column, by Pieri or containment of any site label in the tensor product label. Therefore the binary character is
\[
       \sum_{i=0}^{k}(-1)^i U_i\otimes
           \bigwedge^{n-k+i} U_{f-1}\otimes\operatorname{Sym}^{k-i} U_f .    \tag{3}
\]
The sign in the exterior power accounts for the symmetric binary factor when the occupied deficit type is a column.

The source and target triples are $(a,b,M)$ and $(b,a,M+q)$. In the target all terms with $i>M$ vanish by the exterior dimension. At $0\le i\le M$ the last two factors have the same character at both triples. In centered Gaussian notation this is
\[
           \frac{[b+M-i]!}{[a-M+i]!\,[M-i]!\,[M+q-i]!},
            \qquad [v]=\frac{z^v-z^{-v}}{z-z^{-1}} .
\]
Indeed the two characters before multiplication are $\binom{f}{n-k+i}_z$ and $\binom{f+k-i}{k-i}_z$ by summing distinct and weakly ordered exponents, respectively. This proves equality.

## 3. Larger odd base

If $c\to\infty$ through odd integers, use the earlier [odd deficit theorem, Sections 1–7](../deficit-comparison/Deficits.md). Its third part and gap are $c,q$ respectively, and its parameters are $M$, $L=qc$ and $K=P/L\le1+l/q$. Its lower bound on $L$ holds eventually and $a/P\to\infty$ implies the required inequality $a/P\ge(6000K)^{4K}$. The tail length is correct because $l$ is fixed and the third row has length $c$. This is the only appeal here to that earlier estimate.

It remains to take fixed odd $c\ge3$ and fixed $\beta$. Write
\[
             J=2M+q-c+1,\qquad u=P-q-c+1,\qquad D=P+u .
\]
For a nonzero source some $m\le M$ positive-deficit sites must leave $a-m$ ground sites that fit in dimension $a+q-c+1$. Thus $M+q-c+1\ge0$ and $J\ge0$. The ground exterior factor can be replaced on $SL_2$ by its complement of size $m+q-c+1$. All source profiles therefore have dimension $O(a^J)$ and largest possible binary highest weight at most $Ja+O(1)$, by bounding the $m$ occupied factors by the full tensor product. The implicit constants depend only on the fixed data.

Apply the leading profile proof of [Exterior](../harmonic-products/Exterior.md) with $P=M+qc$ and the above $u,D$. The leading Schur factor is now $\mathbf S_{\gamma'}U_{d+1}$, where $\gamma'$ denotes the transpose partition. The identity coefficient is again strictly positive. The ideal loss uses at most $D-2$ factors of degree $a+O(1)$ and one copy of $U_1$ up to bounded multiplicities. The cycle estimates there require only $D\ge5$ for a singleton when there are $D-2$ cycles. In this setting
\[
                  D-J=2q(c-1)\ge4,\qquad D\ge5 .
\]
For the last inequality, if $q=1$ then $M\ge c-2$ so $J\ge1$, and otherwise $D-J\ge8$. The path count applies uniformly to $Z\le Ja+O(1)$ because $\max(1,J)+1/2<D-1$. Hence $T\gg (Z+1)a^{D-3}$ whenever $S>0$. This dominates $O(a^J)$, proving the comparison.
