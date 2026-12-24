# Only the occupied singleton shape needs room

Proof of [Theorem 4 and Proposition 3](Proof.md#3-a-test-using-every-positive-excess). Research draft pending independent review. We use the exact character calculations of [the long-prefix proof](../long-prefix/Proof.md#3-what-an-error-term-must-supply), called L, and the distinct-letter argument of [the variable-prefix proof](../variable-prefix/Proof.md#51-a-common-weight-still-pays-for-the-dropped-letters), called P. The analytic estimate in this part is elementary.

## 1. The scalar line

Assume the hypothetical sequence and size estimates in [the proof of Theorem 4](Proof.md#3-a-test-using-every-positive-excess). In particular $j=O(a^{.81})$, $B-j\sim B$, $q-j\sim q$. Write $C_*=C_j^+$, so $C_*+D^-_j\le a+2E_*$. Take a sorted minimizing $p$ for the budgets $(\lambda_i-j)_+$ on indices $2,\ldots,a$, with prices one on zero budgets. Existence and exact supporting occupations follow from [P Section 2](../variable-prefix/Proof.md#2-removing-a-tail-of-small-squares) applied at each finite rank. Put
$$
       Y=1/p_2,\qquad W=C_*/Y,\qquad \epsilon=\Lambda^{-4},
                       \qquad E_*=a\Lambda^{-60}.
$$
Then
$$
  C_*\le a+2E_*,\qquad a/\Lambda^2\lesssim (B-j)/C_*\le Y\lesssim\sqrt B=o(a),
       \quad W\to\infty,\qquad
                         p_i\ge 40\epsilon\quad(i\ge3).                       \tag{1}
$$
Indeed the two-axis integral in P Section 2 gives $C_*\gtrsim((B-j)(q-j))^{1/3}\gtrsim(Bq)^{1/3}$. The scalar axis gives the upper bound on $Y$, while $C_*/\sqrt B\gtrsim R^{1/6}/(1+\log R)^{1/3}$. The box on axes two and $i$ of side lengths $Y/4$ and $1/(4p_i)$ gives $p_i\ge Y/(16C_*)\gtrsim\Lambda^{-2}$. Write
$$
         \mathcal L=\sum_{v\ge0}(1-v/Y)_+,\qquad
                     \mathcal L_{\rm out}=\mathcal L_a(p)-\mathcal L,
$$
where $v$ on the scalar line is integral.

Divide $g=b-a$ into $\lceil g/((j+1)\Lambda^{61})\rceil$ positive integers as evenly as possible. At each step increase the outer degree by one and decrease the inner by that integer, adjusting only the first row. All labels remain legal since $g=o(a)$ and $\lambda_1\sim a^2$ by the reduction of Theorem 4. Finish by increasing the outer degree at inner degree $a$ by multiplication by highest vectors, which is injective. A strictly decreasing step must occur, of the form
$$
       (n-1,f+e)\longrightarrow(n,f),\qquad
       n,f\sim a,\quad f\ge a,\quad
            e=O((j+1)\Lambda^{61}),\qquad (n-a)(j+1)=O(E_*) .                 \tag{2}
$$
Use $j=O(a^{.81})$ and $g=o(a)$. Set $F=f-j$, $M=B-j$, $H=\ell(\lambda)$.

## 2. The exact expansion with two leading letters

Use leading letters $1,x$. Let $\gamma$ list the positive excesses over $j$ below row two. With $j\ge3$ let $\xi$ list the positive deficits from $j$ below row two through row $n$ in reverse order. The old endpoint omits the first row of $\xi$, of length $j$. These diagrams fit the available ranks since $B>j$. There is no smallness condition on their first rows or areas. For $j=1$ the deficit is a column and is handled by a variable $y$. Use the auxiliary alphabets $P_+,P_-$ with the second absent for $j=1$.

We recall [L Section 3](../long-prefix/Proof.md#31-exact-expansions) in this rank. Its identities follow from the [mixed character formula](../mixed-center/Mixed.md) and Weyl extraction, with no lower rank restriction beyond having both leading letters. Write $\mathcal H_u=(1,x,\ldots,x^u)$, empty for $u<0$. For cap increase $e'=0,e$, take the following site spaces, ranging over nonnegative auxiliary degrees.

| Base | Power | Auxiliary and leading character |
| --- | --- | --- |
| $j\ge3$ | exterior | $h_i[P_+]h_t[P_-]\mathcal H_{F+e'+t-i}$ |
| $j=1$ | exterior | $h_i[P_+]\mathcal H_{F+e'-i}$ |
| $j=1$ | symmetric | $y h_i[P_+]\mathcal H_{f+e'-i}$ |

Use the sum of the site counts equal to the outer degree. At $j=1$ the $y$ target is that degree minus $H$. Take the requested auxiliary Schur coefficients and the $x^M$ coefficient after multiplying by $1-x$ and the correction
$$
 \begin{cases}
 \displaystyle
 \prod_{p'\in P_+,v\in\{1,x\}}(1-p'/v)
 \prod_{q'\in P_-,v\in\{1,x\}}(1-q'v)
 \prod_{p'\in P_+,q'\in P_-}(1-p'q'),& j\ge3,\\[4pt]
 \displaystyle
 \prod_{v\in\{1,x\}}(1+yv)^{-1}
 \prod_{p'\in P_+}\left((1+yp')^{-1}\prod_{v\in\{1,x\}}(1-p'/v)\right),&j=1 .
 \end{cases}                                                                  \tag{3}
$$
Here each $\mathcal H$ denotes the sum of its weights when used in a character. At $j\ge3$ compare the two endpoints directly. At $j=1$ for ordinary coefficients $P(n,f)$ with all lower rows fixed write
$$
    G=P(n,f)-P(n-1,f),\qquad E=P(n-1,f+e)-P(n-1,f).
$$
In $G$ omit the unit in the unmarked symmetric alphabet. In $E$ retain only terms using a newly available site.

An unmarked site has total auxiliary degree zero. Separate the unmarked exterior powers on $\mathcal H_F$. At count $h$ and exponent $P$ their contribution with the remaining leading root is
$$
             A(h,P)=[z^h x^P]\,(1-x)\prod_{v=0}^F(1+z x^v).                     \tag{4}
$$
The principal sum is the new endpoint, or $G$, with constant correction. Errors are the other corrections there and the old endpoint or $E$. All factors besides (4) are genuine after taking out the explicit correction signs and expanding the prescribed difference. Keep common marked powers intact. The correction and high factors can ultimately be bounded by ordered labels and ordered leading letters. We justify positivity before using this bound.

### 2.1. Counts and scalar weights

We specify the bookkeeping to include the case when the total auxiliary area exceeds the outer degree. Put
$$
   h_0=\begin{cases}
        n-|\gamma|-|\xi|,&j\ge3,\\ H-|\gamma|,&j=1
       \end{cases}
      =R_{j,2}-(n-a)(j-1).
$$
Here $R_{j,2}$ is defined as in the main proof, using all rows after the second through $a$. The integer $h_0$ may be negative.

* The correction has total auxiliary degree $J_R$, $y$ degree $f_R$ and $q_R=J_R+f_R$. Its leading exponent is at least $-q_R$.
* High sites are the new marked sites, the new unmarked exterior sites and, in $E$, unmarked symmetric sites of degree at least $f$. Write $s_I,f_I$ for their marked exterior and symmetric counts, $l_V,l_H$ for their unmarked counts, $L=s_I+f_I+l_V+l_H$, and $J_I$ for total auxiliary degree. A high site with auxiliary degree $i+t=l$ has scalar exponent at least $F+1-l$. Its possible exponents form at most $e+1$ levels at fixed type and fixed split. Every term of $E$ has $L>0$.
* Common marked sites use total auxiliary degree $J_c$ and exterior and symmetric counts $s_c,f_c$. Set $\delta_c=J_c-s_c$. At $j=1$ the common unmarked symmetric space on the principal side has count $k_0=n-H-f_c$ with letters $x,\ldots,x^f$. As in [L Section 3.2](../long-prefix/Proof.md#32-bookkeeping), include the corresponding error space into this one with shift $x^{-f_R}$ in $G$, by padding with $x$. In $E$ multiply each low unmarked letter by $x$ and pad with $x$, giving shift $x^{-k_0}$. The original count there is $k_0-1-f_R-f_I-l_H$. Any nonzero input has $k_0\ge0$ and $f-k_0\ge H-(n-a)\ge C_*/2$ by $H=a-D^-_1\ge C_*-2E_*$.
* For an old endpoint at $j\ge3$ put $(l_0,s_0)=(j,j-1)$, otherwise $(0,0)$.

The unmarked exterior counts on the principal and error sides and the number of singleton labels to insert are
$$
        h=h_0+\delta_c,\qquad
        h'=h+q_R+J_I-s_I+s_0-l_V,\qquad b_*=J_R+J_I+l_0.                      \tag{5}
$$
These identities follow by subtracting used site counts and auxiliary degrees. Each inserted marked exterior singleton adds one to both counts in $\delta_c$. Of the $b_*$ labels, $l_0$ are specifically negative to restore the missing row.

At a given scalar weight write $P'=M-u_c-u_R$. Here $u_c$ is the scalar exponent on the common factors including low unmarked symmetric letters, and $u_R$ is that of the correction, high sites and shift. Before including a symmetric power take its actual low letters and omit the shift. The convention for a principal term is $P'=M-u_c$, $h'=h$, with zero error data.

## 3. The loss and the number of occupied singletons

For axes $3\le i\le a$ give the corresponding positive auxiliary label charge $\delta_i=1-p_i$ when it is present. Other labels have charge zero. The total at the requested auxiliary highest weight is $C_D=\sum_{i=3}^a\delta_i(\lambda_i-j)_+$. By (2) here and (5) of the main proof,
$$
       M/Y+\mathcal L-h_0
                   \le C_D-\mathcal L_{\rm out}+O(E_*) .                      \tag{6}
$$
Indeed the left side equals $C_*+D^-_j-a+C_D-\mathcal L_{\rm out}+(n-a)(j-1)$ by direct subtraction. This identity has no error proportional to the number of charged axes.

At any contributing auxiliary multiplicity, split the requested highest weight among the factors. The old negative row has no positive charge. Denote common and remaining charges by $C_c,C_R$, so $C_c+C_R=C_D$ and $C_R\le(1-40\epsilon)(q_R+J_I)$. Consider the loss
$$
            L_c=u_c/Y+\delta_c-C_c+\mathcal L_{\rm out}.
$$
For any realization in distinct common exterior letters and unrestricted symmetric letters we have $L_c\ge0$. More precisely a common marked exterior letter of scalar exponent $v$, auxiliary degree $l$ and multiplicities $w$ on the charged labels contributes before the slack sum
$$
             v/Y+p_{\ge3}\cdot w-1+(l-|w|).
$$
A negative value requires $l=|w|\ge1$, so the letter is determined by $(v,w)$, including the first exponent fixed by its cap. These pairs are distinct. Their total negative part is at most $\mathcal L_{\rm out}$. A marked symmetric letter has no subtraction of one and an unmarked common letter is harmless. Consequently **the sum of all positive contributions is at most $L_c$**.

Put
$$
           D_0=\epsilon(q_R+J_I)+s_0+LW .
$$
Then $D_0\ge\epsilon$ on errors. For a fixed constant $c_0>0$ and large $a$,
$$
           h'-h+u_R/Y\ge(1-4\epsilon)(q_R+J_I)
                              +\tfrac34 s_0+c_0 D_0.                          \tag{7}
$$
The scalar correction including a possible $G$ shift costs at worst $-2q_R/Y$. The total high exponent after a possible $E$ shift is at least $LC_*/2-J_I$ since $L>0$ for that shift and $F+1\ge C_*/2$. Thus its cost is at least $LW/2-J_I/Y$. Use $1/Y=o(\epsilon)$ and $s_I+l_V\le L$ with $W\to\infty$. This proves (7) also before the symmetric inclusions.

For $A(h',P')\ne0$, some term of (4) gives distinct scalar exponents with sum $P'$ or $P'-1$. In either case
$$
   0\le P'/Y+\mathcal L-h'
               \le O(E_*)-L_c-c_0 D_0 .                                      \tag{8}
$$
The lower bound is the price inequality. For the upper bound combine (5)–(7) and the bound on $C_R$. This estimate includes all principal terms, and holds before and after enlarging the errors.

### 3.1. The occupancy bound

Separate from the common marked exterior singleton sites the two scalar alphabets
$$
       U_+=(1,x,\ldots,x^{\lfloor(1-8\epsilon)Y\rfloor}),\qquad
       U_-=(1,x,\ldots,x^{\lfloor a/\Lambda^8\rfloor}) .
$$
Only the positive one is used at $j=1$. Both fit the caps. In each color exterior Cauchy gives a sum over auxiliary shapes $\alpha$ with scalar character $\mathbf S_{\alpha'} U$ for the transpose $\alpha'$. Write $\alpha^+$ for the positive shape.

**Claim.** Every contributing term in (8), at a fixed common scalar exponent, satisfies
$$
           \alpha^+_1\le 1+(1-12\epsilon)Y+O(E_*/\epsilon).                   \tag{9}
$$
To see this, retain the grading by each individual letter of $U_+$ before specializing to $x$. At the prescribed common scalar weight choose an occurring weight in this finer grading. A semistandard tableau for $\mathbf S_{(\alpha^+)'}U_+$ uses at least $\alpha^+_1$ distinct letters by its first column. This same monomial multiset can be used together with the auxiliary weight split giving $C_c$. Indeed after separating the singleton alphabets, decompose the remaining genuine factors by auxiliary types. Each fixed multiplicity space is tensored with its entire auxiliary module. The scalar weights in these spaces and the finer weights in the singleton Schur functors occur with every weight of the respective auxiliary modules. The split exists because the requested highest weight occurs in the product. Returning by the equivariant exterior Cauchy inclusion gives a realization in distinct common exterior letters with the specified finer degrees. The charge bound also holds for this realization.

Each occurrence of a positive singleton with $v>(1-12\epsilon)Y$ now has positive contribution at least $28\epsilon$, whatever its auxiliary label, by (1). There are $O(E_*/\epsilon)$ such occurrences by (8), and at most $1+(1-12\epsilon)Y$ distinct remaining letters. This proves (9).

Since $b_*\le 2D_0/\epsilon=O(E_*/\epsilon)=o(\epsilon Y)$, every positive shape $\tilde\alpha$ obtained by adding up to $b_*$ boxes to this predecessor satisfies
$$
                 \dim U_+-\tilde\alpha_1\ge 2\epsilon Y .                    \tag{10}
$$
In the negative color every contributing endpoint is contained in $\xi$, with first row at most $j=o(a/\Lambda^8)$. This gives a gap at least $a/(2\Lambda^8)$ there. We did not compare $\dim U_+$ with $\gamma_1$. The latter may be much larger than $Y$.

## 4. A partition estimate for the two-row coefficient

Write $p(n)$ for the ordinary partition number in this section only, zero for $n<0$. Let $p_{\ge2}(n)$ count partitions with no part one. For $n\ge2$,
$$
                p_{\ge2}(n)\ge p(n)/(n+1).
$$
Indeed record the number of ones. Replace two or more ones by a part of their total size. With exactly one, add it to the largest other part. Both procedures are reversible given the record, as is the case of no ones.

For integers $0\le k\le n$ and $n\ge1$ we have the uniform estimate
$$
              p(n-k)\le 2^{-\lfloor k/\lceil 3\sqrt n\rceil\rfloor}p(n).       \tag{11}
$$
The logarithmic derivative of the Euler product gives $r p(r)=\sum_{l=1}^r \sigma_1(l)p(r-l)$ with $\sigma_1$ the sum of positive divisors. For $m=\lceil3\sqrt n\rceil$ and $m\le r\le n$, use $\sigma_1(l)\ge l$ and monotonicity by adding ones to get $r p(r)\ge m(m+1)p(r-m)/2$. Iterate and use monotonicity for the remaining shift. This argument only requires formal series.

For $\Delta=P-\binom h2$, (4) counts partitions of $\Delta$ in an $h$ by $F-h+1$ rectangle minus the corresponding count at $\Delta-1$. This follows by subtracting $0,1,\ldots,h-1$ from the increasing scalar choices. We claim that uniformly for
$$
                 h\sim Y,\qquad 0\le\Delta\lesssim Y E_* ,
$$
the coefficient is nonnegative, is zero at $\Delta=1$, equals one at $\Delta=0$, and for $\Delta\ge2$ satisfies
$$
            p(\Delta)/(2(\Delta+1))\le A(h,P)\le p(\Delta).                    \tag{12}
$$
Indeed both rectangle sides are at least $Y/2$ eventually. The excluded partitions at $\Delta$ have a part larger than a side, possibly after transposition. They number at most $2\Delta p(\Delta-\lfloor Y/2\rfloor)$ by removing a largest part. If the latter argument is nonnegative, (11) saves an exponential in $Y/\sqrt{\Delta}\gtrsim\sqrt{Y/E_*}\gtrsim\Lambda^{29}$, beating every fixed power of $a$. Thus the subtraction leaves at least half the unrestricted count without ones. The upper bound follows directly.

For (8), put $\Delta'=P'-\binom{h'}2\ge0$. The exact scalar sum with $r=\lceil Y\rceil$ is $\mathcal L=r-\binom r2/Y$. Consequently
$$
 P'/Y+\mathcal L-h'
      =\Delta'/Y+
        \frac{(h'-Y-1/2)^2-(r-Y-1/2)^2}{2Y}.
$$
Thus $h'=Y+O(\sqrt{Y E_*})$ and $\Delta'=O(Y E_*)$. Equation (12) proves the required nonnegativity of all nonzero residuals, including those of the enlarged representations. This justifies taking character upper bounds by inclusions.

### 4.1. Replacements

Take an error with nonzero residual and insert $b_*$ singleton labels into the two indicated alphabets, of the prescribed colors. At any sum $u_*$ of their scalar exponents put $P=M-u_c-u_*$. Each ordinary insertion costs at most $1-8\epsilon$ in units of $Y$ and each of the $l_0$ restored negative ones costs $O(\Lambda^{-6})=o(\epsilon)$. Using (7), $J_R+J_I\le q_R+J_I$ and $l_0\le2s_0$, we obtain
$$
           h'-h+(P-P')/Y\ge c_1 D_0 .
$$
Also $|h'-h|\le 3D_0/\epsilon$ by (5). As $D_0=O(E_*)$, both counts are $Y+O(\sqrt{Y E_*}+E_*/\epsilon)=Y+o(\epsilon Y)$. We therefore have
$$
       \frac{\Delta-\Delta'}Y
                =\frac{P-P'}Y+(h'-h)\frac{h+h'-1}{2Y}
                \ge c_2 D_0.                                                 \tag{13}
$$
Conversely (6) and $L_c\ge0$ give
$$
        P/Y+\mathcal L-h\le O(E_*)+C_R-u_*/Y
                             \le O(E_*/\epsilon).
$$
Thus $\Delta=O(Y E_*/\epsilon)$ and $\Delta\ge c_2\epsilon Y\gg1$. Estimate (12) holds also at this larger bound, since $\sqrt{Y\epsilon/E_*}\gtrsim\Lambda^{27}$. Applying (11) to (13), and absorbing the polynomial factors since $D_0\ge\epsilon$, gives
$$
             A(h,P)>0,\qquad
                  A(h',P')\le e^{-\Lambda^{25}D_0} A(h,P).                   \tag{14}
$$
This holds for **every** scalar weight of the inserted factors. Negative principal counts cause no issue since the construction from a nonzero error has just given $h\sim Y$.

## 5. Summing the replacements

We include details since (10) concerns only endpoints reached from contributing errors. Separate the two singleton spaces by exterior Cauchy and hold fixed all remaining common data, including auxiliary types. For each correction and high-site choice replace the auxiliary factors by ordered single labels, retaining scalar weights with multiplicities. The high powers are bounded by tensor powers within each class. These are character inclusions. By (8) and (12) every additional nonzero term in the enlargement has nonnegative residual coefficient.

Use Pieri in each color to move the missing single labels into the corresponding separated singleton shape $\alpha$. At the old endpoint with $j\ge3$ first include its negative target into the new target by the extra $l_0$ labels. Such a path exists because the old shape is contained in the new one. Associativity of tensor products then bounds the old auxiliary multiplicity by the sum of the new multiplicities over enlarged shapes $\tilde\alpha$, counted with the standard tableau numbers $f^{\tilde\alpha/\alpha}$. In positive and negative colors the numbers of added boxes $b_+,b_-$ total $b_*$. All contributing endpoints fit their spaces by (10) and the negative gap. The untouched common counts and auxiliary types are the same, and (5) gives precisely the principal count.

For one path and fixed error data the multiplier against the principal contribution is at most
$$
       e^{-\Lambda^{25}D_0}\dim Z_R
          \prod_{\pm}\frac{\dim\mathbf S_{\alpha'} U_\pm}
                              {\dim\mathbf S_{\tilde\alpha'} U_\pm},           \tag{15}
$$
where $Z_R$ contains the scalar correction, high letters and shift. Omit the absent color. This is the scalar version of [the partial trace in L](../long-prefix/Proof.md#51-path-counts-and-trace) and [P Section 6](../variable-prefix/Proof.md#6-taking-the-trace-and-summing). Here is a direct justification. Project orthogonally onto the transposed Pieri copy of the enlarged Schur module in the product of the predecessor and the added tensor powers, independently in each color. The partial trace over the added factors is scalar on the predecessor by equivariance under the full unitary groups of $U_\pm$. Its scalar is the inverse of the dimension ratio in (15), by taking the trace. Sum on a scalar weight basis of the common factors and the added tensor powers. The projection commutes with the total scalar action. Each of its diagonal entries is nonnegative. When the corresponding error weight has a nonzero contribution, (14) bounds that contribution against every inserted weight. When there is none, the principal trace on that weight is nonnegative by (8) and (12) on the range of the projection. This proves (15). If the projection has no range at a specified total weight, its corresponding diagonal entries vanish. The partial trace identity ensures the stated sum over all added weights at every predecessor weight.

For fixed endpoint of size $l$ in a color the sum over predecessors with $b$ fewer boxes, including path counts, costs at most
$$
       \sum_\alpha f^{\tilde\alpha/\alpha}
           \frac{\dim\mathbf S_{\alpha'}U}{\dim\mathbf S_{\tilde\alpha'}U}
            \le \frac{(l)_{\downarrow b}}{(\dim U-\tilde\alpha_1)^b}
            \le (3a^2)^b .                                                    \tag{16}
$$
Use the hook-content formula and $\sum f^\alpha f^{\tilde\alpha/\alpha}=f^{\tilde\alpha}$ as in [L (19)](../long-prefix/Proof.md#52-cost-of-all-paths). Here $l\le 3a^2$ by total size and $j=o(a)$, and we use (16) only on reached endpoints. The dimension gaps on these endpoints do not depend on which predecessor is then summed. For fixed error data the removed singleton counts determine the old counts, so there is no extra sum over untouched sites.

Finally $D_0$ dominates a constant times $\epsilon(q_R+J_I+l_0+L)$. The correction choices and scalar dimensions cost at most $C_3^{q_R}$ by (3). A high letter has a bounded number of types, at most $e+1\le 2a$ levels and $l+1$ splits at auxiliary degree $l$. Its scalar weight at a level has multiplicity one. For a fixed $L>0$ we may order the classes in a predetermined order and then sum over all ordered lists of $L$ sites. Distributing total auxiliary degree $J_I$ costs at most $2^{J_I+L}$ choices, with the splits costing at most $2^{J_I}$. Hence (16) and all these losses cost at most $\exp(O(\Lambda)(q_R+J_I+l_0+L))$. The negative exponent in (15) absorbs this bound and the sum over all nonzero error data is $o(1)$ by geometric series. At $j=1$ every term of $E$ has $L>0$. At $j\ge3$ every old term has $l_0=j$. The other errors have $q_R>0$.

Thus the absolute error is bounded by $o(1)$ times the nonnegative principal sum. With zero principal sum the same argument excludes all errors. This contradicts the strict decrease in (2) and proves Proposition 3. $\square$
