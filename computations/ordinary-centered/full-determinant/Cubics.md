# Two equal or nearly equal leading rows for cubic plethysm

**Proposition.** Work over $\mathbb C$. For every partition $\tau$ of size $H$, including the empty partition, both multiplicities below are positive.
$$
\begin{array}{cc}
 m=2H+4 & [s_{(m+2,m+2,2\tau)}]h_m[h_3]>0,\\
 m=2H+2 & [s_{(m+2,m,2\tau)}]h_m[h_3]>0 .
\end{array}
$$
Here $2\tau$ doubles the row lengths. The proof constructs highest vectors and requires no numerical checks.

## 1. The column reduction

Let $C$ be the multiset of column heights of $\tau$ and put $u=2\sum_{h\in C}h$. Write $T(C)_i=2\#\{h\in C:h\ge i\}$. The three labels of interest are
$$
 L_0(C)=(u,u,T(C)),\qquad L_2(C)=(u+4,u+2,T(C)),\qquad
 L_4(C)=(u+6,u+6,T(C)).
$$
The outer degree of $L_b(C)$ is $u+b$. Sums of labels are componentwise, so $L_0(C)+L_b(C')=L_b(C\sqcup C')$. In the polynomial ring $A=\operatorname{Sym}(\operatorname{Sym}^3 V)$ on a sufficiently large space, products of nonzero highest vectors stay nonzero and add their weights. We will construct the following vectors.

* $L_0(\{h\})$ for every $h\ge3$.
* $L_0(C)$ for the three pairs drawn with repetition from $\{1,2\}$.
* $L_b(C)$ for $b=2,4$ and $C=\varnothing,\{1\},\{2\}$.

Indeed, remove all heights at least three individually, then pair off the remaining heights arbitrarily. The empty multiset or single height left over uses the last construction. This proves the proposition once the constructions are verified.

## 2. Determinants and contractions

Fix an ordered basis and write $V_d=\langle e_1,\ldots,e_d\rangle$. For an invertible upper triangular $g$ put $\Delta_d=\det(g|_{V_d})$. A vector transforming by $\prod_d\Delta_d^{a_d}$ has highest weight with $i$th part $\sum_{d\ge i}a_d$. Write $c(u,v,w)=uvw\in\operatorname{Sym}^3V\subset A$ for the universal symmetric trilinear form. In auxiliary vector variables define
$$
\begin{aligned}
 F_d(x)&=c(x,x,x)\quad(x\in V_d),\\
 M_d(x)&=(c(e_i,e_j,x))_{i,j\le d},\qquad
 b_d(w)=(c(e_i,w,w))_{i\le d},\\
 D_d(x)&=\det M_d(x),\qquad
 Q_d(w,x)=-\det\begin{pmatrix}M_d(x)&b_d(w)\\ b_d(w)^t&0\end{pmatrix}.
\end{aligned}
$$
In $D_d,Q_d$ the variables lie in $V_d$ or a specified smaller initial space. Acting on the coefficients in $A$ substitutes $gx$ for $x$ and $gw$ for $w$, with an additional factor $\Delta_d^2$ on both determinants by congruence. Their degrees in $A$ are $d,d+1$, and their respective auxiliary degrees are $d$ and $(4,d-1)$.

For binary variables write $F=F_2$ and put
$$
 B=\frac{1}{36}\det(\partial_i\partial_j F)_{i,j\le2},\qquad
 J=\frac{(\partial_1 F)(\partial_2 B)-(\partial_2 F)(\partial_1 B)}{3}.
$$
By the chain rule $B,J$ gain factors $\Delta_2^2,\Delta_2^3$ under substitution. Their coefficient degrees and binary orders are $(2,2),(3,3)$. For $F=x_1^3+x_2^3$ they specialize to $x_1x_2$ and $x_1^3-x_2^3$.

Use the constant-coefficient operators
$$
 \Omega_{x^{(1)}\cdots x^{(k)}}=
 \det\left(\frac{\partial}{\partial x_i^{(j)}}\right)_{1\le i,j\le k}.
$$
Even when the variables have more than $k$ coordinates, only their first $k$ coordinates are differentiated. Each application adds a factor $\Delta_k$ by the chain rule since $g$ preserves $V_k$. Setting a remaining variable of order $r$ to $e_1$ adds $\Delta_1^r$. In particular $\Omega_{xy}^r$ on two binary forms of order $r$ pairs a monomial only with its complementary monomial, with nonzero scalar.

To test nonvanishing, one may assign any complex symmetric trilinear form to $c$. A useful assignment in dimension $d$ is
$$
 F_d(z)=z_1^3+z_2^3+3\sum_{i=3}^d z_i^2 A_i(z_1,z_2),\qquad K(x)=\prod_{i=3}^d A_i(x)
 \tag{1}
$$
with the $A_i$ arbitrary linear forms. On binary variables $M_d(x)$ is diagonal with entries $x_1,x_2,A_3(x),\ldots,A_d(x)$ and $b_d(w)=(w_1^2,w_2^2,0,\ldots)^t$. Hence
$$
 D_d(x)=x_1x_2K(x),\qquad Q_d(w,x)=(w_1^4x_2+w_2^4x_1)K(x). \tag{2}
$$

## 3. Every single height at least three

Put $d=h+2$. We need coefficient degree $2h$ and character $\Delta_d^2\Delta_2^{2h-2}$. All variables in this section are binary.

For **even** $h\ge4$ put $t=(h-4)/2$ and use
$$
 \Omega_{xy}^{d}\big(D_d(x)F(y)^2 B(y)^t\big).
$$
Both orders are $d$. The coefficient degree is $d+2+2t=2h$ and the extra exponent on $\Delta_2$ is $d+2t=2h-2$. In (1) choose $K=(x_1x_2)^{h/2}$. Then $D_d$ is the middle monomial of order $d$, paired with the nonzero middle coefficient $2$ of $F^2 B^t$.

For **odd** $h\ge3$ put $t=(h-3)/2$ and use
$$
 \Omega_{xy}^{2t}\Omega_{wx}^4\big(Q_d(w,x)B(y)^t\big).
$$
The four contractions leave order $d-5=2t$ in $x$. The coefficient degree is $d+1+2t=2h$ and the extra exponent on $\Delta_2$ is $4+4t=2h-2$. In (1) take $K=x_1^t x_2^{t+3}$. By (2) the first four contractions give
$$
 4!\left(\partial_{x_2}^4(x_2K)+\partial_{x_1}^4(x_1K)\right).
$$
The first summand supplies a nonzero middle coefficient. The second vanishes or has exponents $(t-3,t+3)$, so it does not affect the pairing with $(y_1y_2)^t$. This includes $h=3,5$.

## 4. Pairs of small heights

**Two columns of height two.** Use $\Omega_{xy}^4(D_4(x)D_4(y))$ on binary variables, of degree eight and character $\Delta_4^4\Delta_2^4$. In (1) choose $K=x_1x_2$ so both determinants are middle monomials.

**Two columns of height one.** Take four ternary variables $x,y,z,w$ and use
$$
 \Omega_{xyz}\Omega_{xyw}\Omega_{xzw}\Omega_{yzw}
 \big(F_3(x)F_3(y)F_3(z)F_3(w)\big).
$$
The character is $\Delta_3^4$ and the degree is four. Specialize to $F_3(x)=x_1^3+x_2^3+x_3^3+u x_1x_2x_3$. In the coefficient of $u$, the three pure cubes must use distinct axes by their joint determinant. For any assignment of the distinct axes and the mixed term there is exactly one surviving choice in each determinant. All $4\cdot3!$ assignments have the same sign. Exchanging adjacent variables in the order $x,y,z,w$ reverses the two determinants containing both and interchanges the other two. Permuting axes preserves the product since its determinant exponent is four. The linear coefficient is thus $\pm4\cdot3!\cdot(3!)^3\ne0$.

**One column each of heights one and two.** For ternary $w,x,y$ use
$$
 \Omega_{wxy}^2\Omega_{wx}\Omega_{wy}
 \big(Q_4(w,x) F_3(y)\big).
$$
This has degree six and character $\Delta_4^2\Delta_3^2\Delta_2^2$. Specialize to $F_4(z)=z_1^3+z_2^3+z_3^3+3z_3z_4^2$. Then
$$
 Q_4(w,x)=w_1^4x_2x_3^2+w_2^4x_1x_3^2+w_3^4x_1x_2x_3 .
$$
The two binary operators leave $36(w_1^2x_3^2y_2^2+w_2^2x_3^2y_1^2)$. The squared ternary operator sends each monomial to $8$, giving $576$.

## 5. The final empty or single column case

Use binary variables throughout. In the middle column set every remaining variable to $e_1$ after contracting. Each expression inside a differential operator is its full argument.

| $C$ | Vector for $L_2(C)$ | Vector for $L_4(C)$ |
|---|---|---|
| $\varnothing$ | $B(x)$ | $\Omega_{xy}^2(B(x)B(y))$ |
| $\{1\}$ | $\Omega_{xy}^2(D_3(x)F(y))$ | $\Omega_{xy}^3(D_3(x)J(y))$ |
| $\{2\}$ | $\Omega_{xy}^2(D_4(x)B(y))$ | $\Omega_{xy}^4(D_4(x)B(y)^2)$ |

The coefficient degrees in the two columns are $(2,4,6)$ and $(4,6,8)$. The characters in the middle column are $\Delta_1^2$ times $\Delta_2^2,\Delta_3^2\Delta_2^2,\Delta_4^2\Delta_2^4$ respectively. The last column gives $\Delta_2^6,\Delta_3^2\Delta_2^6,\Delta_4^2\Delta_2^8$.

For the middle column take successively $F=3x_1^2x_2$, (1) with $K=x_2$, and (1) with $K=x_1^2$. The values are $-1,12,-6$. For the last column take $F=x_1^3+x_2^3$, then $F_3(z)=z_1^3+z_2^3+6z_1z_2z_3$, then (1) with $K=x_1x_2$. The values are $-2,72,96$. In the middle case $D_3(x)=-x_1^3-x_2^3$ and $J(y)=y_1^3-y_2^3$. All required vectors are therefore nonzero. $\square$

## Independent checks

[The contraction test](contractions.py) evaluates the displayed specializations directly with SymPy for the nine small cases and heights 3 through 11. [The multiplicity test](multiplicities.py) uses only the Python standard library. It checks both labels for all 45 partitions of size at most seven, including the empty partition, and the individual heights 3 through 10 at offset zero. The recorded [contraction values](contractions.txt) and [multiplicities](multiplicities.txt) are independent of the proof.

For the multiplicity test multiply Newton's identity
$$
 m h_m[h_3]=\sum_{r=1}^m h_{m-r}[h_3]\sum_{i\le j\le k}(x_i x_j x_k)^r
$$
by the Weyl alternant and take coefficient $x^{\lambda+\delta}$. For each triple subtract $r$ at its three positions with repetitions, discard negative or repeated exponents, then sort decreasingly with sign and subtract the staircase $\delta$. This yields the smaller label in the recursion. The dimension can be reduced to the current label length at every step by stability.
