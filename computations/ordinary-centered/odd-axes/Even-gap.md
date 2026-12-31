# Even gaps by polarizing a rectangular invariant

Research draft of 31 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Work over $\mathbb C$. In the [notation of the main proof](Proof.md), let $b=a+g$ be odd with $g\ge2$ even, $\lambda\vdash ab$ with $\lambda_1=b+2$, and assume $S>0$. Thus $S=1$ and the complementary label $\sigma$ has Frobenius coordinates $(\alpha_i\mid\alpha_i-1)$ with $\alpha$ strict of size $a$. Set $h=\alpha_1$ and $q=b+2$.

**Proposition.** If $g\mid a+1$ and $h\le g$, the ordinary comparison holds. In particular this gives the entire indicated height range at $a=2g-1,3g-1,4g-1,\ldots$. The polynomial underlying the argument is defined even without divisibility, using any rectangular invariant of width $a+1$.

For $g\ge a$ the diagonal rectangle argument in [the odd-gap note](Odd-gap.md) already suffices. Gap two is covered in [the main proof](Proof.md) §7. Thus put $a+1=mg$ with $m\ge2$ and $g\ge4$. The target asks for $(q^g,\sigma)$ in $\Lambda^b\operatorname{Sym}^{g+2}$, where $q=b+2$ and $\sigma$ is the exterior quadratic source label. As in [the odd-gap note](Odd-gap.md), let $f$ be the alternating polynomial on $a$ sites of degree two each, the exterior product of the monomials $y_i y_j$ with $i\le j<i+\alpha_i$.

## 1. A modified shear lift

Take a symmetric polynomial $R$ of row character $\det^{a+1}$ on $a+1$ sites of degree $g$ in $g$ dimensions. Interpret it also as a symmetric multilinear form on $a+1$ copies of $\operatorname{Sym}^g\mathbb C^g$. Write $v_1,\dots,v_g$ for the standard basis. Choose $R$ nonzero at $m$ copies of each $v_i^g$, normalizing that value to one. Indeed the symmetric average of $m$ blocks of the $g$th determinant power has this property because $g$ is even, and it is nonnegative and sometimes positive at the stated list.

On $b$ sites of a stacked matrix $\left(\begin{smallmatrix}X\\Y\end{smallmatrix}\right)$ of heights $g$ and $h$ take $g$ reserve columns $B$ and $a$ other columns $A$. Use
$$
 F=\det(X_B)^{g+1}
    R\left((X_i^g)_{i\in A},\ \prod_{j\in B} X_j\right)
    f(Y_A-Y_BX_B^{-1}X_A).                                          \tag{1}
$$
The last input to $R$ is a product in the symmetric power, using one vector from each reserve column. As in [the odd-gap note](Odd-gap.md) the determinant clears $f$ since its width is $h+1\le g+1$. At $h=g$ no extra determinant need remain. We will exclude singular reserves for the specific $Y$ coefficients we use. Every column has degree $g+2$, and the highest conditions follow from shear invariance and the row characters. The reserve columns alternate since $g+1$ is odd. The other columns alternate by $f$. We use the sum of signed shuffles with identity coefficient one.

## 2. A triangular evaluation

Set the original reserve columns to $e_i=v_i+v_g$ for $i<g$ and $e_g=v_g$, with their $Y$ columns zero. In $A$ place $m$ copies of $v_i$ for $i<g$ and $m-1$ copies of $v_g$, leaving the $Y$ columns variable. The unshuffled $R$ factor is one. Indeed the axis weights of $R$ force every factor of the last input to contribute $v_g$.

Let $J$ be the displaced original reserve positions. Write $c_i$ for the number of selected $A$ columns on axis $i$ and $\epsilon_i$ for the indicator of $i\in J$. For $i<g$ the maximal power of coordinate $i$ in the $R$ factor is
$$
                   (m-c_i)g+c_i+(1-\epsilon_i)+g\epsilon_i .
$$
The unselected pure powers, the selected polar factors, any unchanged polar $e_i$ and any displaced $e_i^g$ account for these four terms. The required degree is $mg$, so $(g-1)c_i\le1+(g-1)\epsilon_i$, giving $c_i\le\epsilon_i$. This test uses the polynomial $R$ factor alone, hence also applies at singular reserves.

Write $\delta=\sum_{i<g}(\epsilon_i-c_i)=c_g-\epsilon_g$. The reserve now consists of one vector $v_i$ or $e_i$ on each present nonfinal axis, and $1+\delta$ copies of $v_g$. We show that $\delta>0$ contributes zero in the projections used below. This is immediate when $h<g$, thanks to the spare determinant. In general perturb $\delta$ of the repeated $v_g$ columns by adding $z$ times the distinct missing nonfinal basis vectors, leaving one copy unchanged. The determinant has order exactly $\delta$ in $z$. In solving for coordinates in this basis, only the coefficients of the repeated final-axis columns can have poles, all simple. Indeed each present nonfinal coordinate reads off its coefficient without a denominator, and each missing coordinate supplies a coefficient divided by $z$. Thus every pole in a corrected $Y$ argument is multiplied by some $Y$ variable of the selected final-axis $A$ columns. The unchanged original reserve column $e_g$ if present has $Y$ zero. In the first projection we take degree two on each such $A$ column, and hence a pole of order at most $2c_g\le2(\delta+1)<(g+1)\delta$. In §3 there is just one final-axis $A$ column and we take degree three in it, again too little. Multiplication by the determinant power therefore kills those coefficients as $z$ goes to zero. The expression is polynomial, so these are their actual specialized values.

Consequently we need only the terms with $c_i=\epsilon_i$ on every axis. We may represent the shuffle by interchanging each selected axis copy with its matching reserve position, so the new determinant is one and the sign $(-1)^{|J|}$.

In the remainder of this section write $S=J\setminus\{g\}$. By the prescribed axis weights in $R$, each input $e_i^g$ for $i\in S$ must contribute $g v_i^{g-1}v_g$, and all nonselected polar factors $e_i$ contribute $v_g$. The last input is then $v_g^{g-|S|}\prod_{i\in S}v_i$. The $R$ factor has value $(-1/m)^{|S|}$. Here are details of the scalar. Remove the binomial coefficients $g$ from the selected inputs and call the remaining value $R_S$. For $i\in S$ take the first $a$ arguments of $R_{S\setminus\{i\}}$ and the last argument of $R_S$. Differentiate the invariance of $R$ under $v_i\mapsto v_i+t v_g$. The $m$ pure copies of $v_i^g$ contribute $mgR_S$ and the last argument contributes $R_{S\setminus\{i\}}$. Their sum vanishes. Since $R_\varnothing=1$, restoring the binomial coefficients proves the assertion.

Project now to $Y$ degree two in every $A$ column. For each unswapped role the $y$ argument is its original vector plus a combination of selected vectors. Only the original term can contribute in this role, since its vector is used nowhere else. For a swapped role $i$ the new argument is the negative of its original $Y$ vector, with the additional negative of the selected final-axis vector if $i<g$ and $g$ is also swapped. The final-axis argument in that case is simply the negative of the final-axis vector. Degree two in each forces just the negative originals, with no effect on $f$. Thus the projected result is $f$ times
$$
 \left(1+m/m\right)^{g-1}\left(1-(m-1)\right)=2^{g-1}(2-m).
$$
This proves the proposition except for $m=2$.

## 3. A different coefficient when $m=2$

There are two $A$ columns on each axis $i<g$, with $Y$ vectors denoted $A_i,B_i$, and a single one on axis $g$, of $Y$ vector $t$. The notation $A_i,B_i$ is local to this section. Define an operator on the two arguments on axis $i$ by
$$
 (T_iF)(A_i,B_i)=F(A_i,B_i)+\tfrac12 F(-A_i,B_i-A_i)
                              +\tfrac12 F(A_i-B_i,-B_i).
$$
When the final axis stays fixed, the sum with invertible reserve from §2 is $P=\prod_{i<g}T_i f$, by the scalar $1/2$ for each selected copy, including its shuffle sign. When the final axis is exchanged the same expression occurs with negative overall sign and every pair replaced by $(A_i+t,B_i+t)$. Indeed an unselected axis uses $v_i=e_i-e_g$, and on a selected axis the displaced $e_i=v_i+v_g$ has correction equal to the selected vector plus $t$. The final-axis argument is then $-t$, equivalent to $t$ in $f$. The sum with invertible reserve at the specialization is therefore
$$
                  P((A_i,B_i),t)-P((A_i+t,B_i+t),t).
$$

The singular terms vanish for the following coefficient by §2. Select one axis $i<g$ and take degree one in $A=A_i$, degree two in $B=B_i$, degree two separately on all other pairs, and degree three in $t$. Every other pair contributes the original bidegree $(2,2)$ part of its operator, a factor two. In the selected pair the original $f$, interpreted as an alternating multilinear function of the quadratic arguments, uses $A^2\wedge B^2$. The operator replaces it by
$$
     2A^2\wedge B^2-A^2\wedge AB-AB\wedge B^2 .
$$
In the translated term the sought coefficient is
$$
                         3At\wedge B^2-2AB\wedge Bt.
$$
The first, untranslated $P$ has no such coefficient. Thus the displayed bivector enters with the overall factor $-2^{g-2}$. To see that contraction in $f$ with the displayed difference and the final $t^2$ is nonzero, take $t=u_1$, $B=u_2$, $A=u_h$ for the coordinate vectors of the $Y$ space. Here $h\ge3$ since $a=2g-1\ge7$. The monomials $u_1u_h,u_2^2,u_1^2$ all belong to the exterior list of $f$, using $\alpha_2\ge1$. Polarize the remaining arguments to that list with these three removed. They include $u_1u_2$, so the second wedge term has a duplicate and vanishes, whereas the first term is nonzero. Thus the polynomial is nonzero also when $m=2$.

The [finite checks](even.py) verify the pole inequalities, the signed scalar sum and the translated coefficient. See [the transcript](even.txt).
