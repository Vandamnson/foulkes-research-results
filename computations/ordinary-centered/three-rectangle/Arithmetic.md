# The coefficient checks for marked partitions

This note proves the computational statements in [Propositions 4 and 5](Proof.md#4-the-two-paths). The finite part uses exact integer recurrences. For an unbounded index we bound the coefficients by polynomials in that index and in the position in a short interval. The programs and the ranges used are given below.

## 1. Direct coefficient comparisons

Normalize each bracket $[a]$ as $(1-q^a)/(1-q)$ after dropping $z^{a-1}$. All recurrences for products use
$$
             y_j=x_j-x_{j-c}+y_{j-b}
             \quad\text{for}\quad Y(q)=X(q)(1-q^c)/(1-q^b),
$$
with zero at negative subscripts.

### Formal products

In [finite.cpp](finite.cpp) put $B=N-h=n+i+j$. At each $B$ run over $c=\min(n,B-n)$ and take both possible $n$ once. At fixed $n$ let $x=\min(i,j)$ run from one through $\lfloor(B-n)/2\rfloor$. Then $S=\min(B-n,n+x)$, so $c,x\le S$. Start with the Gaussian polynomial for $(n,B-n)$, updated in $c$ by $[B+1-c]/[c]$. Update in $x$ by $[B-n-x+1]/[x]$ to get the normalized multinomial for $(n,i,j)$. At either needed ordering multiply successively by $[B+h]/[n+i+h]$ as $h$ increases from one to four. This gives the normalized polynomial $F(i,j)$ at each $h$.

Test (6) of the proof if $i<j$, (7) if $i\ge j\ge2$, using the indicated values of $h$. Take $S\ge16$, $N\le700$, and if $N\ge260$ restrict to $S\le49$. In (6) first divide by $[n+j+h]$, then to reach $P_k$ multiply $P_{k+1}$ by $[n+i+k+1]/[n+j+k]$. In (7) divide by $[i+1]$ and multiply the result by $[j]/[n+i+h+1]$. Each update computes the series through $\lfloor(\rho+b_1-1)/2\rfloor$ and tests (9). The first half of the input polynomial suffices at the first test, since $P$ times $[b_1]$ is that polynomial. In subsequent updates the same truncation suffices since the new numerator index is at most the preceding value of $b_1$. The code checks this storage condition. Symmetry is used only in preparing polynomial inputs.

In [single.cpp](single.cpp) take $N\le700$, $17\le k\le N/2$, with $k\le52$ if $N\ge260$. Update the Gaussian in $k$ by $[N-k+1]/[k]$, divide by $[N-k+1]$, and test (9) outside index one. We obtain [28,758 tests](single.txt). The two-prefix counts are in [finite.txt](finite.txt).

### Endpoints

In [bounded.cpp](bounded.cpp) take $u\ge1$ and $v>u$. For each table row take $0\le s\le K$, using $h=H$ at zero and $h=g$ otherwise. Test

* $n+u\le15$, $v\le349$,
* $n+u\ge16$, $u+v+s\le15$, $n\le49$.

Here $r\le52$ and $u\le15$. Initialize the two polynomials in Section 6 of the proof at $v=u$. On passing to $v$ from $v-1$ multiply them respectively by
$$
                 [W+v]/[v],\qquad
            \frac{[n+v+s]}{[v+s]}\frac{[W+v]}{[n+v+s+h]} .
$$
Use the right side of (3) in the proof for $E_0$. The checks are exactly (10) and, for $s=0$, all successive suffix differences starting at $\lfloor(D+E_0)/2\rfloor$. The [counts](bounded.txt) are 1,174,344 and 36,624 parameter choices.

### Bounds on the integer sizes

The programs use [word arithmetic](../first-site/finite.cpp) modulo $2^{64l}$, comparing by the sign bit of the final difference. All update denominators have constant coefficient one so intermediate modular reductions preserve these residues.

Before the formal updates the input polynomial has nonnegative coefficients with sum at most $3^N$. Indeed the dimension of $F(i,j)$ is bounded by the multinomial coefficient with parts $n,i+h,j$ since
$$
          \binom Nj\binom{n+i}n\le\binom Nj\binom{n+i+h}n.
$$
When $N\ge260$ and $S\le49$ the dimension is at most $\binom N{53}2^{53}$, since one of the three parts is at least $N-53$. The same bound holds for the single-prefix input with $k\le52$. Hence it is below $2^{371}$ using $(6\cdot700/53)^{53}<128^{53}$.

Each of at most four formal updates increases the bound on absolute coefficients by at most $2N^2$ by the recurrence. The index range has fewer than $N^2$ entries since the initial degree is at most $N^2/2$. For $N\le700$ these updates together cost at most 80 bits, with two further bits sufficient for the subtraction and sign. In the two-prefix calculation with $B+4<260$ we use more than $\lfloor8(B+4)/5\rfloor+85$ bits. All other formal runs use 512 bits.

In [bounded.cpp](bounded.cpp), for $n+u\le15$ one has $W\le36$, $N\le385$. The dimension of the first product is at most $\binom{385}{36} 2^{36}$, and that of the second at most $\binom{385}{15}2^{15}$ since the $n,u$ positions can be chosen disjointly among $N$. Both are below $2^{220}$. In the short sum case $N\le68$, so $3^N$ suffices. Computing signed differences of the two coefficients and subtracting two such differences is safe in 256 bits.

## 2. Bounding coefficients with one unbounded index

The calculations in [rays.py](rays.py) and [endpoints.py](endpoints.py) use the following procedure. We describe the common calculation before specifying the lists. Write $v\ge L$ for the growing integer. The required coefficient is a sum of terms of the form
$$
      \sigma q^{sv+c}F(q)\frac{(1-q)\prod_{a\in I}(1-q^{v+a})}
                                    {\prod_{b\in J}(1-q^b)},                  \tag{12}
$$
where $\sigma$ is a sign, $F$ is fixed with nonnegative coefficients, and $J$ is a fixed list of at least two positive integers. In particular one may append a one to $J$ to eliminate the effect of the numerator $1-q$. For each subset of $I$ of size $i$, sum $a$, and each term $F_j$, we take the coefficient at
$$
                x=l-mv-t,\qquad m=s+i,\qquad t=c+a+j
$$
of the fixed fraction $(1-q)/\prod_{b\in J}(1-q^b)$, with multiplier $\sigma(-1)^i F_j$. The programs count subsets by size and sum.

The [partial fraction routine](../hook-coefficients/narrow.py) supplies a positive denominator $d$ and polynomials $p,e$ of degree at most $|J|-2$, with $e$ having nonnegative coefficients. At $x\ge0$ the fixed coefficient times $d$ is $p(x)$ plus an error bounded in absolute value by $e(x)$. In fact the partial fractions at one give $p(x)$. At a pole $\omega$ the term $C(1-q/\omega)^{-k}$ contributes
$$
                         C\omega^{-x}\binom{x+k-1}{k-1}.
$$
At each nonprincipal root of unity the program bounds $|C|$ by absolute Taylor division in $1-q/\omega$, using $|1-e^{2\pi i a/b}|\ge4\min(a,b-a)/b$ for $0\le a\le b$. To see the division explicitly, when $\omega^j=1$ remove the factor $1-q/\omega$ from $1-q^j$, giving constant $j$ and successive coefficients $(-1)^i\binom j{i+1}$. At other factors use the lower bound for the constant and $\binom ji$ above the constant. At one the numerator removes one zero, and elsewhere its coefficients are bounded by two and one. Expand the inverses only through the required pole multiplicity minus one, adding their bounds against the binomial polynomials above. This gives $e$. It also bounds the nonprincipal part of the polynomial-exponential extension to an arbitrary integer $x$ by $e(|x|)$.

### Scaled intervals

The upper limit is $2l\le nv+\alpha$ with $n>0$ and $U=nL+\alpha>0$. In this section $n$ denotes this slope. Introduce
$$
         r=(nv+\alpha)/U\ge1,\qquad t'=\frac{16n l}{nv+\alpha}.
$$
Then $t'\le8n$, and
$$
            16n x=(t'-16m)Ur+16m\alpha-16nt .                                \tag{13}
$$
Cut at the multiples of 16 up to $8n$. The first interval starts at a specified positive threshold, with the initial range proved separately. For an interval $[a,b]$ there are two cases.

* If $16m\le a$, include the polynomial $p(x)$. Bound its error by the polynomial $e$ evaluated at
$$
           \frac{(b-16m)U+\max(16m\alpha-16nt_{\min},0)}{16n}\,r,
$$
where $t_{\min}$ is the smallest offset for this group. This covers every nonnegative argument. For a negative argument the true coefficient is zero. The integer $x$ is bounded below by the floor of (13) divided by $16n$ at $t'=a$, $r=1$. Add the maximum absolute value of $p$ on the resulting finite list of negative integers as an additional constant error, separately for each offset.
* Otherwise $16m\ge b$. Include only an error bound, since the argument is bounded above at $t'=b$, $r=1$. For nonnegative arguments through that floor use the maximum coefficient of $1/\prod_{j\in J}(1-q^j)$ through the same index. This also bounds the absolute difference of two consecutive coefficients. Multiply by $d$ in the units of the calculation. Entirely negative groups are omitted.

Weights and subset counts multiply both principal contributions and errors, with absolute values for the latter. The programs evaluate sums of polynomial translates using exact moments of the offset lists. For example the coefficient of $r^j$ in the principal part before clearing the common denominator is
$$
     (t'-16m)^j U^j \sum_{h\ge j}\binom hj
                \frac{p_h(16m\alpha-16nt)^{h-j}}{(16n)^h}.
$$

Let $D$ be the maximum polynomial degree bound. Clear denominators and substitute $t'=(a+bz)/(1+z)$, multiplying by $(1+z)^D$. Thus a factor $(t'-16m)^j$ uses the coefficients of
$$
            (a-16m+(b-16m)z)^j(1+z)^{D-j}.
$$
Subtract the error bounds and, for each power of $z$, check that all partial sums of the coefficients in **descending** powers of $r$ are nonnegative. This suffices for $r\ge1$ by summation by parts. Taking $z\ge0$ and the limit at infinity covers the closed interval. The code uses only integer comparisons. This is sufficient even at the last endpoint where the top power in $r$ can cancel.

## 3. The formal products with one growing parameter

For $N\ge701$, $16\le S\le49$ the largest parameter $v$ of $n,i,j$ in Section 4 of the proof is unique. In (6) it can be $n$ or $j$, and in (7) it can be $n$ or $i$. All positive ordered pairs summing to $S$ are used for the two other parameters subject to the indicated order and lower bounds. For (8) put $v=N-k+1$, $S=k-1$ with $16\le S\le51$. Write $M=N-v$, $L=701-M$.

In (6)–(7) cancel the largest factorial in the denominator against $[N]!$. It has index $v$ or $v+1$. Every extra index greater than this largest factorial index cancels one distinct large entry. The remaining extra indices are fixed. This yields
$$
        f(q)=\frac{(1-q)\prod_{a\in I}(1-q^{v+a})}
                   {\prod_{b\in J_0}(1-q^b)},\quad
        |I|=n,\qquad |J_0|=n+1,\qquad
        D=nv+\alpha,\qquad \alpha=\sum I+1-\sum J_0 .
$$
Here $D$ is the degree parameter $\rho$ in (9) of the proof. For (8) we have $I=(1,\ldots,k-1)$ and $J_0=(1,\ldots,k)$. The [program](rays.py) generates these lists, identifying identical triples $(I,J_0,M)$ at fixed $S$. Its zero parameter stands for the growing argument. Substituting 1000 and 1001 gives the lists by the cancellations above, since the comparisons for cancellation are fixed throughout $v\ge L$.

For the ordinary first differences use (12) with $J$ obtained by removing a one from $J_0$, and $F=1$. For $l\le v$, in the two-prefix case both ones cancel with the denominator, giving nonnegativity. In the one-prefix case the initial difference series is
$$
                  H_k(q)=\frac{1-q}{\prod_{j=2}^k(1-q^j)} .
$$
This has nonnegative coefficients outside index one for $k\ge7$. Indeed $(1-q^{420})^4(H_7+q)$ has period 420 in its coefficients beyond index 2101, since multiplying once more by $1-q^{420}$ gives a polynomial of degree at most 2101. This follows from the multiplicities of the roots of unity in the denominator. The [verification](verify.py) checks nonnegativity through 2521. For the induction use $H_k=H_{k-1}+q^k H_k$. By induction on the coefficient index only the entry at $k+1$ can cause difficulty. There the coefficient of $H_{k-1}$ is at least one for $k\ge8$. Indeed it equals the corresponding coefficient for the infinite product, since the single parts $k,k+1$ omitted at the two consecutive sizes cancel. Increasing a largest part injects partitions without ones of size $k$ into those of size $k+1$. The latter include a partition with a tie at the top, using twos at even sizes or three threes and twos at odd sizes. This proves the initial comparison. The scaled calculation starts at $t'=7$, with the shorter first interval starting at $14$ available if a bound fails there. It checks $7U\le8nL$ so either choice overlaps the initial range throughout the ray.

### Cost of crossing the midpoint

For $D<2l\le D+N-1$, put $j=D-l$. We have to show
$$
             (f_j-f_{j-1})+(f_{D-j}-f_j)\ge0.
$$
We use the ordinary first difference at $j$ and bound the absolute cost of the second term. Here $2j\ge D-N+1$ ensures $j>v$ in our range, by the lists. For the scaled coefficient bound retain the additional cost on every interval $[a,b]$ for which
$$
                      (8n-b)U\le8n(L+M).
$$
The omitted intervals cannot meet the required range for larger $v$ either, since $\alpha\le nM$.

Let $J=J_0\setminus\{1\}$ with one occurrence removed and write $p_*(x)$ for the polynomial-exponential extension of the coefficients of $1/\prod_{t\in J}(1-q^t)$. For this function use the partial fractions with denominator list $J_0$ and numerator $1-q$. If $p_+(x)$ denotes the power series coefficient extended by zero at negative indices, then
$$
 p_*(x)=p_+(x)+(-1)^{n-1}p_+(-x-\textstyle\sum J).
$$
Indeed for a term $(1-q/\omega)^{-k}$ in the partial fractions, the extension at negative integers is the negative of its coefficient in the expansion at infinity, by the binomial formula. Invert the full reciprocal denominator to obtain the sign and shift above.

Taking complementary subsets now gives
$$
         f_j-f_{D-j}=\sum_{A\subseteq I}(-1)^{|A|}
                     p_*\left(j-|A|v-\sum A\right).
$$
The contribution of the pole at one vanishes by $n$ successive finite differences of a polynomial of degree at most $n-1$. The nonprincipal part has the bound from Section 2 with list $J_0$. In detail, if $i=|A|$, bound the absolute argument by
$$
 \frac{r}{16n}\left(
      \max(|a-16i|,|b-16i|)\,U+
                 \max_{|A|=i}|16i\alpha-16n\textstyle\sum A|\right).
$$
The latter maximum is attained at a smallest or largest subset sum. Multiply the error by $\binom ni$ and sum over sizes. Its degree is at most $n-2$ since not all entries in $J$ can have a common divisor greater than one. Subtract it in the same scaled calculation, rounding the cost coefficients upwards to common units. This proves both parts of (9) on the [listed rays](rays.txt).

## 4. The endpoint calculation

For $n+u\le15$ in Section 6 of the proof, $u\ge1$ implies $n\le14$ and $3\le r\le17$. Use all rows in this range, all $1\le u\le15-n$ and $0\le s\le K$. The [endpoint program](endpoints.py) removes repeats of $(n,u,s,h)$ since the length used in the test depends only on these data and $v$. Take $L=350$ and $v\ge L$. We return to the notation of the proof here. Let $i=u+s$, $W=n+i+h$, and put
$$
 \begin{aligned}
 A(q)&=\mathcal G(n,i)
           \frac{\prod_{a=1}^W(1-q^{v+a})}{P_W},\\
 B(q)&=\frac{\prod_{a=1}^n(1-q^{v+s+a})
                \prod_{a=1}^u(1-q^{v+s+n+h+a})}{P_n P_u}.
 \end{aligned}
$$
Use (12) for the following two expressions with $D=ni+vW$.

* For (10) use $(1-q^W)A-q^{\epsilon d} B+q^{W+\gamma d} B$ through $2l\le D+W-1$. Cancel $1-q^W$ against the denominator of $A$.
* For (11) use $(1-q)(A-q^{\gamma d}B)$ through $2l\le D-W$. If $n+u=1$ the subtracted term begins past the upper limit and is omitted.

When $W\le4$ all four cases have $s=0$. In the first test replace $W$ by $v$ in the length and in the upper bound, keeping the original products. The numerator of the first term therefore has one further offset zero. The second test is automatic as shown in the proof.

Here $t'$ in (13) starts at 12, corresponding to three quarters of the scaled unit $v+\alpha/n$ with $n$ interpreted as the slope in Section 2. This point is at most $v-u$ by the check at $L$ and the slopes. For $l\le v-u$ the second test is nonnegative since $\gamma\ge2$ and $A$ is genuine. In the first test with $s=0$, before any large factor enters,
$$
           \mathcal G(n,u)/P_{W-1}
           = \frac{1}{P_nP_u\prod_{j=n+u+1}^{W-1}(1-q^j)}
$$
dominates $1/(P_nP_u)$ coefficientwise. For $W\le4$ use $P_W$ in place of $P_{W-1}$ with the same argument. If $s>0$ the subtracted term starts at $v-u$ with coefficient one, covered by $1/P_{W-1}$ in the first term. The other offsets of the first term are all greater than $v-u$. This proves the initial range.

### Large $n$ and short $T$

Now take $3\le T\le15$, $n\ge50$. Use all the products in (6) and (7) with $i+j=T$, including all steps in (6). Here the growing parameter of Section 2 is $n$, starting at 50. The substitutions for (12) use the same lists as in Section 3 above with $n$ as the largest factorial index. Only nonnegativity of $f$ itself is needed. With lists $I,J_0$ use (12) with $J=J_0$ and upper limit twice the coefficient position at most
$$
             (|I|+1)n+\sum I-\sum J_0+T+h .
$$
This is $\rho+N-1$ and so is sufficient. The initial range through $t'=12$ lies below the first large factor. It has a nonnegative series after canceling one against the denominator. The [output](endpoints.txt) verifies the inequalities including 609 tests for this last part.
