# Adjacent Foulkes for every third part at most two

Research draft. Characteristic zero. Independent review pending. This is a partial result for the ordinary conjecture. There is no restriction on the length of the partition.

**Theorem.** Let $b=a+1$. For every $\lambda\vdash ab$ with $\lambda_3\le2$ (padding by zeros when necessary),
\[
                       [s_\lambda] h_a[h_b]\le [s_\lambda] h_b[h_a].
\]
We give a character of an explicit quotient for the entire difference in this range. Only the ordinary multiplicities are compared.

## 1. Setup

Assume $a\ge2$ as $a=1$ is immediate. Write $U_i=\operatorname{Sym}^i\mathbb C^2$ for the binary special linear group, with weights $z^i,z^{i-2},\dots,z^{-i}$. Use two more letters $x,y$ and put $t=xy$, $l=x+y$. For $i\ge0$ define
\[
 A_i(u)=\prod_{j=0}^i(1-u z^{i-2j}),\qquad
 B_i(u)=\prod_{j=0}^i(1+xu z^{i-2j})(1+yu z^{i-2j}).
\]
Use the empty product for negative indices. Set
\[
 F_c(u)=\frac{B_{c-1}(u)}{A_c(u) A_{c-2}(tu)},\qquad
 H(u)=\frac{B_{a-2}(u)}{A_{a+1}(u) A_{a+1}(tu)},\qquad
 P=(1+xz)(1+x/z)(1+yz)(1+y/z).
\]
The new identity is
\[
 \boxed{\displaystyle
 [u^{a+1}]F_a(u)-[u^a]F_{a+1}(u)
             =tP\,[u^{a-2}](1-tu^2)H(u).}                       \tag{1}
\]

To explain its use, separate two binary letters from the other, transverse letters in the ordinary symmetric function. Apply the symmetric function involution $\omega$ on the transverse alphabet only, then specialize that alphabet to $x,y$. This carries $h_n[h_c]$ into $[u^n]F_c(u)$, as shown in [One-two.md, Section 1](One-two.md) or by the following calculation. In the outer logarithm in degree $j$ one encounters the $j$th Adams operation on $h_c$. For a degree-$r$ transverse complete function, applying $\omega$ **after** that operation gives $(-1)^{(j-1)r}$ times the elementary function of degree $r$ on the $j$th powers, by the power-sum expansion. Only $r=0,1,2$ survive, giving the displayed denominator and numerator.

For $\lambda=(A,B,\nu)$ the two cross factors of the Weyl denominator before applying $\omega$ are $\prod_v (1-v/z)(1-vz)$ over the transverse letters $v$. After applying $\omega$ they become $1/P$, since elementary and complete functions are exchanged. Transverse Schur extraction at $\nu$ becomes extraction at $\nu'$ in the two letters $x,y$, which is valid whenever $\nu_1\le2$. This is legitimate degree by degree in the completed symmetric-function ring, since unwanted Schur functions of length greater than two vanish on the specialization. The remaining binary Weyl factor takes weight multiplicity at $A-B$ minus that at $A-B+2$, with the sum $A+B$ fixed by homogeneity. Equivalently, this is the multiplicity of $U_{A-B}$. Thus the desired ordinary difference is the multiplicity of $U_{A-B}\otimes\mathbf S_{\nu'}\mathbb C^2$ on the right of (1) **after division by $P$**. The second group here is the transverse general linear group. We only make this assertion for dominant $(A,B,\nu)$.

## 2. Positive character

Let $E$ be the transverse plane of letters $x,y$, and $L=\bigwedge^2 E$. Consider the algebra
\[
  \mathcal R=\operatorname{Sym}\left(U_{a+1}\oplus (U_{a+1}\otimes L)\right)
             \otimes\bigwedge\left(U_{a-2}\otimes E\right)
\]
with every generator of degree one. Its character series is $H(u)$. Pair the two copies of $U_{a+1}$ by the nondegenerate binary invariant. This gives a nonzero quadratic element $Q$ of transverse type $L$ in the ordinary polynomial algebra, independently of the symmetry of the binary pairing, because the copies are distinct. Multiplication by $Q$ is injective also on $\mathcal R$, which is free over the polynomial factor. Hence
\[
                       t[u^{a-2}](1-tu^2)H(u)
            =\operatorname{ch}\left(L\otimes(\mathcal R/(Q))_{a-2}\right).
\]
The character is genuine. This proves the theorem from (1), including empty tails and one-column tails, for which the determinant factor gives zero.

## 3. The coefficient identity

Here all rational functions are formal power series at $u=0$ over $\mathbb Q(z,x,y)$. Put $v=z^{a+1}$, $w=1/v$ and introduce the polynomials
\[
 C(r)=(1-ru)(1-tru),\qquad D(r)=1+lru+tr^2u^2 .
\]
Set
\[
        L_+=D(v/z)C(w),\qquad L_-=D(wz)C(v).
\]
The following are cancellations of the two end weights of strings:
\[
 \begin{split}
 F_a(zu)&=H(u)L_+(1-tvu)(1-tz^2wu),\\
 F_{a+1}(u)&=H(u)D(v/z)D(wz)(1-tvu)(1-twu),\\
 H(u)L_+&=J(zu),\qquad H(u)L_-=J(z^{-1}u),\\
 J(u)&=\frac{B_{a-1}(u)}{A_a(u)A_a(tu)} .
 \end{split}                                                    \tag{2}
\]
The next step is a polynomial identity using $z,v$ as **independent** parameters and $w=1/v$. Define
\[
 \begin{split}
 R(U)={}&-\frac1{v^2-1}
 +\left(-\frac{lv}{v^2-1}+\frac{tz^3}{v(v^2-z^2)}\right)U\\
 &-\frac{t(tz^2(v^2-1)+v^4-z^2)}{(v^2-z^2)(v^2-1)}U^2
 +\frac{t^2vz}{v^2-z^2}U^3 .
 \end{split}
\]
Then
\[
\begin{split}
 &w L_+(1-tvu)(1-tz^2wu)
     -uD(v/z)D(wz)(1-tvu)(1-twu)
     -t P u^3(1-tu^2)\\
 &\hspace{30mm}=w L_+ R(zu)-v L_- R(z^{-1}u).                  \tag{3}
\end{split}
\]
Here $P=(1+lz+tz^2)(1+l/z+t/z^2)$. Identity (3) can be checked by multiplying by $(v^2-z^2)(v^2-1)$ and collecting the eight powers of $u$ from zero through seven. [adjacent.py](adjacent.py) does that in the integer Laurent polynomial ring. One way to obtain the cubic is to determine its coefficients successively from the first four powers on the left, since the multiplier of the new coefficient in degree $i$ is $wz^i-vz^{-i}$. The last four powers also agree.

Now specialize $v=z^{a+1}$. The denominators displayed in $R$ are nonzero in the rational function field. Multiply (3) by $H(u)$ and take $[u^{a+1}]$. By (2) the right side vanishes because
\[
      [u^{a+1}]\left(w(JR)(zu)-v(JR)(z^{-1}u)\right)
       =\left(wz^{a+1}-vz^{-a-1}\right)[u^{a+1}](JR)(u)=0 .
\]
On the left, $wF_a(zu)$ contributes exactly $[u^{a+1}]F_a(u)$, so the result is (1).

## 4. Scope

The cancellation in (3) uses the adjacent gap through the equality $v=z^{a+1}$ in the coefficient extraction. Also the involuted transverse alphabet has two variables, so this argument only establishes positivity for tails with parts at most two. No implication about larger gaps or unrestricted tails is assumed.

## 5. Reproduction

Run `python3 -B adjacent.py` with the directory structure in the review archive. In addition to the formal check of (3), [adjacent.py](adjacent.py) compares 286 binary characters from the quotient with a transverse involution calculation, including $m=a-1$ for the length $m$ of the tail. It checks 56 of them independently by ordinary cycle traces. See [adjacent.txt](adjacent.txt). For an all-gap result on partial sums and on some of the individual inequalities, see [Shifted.md](Shifted.md).

