# Equality and extreme binary weights at common length one

Use [Comparison](Comparison.md) with $c=1$, $\beta=(1^l)$ and $\gamma=(1^{q+l})$. Put $Q_j(t)=\prod_{i=1}^j(1-t^i)$ with $Q_0=1$. In a binary character write $t=z^{-2}$ so that moving down one step in the weight polynomial lowers the weight by two.

## 1. Exact equality for $p=0$

When there are no extra positive letters, extraction at a deficit column forces each colored site to use exactly one deficit letter, since a symmetric factor of degree two or more cannot contribute by Pieri. For a column of height $u$ this applies after any deficit letters are used by the contraction factor. The term of the contraction factor of degree $j$ that can contribute has character $(-1)^j U_j s_{(1^j)}(Y)$ by exterior Cauchy. Exterior Cauchy also shows that the remaining column from the colored sites selects $\operatorname{Sym}^{u-j} U_{f+1}$. The coefficient of each resulting column product is one by Pieri.

The two expressions therefore have terms $(-1)^j U_j$ times, respectively,
\[
         \bigwedge^{l+q-j} U_{b-1}\otimes\operatorname{Sym}^{l-j} U_b,
         \qquad
         \bigwedge^{l-j} U_{a-1}\otimes\operatorname{Sym}^{l+q-j} U_a,
              \qquad 0\le j\le l .
\]
Beyond $l$ the target has too many uncolored sites. These products agree as binary characters. In fact $\bigwedge^h U_{d-1}$ has highest weight $h(d-h)$ and normalized polynomial $Q_d/(Q_hQ_{d-h})$, by subtracting $0,1,\ldots,h-1$ from the chosen strictly increasing indices. Likewise $\operatorname{Sym}^s U_d$ has highest weight $sd$ and polynomial $Q_{d+s}/(Q_s Q_d)$. The rectangular partition polynomial used here follows by separating parts equal to the largest part and induction. Substitution gives on both sides
\[
                       \frac{Q_{b+l-j}}{Q_{l+q-j}Q_{l-j}Q_{a-l+j}} .
\]
The polynomial degree in $t$ equals the highest binary weight of each product, so these agree as well. This proves equality for all legal parameters, without an asymptotic assumption.

## 2. The edge at $p>0$

Now put $r_0=p+l$ and $D=2r_0+q$. Suppose $k/a\to D$. For large $a$ the lower terms in [Comparison, Section 3](Comparison.md) cannot reach this weight, since their maximum is at most $(D-2)a+O(1)$. In the leading character (2) there are three factors, a complementary exterior power, the same Schur label $\rho'$ in the smaller positive sites, and a symmetric power for the deficit column. Only the degrees and the numbers of factors change.

Write $n(\tau)=\sum_i(i-1)\tau_i$. The binary character $\mathbf S_\tau U_j$ has maximum weight $j|\tau|-2n(\tau)$. After this top power of $z$ is removed, its normalized polynomial is
\[
          \prod_{(i,h)\in\tau}\frac{1-t^{j+1+h-i}}
                                      {1-t^{\operatorname{hook}_\tau(i,h)}}.
\]
This principal specialization follows from the Weyl determinant at $1,t,\ldots,t^j$ by Vandermonde cancellation. Equivalently use the semistandard tableaux formula for the finite specialization. For the edge calculation only the low powers are needed. At degrees $o(a)$ both choices $j=b-2,a-2$ have exactly the same coefficients, since tableaux using a letter of index at least $a-1$ already cost at least $a-2$ before removing the fixed power $n(\tau)$. The common coefficients are nonnegative. Write $P_{\rho'}$ for this stable normalized series.

The largest weights in the two leading terms are identical, namely
\[
 \begin{split}
 M_S&=(r_0+q)(a-r_0)+p(b-2)-2n(\rho')+lb,\\
 M_T&=r_0(a-r_0)+p(a-2)-2n(\rho')+(l+q)a .
 \end{split}
\]
Subtracting gives zero by $r_0=p+l$. If $k>M_S$ there is no contribution on either side. Otherwise $j_0=(M_S-k)/2=o(a)$ is a nonnegative integer. Through this degree the Gaussian numerator factors for the exterior and symmetric powers have not yet appeared. With the binary Weyl difference the gap is
\[
 [t^{j_0}]\,(1-t)P_{\rho'}(t)\left(
            \frac1{Q_{r_0}Q_{l+q}}-\frac1{Q_{r_0+q}Q_l}\right).      \tag{1}
\]
The two denominator products have the same sum of indices, and the smaller index increases from $l$ to $\min(r_0,l+q)$. A single step from $(u,v)$ to $(u+1,v-1)$, $v\ge u+2$, changes the reciprocal product by
\[
        \frac{t^{u+1}(1-t^{v-u-1})}{Q_{u+1}Q_v}.
\]
Cancel the numerator factor in $Q_v$ and the Weyl factor $1-t$ in $Q_{u+1}$. Every coefficient is nonnegative. Telescoping proves (1) is nonnegative. This proves the comparison at the edge, even when the two largest weights agree exactly.

## 3. The three-factor case

It remains to treat $c=1,q=1,\rho=(1)$ and $\beta=\varnothing$. Use juxtaposition for tensor product. For $a\ge3$ the two characters from [Comparison, (1)](Comparison.md) are
\[
 \begin{split}
 S_{\rm char}&=(\bigwedge^2 U_a) U_{a-1}-U_1 U_a,\\
 T_{\rm char}&=U_{a-1} U_{a-2} U_a+U_{a-1}
                                  -U_1 U_a-U_1 U_{a-2}.
 \end{split}
\]
In the target the two colored units are either in distinct sites or together at one site. The two negative terms use one unit in the prefactor. Using both units there leaves too many uncolored sites. Their difference is
\[
           U_{a-1}(U_{a-2}U_a-\bigwedge^2 U_a)-U_{a-3}.
\]
By the binary tensor rule $U_i U_j=\sum_{t=0}^{\min(i,j)} U_{i+j-2t}$, the product in parentheses before subtraction contains all even indices from $2$ to $2a-2$. The alternating square contains $U_{2a-2},U_{2a-6},\ldots$ down to $0$ or $2$. This also follows by summing the pairwise distinct weights in the square. Hence the parenthesis contains $U_{2a-4}$ with positive coefficient and the only possible negative term is $-U_0$. Since $U_{a-1}U_{2a-4}$ contains both $U_{a-3}$ and $U_{a-1}$, the full difference is a genuine character. This proves the comparison at all binary weights.

