# Splitting marked factors in the binary restriction

Research draft, 27 December 2026. Characteristic zero. The proof uses complex representations. Byline left blank for review. Independent mathematical review and formal verification are pending.

## 1. A comparison with an auxiliary factor

Let $U$ be a plane and $X$ any finite-dimensional space. Write $U_t=\operatorname{Sym}^t U$, $X_t=\operatorname{Sym}^t X$ and
$$
 \begin{aligned}
 F_{a,b}(V)&=\operatorname{Sym}^b(\operatorname{Sym}^a V)
                  -\operatorname{Sym}^a(\operatorname{Sym}^b V),\\
 J_{a,b}(U)&=\bigotimes_{r=a}^{b-1} U_r,\qquad
                   N=\sum_{r=a}^{b-1}r .
 \end{aligned}
$$
A difference is interpreted in the representation ring. We call it positive if every irreducible has nonnegative multiplicity, allowing the zero representation. A subscript $p$ on a character on $U\oplus X$ selects total degree $p$ in $X$.

**Theorem 1.** For $b>a\ge1$ put $P=a+\mathbf 1_{b=a+1}$. Then
$$
       \boxed{\qquad
           J_{a,b}(U)\otimes F_{a,b}(U\oplus X)_p
           \quad\text{is positive for }\mathrm{GL}(U)\times\mathrm{GL}(X)
                     \quad(0\le p\le P).\qquad}                    \tag{1}
$$
In fact it is a sum of $b-a$ positive differences, one for each increase in the inner degree. Through $p\le a$, the $\mathbf S_\nu X$ coefficient for $\nu\vdash p$ and $\ell(\nu)\le\dim X$ is nonzero exactly when $\nu_1\ge2$.

Two consequences give other ways to read (1).

* For each positive diagonal operator on $U$, the trace on every $\mathbf S_\nu X$ multiplicity space compares in the desired direction **without** $J_{a,b}$. This follows by dividing scalar values by its strictly positive trace. The nonvanishing criterion gives strictness for every such operator when $p\le a$ and $\nu_1\ge2$.
* At $b=a+1$, there is a comparison of ordinary Schur coefficients **after** multiplication by a single two-row Schur function. For $\lambda=(A,B,\nu)$ of the required degree, $p=|\nu|\le a+1$ and $m\ge\max(0,p-2)$,
$$
                    [s_\lambda]\,s_{(m+a,m)}
                          \big(h_{a+1}[h_a]-h_a[h_{a+1}]\big)\ge0 .           \tag{2}
$$
Section 6 includes all gaps and a second condition on $m$.

The conclusion in (1) retains the two binary variables and the entire transverse Schur type. The passage from this comparison to individual multiplicities of $F_{a,b}(V)$ is still open here. Section 7 gives an obstruction to doing that passage separately in each group of the proof.

### The argument

Use a discrete form of the interpolation in [Linear area, Section 2](../linear-area/Area.md#2-interpolation-with-fixed-columns). We derive it here. At each step the terms of negative sign involve one marked factor. Split off a letter from that factor repeatedly. One copy of its symmetric power occurs at every step of this splitting. The total binary character of these copies is an Euler characteristic on a projective line.

The sign follows from a general fact about graded modules generated in degree zero. To use it at all gaps we need one such module for every intermediate degree. They are modules of sections on products of projective spaces. The different twists in the factors are consecutive integers, which forces the cohomology vanishings needed for generation.

## 2. Changing a degree by one

Use binary letters $1,q$ and write
$$
 [m]=\frac{1-q^m}{1-q},\qquad
 G(t,n)=\operatorname{ch}\operatorname{Sym}^n U_t
        =\prod_{r=1}^t\frac{[n+r]}{[r]} \quad(n\ge0).
$$
Set $G(t,n)=0$ for $n<0$. The character formula follows by expanding $\prod_{v=0}^t(1-zq^v)^{-1}$ in $z$, or by its recurrence in $t,n$. Binary characters are determined by this specialization and their homogeneous degree. We write $\mathcal S[Z]=\sum_{k\ge0}h_k[Z]$ for the symmetric algebra and use spaces for their characters inside plethysms. Define
$$
   P_j(z)=\mathcal S\left[z\sum_{r=1}^j [j-r+1]X_r\right],\qquad
                     W_i=\bigoplus_{r=1}^i X_r .
$$
Here a polynomial $[j-r+1]$ stands for the alphabet of the indicated binary weights. Each factor counted by $z$ in $P_j$ uses at least one letter of $X$.

Define a linear functional in $z$ by
$$
 H_j(z^\ell)=G(a,b-\ell)
                   \prod_{v=a+1}^j\frac{[v-\ell]}{[v]},
                    \qquad a\le j\le b .
$$
There are only finitely many powers of $z$ in each transverse degree. At $j=a$ the pure binary factors are supplied by $G(a,b-\ell)$. At the other endpoint $H_b(z^\ell)=G(b,a-\ell)$, by cancellation for $\ell\le a$, by a zero factor for $a<\ell\le b$ and by the convention for larger $\ell$. Hence
$$
                \operatorname{ch} F_{a,b}(U\oplus X)
                     = H_a(P_a)-H_b(P_b).
$$
The endpoint formulas hold in every degree.

For $i=j+1$ write $W_i(X/q)=\sum_{r=1}^i q^{-r}X_r$. The two identities
$$
 \begin{aligned}
   P_{j+1}(z)&=P_j(z)\mathcal S[zq^i W_i(X/q)],\\
   P_{j+1}(z/q)&=P_j(z)\mathcal S[z W_i/q]
 \end{aligned}
$$
follow by adding the last or the first binary weight in each positive transverse degree. Also
$$
 H_{j+1}(f(z))=H_j\left(\frac{f(z)-q^i f(z/q)}{1-q^i}\right).
$$
Put $A_{j,s}=[z^s]P_j(z)$ and let $B_{i,k,d}$ be the transverse degree $d$ part of $\operatorname{Sym}^k W_i$. Substitution gives the exact step
$$
 \begin{aligned}
 \operatorname{ch}J_{a,b}\cdot\big(H_j(P_j)-H_{j+1}(P_{j+1})\big)
   &= \sum_{s\ge0,\ k\ge1,\ d\ge k} A_{j,s}\,B_{i,k,d}\,
        C_{j,s+k}\ \frac{q^{i-k}-q^{ik-d}}{1-q},\\
 C_{j,\ell}&=G(a,b-\ell)
         \prod_{v=a+1}^j [v-\ell]\prod_{v=j+2}^b[v].
 \end{aligned}                                                         \tag{3}
$$
Indeed the constant terms of both new symmetric algebras cancel. Their two positive parts acquire the weights $q^{i-k}$ and $q^{ik-d}$ respectively. The factor $[i]$ of $J_{a,b}$ cancels the same denominator.

On transverse degree $p\le P$ we have $s+d\le p$, hence $s+k\le p$. All factors of $C_{j,s+k}$ are genuine in this range, since $p\le a$ or the first product is empty. The binary degree of $C_{j,\ell}$ is $ab+N-j(\ell+1)$. In the sign-sensitive fraction the sum of the two exponents minus one is $j(k+1)-d$. Including $A_{j,s}$ gives the common binary degree $ab+N-p$. These degree checks will also apply to the groups taken below.

## 3. Splitting the marked row

The fraction in (3) has a negative sign just when
$$
                       d> i(k-1)+k .                               \tag{4}
$$
If $k\ge2$ this is impossible at $d\le p\le P\le i$. If $k=1$ the fraction is zero at $d=1$ and negative for all larger $d$. With $d\ge2$ fixed, the space $B_{i,1,d}$ is $X_d$. In each $B_{i,k,d}$ for $2\le k\le d$ set aside one copy of $X_d$ as well. It is the polarization into $k-1$ factors of degree one and one factor of degree $d-k+1$. More precisely the map on a pure power is
$$
            x^d\longmapsto [x]^{k-1}[x^{d-k+1}]
                  \quad\text{in }\operatorname{Sym}^k W_i ,
$$
with square brackets marking the generators in this formula. Multiplication of the factors back in $\operatorname{Sym} X$ is the identity. This includes $k=d$ when all degrees agree. The complement can be taken to be the kernel of multiplication.

Every remaining term is positive. In fact its binary fraction is a nonnegative power of $q$ times a string $[r]$ with $r\ge1$, hence the character of a symmetric power with a determinant twist. A zero term may be omitted. For the set-aside copies factor out $A_{j,s} X_d$ and the last product in $C_{j,\ell}$. Use
$$
           g=b-a,\qquad u=j-a,\qquad c=a-s-d,\qquad L=d-1 .
$$
Here $0\le u<g$, and $c\ge0$ unless the gap is one, when $u=0$ and $g+c\ge0$. Introduce
$$
        M_t=\operatorname{Sym}^{g+c+t}U_a
                    \otimes\bigotimes_{v=0}^{u-1} U_{c+t+v}
                       \qquad(t\ge0).                                \tag{5}
$$
The index $t=d-k$ runs from $0$ to $L$. The remaining scalar in (3) is
$$
          q^{i-d}\sum_{t=0}^{L}
                  \frac{q^t-q^{i(L-t)}}{1-q}\operatorname{ch} M_t .          \tag{6}
$$
To see this, note that $b-(s+k)=g+c+t$ and that $[v-(s+k)]$ in the first product of (3) runs from $[c+t+1]$ to $[c+t+u]$. The sign of (6) follows from the next two lemmas.

## 4. An Euler characteristic for a graded module

**Lemma 2.** Let $i\ge1$. Suppose $M=\bigoplus_{t\ge0}M_t$ is an equivariant graded module over $\operatorname{Sym}U_{i-1}$ generated by $M_0$. Assume $M_t$ are finite-dimensional polynomial binary modules of degree $D+(i-1)t$, with zero spaces allowed. Then for $L\ge1$,
$$
                    \sum_{t=0}^{L}
                       \frac{q^t-q^{i(L-t)}}{1-q}\operatorname{ch} M_t       \tag{7}
$$
is a positive binary character of degree $D+iL-1$.

**Proof.** On the projective line of lines in $U$ write $\mathcal L\subset U$ for the tautological line and $\mathcal D=U/\mathcal L$. A constant space stands for its trivial bundle with its given equivariant structure. Multiplication of forms gives
$$
           0\longrightarrow\mathcal L\otimes U_{i-1}
              \longrightarrow U_i\longrightarrow\mathcal D^i
              \longrightarrow0 .
$$
Let $K_t$ be the kernel of $\operatorname{Sym}^t U_{i-1}\otimes M_0\to M_t$. In $\operatorname{Sym}^L U_i\otimes M_0$ quotient by the sum of the images of
$$
           \operatorname{Sym}^{L-t}U_i\otimes\mathcal L^t\otimes K_t,
                                \qquad 0\le t\le L ,
$$
using multiplication in the symmetric algebra. Denote the quotient by $\mathcal B$.

Locally split off $\mathcal D^i$ and group by the number $t$ of factors from $\mathcal L\otimes U_{i-1}$. At that number the relations are exactly $K_t$ with the corresponding line factors. Indeed the terms from $K_v$ with $v<t$ are products by $t-v$ free factors in $U_{i-1}$ and so already lie in $K_t$. Taking $K_t$ supplies them all. Thus the quotient is locally free. The filtration by at least $t$ such factors is intrinsic, and its successive quotients are
$$
                         \mathcal L^t\mathcal D^{i(L-t)}\otimes M_t .          \tag{8}
$$
In particular $\mathcal B$ is a quotient of a trivial bundle. Tensoring this quotient map by $\mathcal L=\mathcal O(-1)$ gives $H^1(\mathcal B\otimes\mathcal L)=0$, since $H^1(\mathcal O(-1))=0$ and the curve has no $H^2$.

For integers $t,h\ge0$ the equivariant Euler characteristic of $\mathcal L^{t+1}\mathcal D^h$ on the letters $1,q$ is
$$
                 q\,\frac{q^t-q^h}{1-q}.
$$
For example write $\mathcal D=\det U\otimes\mathcal L^{-1}$ and use the two cohomology groups of a line bundle on the projective line. Equivalently the two affine charts give the weights $q^{t+1},\ldots,q^h$ for $h>t$, none for $h=t$, and the negative of $q^{h+1},\ldots,q^t$ for $h<t$. Additivity on (8) identifies (7) with
$$
                     (\det U)^{-1}H^0(\mathcal B\otimes\mathcal L).
$$
Its degree follows from (8), and it is polynomial because all weights in (7) have nonnegative exponents in both letters. This proves the lemma. $\square$

## 5. Generating the required modules

**Lemma 3.** If $g\ge u\ge0$ and $c\ge0$, the spaces in (5) form an equivariant graded module over $\operatorname{Sym} U_{a+u}$ generated in degree zero. For $u=0$ it suffices that $g+c\ge0$.

**Proof.** With $u=0$ this is multiplication of symmetric powers. Otherwise consider
$$
             Y=\mathbf P(U_a^*)\times(\mathbf P(U^*))^u ,
             \qquad \dim Y=a+u .
$$
We use lines and the positive twist in each factor. Let $\mathcal A=\mathcal O(1,\ldots,1)$ and $\mathcal T=\mathcal O(g,0,1,\ldots,u-1)$. Then $M_t=H^0(Y,\mathcal T\mathcal A^{c+t})$. An equivariant system of sections $U_{a+u}\subset H^0(Y,\mathcal A)$ is dual to multiplication of one binary form of degree $a$ and $u$ linear forms. It has no common zero, since a product of nonzero forms is nonzero. This defines the module structure.

It suffices to prove surjectivity of
$$
 U_{a+u}\otimes H^0(\mathcal T\mathcal A^{n-1})
                   \longrightarrow H^0(\mathcal T\mathcal A^n)\qquad(n\ge1).
$$
Use the Koszul complex on the system, tensored with $\mathcal T\mathcal A^n$. It is exact since locally one of the sections is a unit. Breaking the complex into short exact sequences, it is enough that
$$
                 H^{k-1}(Y,\mathcal T\mathcal A^{n-k})=0
                                \qquad(2\le k\le a+u+1).                      \tag{9}
$$
Indeed the cokernel of the section map embeds into the first cohomology of its kernel, which embeds successively into the next higher cohomology of the preceding kernels under these vanishings.

Put $w=n-k$. The twist of the first factor is $g+w\ge-a$. Hence it has only possible cohomology in degree zero. For $w\ge0$ every other twist is nonnegative. For $-u\le w<0$ one twist is $-1$, so all cohomology vanishes. For $w<-u$ all $u$ remaining factors can contribute only in degree one each, giving total degree $u$. But $k=n-w\ge u+2$, so $k-1>u$. This proves (9) by the [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS) and the [Künneth formula](https://stacks.math.columbia.edu/tag/0BEC). $\square$

Now $i-1=a+u$, and $D=a(g+c)+uc+\binom u2$ in Lemma 2. The prefactor in (6) is a nonnegative determinant twist. This proves positivity of each step and hence of (1).

For the assertion about support, the surviving marked terms have no column component. A marked factor of transverse degree at least two precludes a column by Pieri. If every marked factor is linear, their symmetric power in $B_{i,k,d}$ is $X_d$. The $d=1$ term cancels and the other terms again preclude a column.

Conversely suppose $p\le a$ and $\nu_1\ge2$. Remove a horizontal two-strip from $\nu$ to get $\tau$, possible by taking the bottom boxes of the rightmost two columns. Use $j=a$, $d=2$, $s=p-2$. The term of $A_{a,s}$ of degree $s$ is $\operatorname{Sym}^s(U_{a-1}\otimes X)$, containing type $\tau$ by Cauchy since $\ell(\tau)\le s\le a-2$. In (7) the character is that of the kernel of
$$
        U_a\otimes\operatorname{Sym}^{b-p} U_a
                      \longrightarrow \operatorname{Sym}^{b-p+1} U_a .
$$
This kernel is nonzero because $b-p\ge1$ and $\dim U_a\ge2$. Tensor with $X_2$ and apply Pieri. Every other term of the grouped expansion is positive, so the indicated type occurs. This completes Theorem 1.

## 6. Multiplying the ordinary difference

Decompose $J_{a,b}(U)=\bigoplus_{r\ge s\ge0} m_{r,s}\mathbf S_{(r,s)}U$, with $r+s=N$. For any integer $m\ge0$ set
$$
                R_m=\sum_{r,s}m_{r,s}s_{(r+m,s+m)},\qquad
                F=h_b[h_a]-h_a[h_b] .
$$

**Corollary 4.** For $\lambda=(A,B,\nu)\vdash ab+N+2m$, $p=|\nu|\le P$ and either $m\ge p-2$ or $m\ge\nu_1$,
$$
                              [s_\lambda]\,(R_m F)\ge0 .                        \tag{10}
$$
With $B\ge m$ the coefficient is exactly the multiplicity of $\mathbf S_{(A-m,B-m)}U\otimes\mathbf S_\nu X$ in (1), for $X$ of sufficient dimension. If $B<m$ it is zero.

**Proof.** Write $E(X)=\prod_{x\in X}(1-x)$ on the transverse letters. For any homogeneous character $f$ of the required degree,
$$
            [s_\lambda]f=[q^B s_\nu(X)]\, (1-q)E(X)E(X/q) f(1,q,X)
$$
by the Weyl determinant. For a two-row Schur function $s_{(v,w)}$, the cross product
$$
 E(X)E(X/q)\,s_{(v,w)}(1,q,X)
$$
equals $s_{(v,w)}(1,q)$ plus terms whose transverse Schur shapes have first row at least $w+1$. Indeed in $n$ letters expand the numerator alternant along the first two letters. The two largest exponents give the stated main term upon division by the two internal Vandermondes and the leading binary monomial from the cross factors. Every other choice leaves an exponent at least $w+n-2$ in the remaining alternant. The first row there is therefore at least $w+n-2-(n-3)=w+1$. Negative powers in the first two letters are harmless.

Now $w\ge m$ for every summand of $R_m$, and $F(1,q,X)$ has no terms of transverse degree less than two by (3). Thus all nonprincipal terms after multiplication have transverse degree at least $m+3$ and first row at least $m+1$ by Schur containment. Either hypothesis removes them. The remaining extraction is
$$
         [q^{B-m}s_\nu(X)]\, (1-q)\,\operatorname{ch}J_{a,b}(U)\,F(1,q,X).
$$
Use $A\ge B$ and Theorem 1. For $b=a+1$ the binary module is just $U_a$, giving (2). $\square$

Equivalently (10) is an explicit set of inequalities on ordinary Foulkes differences. Each is the sum of those differences with weights $\sum_{r,s}m_{r,s}c^{\lambda}_{\gamma,(r+m,s+m)}$, where $\gamma$ runs over partitions of $ab$ and $c$ is a Littlewood–Richardson coefficient.

## 7. What does not follow

There are two distinct changes between (1) and the unrestricted problem. The binary restriction alone does not extract transverse highest vectors for the full linear group. Formula (10) uses an auxiliary character to cancel the two cross factors in the required degrees. Also a tensor factor cannot be cancelled in a positive-character inequality on the strength of its nonvanishing.

Here is a direct test of the second issue. Take $a=6$, $b=7$, $j=6$, $s=0$, $d=4$. The copies of $X_4$ set aside in Section 3 give the positive binary character
$$
             C(q)=\sum_{k=1}^4 G(6,7-k)\frac{q^{7-k}-q^{7k-4}}{1-q}.
$$
The projected coefficient $[q^{19}]\, (1-q)C(q)/[7]$ in the series at zero is $-1$. Both ordinary multiplicities at $(19,19,4)$ are $7$. The division applied to one group therefore gives an incorrect sign for the total, even in a case of equality.

There is also a failure just beyond the bound of Lemma 3. For $(a,u,g,c,d)=(4,1,2,-1,2)$, continuing the formula by $U_{-1}=0$ gives $M_0=0$ and $M_1=\operatorname{Sym}^2 U_4$, so (7) has dimension $-15$. This is a test of the grouping when one permits $s+d=a+1$ at a nonadjacent gap. It does not give a counterexample to (1) in a larger range, nor to the ordinary conjecture.
