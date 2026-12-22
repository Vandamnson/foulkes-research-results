# Beyond two columns in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The arguments and their earlier inputs await independent mathematical review. Work in characteristic zero.

## 1. An allowance beyond a fixed width

Write $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$, $h_i=\nu'_i$ for the column lengths of the diagram below the first two rows. Use zero padding. Set
$$
 \begin{gathered}
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
     t_c=\sum_{j\ge3}(\lambda_j-c)_+=\sum_{i>c}h_i,\qquad
     d_c(n)=\sum_{i=1}^c(n-2-h_i).
 \end{gathered}                                                               \tag{1}
$$
In the plethysms $h$ denotes a complete homogeneous symmetric function. We can assume $\ell(\lambda)\le a$ by Pieri.

**Theorem 1.** For some absolute $\epsilon>0$, all sufficiently large $a$ and every $b\ge a$,
$$
              \boxed{\qquad t_2\le \epsilon\, a/\log a
                                \quad\Longrightarrow\quad S\le T .\qquad}       \tag{2}
$$
A [finite coefficient formula](Strips.md#9-a-finite-formula-at-the-first-gain) gives a separate test that requires no asymptotic estimates. There is no condition in (2) on the first two column lengths of $\nu$, on the height, or on the second row. More generally for each fixed even $c\ge2$ there is an $\epsilon_c>0$ such that, for sufficiently large $a$ and every $b\ge a$, it suffices that
$$
                    t_c\le\epsilon_c\, a/\log a,\qquad d_c(a)\le\epsilon_c a.   \tag{3}
$$
The constants and onset are implicit. The unrestricted conjecture remains open.

The distinction between the two allowances in (3) is useful. For instance take $b=a+1$, $m=\lfloor a/\sqrt{\log a}\rfloor$, $v=\lfloor a/(\log a)^{3/2}\rfloor$ and
$$
         \nu=(c+v,c^{a-3-m}),\qquad B=\lfloor a^2/(\log a)^2\rfloor .
$$
Here $t_c=v$ and $d_c(a)=cm$. The width grows, the total deviation is much larger than $\sqrt B$, and there are more than $B/a$ missing rows. The criterion below gives strict inequality eventually.

**Theorem 2.** Fix even $c\ge2$ and $C>0$. Suppose along a sequence that
$$
 \begin{gathered}
     a\to\infty,\qquad 0<b-a=o(a),\qquad \ell(\lambda)\le a,\\
     M=\sqrt B=o(a),\qquad M\ge a/(C\log a),\qquad
                        t=t_c=o(M),\qquad d_c(b)=o(a).
 \end{gathered}                                                               \tag{4}
$$
For $a<n\le b$ set $j=c-1$ and
$$
 \begin{gathered}
 \mu=(h_c,h_{c+1},\ldots),\qquad \beta(n)=(n-2-h_j,\ldots,n-2-h_1),\\
 R(n)=n-|\mu|-|\beta(n)|,\qquad N(\rho)=\sum_i(i-1)\rho_i,\\
 H(n)=j+N(\mu)+N(\beta(n))+\binom{R(n)_+}2
                         +{\bf1}_{j=1}(n-2-h_1).
 \end{gathered}                                                               \tag{5}
$$
Put $H_\ast=H(a+1)$ if $c=2$ and $H_\ast=H(b)$ otherwise. Eventually
$$
      T\ge S,\qquad T>S\quad\Longleftrightarrow\quad B\ge H_\ast,\qquad
                    T-S=1\quad\text{if } B=H_\ast .                            \tag{6}
$$
In particular the number of columns beyond $c$ can tend to infinity. The threshold extends the one in [Fixed columns](../fixed-columns/Fixed.md#1-results), denoted by F below.

**Deduction of Theorem 1.** Otherwise use $\epsilon=1/i$ or $\epsilon_c=1/i$ and take successive failures with $a\to\infty$. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) results give $b-a=o(a)$ and $M=o(a)$. Since $\lambda_3\le c+t_c=o(a)$, the [distributed shear bound](../distributed-shear/Comparison.md#1-the-result) forces $M\ge a/(10^4\log a)$ eventually. Thus $t_c=o(M)$. In (3) we already have $d_c(a)=o(a)$. In (2) the [two-box estimate](../slot-complex/Slots.md#1-main-result) excludes any subsequence with $p\le(2-\delta)a$ for fixed $\delta>0$. As $p=2(a-2)-d_2(a)+t_2$, this gives $d_2(a)=o(a)$ as well. Now $d_c(b)=d_c(a)+c(b-a)=o(a)$, contradicting (6). The diagonal is equality.

**Method.** We count the positive excess and the deficits separately. After fixing every factor that uses an excess letter, only a fixed number of deficit letters remain. Two subtractions on those letters can have long alternating expansions. Interpolation in the number of empty sites turns their leading term into deletion of two actual scalar levels. Divided differences control the error even for columns much taller than $M$. Near the threshold we change the reference width by one and estimate the cost of restoring the crossing factors.

## 2. A step and its pure factor

Assume (4). Write $F(n,f)$ for the ordinary multiplicity at $(nf-B-p,B,\nu)$ with outer degree $n$ and inner degree $f$. We compare the new and old terms in
$$
       T-S=\sum_{n=a+1}^b\big(F(n,f)-F(n-1,f+1)\big),\qquad f=a+b-n.             \tag{7}
$$
All first rows are legal since $nf\ge ab$, $B=o(a^2)$ and $p=O(a)$. We work along arbitrary sequences of steps. Estimates along all such sequences are uniform by selection of an offending index.

Here is the exact input from [F, Section 2](../fixed-columns/Fixed.md#2-the-exact-character-and-its-positive-groups), which is a finite character identity at any width. Choose $l=c$ or $c-1$. Use transposed excess and deficit alphabets $U,Y$ with respective target shapes
$$
            (h_{l+1},h_{l+2},\ldots),\qquad (n-2-h_l,\ldots,n-2-h_1).
$$
Take $\dim Y=l$ and enough letters for the first shape. Put $F_0=f-l+1$, $A_d=1+q+\cdots+q^{d-1}$, and
$$
               V_{ij}=\bigwedge^i U\otimes\bigwedge^j Y,\qquad
                              F_{ij}=F_0-i+j .
$$
Only groups with nonzero $V_{ij}$ are needed and $F_{ij}=a+o(a)$. Use $z$ for the site count. Take the full symmetric algebra on $z A_{F_{ij}}\otimes V_{ij}$ if $l+i+j$ is even, and the full exterior algebra otherwise. Multiply over all groups and include
$$
 (1-q)\frac{\prod_{u\in U,y\in Y}(1-uy)}
      {\prod_{u\in U}(1+u)(1+u/q)\prod_{y\in Y}(1+y)(1+qy)} .                   \tag{8}
$$
Extract $z^n q^{B-l}$ and the two indicated Schur characters. This gives $F(n,f)$. Indeed the mixed character formula uses two binary variables, positive changes and reversed deficits. Their total alphabet length before transposition is at most $n$ since $h_{l+1}\le h_l$. Transposing in the last two alphabets sends the site symmetric powers to exterior powers on the letters and switches the site parity once per chosen letter. This gives the displayed rule including (8).

A list specifies one partition $\rho_{ij}$ for each group. By Cauchy its transverse factor is $\mathbf S_{\rho_{ij}} V_{ij}$, its site count is $|\rho_{ij}|$, and its scalar is $s_\sigma[A_{F_{ij}}]$ with $\sigma=\rho_{ij}$ in symmetric parity and $\sigma=\rho'_{ij}$ in exterior parity. The empty group is $(0,0)$. Call $(0,l)$ the pure group. It has transverse letter $\det Y$, symmetric parity and scalar at count $r$
$$
                 G_{f+1}(r)=h_r[A_{f+1}],\qquad
       G_d(k)=\prod_{i=1}^k\frac{1-q^{d-1+i}}{1-q^i}.
$$
Holding everything else fixed, pure count $r$ on the new side corresponds to $r-1$ on the old side with identical transverse multiplicity. This follows by removing a determinant from the deficit shape, which has last part at least one. Count zero has no old term. The ratio of old to new pure scalars is
$$
                    G_{f+2}(r-1)/G_{f+1}(r)=(1-q^r)/(1-q^{f+1}) .             \tag{9}
$$
Use zero at $r=0$. In our applications $r=o(a)$ because it is at most $n-2-h_1$. For $l=c$ the grouping in Section 4 will leave this factor untouched.

For a scalar shape $\tau$ the hook and content formula is
$$
      s_\tau[A_d]=q^{N(\tau)}
             \prod_{x\in\tau}\frac{1-q^{d+\operatorname{ct}(x)}}{1-q^{h(x)}} . \tag{10}
$$
Here $h(x)$ is hook length and $\operatorname{ct}(x)$ is column minus row. We call the lowest power the initial exponent, and call a polynomial normalized when that power has been removed.

## 3. Interpolation for two deleted levels

For a polynomial in $w$ let $\mathcal L$ replace $w^j$ linearly by $G_F(k+j)$. In this section $k,F\sim a$ and $\tau$ has fixed bounded width and size $o(a)$. Use the virtual alphabet convention
$$
             s_\tau[A-w]=
          \sum_{\tau/\sigma\ {\rm vertical}}(-w)^{|\tau|-|\sigma|}s_\sigma[A].
$$
We will need an estimate on the entire circle $|q|=q_0=e^{-1/L}$, $1\ll L=o(a)$.

**Lemma 3.** For $P(w)=s_\tau[A_{F+1}-w-qw]$, uniformly on the circle,
$$
 \mathcal L P=G_F(k)\left(P(1)+
                O\big(e^{-a/(2L)} P(1)|_{q=q_0}\big)\right),\qquad
                         P(1)=s_\tau[q^2 A_{F-1}].                              \tag{11}
$$
The error bound keeps the empty rectangle $G_F(k)$ at the complex argument. There is no condition on $\ell(\tau)/L$.

**Proof.** Use the Newton expansion in the nodes $1,q,q^2,\ldots$. With $[x_0,\ldots,x_d]$ denoting divided difference,
$$
 \frac{\mathcal L P}{G_F(k)}
      =\sum_{d=0}^{|\tau|} [1,q,\ldots,q^d]P\,
          q^{d(k+d)}\prod_{i=1}^d\frac{1-q^{F-i}}{1-q^{k+i}} .                  \tag{12}
$$
Indeed applying $\mathcal L$ to $\prod_{i=0}^{d-1}(w-q^i)$ applies the same polynomial in the forward shift of $k$ to $G_F(k)$. The displayed multiplier follows by induction using the ratio for $k+1$ and $k$. Its modulus for $d\ge1$ is at most $3^d e^{-dk/L}$ eventually.

We bound the divided differences without dividing the estimate by small differences of nodes. For an alphabet $X$ of $i+1$ distinct elements one has
$$
            [X]_w\,s_\theta[X-w]=
         \begin{cases}
          (-1)^i s_{\theta-(1^i)}[X],&\ell(\theta)=i,\\
          0,&\text{otherwise}.
         \end{cases}                                                          \tag{13}
$$
At a node, the value is the Schur polynomial on the other $i$ elements. In the Lagrange sum, put these alternant formulas over the common Vandermonde. The extra exponent is zero. A shorter diagram repeats that exponent, a longer one vanishes at each node, and length $i$ gives (13) by expansion in the extra column. This includes $i=0$.

Put $D(x,y)=s_\tau[A_{F+1}-x-y]$. The divided difference in (12) is
$$
         \sum_{i=0}^d q^{d-i}
              [1,\ldots,q^i]_x [q^{i+1},\ldots,q^{d+1}]_y D(x,y).              \tag{14}
$$
This is the product rule applied to monomials of $D(w,qw)$, including the scaling of its second argument. The two node sets $X,Y$ in each summand are disjoint. Expand by the Littlewood–Richardson rule over $X-x,Y-y$ and the rest of the alphabet. Formula (13) applies separately to both sets.

Here is a bound on one block $X=q^b A_{i+1}$. After (13) compare its absolute value with $s_\theta[X\setminus\{q^b\}]$ evaluated at $q_0$. If $\ell(\theta)=i$ and $\theta_1\le c$, the ratio is at most
$$
              (1+c)^i q_0^{-bi-|\theta|-\binom i2}.
$$
In fact writing $\omega=\theta-(1^i)$, the quotient $s_\omega[A_{i+1}]/s_\omega[A_i]$ at $q_0$ is the product over $j=1,\ldots,i$ of
$(1-q_0^{\omega_j+i+1-j})/(1-q_0^{i+1-j})$, each at most $1+c$. The remaining powers come from scaling and the removed determinant. For $i=0$ use one. The same argument applies to the second block.

The resulting nonnegative sum is bounded by $s_\tau[A_{F+1}](q_0)$ since both alphabets left after dropping nodes are subalphabets. By (10) this costs at most $\exp(O(|\tau|/L))$ relative to $P(1)$ at $q_0$, since all numerator lengths are $a+o(a)$ and the alphabet loses only two levels. Thus the cost for a divided difference of order $d\ge1$ is at most
$$
         (d+1)(1+c)^d\exp\big(O((d^2+|\tau|)/L)\big)\,P(1)|_{q=q_0}.
$$
As $d\le|\tau|=o(a)$, multiplication by the bound in (12) gives a geometric tail of order $O(e^{-a/(2L)})$. The term at $d=0$ gives (11).

## 4. The interior lists

Consider first a sequence of steps on which
$$
                           R(n)\le(\sqrt2-\delta)M                              \tag{15}
$$
for a fixed $0<\delta<1$. Choose $l=c$ in Section 2. The target shapes on $U,Y$ are now
$$
        \gamma=(h_{c+1},\ldots),\qquad y=(n-2-h_c,\ldots,n-2-h_1).
$$
Thus $|\gamma|=t=o(M)$, $|y|=o(a)$ and
$$
                R(n)=2+y_1-\sum_{i\ge2}y_i-t .                                 \tag{16}
$$

Fix the diagrams of all nonempty groups with positive transverse multiplicity. At most $t$ sites use $U$. The count $k$ of empty sites satisfies $k\ge n-t-|y|\sim a$. The pure order is $r$. For three groups replace the ordinary scalar $s_\sigma[A_{F_{ij}}]$ by
$$
 \begin{array}{c|c}
       (i,j)&\text{replacement}\\ \hline
       (1,0)&s_\sigma[A_{F_0-1}-w-w/q]\\
       (0,1)&s_\sigma[A_{F_0+1}-w-qw]\\
       (1,1)&s_\sigma[A_{F_0}-w].
 \end{array}                                                                  \tag{17}
$$
Apply $\mathcal L$ of Section 3 to their product with $F=F_0$, using the fixed $k$, in place of the empty factor. The other scalars remain unchanged. This exactly includes the crossing factors of (8), leaving only $1-q$ outside. Indeed the exterior Cauchy identity with virtual alphabet $z A-C$ incorporates the inverse factors on individual letters. Ordinary Cauchy with $z A-1$ on $U\otimes Y$ incorporates the mixed numerator. Extracting the nominal site powers sets $w=z^{-1}$, so that a strip of size $i$ makes room for $i$ more empty sites. All transverse multiplicities are those of the original list. The pure group is distinct since $c\ge2$.

Let $P$ be the new scalar product with $G_{F_0}(k)$, with the group $(0,1)$ evaluated at $w=1$ and with the other two replacements at $w=0$. This is positive in the sense of nonnegative coefficients. The scalar width of group $(0,1)$ is at most $c$ by transposition. Write $E$ for the initial exponent of $P$, including the shift $2|\sigma_{01}|$. Set
$$
                     K=B-c-E-r,\qquad \widehat P=q^{-E}P.                      \tag{18}
$$

**Lemma 4.** Let $J$ be the difference between the exact new and old scalar products of the matched list before the factor $1-q$, including (17). If $L\asymp M$ and $|q|=q_0=e^{-1/L}$, then on the whole circle
$$
              |J-q^r P|\ \le\ o(1)\,q_0^r P(q_0)
                 \frac{|G_{F_0}(k)(q)|}{G_{F_0}(k)(q_0)} .                     \tag{19}
$$

**Proof.** First expand the two groups using $U$ in (17) by strips. Fix a term with a total of $v$ removed boxes. Lemma 3 applies at $k+v$ to the remaining group. Its error has a saving $e^{-a/(2L)}$ for either orientation. For a scalar shape $\tau$ from one of the two groups using $U$ in (17) we have $|\tau|\le t$. At the real point a single removal to $\sigma$ satisfies
$$
       \frac{s_\sigma[A_d]}{s_\tau[A_d]}
            \le C_1\frac{|\tau|}{L}\frac{f^\sigma}{f^\tau},                     \tag{20}
$$
where $f^\tau$ is the number of standard tableaux. This is [F (36)](../fixed-columns/Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles). In (10) the initial exponent costs at most $e^{t/L}$, the missing numerator at most two, and the remaining hook ratios are bounded by the ordinary ratios of hook lengths, with $1-q_0$ from the removed box. For each strip take one path of single removals. Branching bounds the sum over paths of length $u$ by $(C_1t/L)^u$. The three successive strip choices in the two groups and the scalar monomials cost at most $C_2^v$ for $v>0$. Changing $k$ to $k+v$ costs at most $3^v$ in modulus relative to the unshifted complex rectangle by the product formula.

It remains important to take the difference of orientations before charging the terms with $v>0$. After the deletion in Lemma 3, (9) is the exact pure ratio.
The empty rectangle at $k+v$ changes by $(1-q^{F_0+k+v})/(1-q^{F_0})$, which is $1+O(e^{-a/(2L)})$ on the circle. For the remaining product $W$ excluding this rectangle and the pure group, increasing each length by one to give $W^+$ satisfies
$$
                |W^+(q)-W(q)|\le W^+(q_0)-W(q_0)
                            =O(e^{-a/(2L)}) W(q_0).                            \tag{21}
$$
Indeed alphabet extension has coefficientwise nonnegative difference, with the same monomial shifts. The real bound follows from (10) by summing $O(L^{-1}e^{-(a-o(a))/L})$ over $o(a)$ boxes. The factor $a/L$ is absorbed since $a/L\to\infty$. This argument also bounds the old real product used for the error from (11).

Consequently the paired difference at each strip choice has main term $q^r$ times the new product after the deletion, and absolute error bounded using (21), the empty factor at its complex argument and (11). This includes $r=0$ directly. Since $r=o(a)$ the error is $o(q_0^r)$ times the same bounds without the saving. The terms with $v>0$ cost a geometric sum with ratio $O(t/L)=o(1)$ relative to the right side of (19) without the little-oh. The term with $v=0$ gives (19).

## 5. Comparing coefficients in the interior

We use the estimates of [F, Section 3](../fixed-columns/Fixed.md#3-scalar-estimates) with a minor extension. For fixed $\eta>0$ and $K\ge\eta B$ there is an $L\asymp_{\eta,c} M$ such that $\widehat P$ at $q_0=e^{-1/L}$ has mean $q\partial_q\log\widehat P=K$. Its variance $V=(q\partial_q)^2\log\widehat P$ satisfies $V\asymp L^3$ and
$$
                 [q^K](1-q)\widehat P
                    \sim\frac{q_0^{-K}(1-q_0)\widehat P(q_0)}{\sqrt{2\pi V}} . \tag{22}
$$
The empty rectangle supplies a mean of order $L^2$, a variance of order $L^3$ and the circle bound
$$
     \frac{|G_{F_0}(k)(q_0 e^{\mathrm i\theta})|}{G_{F_0}(k)(q_0)}
       \le C_3\exp(-c_3 L\min(1,L^2\theta^2)),\qquad |\theta|\le\pi.            \tag{23}
$$
The other groups using only $Y$ have bounded hook multiplicities since one dimension of every scalar shape is bounded. Their normalized log derivatives of orders $s=1,2,3$ in $-\log q$ are $O(L^{s+1})$ by summing the hook series, with the content lengths all $a+o(a)$. The groups using $U$ have just $o(M)$ boxes. Each box costs $O(L^s)$ on the disk of radius $1/(2L)$ about $1/L$, by the geometric series. Means and variances of normalized products are nonnegative. These bounds bracket the desired mean, using small and large fixed multiples of $M$, and give the quadratic expansion on $|\theta|\le L^{-7/5}$ with cubic error $O(L^{-1/5})$. Equation (23) controls the complement. This proves (22), and integrating (19) with $|1-q|\le (1-q_0)(1+O(L|\theta|))$ proves
$$
                  [q^{B-c}](1-q)J\sim [q^K](1-q)\widehat P
                          \qquad (K\ge\eta B).                                \tag{24}
$$
Thus all these lists give strict gains. At any fixed $L/M>0$, even for negative $K$, (19) bounds the absolute contribution by $O(q_0^{-K}\widehat P(q_0))$.

**A list with room to spare.** To treat $K<\eta B$, fix all diagrams using $U$. In their transverse product take the $\gamma$ multiplicity and decompose the result on $Y$ into Schur modules. Do this on the new side, retaining an individual copy of type $\xi$ and a partition $\rho$ with $c_{\xi,\rho}^{y}>0$, a Littlewood–Richardson coefficient. The remaining groups using $Y$ alone have to supply $\rho$. Equivalently expand the skew shape $y/\xi$. Each occurrence of $\rho$ in that expansion may be counted separately. By (9) the old transverse pairing for a fixed list is identical, so this splitting of its common multiplicity is legitimate. We have
$$
           |\xi|\le ct,\qquad \rho\subseteq y,\qquad
      \rho_1-\sum_{i>1}\rho_i\ \le\ R(n)-2+t+ct\ \le\ (\sqrt2-\delta/2)M         \tag{25}
$$
eventually. There are polynomially many remaining lists counting multiplicity because all dimensions $\binom c i$ are bounded. This follows from the dimension formula on the fixed spaces and the polynomial number of partitions of bounded length. We need no bound on the number of choices made before fixing $\rho$.

**Lemma 5.** For a partition $\rho$ of length at most $c$, the smallest number of singletons needed to supply $\rho$ using only $Y$ and $\bigwedge^2Y$ is
$$
                 w=\max(2\rho_1-|\rho|,\ |\rho|\bmod 2).
$$
We can take the singleton diagram to be the single row $(w)$. The pair diagram has at most $\binom c2$ rows.

**Proof.** A product with $w$ singleton boxes and $v$ pairs has size $w+2v$ and first row at most $w+v$, by Pieri. For the converse remove a horizontal strip of $w$ boxes from $\rho$ so that the remaining shape $\psi$ has size $2v$ and first row at most $v$. If $2\rho_1>|\rho|$, shorten the first row to the sum of all the others. Otherwise remove one corner in odd size and nothing in even size.

Now $\mathbf S_\psi Y$ occurs in $(\bigwedge^2Y)^{\otimes v}$. Indeed $\psi'$ dominates $(2^v)$ since it has at most $v$ parts of average two after padding. Use the Kostka criterion and transpose, or successively remove vertical pairs, always taking both rows of length $v$ if present and any unique row of length $v$ together with a corner in a shorter row otherwise. When all rows are shorter, use the last two rows. This reduces to the same condition at $v-1$. By Schur–Weyl duality some Schur functor on $\bigwedge^2Y$ already contains $\mathbf S_\psi Y$. Its diagram has at most $\binom c2$ rows. Pieri with $\operatorname{Sym}^w Y$ now gives $\rho$.

The list of Lemma 5 fits since only $o(a)$ nonempty sites are needed. The pair scalar has bounded height and contributes $O_c(a)$ to the initial exponent. The singleton scalar has initial exponent $N(\chi')+2|\chi|\le\binom{|\chi|}2+2|\chi|$. The fixed groups using $U$ cost $O(t^2)$ and the shift $r$ costs $o(a)$. By (25) this gives $K\ge\eta_0 B$ for some fixed $\eta_0>0$ depending on $\delta,c$.

**Comparison with small indices.** Let $L_1$ be the radius parameter in (22) for this list and let $P_U$ denote the normalized product of the fixed groups using $U$. By (22) and (24) the gain is at least
$$
                         e^{c_4 M}P_U(e^{-1/L_1})                              \tag{26}
$$
for some $c_4>0$. Indeed $K/L_1\gtrsim M$ and every remaining normalized factor has constant coefficient one. For the small indices use $L=\sqrt\eta M<L_1$. All normalized factors outside $P_U$ together cost at most $\exp(C_c L)$ at the real point by bounded hook multiplicities and $\sum_{i\ge1}-\log(1-e^{-i/L})=O(L)$. The fixed positive polynomial $P_U$ can only decrease. Thus the absolute bound following (24), summed over the polynomially many lists with $K<\eta B$, is at most
$$
                   a^{O_c(1)}e^{(C_c+1)\sqrt\eta M}P_U(e^{-1/L_1}).
$$
Choose $\eta<\eta_0$ sufficiently small. This is negligible against (26), uniformly in the fixed data. There is at least one choice of those data, taking only $\gamma$ in group $(1,0)$ and $\rho=y$. This proves strict increase in (7) under (15).

## 6. The boundary lists

Return to $j=c-1$ and take $l=j$ in Section 2, with targets $\mu,\beta(n)$ in (5). Abbreviate $R=R(n)$. Retain the crossing factors in (8) as separate series. Call a list using none of them a base, retaining $1-q$ throughout. A term using a total of $u$ transverse letters from the crossings has empty count
$$
             k=R+u+\sum_{i+d\ge2}(i+d-1)|\rho_{id}|.                           \tag{27}
$$
Both letters of a mixed crossing count towards $u$. The empty factor is now exterior, with initial exponent $\binom k2$ and normalized product $G_{F_0-k+1}(k)$. The Laurent powers from the crossings save at most $u=O(a)$ in the scalar degree. Thus if $R/M$ has limit greater than $\sqrt2$, possibly infinite, neither orientation contributes. Here the matching (9) also works on the old side by adding one pure factor, with the same empty count.

Suppose for the rest of Sections 6 through 8 that $R/M\to\sqrt2$. In any potentially contributing term,
$$
                 k\sim R,\qquad k-R=o(M),\qquad
                      \sum_{i+d\ge2}(i+d)|\rho_{id}|=o(M).                     \tag{28}
$$
When $j>1$ this includes the pure group. In the singleton on $U$ the scalar shape is the transverse shape itself, since $l$ is odd. It lies in $\mu$, has first row $a-o(a)$, and the remaining rows total at most $t=o(M)$. Indeed all but $o(M)$ of the $U$ letters are in this singleton, $h_c\sim a$ and the other parts of $\mu$ total $t$. The deficit singleton has bounded height and size $o(a)$. Thus the scalar heights are $o(a)$, every relevant alphabet fits in both orientations, and every numerator length in (10) is at least $a-o(a)$. The same conclusions hold for bases obtained by restoring all the crossing letters to their singleton groups.

**Restoring letters.** At a fixed set of crossing degrees the transverse representations in (8) are bounded by ordered copies of their defining letters. Indeed the individual inverse factors give signed symmetric powers and the mixed numerator gives exterior powers of $U\otimes Y$. Use Pieri paths to restore these letters to the singletons and reduce $k$ by $u$. The sum of the restored transverse multiplicities over the paths bounds the original one. Hence one may distribute the original scalar cost over these paths in proportion to those multiplicities. At fixed $u\ge1$ the number of choices of degrees across the five factors is bounded by $C_5^u$ independent of the dimensions. The paths themselves will be summed using ratios of Schur polynomials.

Write $P$ for the full new scalar product of a base before $1-q$, $E$ for its initial exponent, $r$ for its pure count. Use
$$
                              K=B-j-E-r.                                      \tag{29}
$$
All comparisons in this region use the matched difference. For any matched term the first possible exponent is its new initial exponent plus its pure order and its Laurent shift. Indeed (9) and (10) give the multiplier $q^r$ plus corrections starting at degree $a-o(a)$, using the pure order of the term in question. This assertion concerns the scalar before $1-q$. It uses (28), also for a term initially seen on the old side.

Each distributed term starts at least
$$
                                 u(R-o(M))                                     \tag{30}
$$
steps after the receiving base. Increasing the empty count by $u$ costs at least $uR$, the two singleton initial exponents can fall by at most $u(t+1+j)$, and the Laurent shift and the pure order can save at most $2u$. The pure order changes only if $j=1$. It follows that a negative $K$ has no charges. When $0\le K<R/2$ there are also no charges. In that case discard the content numerators and keep the leading difference $q^r$. With $1-q$ cancel one hook of length one from the empty shape. The remaining inverse hook product contains at least one further factor $(1-q)^{-1}$ from the large positive singleton, giving a strictly positive coefficient at $K$ and one at $K=0$.

**First index.** The unique base of smallest starting exponent in this range has $k=R$ and only the two singletons outside the empty group. It has multiplicity one and starts, after the shift by $j$, at $H(n)$. Indeed if $k=R+v$ for another base, at most $2v$ letters are outside the singletons. By containment the reduction of their initial powers is at most $2v(t+1+j)$ and the possible saving in pure order is at most $2v$. The empty cost increases by at least $vR$. Bases beyond (28) cannot contribute. To finish the boundary argument we need a strict gain also at larger $K$.

## 7. A scalar estimate at the boundary

Take a receiving base with $K\ge R/2$ in (29). In particular $K=o(M^2)$ by (28). Normalizing $P$ and multiplying by $1-q$ removes one hook of length one from its denominator. Denote the resulting product by $Z$. Let $Z_\infty$ discard all content numerators from $Z$, leaving just inverse hook factors. We will use two estimates, first when there is sufficient variance, then for the smaller indices where the costs in (30) are large relative to the available scalar degree.

For a real radius $q_0=e^{-1/L}$ write $m(L)=q\partial_q\log Z(q_0)$, with derivatives evaluated at $q_0$. For all $L\to\infty$, $L=o(M)$ the empty factor after cancellation has mean and variance of orders $L^2,L^3$. It has the bound (23), up to a factor $1+O(L|\theta|)$ from $1-q$. Indeed its normalized rectangle sides are $k\sim\sqrt2 M$ and $F_0-k\sim a$. Sum the denominator on $[L,2L]$ as in (23). The numerator log cost and the cost to its second derivative are $o(L)$ and $o(L^3)$, respectively. The same calculation without the cancellation works for all the distributed terms.

The two singletons have bounded hook multiplicities apart from the boxes below the first row of the positive singleton. The hooks on that first row are distinct. Those exceptional boxes and all nonsingleton boxes together number $o(M)$ by (28). All numerator lengths are at least $a-o(a)$, with $O(a)$ factors. Thus, for $V=(q\partial_q)^2\log Z(q_0)$,
$$
      c_6 L^3\le V\le C_6(L^3+ML^2),\qquad
            c_6 L^2\le m(L)\le C_6(L^2+ML).                                   \tag{31}
$$
The lower bounds use nonnegative means and variances for the other normalized factors. For the upper bounds each additional inverse hook has mean at most $L$ and variance at most $L^2$. Numerators cost $O(a^{s+1}e^{-a/(2L)})=o(L^{s+1})$ for derivative $s=1,2$. The same upper bounds hold with the numerators omitted.

**Larger radius parameters.** If $m(M^{1/4})\le K$, by continuity there is an $M^{1/4}\le L=o(M)$ with $m(L)=K$. Indeed a sufficiently large constant times $\sqrt K$ suffices at the upper end by (31), taking the maximum with $M^{1/4}$. Then the exact matched contribution of the base is
$$
                      (1+o(1))\frac{q_0^{-K} Z(q_0)}{\sqrt{2\pi V}} .           \tag{32}
$$
For the normal approximation, the inverse hook log factors of lengths $h\le L\log^2 a$ have third derivative on the vertical line $1/L-\mathrm i\theta$ bounded in absolute value by $O(L\log^2 a)$ times their individual real variances. This follows from the geometric series or the ratio $h(1+q_0^h)/(1-q_0^h)$. The longer denominator hooks contribute less than any inverse power of $a$ to these derivatives. For the content numerators use the separate bounds on their total third derivative and variance. Their total third derivative is $O(a^4 e^{-a/(2L)})=o(L^4)$ and their total variance is $o(L^3)$. Thus the third derivative of the full log is $O(L\log^2 a\ V)$. When $|\theta|\le L^{-7/5}$ the cubic remainder is $o(V\theta^2)$ and on bounded $\sqrt V\theta$ intervals it tends to zero. On the complement the empty bound saves $\exp(-\Omega(L^{1/5}))$, absorbing polynomial factors.

The multiplier for the difference, after taking out $q^r$, is $1+o(1)$ on this central arc. As in (21), the nonempty factors other than the pure group have combined size $O(a)$, so their relative change is $O((a/L)e^{-(a-o(a))/L})$ there. The normalized empty rectangle changes by $1+O(e^{-(a-o(a))/L})$ using its product formula. Divide the error by $q_0^r$ and use $r=o(a)$. On the whole circle apply (21) to the nonempty product without the pure factor, now using $O(a)$ boxes, and telescope the empty ratio. By (9) the absolute difference is bounded by a constant times $q_0^r$ times the real new product, retaining the complex empty decay. This avoids losing $q_0^{-r}$ off the arc. Integration gives (32).

In particular, for any distributed term, integrating the whole-circle bound at this same $L$ costs at most
$$
          C_7 q_0^{-(B-j)} (1-q_0)L^{-3/2} q_0^{r'} P'(q_0) .                  \tag{33}
$$
Here $P'$ denotes its new scalar before $1-q$, including any Laurent monomial but omitting the sign, and $r'$ is its own pure order. We used the empty rectangle of that term in (23). The estimate does not assume that $L$ gives its mean.

**Smaller radius parameters.** Suppose $m(M^{1/4})>K\ge R/2$. Write $m_\infty$ for the mean of $Z_\infty$ and choose $0<L<M^{1/4}$ so that
$$
                            m_\infty(L)=K-\lfloor M^{7/8}\rfloor .
$$
Indeed $m_\infty$ increases from zero and dominates $m$. Also $1/L=O(\log a)$ since the mean is at most $O(a)/(e^{1/L}-1)$. The inverse hook product has nondecreasing coefficients by the surviving factor $(1-q)^{-1}$. Its tilted distribution has variance $O(aL^2)=O(M^{3/2}\log a)$. Chebyshev gives a probability at least $1/2$ in $[K-2M^{7/8},K]$ eventually. Taking one coefficient there and using monotonicity gives
$$
                 [q^K]Z_\infty\ \ge\
                 q_0^{-K} Z_\infty(q_0)\exp(-o(M/L)).                          \tag{34}
$$
Indeed $M^{7/8}/L+\log a=o(M/L)$. All content numerators differ from one in total by $O(a e^{-(a-o(a))/L})$ on the circle. The errors in the difference multiplier after removing $q^r$ obey the same bound, allowing $r=o(a)$ in the exponent, by (9). Thus the exact matched coefficient is at least half the right side of (34) eventually. At this radius we may use (33) with $C_7 L^{-3/2}$ replaced by $O(1+L)$, by the whole-circle product bounds and $|1-q|\le2$. The additional factor $(1-q_0)^{-1}$ if needed costs at most $O(1+L)$, absorbed by $\exp(o(M/L))$.
## 8. Paying for all crossing terms

Fix a base in Section 7 and use its radius. In both regimes $M/L\to\infty$. Compare (33) with (32), or use the bound after (34) with (34). Apart from the ratio of the actual real scalars $q_0^{r'}P'(q_0)/(q_0^r P(q_0))$, the total cost is $\exp(o(M/L))$. For (32) this follows from $\sqrt V/L^{3/2}=O(\sqrt{1+M/L})$ by (31). For (34) use $Z(q_0)\sim Z_\infty(q_0)$.

Each additional empty site at current count $v\ge R$ costs at most
$$
           \frac{q_0^v-q_0^{F_0}}{1-q_0^{v+1}}\le 2e^{-R/L}.                   \tag{35}
$$
Each crossing letter can cost $e^{1/L}$ from the Laurent shift and another $e^{1/L}$ if it lowers the pure order. It remains to sum the real singleton ratios over all inverse paths.

For a scalar shape $\theta$ of bounded height $d$, deleting one box costs at most $C_d e^{d/L}$ by (10). Indeed on a row the hooks shortened by one are distinct and at least two, so their real ratios telescope to at most $(1-q_0)^{-1}$, canceled by the deleted hook. At most $d-1$ changed hooks in the column cost at most two each. The content denominator costs at most two. This applies to the deficit singleton with boundedly many choices.

For the positive singleton, write $\theta=(w,\omega)$, with $w=a-o(a)$ and $|\omega|\le t$. Throughout any restoring path read in reverse the first row remains $a-o(a)$, by (28). Deleting from that row costs at most two by the same row argument since its last column has no other box. Deleting from $\omega$ changes one further hook in the first row by a ratio at most two. As in (20), now retaining the possible cost of the initial exponent, summation over all deletions in $\omega$ costs at most
$$
                        4 e^{(t+1)/L}(1-q_0)t .
$$
Here the ordinary dimension ratios used in branching are those on $\omega$ alone. Hence the summed single-letter cost, including the bounded choices of groups, is at most $C_8 e^{(t+j+2)/L}(1+t/L)=\exp(o(M/L))$. No dependence on the dimension of $U$ is required.

By (35) the summed cost over all $u\ge1$ relative to the given base is bounded by
$$
                 \exp(o(M/L))\sum_{u\ge1}
                          \exp\big(-u(R-o(M))/L\big)=o(1).
$$
The estimates use only terms in (28). Terms that cannot reach the requested coefficient can be dropped before making the assignments. Each receiving base therefore keeps a positive gain. Together with Section 6 this proves that in the critical limit the step difference is nonnegative, positive precisely at $B\ge H(n)$, and one at equality.

**Conclusion.** Along any sequence of steps pass to a limit of $R(n)/M$ in the extended reals. Above $\sqrt2$ both sides vanish and $B<H(n)$. Below $\sqrt2$, Section 5 gives strict increase and $B>H(n)$ since $N(\mu)=O(t^2+t)$, $N(\beta(n))=O_c(a)$ and $a=o(B)$. At equality of the limit with $\sqrt2$ use the preceding boundary argument. This proves the step assertions uniformly.

When $j=1$, $R$ is constant in $n$ and $H(n)$ increases by one at each step. When $j\ge3$, $R$ drops by $j-1$ at each step. If $R(b)/M$ is strictly below $\sqrt2$ in the limit, $B>H(b)$ and the final step gives a gain. Otherwise $R(n)\ge R(b)\gtrsim M$ throughout and the binomial term strictly decreases by more than the bounded increase of $N(\beta(n))$. The minimum is unique at $b$. Applying this reasoning on subsequences proves (6) and Theorem 2.
## 9. A finite formula at the first gain

The initial comparison in Section 6 has a finite version. It also gives further coefficients. Let $j\ge1$ be odd, $c=j+1$, $b>a$, $\nu$ of length at most $a-2$, and use (5) at each step. Assume $B\ge\max(j,\nu_1)$ and $2B+p\le ab$. Write
$$
 d=\max(j,\ell(\mu)),\quad r_0={\bf1}_{j=1}(n-2-h_1),\quad
 F_0=f-j+1,\quad e(n)=\min\{R(n)-2d-2,F_0-R(n)-r_0\}.
$$

**Proposition 6.** At a step with $e(n)\ge0$ and $B\le H(n)+e(n)$ the new multiplicity minus the old one equals
$$
   [q^{B-H(n)}]\
       \frac{1-q}{\displaystyle
           \prod_{i=1}^{R(n)}(1-q^i)
           \prod_{x\in\mu}(1-q^{h(x)})
           \prod_{x\in\beta(n)}(1-q^{h(x)})}.                                  \tag{36}
$$
A negative index gives zero. At index zero the difference is one, and it is positive through the entire displayed range of nonnegative indices. This uses no earlier asymptotic result.

If $e(n)\ge0$ at every step, the minimum $H_\ast$ in Theorem 2 is unique by the same successive differences. Thus $T-S$ is zero before $H_\ast$ and one at $H_\ast$ whenever these indices are legal. Equation (36) can be summed through $B=H_\ast+\min_n e(n)$.

**Proof.** Fix the step. Put $R=R(n)$, $e=e(n)$. Use (27) and let $v=k-R\ge0$. At $v=0$ the two singletons and the empty group are forced, all with multiplicity one. The empty shape is a column of height $R$ and the singleton shapes have heights at most $d$. The pure order is $r_0$. All fit. In the new scalar the first content numerator among these factors has degree at least $F_0-R+1$. Indeed the positive singleton has length parameter $F_0-1$ and height at most $d<R-1$. For $j=1$ the deficit singleton is already the pure factor. By (9) the difference starts with $q^{r_0}$ times the new product and its next multiplier corrections start at degree at least $F_0-R+1$. As $F_0-R-r_0\ge e$, (36) follows for this list. Removing $1-q$ leaves at least one inverse hook of length one since $\beta(n)$ is nonempty.

For $v>0$ consider a term with $u$ crossing letters. Relative to the forced list at most $2v$ letters are missing from the singletons by (27), which includes $u\le v$. Their initial exponents can fall by at most $2v(d-1)$ by containment. The Laurent exponent is at least $-v$. Writing $E_0=\binom R2+N(\mu)+N(\beta(n))$, the term therefore starts no earlier than
$$
                         E_0+v(R-2d+1)
$$
before taking the matched difference. The pure order $r'$ satisfies $r'\ge r_0-2v$. If $2v\ge r_0$ this lower bound alone puts the term at or after $E_0+r_0+v(R-2d-1)$.

If $2v<r_0$, the empty count fits since $F_0\ge R+r_0$. Every other nonsingleton has scalar height at most $v$ and length parameter at least $F_0-d$, taking exactly $\ell(\mu)$ positive letters in the transposed alphabet. The singleton heights are at most $d$. The non-pure content corrections therefore start at degree at least $F_0-R-v+1>r_0-2v$. By (9) the difference gains at least $r_0-2v$ steps, giving the same lower bound. This includes every old term by the pure correspondence. Since $R-2d-1>e$, no such term reaches (36).

**Example.** Take $(a,b)=(14,15)$ and $\nu=(4,2,1^{10})$. At $j=1$ we have $\mu=(2,1,1)$, $\beta=(1)$, $R=10$, $d=3$, $H=50$ and $e=2$. Thus the first three gains are $1,3,8$. The [exact calculation](levels.txt) gives the next four as $17,34,62,108$. At $(a,b)=(15,17)$ and $\nu=(3,2,1^{10})$ the minimum is $59$, and the first gains are $1,4,11$. Both examples have legal first rows throughout the tested ranges.

The [interpolation check](interpolation.py) compares (11)–(14) in exact rational arithmetic, testing the expansion and the two divided difference identities. The [pair check](pairs.py) computes the minimum in Lemma 5 by vertical Pieri. The [coefficient check](levels.py) extracts the characters at three reference widths, including zero. The computations test finite instances. They do not prove the uniform estimates or settle the general conjecture.
