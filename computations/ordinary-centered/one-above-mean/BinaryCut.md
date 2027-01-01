# Combining six and seven sites, or seven and eight

Work with characters of $\mathrm{SL}_2(\mathbb C)$. Use $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j]=U_{j-1}$ for $j>0$, and $G(h,p)=\operatorname{Sym}^p U_h$, zero at a negative index. Write $F\succeq0$ for nonnegative irreducible multiplicities. Put
$$
 D_{h,v}(x,y)=G(h+x,y)G(h,x+v)-G(h+y,x)G(h,y+v).
$$
Here $s=6$ or $7$, $0\le x<y$, $D=x+y$, and $t=s-3$. Define
$$
 \begin{aligned}
 W_3&=[3][s-5],\\
 W_4&=\begin{cases}
          2[6]+3[4]+2[2], &s=6,\\
          3[8]+7[6]+9[4]+6[2], &s=7 .
       \end{cases}
 \end{aligned}
$$

**Proposition.** We have
$$
 \mathbf1_{s=6}[6]D_{s,2}(x,y)+
        \sum_{g=3}^4 W_g D_{s+1,s+1-g}(x-1,y-1)
         \succeq [s-4]D_{s,t}(x,y).                                         \tag{1}
$$
When $x=0$, the shifted term means $G(s,y-1)G(s+1,s-g)$. These are precisely the indicated contributions used at the two smallest site counts.

The proof uses the exterior comparison and an integer polynomial certificate. The [script](binary_cut.py) and [output](binary_cut.txt) are part of the proof.

## 1. The positive margins to be checked

For $x=0$ we use the following inequality with $D=y$, proved in §3:
$$
 \sum_{g=3}^4 W_g G(s,D-1)G(s+1,s-g)
       -[s-4]\big(G(s,D)G(s,t)-G(s,D+t)\big)
       +\mathbf1_{s=6}[6D+16]\succeq0.                                    \tag{2}
$$
Indeed $D_{6,2}(0,D)$ is genuine by the surjectivity of multiplication of symmetric powers of $U_6$. For $D\ge1$ it contains $U_{6D+10}$ by comparing the top two weights of both products. Thus $[6]D_{6,2}(0,D)\succeq [6D+16]$.

For $x\ge1$ define
$$
 \begin{aligned}
 Q_i&=[s-4]G(i,t-i)G(s-i,D+t)
          -\mathbf1_{s=6,\ i=1}[5D+17],\\
 C_i&=\sum_{g=3}^4 W_g G(i,s+1-g-i)G(s+1-i,D+s-1-g),\\
 X_i&=C_i-[D]Q_i-Q_{i+1}.
 \end{aligned}
$$
Use positive $i$ only. Each $Q_i$ is genuine. At $(s,i)=(6,1)$ the subtracted string comes from $U_1\subset[2][3]$ multiplied by the top $U_{5D+15}$ in $G(5,D+3)$. Also $Q_i=0$ at $i>t$. In §3 we prove
$$
                         X_i\succeq0\quad(1\le i\le t,\ D\ge3).             \tag{3}
$$
For $i>t$ this just says $C_i\succeq0$.

## 2. Changing the exterior dimension by two

For $M\ge1$ write
$$
        T_i(M,u)=E_{u+i}^M-E_{u-i}^M,\qquad E_j^M=\bigwedge^j U_{M-1},
$$
using zero outside the exterior range. Assume $D\ge47$. At $3\le D\le46$ the script checks (1) directly. Set $N=D-2$, $T_i=T_i(N,x-1)$, $\widehat T_i=T_i(D,x)$. We will only need $i\le5$.

At even $M$ and $0\le u<M/2$, $T_i(M,u)$ is genuine by the primitive exterior decomposition for the invariant symplectic form. At odd $M\ge45$ and $1\le i\le5$ its product with any odd-index $U_e$ is genuine. Here is the verification. When $u<i$ the assertion is immediate. Otherwise put $K=u-i$ and $J=\min(u+i,M-u-i)>K$. The [exterior classification, Theorem 3](../exterior-drops/Proof.md#3-the-exterior-differences) gives each step $E_j^M-E_{j-1}^M$ for $K<j\le J$, $j\ge2$, as a genuine character or such a character plus $U_{R-2}-U_R+U_{R+2}$ at even $R\ge2$. The latter has genuine product with each odd-index $U_e$ by Clebsch–Gordan. When $K=0$ we have $u=i$ and $J=2i\ge2$, so group the first two steps. The alternating square $E_2^M$ contains $U_2$, and $U_2-U_0$ likewise has genuine product with $U_e$.

The [common-root identity](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) gives
$$
     D_{s,t}(x,y)=
       \sum_{i=1}^t G(i,t-i)G(s-i,D+t)\widehat T_i .
$$
Apply the same identity to all terms of (1). For $s=6$ retain from the $i=1$ coefficient of $[6]D_{6,2}$ just its top string $[5D+17]$, since that coefficient is $[6][2]G(5,D+2)$. The unused genuine coefficients have odd-index constituents whenever $D$ is odd, so the discarded terms have genuine total character by the preceding paragraph. It suffices to prove
$$
                      \sum_i C_iT_i\succeq\sum_i Q_i\widehat T_i.           \tag{4}
$$

Separating the extreme weights $z^{D-1},z^{1-D}$ of $U_{D-1}$ gives the exact identity
$$
               \widehat T_i=T_{i-1}+(z^{D-1}+z^{1-D})T_i+T_{i+1}.
$$
Apply the [neighboring exterior estimate](ExteriorStep.md) to the last term after multiplying by $Q_i$. It bounds $Q_i T_{i+1}$ by $Q_i[N]T_i$. For odd $D$ all indices in $Q_i$ and $C_i$ are odd, as follows by taking the degrees modulo two. Since $[N]+z^{D-1}+z^{1-D}=[D]$ and $T_0=0$, the left side of (4) minus the right side dominates
$$
                       \sum_{i=1}^{t+1} X_i T_i .
$$
This last sum is genuine by (3) and the same parity check. This proves the reduction.

## 3. A finite certificate for all $D$

We give the details to distinguish a proof of a uniform sign from evaluating the character at a list of values. The implementation uses only integers.

**Clearing the denominator.** The function `families` lists the left side of (2), or $X_i$ in (3), as signed summands
$$
                   C(z)G(h,D+t')\prod_{(a,b)}[aD+b].
$$
Here $C$ is a fixed character. A summand has top exponent $LD+w$, where $L=h+\sum a$ and $w=\deg C+ht'+\sum(b-1)$. Take $H=\max L$ and $c=\max w$. All $H-L,c-w$ are even. Multiply the sum by $z^{-HD-c}$, put $q=z^{-2}$, and multiply by $1-q$. The coefficient of $q^\ell$ for $2\ell\le HD+c$ is now the multiplicity of $U_{HD+c-2\ell}$. From the Gaussian factorial formula we get
$$
                  \frac{\sum_{r=0}^H q^{rD} A_r(q)}
                             {\prod_{h=2}^H(1-q^h)}.                       \tag{5}
$$
In fact a summand starts at $q^{((H-L)D+c-w)/2}$. Use the numerator factors $1-q^{D+t'+j}$, $1\le j\le h$, and $1-q^{aD+b}$. To complete the Gaussian denominator to length $H$, take the extra factors $1-q^j$, $h<j\le H$, replacing one such factor per bracket by $1+\cdots+q^{j-1}$. This describes `normalized`. At $D=3,63$ we also verify (5) directly by independent expansion of the original products.

**The coefficient functions.** Write $f_r(u)$ for the coefficient of $q^u$ of $A_r(q)$ divided by the denominator of (5), zero at negative indices. Let $T=\operatorname{lcm}(2,\ldots,H)$, $d=H-2$, $B=64$, and
$$
                   R(q)=A_r(q)\prod_{h=2}^H
                           (1+q^h+\cdots+q^{T-h}).
$$
The new denominator is $(1-q^T)^{d+1}$. The script checks $\deg R<B+(d+1)T$. Thus for all $u\ge B$,
$$
       d!\,T^d f_r(u)=
             \sum_{a\equiv u\bmod T} R_a \prod_{j=1}^d(u-a+jT).             \tag{6}
$$
Indeed the terms with $a>u$ have a zero factor. For each residue of $u$, expand this polynomial in powers of $u$. Taking the minimum in each power over the residues gives an integer polynomial lower bound for the scaled coefficient. For $0\le u<B$ use direct series division, keeping the same positive scale.

**The ranges.** For $D<B$ the script uses direct multiplication. Take $D\ge B$ and write $\ell=kD+u$, $0\le u<D$. Since $B>c\ge0$ we have $0\le k\le\lfloor H/2\rfloor$. The multiplicity in question is
$$
                         \sum_{r=0}^k f_r((k-r)D+u).
$$
* At $u<B$ use the exact last term. Put $D=B+X$, except at $2k=H-1$ where $D=\max(B,2u-c)+X$. At $2k=H$ only $2u\le c$ is needed.
* At $u\ge B$ put $u=B+X$. The case $2k=H$ is impossible. At $2k=H-1$ set $D=2u-c+Y$, and otherwise set $D=u+1+Y$.

These substitutions include every required pair with nonnegative $X,Y$. In each range substitute the indicated affine arguments in the lower bounds (6), retaining the exact terms as specified. The script verifies that every coefficient of the resulting sum in $X,Y$ is nonnegative. This proves (2) and (3).
