# A contraction formula and rational Catalan polynomials

Research draft, 13 December 2026. Characteristic zero. Independent review pending. This is a partial result for ordinary Foulkes.

## The adjacent comparison

Let $a\ge4$, $b=a+1$ and $\lambda=(A,B,\nu)\vdash ab$ have length $L=a-h\ge4$. Use the sufficient hypotheses of [Mixed.md](../common-roots/Mixed.md), which we repeat for precision. Choose an even integer $2\le r\le q=\lambda_3$, and put
\[
 w=q-r,\quad t=\sum_{j=3}^L(\lambda_j-r)_+,\quad
 D=\sum_{j=3}^L(r-\lambda_j)_+,\qquad
 E=a-(h+1)r-2w-t-D .
\]
Assume $E\ge 2\mathbf 1_{r=2}$ and at least $h$ of the tail parts equal $q$.

**Theorem.** Suppose $|\nu|$ is odd. If every integer from $2$ to $h+1$ is coprime to $a+1$, the ordinary comparison holds for $\lambda$. In particular it suffices that $a+1$ be prime. More precisely the coprimality test on $u+1$ is needed only at those $1\le u\le h$ where no other binary comparison has been supplied.

There is no fixed upper bound on $h$. For instance let $p$ be any sufficiently large prime, take $a=p-1$, $h=\lfloor a/5\rfloor$, $L=a-h$ and
\[
                       \lambda=(A,B,4^{L-3},3).
\]
Here $q=r=4$, $D=1$ and $(h+1)4+1\le a$ eventually. The proof compares all valid first two rows, with either parity of their difference as permitted by the total degree.

## 1. A reduction using only generation at a single degree

Use $U_j=\mathrm{Sym}^j\mathbb C^2$, $G(i,j)=\mathrm{Sym}^j U_i$ and $[m]=(z^m-z^{-m})/(z-z^{-1})$ so $U_j$ has character $[j+1]$. In all formulas products of characters are tensor products.

Fix $n\le a$ and put $u=a-n$. Let $N$ be any graded equivariant module over $S=\mathrm{Sym}(U_n)$ generated through degree $n$ in the sense that $S_e N_n=N_{n+e}$ for $e\ge0$. We do not require assumptions about its relations for the next result. Use a binary form $X$ of degree $n$ as the coefficient variable, using self-duality of binary special linear representations. There is a surjection for every $d\ge1$,
\[
             N_a G(a,d)\longrightarrow N_{a+d} G(u,d).             \tag{1}
\]
Regard $G(a,d)$ as the degree-$d$ polynomial functions of a degree-$a$ form $Y$. Substitute $Y=XL$ where $L$ has degree $u$ and let the coefficients of $X$ act on $N_a$. The output is degree $d$ in the coefficients of $L$, as required. This is intrinsic, since a degree-$d$ form on $Y$ pulls back into $S_d G(u,d)$. To prove surjectivity first use $N_n S_u$ in the left factor. As $N_{a+d}$ is generated from $N_n$ it suffices that the pullbacks times $S_u$ fill $S_{u+d} G(u,d)$. This is the binary multiplication lemma in [Binary.md, Section 1](../common-roots/Binary.md), with extra degrees and degree of $L$ both equal to $u$.

Write $J_{n,u,d}$ for the kernel of (1). The following identity holds in the fraction field of binary characters, with genuine kernel on the right:
\[
 \boxed{\quad
 N_a G(a,u+d)-N_{a+d}G(a+d,u)=
          \frac{G(a+d,u)}{G(u,d)}\,J_{n,u,d}.
 \quad}                                                        \tag{2}
\]
Indeed the Gaussian product formula gives $G(a,u+d)G(u,d)=G(a+d,u)G(a,d)$. No cancellation in the order on representations is presumed. Dividing by a genuine character need not preserve nonnegative multiplicities.

## 2. Adjacent gaps and parity

For $d=1$, (2) takes the form
\[
 N_aG(a,u+1)-N_{a+1}G(a+1,u)
                  =R_{a+1,u+1}\ J_{n,u,1},\qquad
 R_{p,q}=\frac{[p+q-1]!}{[p]!\,[q]!}.
                                                                  \tag{3}
\]
Here $[m]!=\prod_{j=1}^m[j]$. Suppose $\gcd(p,q)=1$. Up to centering and the step-two change of variable this is the rational Catalan polynomial. More explicitly, with $x=z^{-2}$,
\[
  R_{p,q}=z^{(p-1)(q-1)}\,
  \frac{1-x}{1-x^{p+q}}\binom{p+q}{q}_x.
\]
The coefficient polynomial on the right is symmetric and unimodal **within each parity** by [Eric Nathan Stucky, Theorem 1.2 with the first parameter zero](https://arxiv.org/pdf/1812.04578#page=2). In our setting the two coprime integers are $u+1<a+1$. Symmetry also follows from the displayed product. The degree $T=(p-1)(q-1)$ is even.

It follows that $R_{p,q}U_j$ is genuine for **every odd $j$**. In fact if $c_i$ are the coefficients with out-of-range values zero, the multiplicity at highest weight $T+j-2i\ge0$ is
\[
                          c_i-c_{i-j-1}.                         \tag{4}
\]
This follows by first differencing the convolution with a string. The two indices have the same parity and the first is no farther from $T/2$ than the second, so the difference is nonnegative. The use of odd $j$ matters. For $p,q\ge2$ the rational Catalan polynomial itself has initial coefficients $1,0$, so it is generally not a character in this normalization.

Apply this to the module $N=P_n$ of [Many.md](../common-roots/Many.md), consisting of the projected transverse highest spaces on $n$ sites. Its generation bound in [Mixed.md](../common-roots/Mixed.md) is $c_n=a-ru-E\le n$. Every binary constituent of $N_a$ has parity $an-|\nu|$. The kernel $J_{n,u,1}$ therefore has parity
\[
                 an-|\nu|+a\equiv au+|\nu|\pmod2.
\]
Coprimality of $a+1,u+1$ implies $au$ even. Thus odd $|\nu|$ puts the entire kernel in odd parity, as required by (4). For $u=0$ equation (2) is just generation. Summation over $L\le n\le a$ proves the theorem by the direct source decomposition and independent target lifts in [Many.md, Section 2](../common-roots/Many.md).

This works summand by summand. In particular for $r\ge4$ one may omit the tests on $u=1,2$ by [Odd.md](../common-roots/Odd.md), as well as the test on $u=3$ whenever that draft covers it. The special case $r=q=2$ uses $|\nu|\ge a$ as before.

## 3. Why the conditions cannot simply be dropped

If $\gcd(a+1,u+1)>1$, the quotient in (3) has a genuine pole before multiplication by the kernel. For any common divisor $g>1$ the multiplicity of a primitive $g$th root in the uncentered numerator factorial minus those in the denominator factorials is $-1$. Thus applying a polynomial unimodality theorem to that quotient alone is invalid. Nevertheless (2) shows that the full product is a polynomial. Similarly, for an even kernel a scalar constituent times the rational Catalan polynomial can contribute a negative multiplicity at the second weight. Other constituents can compensate. Neither observation is a counterexample to ordinary Foulkes.


There is also an explicit warning about using divisibility as a substitute for the geometry of $J$. For $p=16,q=4$ take the abstract genuine even character $J'=U_{54}+U_0$. Then $R_{16,4} J'$ is a Laurent polynomial, but its $U_1$ multiplicity is $-1$. The exact quotient and its multiplicities are checked in [probe.py](probe.py). This example has the parity that an odd transverse size would give at $a=15,u=3$. We have not identified $J'$ with any kernel in the ordinary problem.
