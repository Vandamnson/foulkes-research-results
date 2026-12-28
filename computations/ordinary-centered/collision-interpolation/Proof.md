# Two-column tails and binary collisions in all degrees

Research draft of 28 December 2026, developed with OpenAI Codex. Work over the complex numbers. Independent mathematical review is pending.

## 1. The formula

For site count $n$ and degree $c$, write $U_j=\operatorname{Sym}^j\mathbb C^2$ and $G(j,r)=\operatorname{Sym}^r U_j$. We use binary $\mathrm{SL}_2$ characters. For a tail $\nu$ of area $p$, put
$$
 K^\nu_{n,c}=\sum_{\substack{A+B=nc-p\\ A\ge B\ge\nu_1}}
      \big\langle s_{(A,B,\nu)},h_n[h_c]\big\rangle U_{A-B}.
$$
Use $\nu_1=0$ for the empty tail. To compare the ordinary multiplicities at $b>a$ one needs the sign of each irreducible coefficient in $K^\nu_{b,a}-K^\nu_{a,b}$.

Let $\rho=(d_1,\dots,d_k)\vdash n$ and set
$$
 r_d=\#\{i:d_i=d\},\qquad
 P_d=d(c+2)+p-2\sum_i\min(d,d_i),\qquad
 R=P_1=c+p-2(k-1).
$$
Define
$$
 H^\nu_\rho(c)=
          \mathbf S_\nu U_{k-3}\ \otimes\
          \bigotimes_{d:r_d>0}G(P_d,r_d).                              \tag{1}
$$
A negative displayed degree in the product gives zero. For $\nu=\varnothing$ take the first factor to be the trivial character, also at $k=1,2$. For $p>0$ take zero at $k<3$ or $\ell(\nu)>k-2$. We can always omit $R<0$. Indeed if $m=\min d_i$, then $P_m=mR-(m-1)p$.

**Theorem 1.** For all positive integers $n,c$ and $\nu_1\le2$,
$$
                      K^\nu_{n,c}=\sum_{\rho\vdash n} H^\nu_\rho(c).     \tag{2}
$$
In fact every quotient in the collision filtration of Section 2 fills its upper bound. For arbitrary $\nu$, the right hand side is an upper bound in the order of binary characters.

The [marked-line argument](../marked-line/Marked-line.md) gives the upper bound, and attains it for $\nu_1\le2$ when $c\ge n-2$. The restriction on $c$ affects the target as soon as $b-a>2$. We remove it by summing the dimensions of the upper spaces. We also compute their characters grouped by $k$ for every $c$, including when the evaluation bundle has negative line summands. The proof uses a recursion of the same form as in the [KOH identity for Gaussian polynomials](https://www.math.ucla.edu/~pak/hidden/papers/Macdonald-Elementary_proof.pdf#page=1).

For example, at $(n,c)=(8,2)$, $\nu=(2,2)$, all of (2) comes from $k=4$, $R=0$. The factor at the marks is trivial and the remaining character is $G(2,4)=U_8+U_4+U_0$. The reverse orientation has zero multiplicity. Section 6 gives a comparison with nonzero source across arbitrary gaps. Formula (2) does not imply that the two orientations compare separately at fixed $k$.

## 2. An upper bound by collisions

We recall the argument to specify the map being measured. Polarize the $p$ transverse letters, writing $x_i$ for the binary vector at site $i$ and $z_{i,l}$ for the transverse variables. Use symmetric sites of total degree $c$ each, multilinearity in the $p$ columns, and invariance under
$$
              z_{i,l}\longmapsto z_{i,l}+L_l(x_i)
$$
for arbitrary linear forms $L_l$. The multiplicity space of the Specht module $[\nu]$ on the columns is $K^\nu_{n,c}$. Indeed on every Schur module the invariants for the indicated unipotent radical are the Levi representation on the first two rows and the tail. A highest vector for the Levi inside the invariants is already a highest vector for the whole group. Polarizing the tail gives its Specht module.

For $p>0$ we may assume $n\ge3$ by the horizontal strip rule. Write $g_\phi$ for the coefficient indexed by a map $\phi$ from labels to sites. Shear invariance reads $\sum_i x_i g_{\ldots i\ldots}=0$ in each position. Introduce binary marks $v_l$ and an auxiliary nonzero vector $h$. With brackets denoting determinants, form
$$
 F(x,v)=\sum_\phi g_\phi(x)\prod_{l=1}^p
 \frac{[h,x_{\phi(l)}]^2\prod_{j\ne\phi(l)}[v_l,x_j]}{[h,v_l]^2}.    \tag{3}
$$
For each mark separately the numerator sum has value and first derivative zero at $v_l=h$. For generic $x$ divide by $\prod_j[h,x_j]$. The value is $\sum_i [h,x_i]g_{\ldots i\ldots}$, and the derivative in direction $d$ is this value times $\sum_j[d,x_j]/[h,x_j]$ minus $\sum_i[d,x_i]g_{\ldots i\ldots}$. Polynomiality follows. Evaluation at $v_l=x_{\phi(l)}$ recovers $g_\phi$ times $\prod_l\prod_{j\ne\phi(l)}[x_{\phi(l)},x_j]$. Since the degree in each mark is $n-3$, interpolation at distinct $x_i$ also proves independence of $h$, hence equivariance. The degree in each site is $c+p$, and the sites are symmetric. At $p=0$ take $F$ to be the original polynomial.

Order the partitions $\rho$ by decreasing lexicographic order. Set the $n$ sites equal in groups of sizes $d_i$, with values $t_i$, and evaluate the kernel of the earlier restrictions. The last evaluation is injective on the remaining space. Each evaluation is divisible by
$$
         \prod_{i<j}[t_i,t_j]^{2\min(d_i,d_j)}
         \prod_{i,l}[t_i,v_l]^{d_i-1}.                                \tag{4}
$$
The mark factors follow term by term from (3) at generic points. For sizes $e\ge f$ place $s$ out of the $e+f$ sites at affine coordinate $x+y$ and the rest at $x$. The coefficient of $y^j$ is a polynomial in $s$ of degree at most $j$, since terms differentiating $i$ distinct shifted sites have a factor $\binom{s}{i}$ by symmetry. This coefficient vanishes at $0,\ldots,f-1$ and $e+1,\ldots,e+f$ by the earlier evaluations. For $j<2f$ it therefore vanishes at $s=f$. Distinct bracket factors are relatively prime.

Division leaves degree $P_{d_i}$ at $t_i$, symmetry among equal sizes and degree $k-3$ per mark. Schur–Weyl duality gives the upper bound (1) on the image of type $\nu$. To prove (2) it suffices to prove equality of total dimensions in a positive sum containing all the indicated types.

## 3. Grouping by the number of clusters

Write $[i]=(z^i-z^{-i})/(z-z^{-1})$, $[i]!=\prod_{l=1}^i[l]$ for $i\ge0$, and use the centered binomial
$$
        C(v,j)=\frac{\prod_{l=0}^{j-1}[v-l]}{[j]!}\qquad(j\ge0).
$$
Thus $C(v,j)=G(v-j,j)$ for $v\ge j$, $C(v,j)=0$ for $0\le v<j$, and $C(v,j)=(-1)^jG(-v-1,j)$ for $v<0$. A negative *top* argument in this formula is allowed. A negative degree on $G$ still denotes zero.

Fix $c\ge1$. For $k,R,r\ge0$ define $Z_{k,R}(r)$ by summing over partitions $\sigma$ of $r$ of length $h\le k$. Write $m_d$ for the number of parts of size $d$ in $\sigma$. The term of $\sigma$ is
$$
 G(R,k-h)\ \prod_{d:m_d>0} G\left(R+d(c+2)-2\sum_i\min(d,\sigma_i),m_d\right).
                                                                         \tag{5}
$$
At $r=0$ this gives $G(R,k)$. Subtracting one from each part of $\rho$ shows that (1) summed at fixed length $k$ is
$$
            \mathbf S_\nu U_{k-3}\ Z_{k,R}(n-k),\qquad R=c+p-2(k-1),       \tag{6}
$$
with the usual exceptions for the marks. Set $Z=0$ at $R<0$.

**Lemma 2.** With $k,R\ge0$ and $R\ge c+1-2k$, one has
$$
 Z_{k,R}(r)=\sum_{j=0}^{\min(r,R)}(-1)^j C(c+1-k,j)
                              G(R-j,k)G(c,r-j).                         \tag{7}
$$
For $0\le R<c+1-2k$, sum instead up to $\min(r,c+1-k)$ and replace $G(R-j,k)$ by $C(R-j+k,k)$, including its negative top convention.

**Proof.** Let $Z_{k,R}(u)$ in this proof denote the generating series in $r$ and set $D_c(u)=\prod_{i=0}^c(1-u z^{c-2i})$. Removing a column of height $h$ in (5) gives
$$
 Z_{k,R}(u)=\sum_{h=0}^k u^h G(R,k-h) Z_{h,R+c+2-2h}(u).                   \tag{8}
$$
If the new parameter is negative, all terms of that height are zero by the smallest part argument of Section 1. At $h=0$ the last series is one. At $h>0$ the new nonnegative parameters always satisfy the first range of the lemma.

We verify the numerator $D_c Z$ by induction on the coefficient index $s$, simultaneously for all parameters. It suffices to check
$$
 \sum_{h=0}^{\min(k,s)}(-1)^{s-h} C(R+k-h,k-h)
       C(c+1-h,s-h)\, C(R+c+2-s,h)
     =(-1)^s C(c+1-k,s) C(R-s+k,k).                                    \tag{9}
$$
Indeed, for $s\le\max(c+1,R)$ the last top argument on the left is nonnegative. A negative new parameter, or $s-h$ above that parameter, forces the last binomial to vanish. For $h=0$ the two last binomials with their sign give the coefficient of $D_c$. On the right, $k\le c+1$ truncates at $s=c+1-k$, and in the first range this is at most $R+k$. For $k>c+1$ one has $s\le R+k$ in the indicated interval. Thus in the first range $s>R$ always gives zero there. Beyond the interval the left side of the recursion for the numerator is zero by induction. Terms with $h\le c+1$ end by $c+1$, and those with $h>c+1$ end by $R+c+2-h\le R$. This also explains why (9) need not be continued to arbitrarily large $s$ in the recursion.

For (9) first take $c,R\ge s$ and put $q=z^{-2}$. Divide by $(-1)^s C(R+k,k) C(c+1,s)$. With $(a;q)_h=\prod_{i=0}^{h-1}(1-aq^i)$, the left side becomes
$$
 \sum_{h=0}^s
 \frac{(q^{-s};q)_h(q^{-k};q)_h(q^{-R-c-2+s};q)_h}
      {(q;q)_h(q^{-k-R};q)_h(q^{-c-1};q)_h}\ q^h .
$$
The [terminating $q$-Pfaff–Saalschütz sum](https://dlmf.nist.gov/17.7.E4) gives the right side after the same division. For example the exponent $h$ in the last factor includes $\binom h2$ from centering the three binomials, canceled by $-\binom h2$ in converting the last binomial. Before division both sides of (9) are Laurent polynomials in $z^R,z^c$ over $\mathbb Q(z)$ for fixed $k,s$. Interpolation gives (9) also at small parameters. This proves the lemma.

### 3.1. Sections in either range

For $k\ge1$ take the space $\mathbb P^k$ of degree-$k$ binary divisors and the rank-$k$ bundle $E_c$ with fiber $H^0(D,\mathcal O_D(c))$ at $D$. Then for all $R,r\ge0$,
$$
         Z_{k,R}(r)=H^0\left(\mathbb P^k,
                    \mathcal O(R)\otimes\operatorname{Sym}^r E_c\right).      \tag{10}
$$
For $k\le c+1$ the universal divisor gives the exact sequence
$$
        0\to U_{c-k}\mathcal O(-1)\to U_c\mathcal O\to E_c\to0,
$$
with $U_{-1}=0$. Resolve the indicated symmetric power by its Koszul complex and twist by $R$. In position $-j$ the line twist is $R-j$. The only possible positive sheaf cohomology on these terms is in degree $k$, requiring $j\ge R+k+1$. Its total degree is negative. The resolved bundle therefore has no higher cohomology, and its Euler character is (7) with the extended convention. This uses binary self-duality, including for the top cohomology of a line bundle.

For $k>c+1$ the sequence instead gives
$$
       0\to U_c\mathcal O\to E_c\to U_{k-c-2}\mathcal O(-1)\to0.
$$
It splits since $H^1(\mathcal O(1))=0$, and the splitting can be made equivariant by averaging over the compact form. Its sections after symmetric power and twist give (7) directly, since $(-1)^j C(c+1-k,j)=G(k-c-2,j)$. This proves (10). In (6) one always has $R\ge c+1-2k$, so the second convention of Lemma 2 is only needed for the more general statement.

## 4. Counting the upper spaces

For now take dimensions on the binary side and keep two letters $x,y$ recording the transpose of the tail. Write $t=xy$, $l=x+y$, $P=(1+x)(1+y)=1+l+t$. For $k\ge2$ the mark factors satisfy
$$
       \sum_{\nu_1\le2}\dim(\mathbf S_\nu U_{k-3})\,
                 s_{\nu'}(x,y)\,v^{2k-4-|\nu|}
                =(v+x)^{k-2}(v+y)^{k-2}.                                 \tag{11}
$$
This is exterior Cauchy, using a zero-dimensional space at $k=2$. Keep just $k\ge2$ in the upper bound. The omitted $k=1$ term is $U_{nc}$ for the empty tail, always attained by the single row. For $p=0$ and $k\ge2$ each factorization (4) already contains at least two brackets, so these terms can have only $B\ge2$.

Sum these upper dimensions with weights $u^n s_{\nu'}(x,y)$ and denote the result by $H_c$. By (7) the sum in $r$ of the dimensions for fixed $k,R$ has generating function
$$
       \frac1{(1-u)^{c+1}}\,[v^R]\frac{(1-uv)^{c+1-k}}{(1-v)^{k+1}} .
$$
Here $R=c-2-(2k-4-p)$ is in the first range whenever it is nonnegative. Thus (11) gives, for $c\ge2$,
$$
 \begin{aligned}
 H_c&=\frac1{(1-u)^{c+1}}[v^{c-2}]
   \sum_{k\ge2}\frac{u^k(1-uv)^{c+1-k}}{(1-v)^{k+1}}
                      (v+x)^{k-2}(v+y)^{k-2}\\
 &=\frac{u^2}{(1-u)^{c+1}}[v^{c-2}]
     \frac{(1-uv)^c}{(1-v)^2(A_0-B_0v)},\\
 &\hspace{20mm} A_0=1-ut,\qquad B_0=1+u(1+l).
 \end{aligned}                                                               \tag{12}
$$
The quadratic terms in $v$ cancel when summing the geometric series. Partial fractions give
$$
 P^2 H_c=
   \frac{(1+ux)^c(1+uy)^c}{(1-u)^{c+1}(1-ut)^{c-1}}
       -\frac{1-ut}{1-u}-\frac{cuP}{(1-u)^2}.                                \tag{13}
$$
In detail, $B_0-A_0=uP$ and $B_0-u A_0=(1+ux)(1+uy)$. The pole at $A_0/B_0$ gives the first term of (13). Writing $J(v)=(1-uv)^c/(A_0-B_0v)$, the double pole at one gives $(c-1)J(1)-J'(1)$ inside the coefficient calculation, yielding the last two terms after multiplying by the prefactors. A polynomial part has degree at most $c-3$ and does not contribute. For $c=1$ the upper sum is zero by $R<0$, and (13) holds directly.

## 5. Counting the actual spaces

Apply the symmetric-function involution to just the transverse alphabet, specialize that alphabet to $x,y$, and set both binary letters equal to one. The generating function of $h_n[h_c]$ with weight $u^n$ is the first term on the right of (13). Indeed the positive transverse degrees in a site become two exterior letters with $c$ copies each, and one commuting product letter with $c-1$ copies, in addition to $c+1$ ordinary copies of one. The exterior signs follow by applying the involution to the *outer* power-sum expansion, where the $j$th Adams operation in transverse degree $s$ acquires $(-1)^{(j-1)s}$.

For clarity, the specialization of a Schur function $s_\lambda$ is
$$
          \sum_{\eta\subseteq\lambda} s_\eta(1,1)
                                    s_{\lambda'/\eta'}(x,y).                \tag{14}
$$
It vanishes when $\lambda_3>2$ by the column bound in the skew factor. For $\lambda=(A,B,\nu)$ with $B\ge2$, $\nu_1\le2$, (14) is
$$
                   P^2 (A-B+1)s_{\nu'}(x,y).
$$
Here is a direct verification. Before putting the binary letters equal to one, use binary variables $z_1,z_2$. The specialized Schur function is divisible by each $z_i+x,z_i+y$. Setting one negative letter equal to the opposite of one ordinary letter cancels them in the complete generating function, and the remaining one of each type gives zero at $B\ge2$ by (14) with one letter in each block. The transverse degrees in (14) range from $p$ to at most $p+4$, since one can remove at most two boxes from each of the first two rows into the skew factor. The degree-$p$ term is $s_{(A,B)}(z_1,z_2)s_{\nu'}(x,y)$. Comparing the lowest and highest possible transverse degrees after division by the four linear factors proves the claim.

For positive $nc$ the only occurring diagram with $B<2$ is the single row, with multiplicity one. For example restriction to the first two letters and taking the coefficient with one second letter rules out $(nc-1,1)$. To rule out the longer hooks as well, keep one ordinary letter and one involuted transverse letter $x$. Then the complete generating function in $u$ at inner degree $c\ge1$ is $(1+ux)/(1-u)$, already exhausted at every positive $n$ by the single row. Every hook has nonzero specialization with nonnegative coefficients. With two letters of each kind the row of length $nc$ contributes $ncP+1-t$. Together with the constant this sums to the last two terms subtracted in (13).

It follows that (13) counts exactly $P^2$ times the actual dimensions with the empty cases of second row less than two removed. Thus every upper bound of Section 2 at width at most two is attained. Indeed the differences are genuine binary characters, multiplied in this count by nonzero Schur polynomials with nonnegative coefficients. Even setting $x=y=1$ would detect any nonzero loss. This proves Theorem 1.

## 6. An all-gap comparison with one row missing

Here is a finite application. Take $m\ge2$, $a=m+3$, $b=a+d$ with $d\ge1$, and $\nu=(2,1^{m-1})$. These are diagrams with $a-1$ rows and just one two below row two.

**Theorem 3.** For all legal $(A,B,\nu)$ of size $ab$,
$$
 \begin{aligned}
 B<a+\binom m2 &\quad\Longrightarrow\quad T=S,\\
 B\ge a+\binom m2 &\quad\Longrightarrow\quad T>S,
 \end{aligned}
$$
where $S,T$ are the multiplicities for $h_a[h_b],h_b[h_a]$. In particular there is no lower bound on $a$ beyond $m\ge2$, or upper bound on the gap. The general [first difference calculation](../two-column-tails/Tails.md#1-statements-and-earlier-results) locates the onset in a larger class. We prove positivity here all the way to $A=B$ or $A=B+1$.

### 6.1. Two cluster lengths

In (6) the smallest possible length is $k=m+2=a-1$. At $k=a$ the target has $R=0$ and the source has $R=d$, so both have the same term $\mathbf S_\nu U_{a-3}\ G(a,d)$. There is no longer contributing length. At $k=a-1$ the mark factor is $[m]$ by removing a column of full height. Thus (7) gives
$$
\begin{aligned}
 \frac{K^\nu_{b,a}-K^\nu_{a,b}}{[m]}
 &=G(a-1,2)G(a,d+1)-[2][a]G(a,d)+G(a,d-1)\\
 &\qquad -[b+1]G(a-1,d+2)+[d+2]G(a-1,d+1).
\end{aligned}                                                                \tag{15}
$$
The quotient notation just factors the two surviving mark characters. This also shows why positivity after that factor is restored is enough. The remaining expression before multiplication need not be a genuine character. At $(m,d)=(2,1)$ it has coefficient $-1$ on the trivial representation.

Write $D=K^\nu_{b,a}-K^\nu_{a,b}$. By the [single-two identity, equation (1)](../super-characters/One-two.md), equivalently by the factorial formula in (15),
$$
          D=\frac{[d][m][b+2][b+1]}{[2][a]}\ G(m,d+2).                      \tag{16}
$$
We will remove both denominators. Put $G_i=G(m+i,d+2-i)$ for $i=0,1,2,3$. For $i=0,1$ use
$$
 [m+i][b+2-i]=[a][b-1]-[3-i][d+2-i],\qquad
 [d+2-i]G_i=[m+i+1]G_{i+1}.
$$
The second identity also holds at $i=2$. Substitution twice gives
$$
 D=\frac{[d][b-1]}{[2]}\big([b+1]G_0-[3]G_1\big)+[3][m+2]G_3.                \tag{17}
$$

### 6.2. Exterior powers remove the negative term

Set $V=U_{b-2}$. On the projective line use the evaluation sequence
$$
      0\to M\to V\mathcal O\to\mathcal O(b-2)\to0,
      \qquad M=U_{b-3}\mathcal O(-1).
$$
The kernel description follows by dividing a form vanishing at a point by its linear factor. Take the exterior powers of orders $m+1,m$ and twist by $2,b$ respectively. In the first sequence the quotient is $\bigwedge^m M(b)$, and in the second it is $\bigwedge^{m-1}M(2b-2)$. Here $\bigwedge^i M(j)$ means $(\bigwedge^i M)\otimes\mathcal O(j)$. Taking the difference of Euler characters cancels $\bigwedge^m M(b)$. Since $G_0=\bigwedge^m V$ and $G_1=\bigwedge^{m+1}V$ by the binary Vandermonde identity,
$$
       [b+1]G_0-[3]G_1
       =[m-2]G(m+1,d)+[2b-m]G(m-1,d+2).                                  \tag{18}
$$
The first term comes from the negative of the Euler character of $\mathcal O(1-m)$, including zero at $m=2$.

Multiply the first Gaussian on the right by $[b-1]$ to obtain $[d+1]G(m+1,d+1)$, and the second to obtain $[d+3]G(m-1,d+3)$. Now $[d][d+3]/[2]=G(2,d)-1$. Hence
$$
 \boxed{\begin{aligned}
 D={}&[m-2]G(2,d-1)G(m+1,d+1)\\
     &+[2b-m]\big(G(2,d)-1\big)G(m-1,d+3)\\
     &+[3][m+2]G(m+3,d-1).
 \end{aligned}}                                                             \tag{19}
$$
All three lines are genuine. For the middle one put $L=2b-m-1=m+2d+5$. In $G(2,d)=U_{2d}+U_{2d-4}+\cdots$ the last index is zero or two. The product $U_L U_{2d}$ already contains $U_L$ by Clebsch–Gordan. This pays for the subtraction. It would in general be invalid to divide a positive character by $[2]$ without such a check.

### 6.3. No gaps in the multiplicities

All intervals of highest weights in this argument have step two. The middle line of (19) has largest weight
$$
        H=L+2d+(m-1)(d+3)=md+4m+3d+2 .
$$
The first line, when present, has largest weight $md+2m+3d-4$, and the third has largest weight $md+3d$. Thus the largest weight of $D$ is $H$, with coefficient one. The corresponding $B=(ab-m-1-H)/2$ equals $a+\binom m2$.

For $d\ge2$, the first two factors of the middle line contain every highest weight in
$$
                         [m+5,m+4d+5].                                    \tag{20}
$$
Indeed a second summand of $G(2,d)$ restores $U_L$ in the above argument. Put $v=\max(m-1,d+3)$ and $u=\min(m-1,d+3)$. The last factor is $G(v,u)$ by rectangle transposition. It contains the weights
$$
        vu-4i,\qquad 0\le i\le \lfloor u/2\rfloor\lfloor v/2\rfloor.
$$
To see this multiply highest vectors from $\lfloor u/2\rfloor$ copies of $G(v,2)$, using one more copy of $U_v$ if $u$ is odd. These products in a polynomial algebra are nonzero. The last weight in the list is at most $u+v\le m+4d+5$.

If $vu\ge m+4$, this list comes within one of (20) or meets it. In fact consecutive entries differ by four and the interval has length $4d$. The intervals of Clebsch–Gordan products with (20) then cover every weight of the required parity from zero or one through $H$. Explicitly, for a fixed entry $j$ the highest possible result is $m+4d+5+j$ and the least is its distance to the step-two set (20). There are no intervening gaps. For consecutive entries $j,j+4$ the latter minimum is at most $m+4d+5+j$, as is seen by using the upper endpoint in (20). The sole exception to $vu\ge m+4$ is $(m,d)=(2,2)$. There the middle line reaches two and the third contains $U_0$ in $U_2U_3U_5$.

If $d=1$ the first two factors of the middle line instead give $U_{m+5}+U_{m+9}$. The last factor $G(4,m-1)$ contains all multiples of four from zero or four through $4(m-1)$ by the same product argument. At $m\ge3$ the values with the factor $U_{m+5}$ reach the center to within the required parity for $m$ even or $m\equiv3\bmod4$. For $m\equiv1\bmod4$, $m\ge5$, use also $U_6\subset G(4,3)$ (the weight counts at six and eight are three and two). Here $m-4$ is odd, so $G(4,m-4)$ contains the multiples of four from $4$ to $4(m-4)$. Adding six by highest-vector products gives $10,14,\ldots,4m-10$, containing $m+5$. The two lists overlap in their Clebsch–Gordan intervals. In all cases the product with $U_{m+9}$ at $4(m-1)$ extends the upper end by four without a gap. Finally at $m=2$ the middle line reaches three, and $U_2U_3$ in the third line supplies one. This proves Theorem 3.

The calculation concerns ordinary multiplicities. It makes no assertion about ranks of a particular transfer map. The unrestricted conjecture remains open here.
