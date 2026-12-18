# Two-column tails at every gap

Research draft, 13 December 2026. Characteristic zero. Independent review pending. A separate [adjacent argument](Adjacent.md) proves every individual inequality at gap one.

## 1. Statements

Let $2\le a<b$, $d=b-a$, $N=a+b$ and $\nu=(2^n,1^{m-n})$ with $1\le n\le m$. Put $w=m+n$ and
\[
 c(A,B)=[s_{(A,B,\nu)}]\big(h_b[h_a]-h_a[h_b]\big),
 \qquad A\ge B\ge2,\qquad A+B=ab-w.
\]
Write $U_i=\operatorname{Sym}^i\mathbb C^2$, with character $z^i+z^{i-2}+\dots+z^{-i}$, and set $G(i,k)=\operatorname{Sym}^k U_i$. Put
\[
 D_{m,n}(z)=\sum_{A,B} c(A,B)\operatorname{ch} U_{A-B}.
\]

**Theorem.** For every such pair of top rows,
\[
 \boxed{\displaystyle\sum_{B'=2}^B c(ab-w-B',B')\ \ge\ 0.}                 \tag{1}
\]
Define a finite set of indices by
\[
 1\le k\le n,\quad 0\le j<\min(d,k),\quad
 p=a-k+j+1,\quad r=b-j,\quad m-k+2\le i\le p.
\]
At each index set $C=2pr-ab-i(N-w)$. If the set is empty the difference is zero. Otherwise an **individual** ordinary inequality $c(A,B)\ge0$ holds whenever
\[
                  A-B+1\ \ge\ \min(\max C,-\min C).                    \tag{2}
\]
For $m>a-2$ the individual inequalities are automatic since the source has at most $a$ rows by the horizontal strip rule on the tensor power. When $m\le a-2$ a sufficient version of (2) is
\[
 A-B+1\ \ge\ ab-(m+1)(N-w)+(n-1)\max(0,d-w).                         \tag{3}
\]
Another sufficient condition for $n=1$ is $A-B+1\ge a(a-m-1)$. One-column tails have zero difference by [One-two.md](One-two.md).

**Exact expansion.** Identify representations with their characters. For the stated indices,
\[
 \boxed{\displaystyle D_{m,n}(z)=
  \sum_{k,j,i} z^C\,
   \mathbf S_{(r-i-1,p-i)}U_i\ G(i-2,k)\
   \mathbf S_{(2^{n-k},1^{m-n})} U_{i-3}.}                            \tag{4}
\]
Use $U_{-1}=0$ and the empty Schur functor as the trivial representation. In particular (4) involves only nonnegative weight coefficients. The shifts $z^C$ are essential, so the formula by itself does not imply nonnegative irreducible multiplicities throughout the middle.

To derive (1), take weight $A-B$ in (4). To derive (2), the coefficient at that weight minus the one two higher is $c(A,B)$. For a genuine binary character shifted by $C$ this difference is nonnegative if $A-B+1\ge C$, by symmetry and monotonicity on each parity away from the center. Either use all the shifts as given or invert $z$ in the entire formula, which preserves $D_{m,n}$ and negates every shift. For (3), the maximum at fixed $k,j$ occurs at $i=m-k+2$. Write $h=k-1-j$. The shift there minus $ab-(m+1)(N-w)$ equals
\[
                h(-d-w+2j)+j(d-w)\le (n-1)\max(0,d-w),
\]
since $j<n$ and $w\ge2n$. For $n=1$ the minimum occurs at $k=1,j=0,i=a$ and is $-a(a-m-1)$.


## 2. A symmetric kernel

Let $q$ be indeterminate, $(X)_i=\prod_{s=0}^{i-1}(1-Xq^s)$ and $\binom{a}{i}_q$ the Gaussian coefficient. We use zero if the top index is below $i$. Let
\[
 W_i(a,b)=\binom{a}{i}_q [u^{b-i}]\frac1{(u)_i(1-q^a u)}
         =\binom{a}{i}_q\sum_{h=0}^{b-i}q^{ah}\binom{b-h-1}{i-1}_q
\]
for $i\ge1$, extending by zero if either argument is less than $i$.

First, $W_i(a,b)=W_i(b,a)$. For $i=1$ this is $(1-q^{ab})/(1-q)$ for positive arguments. For $i>1$ and $a,b\ge i$, use
\[
 (1-q^i) W_i(a,b)=
 \binom{a-1}{i-1}_q \binom{b-1}{i-1}_q
           - q^{a+b-i} W_{i-1}(a-1,b-1).
\]
Indeed $(1-q^i)\binom{a}{i}_q=(1-q^a)\binom{a-1}{i-1}_q$. Distribute $1-q^a$ across the sum and pair consecutive terms using
$\binom{l}{i-1}_q-\binom{l-1}{i-1}_q=q^{l-i+1}\binom{l-1}{i-2}_q$.
This proves symmetry by induction.

For $r>p$, symmetry and the generating function give
\[
\begin{split}
 q^p W_i(p,r-1)-q^r W_i(p-1,r)
   &= \binom{r}{i}_q\binom{p-1}{i-1}_q-\binom{p}{i}_q\binom{r-1}{i-1}_q\\
   &= q^i s_{(r-i-1,p-i)}(1,q,\ldots,q^i).                        \tag{5}
\end{split}
\]
If $p<i$ read the last expression as zero. Otherwise use
$\binom{p-1}{i-1}_q=\binom{p}{i}_q-q^i\binom{p-1}{i}_q$
and its counterpart at $r$. The resulting determinant is Jacobi–Trudi since $h_l(1,q,\ldots,q^i)=\binom{l+i}{i}_q$.

Consequently for $k\ge1$,
\[
 q^{ak}W_i(a,b-k)-q^{bk}W_i(a-k,b)
   =\sum_{j=0}^{\min(k,d)-1}
      q^{ab-pr+i} s_{(r-i-1,p-i)}(1,q,\ldots,q^i),                 \tag{6}
\]
with $p,r$ as in the theorem. Indeed apply (5) after multiplication by $q^{ab-pr}$ along the sequence $(a-k+j,b-j)$. Consecutive values of $q^{ab-uv}W_i(u,v)$ telescope. For $k>d$, after $d$ steps the pair is $(b-k,a)$ with the same value as $(a,b-k)$. In either case $r>p$ at every step.

## 3. The two odd letters

Use the notation $F_c(u)$, $P$, $x,y$, $t=xy$ of [Adjacent.md, Section 1](Adjacent.md). Set $q=z^{-2}$, $X=x/z$, $Y=y/z$, $T=XY=tq$ and
\[
 M_i=\prod_{l=0}^{i-1}(X+q^l)(Y+q^l).
\]
The normalized generating function of the transformed plethysms is
\[
 F_c(z^{-c}u)=\frac{(-Xu)_c(-Yu)_c}{(u)_{c+1}(Tu)_{c-1}}.
\]
The terminating [q-Pfaff–Saalschütz summation, DLMF 17.7.4](https://dlmf.nist.gov/17.7.E4), with upper parameters $-1/X,-1/Y,q^{-c}$ and first lower parameter $u$, gives
\[
 \frac{(-Xu)_c(-Yu)_c}{(u)_c(Tu)_c}
   =\sum_{i=0}^c \binom{c}{i}_q
       \frac{u^i M_i}{(u)_i(Tu q^{c-i})_i}.
\]
For clarity, the quotient $(q^{-c})_i/(q^{1-c}/(Tu))_i$ in the summand contributes $(Tu/q)^i(q)_c/((q)_{c-i}(Tu q^{c-i})_i)$, which gives precisely this normalization.

Multiply the last identity by $(1-Tu q^{c-1})/(1-u q^c)$. When extracting $[u^l]$ with $l\ge1$, the $i=0$ contribution is $q^{cl}(1-t)$ and the $i=1$ contribution is $M_1 W_1(c,l)$. Both are symmetric in $c,l$. At $i\ge2$ the denominator involving $T$ shortens to $(Tu q^{c-i})_{i-1}$. Expanding it by the finite alphabet complete functions gives
\[
 M_i\sum_{k\ge0}\binom{i+k-2}{k}_q T^k q^{(c-i)k}\,W_i(c,l-k).
\]
Subtract the orientation $(c,l)=(b,a)$ from $(a,b)$, so $k=0$ cancels and (6) applies. Undoing the normalization gives
\[
 \frac{[u^b]F_a(u)-[u^a]F_b(u)}{P} =
 \sum_{i\ge2,\ k\ge1,\ 0\le j<\min(k,d),\ p\ge i}
 z^{ab}\frac{M_i}{P}\binom{i+k-2}{k}_q t^k q^{(1-i)k+ab-pr+i}
          s_{(r-i-1,p-i)}(1,q,\ldots,q^i).                         \tag{7}
\]
This is a finite polynomial in $x,y$, because
\[
 \frac{M_i}{P}=q^{i(i-1)}
           \prod_{l=2}^{i-1}(1+xz^{2l-1})(1+yz^{2l-1}).
\]

By the transverse involution and Weyl calculation of [Adjacent.md](Adjacent.md), extraction of $s_{(m,n)}(x,y)$ on the left gives all desired binary multiplicities at dominant top rows. To see that there are no extraneous high weights, substitute $x\mapsto zx$, $y\mapsto zy$ before taking the quotient. Each inner weight then has highest exponent at most $c$, so the numerator has highest exponent at most $ab$. The polynomial $P$ after this substitution has highest exponent four with nonzero leading coefficient. Thus the degree-$w$ transverse coefficient before substitution has highest exponent at most $ab-w-4$, exactly the cutoff $B\ge2$. The binary parity is $ab-w$ by homogeneity. This proves that the transverse coefficient is $D_{m,n}$.

Finally the exponents $2l-1$ form a binary weight string centered at $i$. The exterior Cauchy identity gives the transverse coefficient after removing $t^k$ as $z^{i(w-2k)}\mathbf S_{(2^{n-k},1^{m-n})} U_{i-3}$, requiring $k\le n$ and $i\ge m-k+2$. The Gaussian and the two-row Schur function in (7) contribute their centered binary characters times $z^{-(i-2)k}$ and $z^{-i(N-k-2i)}$ respectively. Combining all powers of $z$ gives $C=2pr-ab-i(N-w)$ and proves (4).


## 4. Reproduction and limitations

With the directory structure in the review archive, run `python3 -B shifted.py` from this directory. [shifted.py](shifted.py) checks (6) in 4,395 cases by integer arithmetic, and (4) at all $2\le a\le11$, $1\le d\le5$, $1\le n\le m<b$ by the transverse involution. It also compares 315 of the 2,275 characters with an independent ordinary cycle computation. See [shifted.txt](shifted.txt). Among the tested dominant shapes of length at most $a$, 27,718 satisfy (2) and 14,002 lie outside (2). The latter are checked directly in this finite calculation.

The positive expansion describes a family of partial sums at fixed transverse shape. In particular the statement does not follow by summing differences over other tails. Conversely, nonnegative partial sums alone allow some individual differences to be negative. The remaining problem in this family is monotonicity near the center of (4) when (2) fails and no separate argument applies.

