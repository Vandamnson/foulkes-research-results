# A partial-product restriction up to the binary tail threshold with three rows free

Over the complex numbers let $b=a+d\ge a$, $n\ge3$, and put $q=d+n$. Assume
$$
                    a\ge\max(128,8n+64),\qquad b\ge2(n+14)^2.       \tag{1}
$$
Restriction of degree-$a$ polynomials on degree-$b$ forms to forms having $q$ linear factors is injective on every type $\lambda$ with
$$
             t=\sum_{j>3}\lambda_j\le a-n-\mathbf1_{\{d=0,\ a\text{ odd}\}}.
                                                                       \tag{2}
$$
Only the three largest rows are exempted from this count. The allowed number of extra factors $n$ can grow with the parameters. This is a partial-product assertion. The corresponding question on the fully split locus is stronger.

## 1. A ternary test

Use the notation of [Section 1 of the ternary proof](Proof.md#1-a-polynomial-test-at-several-directions). Thus $p$ generic ternary vectors $y_j$ receive derivatives from $x$. Let $G(x;y_1,\ldots,y_p)$ be homogeneous of degree $c+p-2$ in $x$, degree $r=c+h$ in each $y_j$, symmetric in the $y_j$, with $c,h\ge1$, $p\ge3$. Suppose
$$
 \prod_{j\ne l}(y_j\cdot\partial_x)G=0\qquad\text{for each }l.
$$
Then $G=0$ if $p-2>h$ and either
$$
                r\ge 3h+1
                 \qquad\text{or}\qquad
                p-2\ge\binom{2h+2}2.                             \tag{3}
$$
We will also use $p-2=h$ in the first alternative, when $c+p-2$ is odd.

For clarity we detail the adjustments to that proof. Section 1 works also for $c=1$ and $p-2=h$. For the derivative omitting $i,j$ it gives
$$
            H_{ij}=[x,y_i,y_j]^c N_{ij}
$$
with degrees $h,h$ at $i,j$ in $N_{ij}$, and on every binary plane the triangle identity for
$$
                       [y_i,y_j]^{c+1}N_{ij}.
$$
For the first alternative in (3), Section 2 forces each $[y_i,y_j,y_l]$ with $l\ne i,j$ to divide $N_{ij}$. If $p-2>h$ that already gives zero. At equality their product uses up both degrees, so $H_{ij}$ equals
$$
         [x,y_i,y_j]^c\prod_{l\ne i,j}[y_i,y_j,y_l]
$$
times a polynomial independent of $i,j$. This explicit product has odd sign under interchange of $i,j$ when $c+p-2$ is odd, whereas $H_{ij}$ is symmetric.

For the second alternative, assume the $N_{ij}$ nonzero and use the least diagonal order $u$ and the leading coefficient
$$
 T(v,w)=[\epsilon^u]N_{ij}(v,v+\epsilon w).
$$
The omitted labels remain free. As in Section 3 there, put $y_i=y_l+Xw$, $y_j=y_l+Yw$ and $L=c+1+u\ge2$. The triangle identity gives
$$
       (Y-X)^L V(X,Y)\in(X^L,Y^L),\qquad V(0,0)=T(y_l,w)
$$
with the plane bracket normalized by $[y_l,w]=1$. A mixed term of degree $L$ forces $V(0,0)=0$. Thus for any fixed nonzero $w$, the homogeneous polynomial $T(v,w)$ of degree $2h-u$ in $v$ vanishes at the $p-2$ other generic vectors $y_l$.

Interpolation gives $T=0$, since the evaluation functionals at generic points span once their number reaches the dimension, and $w$ is arbitrary. This contradicts the choice of $u$. As usual the products omitting two labels form a basis, so vanishing of all $H_{ij}$ gives $G=0$.

## 2. Scheduling rules

A highest vector in the kernel has transverse degree $t$ in letters outside the first three coordinates. Write the space of linear factors as $U_0\oplus Z$ with $U_0$ on those three coordinates. Evaluate the equation on
$$
                H+\sum_{|\kappa|>0}z^\kappa T_\kappa ,
$$
where $H$ is a ternary form of degree $b$, $z^\kappa$ is a monomial in the $Z$ letters, and $T_\kappa$ is a ternary form of degree $b-|\kappa|$. Take each multihomogeneous component in the $T_\kappa$ and polarize in each of them. If the arguments have $q$ fixed linear factors in $U_0$ in common, every resulting expression is zero, by linearity in each polarized slot. It suffices to show that these expressions are zero for arbitrary arguments.

For a given component we have $s$ active ternary slots of degrees $b-k_i$ with $k_i\ge1$, $\sum k_i=t$, and $a-s$ copies of a residual ternary form $H$ of degree $b$. Put $U=t-s=\sum(k_i-1)$. Additional slots $k_i=0$ may be obtained by polarizing $H$ while keeping a number of copies of $H$ repeated. We may order all active slots as desired.

Starting from $q$ labels, pass the slots one by one using increments one or two. At position $i$ let $w_i$ denote the number of increments two so far and write
$$
 p_i=q+i+w_i,\qquad r_i=a-i,\qquad h_i=n+k_i+w_i-2.
$$
At an increment two it is sufficient that $r_i\ge h_i$ by testing on products of $p_i-2$ labels. At an increment one, we may use Section 1 with $c=r_i-h_i$ when
$$
\begin{gathered}
      r_i\ge h_i+1,\qquad d+i>k_i,\qquad
      r_i\ge3h_i+1\ \text{ or }\ p_i-2\ge\binom{2h_i+2}2 .
\end{gathered}\tag{4}
$$
For $r_i\ge3h_i+1$ and $b-k_i$ odd we may allow $d+i=k_i$. Indeed $p_i-2-h_i=d+i-k_i$.

These rules eliminate slot $i$ because fixing the subsequent slots and $H$ on products with $p_i$ common labels leaves degree $r_i$ in each label. More precisely, after the $i$th step we claim vanishing whenever the arguments after slot $i$, including $H$, have $p_i$ common factors. The earlier arguments are arbitrary. To prove this claim, test slot $i$ at $x^{b-k_i}$. The preceding step kills every derivative in $x$ using $p_{i-1}$ distinct labels, since the replacement in this slot then has exactly those prescribed factors, possibly with further factors. At an increment two the products of $p_i-2$ labels form a basis as in the ternary proof. At an increment one, (4) gives the test of Section 1 since $b-k_i=p_i-2+c$ and $p_i-2-h_i=d+i-k_i$. Thus the claim follows by spanning with powers. The form degree at slot $i$ is always at least $p_{i-1}$ under these rules, so every earlier step has sufficient room to prescribe the factors. With $w$ total increments two and $r$ repeated copies of $H$ left, we finish by the ternary theorem in [Section 4 of the ternary proof](Proof.md#4-successively-freeing-arguments) provided
$$
                         r\ge n+w,\qquad b\ge(n+w+1)^2-3.          \tag{5}
$$
Indeed the final label count is $b-r+n+w$.

## 3. Choosing the order

Put $J=\lfloor a/8\rfloor$, so $J\ge16$. First place the $w$ slots with $k_i>J$ in decreasing order, all with increment two. Here $w\le7$ because $t\le a<8(J+1)$. At $i=1$ we have $k_i\le t\le a-n$ so $r_i\ge h_i$. At $2\le i\le w$, $k_i\le a/2$, giving the same inequality since $a/2\ge n+12$.

All remaining increments are one. Next place
$$
                        M=\min(J,U-w)
$$
extra slots with $k_i=0$. This is nonnegative since $U\ge wJ$. At a square ($d=0$), if $w+M<J$ there are two possibilities.

* If $a-t\ge n+1$, increase $M$ by one.
* If $a-t=n$, then $a$ is even. Keep $M$ and put one slot with $k_i=1$ immediately after the zero slots. Indeed $w+M<J$ implies $w=0$ and $U<J$. Thus $s=a-n-U>U$ and at least one slot has $k_i=1$.

Place the remaining positive slots in decreasing order. We call this last list the ordered remainder. The final number of repeated arguments is $r=a-s-M\ge n+w$ since $a-s=a-t+U$ and an extra unit of $M$ was used only with an extra unit of $a-t$. Thus (5) is met. In particular the polarization is available and no label count exceeds $b$.

For every increment one we have $d+i>k_i$, apart from the possible even-square step $i=k_i=1$ where $b-k_i$ is odd. Indeed the zero slots always satisfy this. The possible specially placed singleton satisfies it unless it is first at the square. At the ordered remainder, if $w+M\ge J$ then $i>J\ge k_i$. If the original $w+M<J$, we had $w=0$ and $M=U$ before any adjustment, so $k_i\le U+1$ and $d+i\ge U+2$ there.

For the zero slots, the possible special singleton and the first $J$ slots of the ordered remainder, $i\le2J+8$ and $h_i\le n+J+5$. Hence
$$
                 r_i\ge a-2J-8\ge3(n+J+5)+1
$$
since $a-5J\ge3a/8\ge3n+24$. This proves (4) there, including the parity case.

At every later position $k_i\le7$, since the ordered remainder has by then used at least $J+1$ slots of size at least $k_i$ and $t<8(J+1)$. Thus $h_i\le n+12$. When $k_i=1$, $r_i\ge r\ge n+w=h_i+1$. For $k_i\ge2$ use
$$
 U\ge wJ+(J+1)(k_i-1),\qquad M\le J,
$$
giving $U-M\ge w+k_i-1$ and hence $r_i\ge n+w+k_i-1=h_i+1$.

Finally if $r_i\le3h_i$, then
$$
 p_i-2=b-r_i+n+w-2\ge b-2n-38
     \ge\binom{2n+26}2\ge\binom{2h_i+2}2.
$$
This proves the remaining conditions in (4) and concludes the argument.
