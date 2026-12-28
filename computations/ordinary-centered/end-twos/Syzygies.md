# A comparison for relations over the binary line

Work over the complex numbers. We use binary special linear characters
$$
  U_j=\operatorname{Sym}^j\mathbb C^2,\qquad
  [j]=(z^j-z^{-j})/(z-z^{-1}),\qquad
  G(S,p)=\operatorname{Sym}^p U_S,\qquad E_i^M=G(i,M-i).
$$
Here $[j]=U_{j-1}$ for $j>0$, the bracket is signed for all integers, and a negative argument of $G$ gives zero. Removing a staircase identifies $E_i^M$ with the character of $\bigwedge^i U_{M-1}$. Use $\mu_j$ for the multiplicity of $U_j$ and $F\succeq0$ for a genuine character.

## 1. A Koszul sum

Let $B,n,p$ be positive integers, $S=n+B-1$, $1\le k\le n$, and let $K$ be any integer. Set
$$
 \begin{gathered}
   C_l=\bigwedge^l U_{n-1}\otimes\operatorname{Sym}^{p+k-l} U_S,\\
   R(K)=[\max(0,K)]C_k+
     \sum_{l=k+1}^n (-1)^{l-k}[K-(l-k)B]\,C_l .                         \tag{1}
 \end{gathered}
$$
Zero or impossible exterior degrees use the usual convention, in particular $\bigwedge^0=1$.

**Lemma 1.** The character $R(K)$ is genuine. If $|K|\ge2$, then
$$
                        \mu_2 R(K)\ \ge\ \mu_0 R(K).                     \tag{2}
$$
Equivalently $(U_2-U_0)R(K)\succeq0$. For $|K|=1$ and $S\ge2$ we have
$$
                        \mu_2 R(K)+\mu_4 R(K)\ \ge\ \mu_0 R(K).          \tag{2a}
$$

**Proof of genuineness.** On a projective line of linear forms $x$, take the Koszul differential $d_{x^B}$ induced by multiplication $U_{n-1}\to U_S$ by $x^B$. More generally for $r\in U_B$, $d_r$ removes a wedge entry $v$ and multiplies the symmetric factor by $rv$, with the usual alternating signs. The differentials anticommute. At every $r\ne0$ this complex is exact at all positive exterior indices, since the $n$ linear forms are independent. The ranks are constant, as one can also see by extending the $n$ forms to a basis.

Write $\mathcal A$ for the kernel subbundle in $C_k\mathcal O$ at $r=x^B$ and $\mathcal F$ for its quotient. Thus
$$
 0\to\mathcal A\to C_k\mathcal O\to\mathcal F\to0,\qquad
 \cdots\to C_{k+2}\mathcal O(-2B)\to C_{k+1}\mathcal O(-B)
                      \to\mathcal A\to0.                                  \tag{3}
$$
These are equivariant sequences. The second resolves $\mathcal A$ by exactness on the fibers. Use $\chi(\mathcal O(j))=[j+1]$ and twist by $K-1$. For $K\ge0$ the sum (1) is $\chi(\mathcal F(K-1))$, and for $K\le0$ it is $-\chi(\mathcal A(K-1))$. Since $\mathcal F$ is generated and $\mathcal A$ is a subbundle of a trivial bundle this gives
$$
  R(K)=
    \begin{cases}
       H^0(\mathcal F(K-1)) & K\ge0,\\
       H^1(\mathcal A(K-1)) & K\le0 .
    \end{cases}                                                            \tag{4}
$$
Both descriptions hold at zero.

Use the splitting theorem on the line and the equivariant filtration by decreasing line degrees. For example, the terms of largest line degree form a canonical subbundle by evaluation after undoing that degree. Repeating on the quotient gives pieces $L_j\otimes\mathcal O(j)$ for $\mathcal F$ and $H_j\otimes\mathcal O(-j)$ for $\mathcal A$, all $j\ge0$, with genuine multiplicity spaces. Then for $K\ge1$ the character in (4) is $\sum_j L_j U_{K-1+j}$ and for $K\le-1$ it is $\sum_j H_j U_{-K-1+j}$. Thus (2) already holds for $|K|\ge2$ since $(U_2-U_0)U_a\succeq0$ for $a\ge1$.

## 2. The two boundary values

Put $E=C_k$ and define
$$
  H=\bigcap_{r\in U_B}\ker(d_r:E\to C_{k-1}),\qquad
  L^*=\bigcap_{r\in U_B}\ker(d_r^*:E^*\to C_{k+1}^*).
$$
These are $H_0,L_0^*$ respectively. Indeed pure powers span $U_B$, and the constant sections of $\mathcal A$ and of $\mathcal F^*$ are exactly these intersections. From (3) and its dual we have inclusions
$$
              E/H\ \subseteq R(1),\qquad E^*/L^*\ \subseteq R(-1)^*           \tag{5}
$$
using Serre duality. We will show
$$
         \mu_0 H\le\mu_4(E^*/L^*),\qquad
         \mu_0 L^*\le\mu_4(E/H).                                            \tag{6}
$$
In either sign the terms $j\ge1$ in the splitting formula satisfy (2) on their own. For $j=0$ use (5)–(6) to cover the trivial multiplicity by the full multiplicity at four, unused in the comparison for $j\ge1$. This proves (2a).

### A pencil of differentials

Take independent $r,t\in U_B$. Then
$$
                  \ker d_r\cap\ker d_t\ \text{ in } E
                       = d_r d_t C_{k+2}.                                  \tag{7}
$$
For a proof, on a new projective line $[X:Y]$ use the pencil $D=X d_r+Y d_t$. It is exact in positive exterior degrees on every fiber. Let $\mathcal K$ be its kernel in $E\mathcal O$. Resolving that kernel gives
$$
        \cdots\to C_{k+2}\mathcal O(-2)\to C_{k+1}\mathcal O(-1)
                               \to\mathcal K\to0 .
$$
There is a surjection $H^1(C_{k+2}\mathcal O(-2))\to H^0(\mathcal K)$. Indeed map first to $H^1$ of the image sheaf, using vanishing of $H^2$ on the line, then invert the connecting isomorphism given by acyclicity of the middle term. On a Čech representative $u/(XY)$ this gives, up to sign, $d_r d_t u$. The first differential gives $d_r u/Y+d_t u/X$, which splits on the two affine opens, and applying $D$ to $d_t u/X$ gives $d_r d_t u$. The common kernel consists of the constant sections of $\mathcal K$, proving (7).

### Separate actions

Act on the symmetric factor alone by $A\in\mathfrak{sl}(U_S)$ as a derivation at every exterior degree. Its commutator with $d_r$ is a Koszul contraction for the linear map $v\mapsto A(rv)$, so it anticommutes with every $d_t$. In particular
$$
  A d_r d_t=d_r d_t A-d_t[A,d_r]+d_r[A,d_t].
$$
Every term has image in the annihilator of $L^*$. By (7) this gives
$$
                          A H\subseteq (L^*)^\perp,\qquad
                          A^\vee L^*\subseteq H^\perp,                       \tag{8}
$$
where $A^\vee$ is the contragredient action.

For $S\ge2$ the summand $U_4$ generates $\mathfrak{sl}(U_S)$ as a Lie algebra. Indeed this Lie algebra is $U_2+U_4+\cdots+U_{2S}$ and the algebra generated by $U_4$ is stable under the binary group. The bracket of $U_4$ with itself has nonzero projection to $U_2$ since
$\operatorname{tr}([A,B]C)=\operatorname{tr}(A[B,C])$ with $C\in U_2$, the binary action is nontrivial on $U_4$ and the trace form restricts nondegenerately to each summand by multiplicity one. For binary raising and weight operators $e,h$ with $[h,e]=2e$, the element $e^2$ is highest in $U_4$, and $he+eh$ lies in that same summand by lowering. Its bracket with $e^j$ is $4j e^{j+1}$, giving all remaining highest vectors.

Now (8) associates to every binary invariant vector in $H$ a map $U_4\to (L^*)^\perp$, and likewise to each invariant in $L^*$ a map $U_4\to H^\perp$. Both associations are injective. A vector in the kernel would be killed by all of $\mathfrak{sl}(U_S)$ on the symmetric factor, impossible for a nonzero vector since $p>0$ and the symmetric power of the standard representation and its dual have no invariants. Binary self-duality proves (6) and completes Lemma 1. $\square$

## 3. A layer comparison

Let $M\ge5$, $1\le i<M$, $0\le x<y$, and set
$$
  D=x+y,\qquad T_i=G(x+i,y-i)-G(y+i,x-i),\qquad V=E_i^M T_i .
$$

**Lemma 2.** At all positive output weights $V$ has nonnegative multiplicities. If $\mu_0 V<0$, then $i$ and $M$ are both odd and
$$
                   \mu_2 V\ge-\mu_0 V,\qquad \mu_4 V\ge-\mu_0 V.             \tag{9}
$$
The second inequality has just one exception, namely $M=5$, $i=1$, $(x,y)=(5,6)$.

**Proof.** There is nothing to check at $i>x$. At even $D$ use symplectic exterior transfer on $U_{D-1}$ with the two exterior indices $x-i$ and $x+i$ whose sum is at most $D$. At odd $D$ and $i=x$ the factor $G(2i,y-x)$ contains $U_{2i}$, by multiplying the linear terms in $\operatorname{Sym}(U_{2i})$ by a power of the quadratic invariant. We have $E_i^M U_{2i}\succeq E_i^M$ by the [last multiplication argument](../exterior-drops/Proof.md#4-applying-the-classification). Indeed $E_i^M=G(i,M-i)$ is generated by multiplying $G(i,M-i-1)$ by $U_i$, with all highest products independent. Thus $V\succeq0$ here.

Suppose $D=2h-1$ and $i<x$. In the [classification of exterior differences](../exterior-drops/Proof.md#3-the-exterior-differences) the factor $T_i$ is $B_J-B_{x-i}$ with $J=\min(x+i,y-i)$. For $i>1$ the positive output claim and the restriction on $i$ follow from [Section 4 there](../exterior-drops/Proof.md#4-applying-the-classification), using the same last multiplication on $G(i,M-i)$. More explicitly, the coupled highest product $U_{s+i}$ is present for every copy of $U_s$ in $G(i,M-i-1)$, and the possible other constituents are a subset of
$$
                   U_{s+i-2j}\qquad (1\le j\le\min(i,s)).                    \tag{10}
$$
All cases with a possible remaining scalar in the [finite list](../exterior-drops/layers.txt) have $i$ odd. At $h\ge23$ only $y=x+1$, $i=x-1$ with $x$ even remains for $i>1$. For odd $i$ a scalar requires $M$ odd by parity.

At $h\ge23$ write $Q_R=U_{R-2}+U_{R+2}-U_R$. At $i=1$ the only non-genuine options for $T_i$ are a genuine remainder plus $Q_R$ at $R=h(h-1)-2$ or at $R=2$. Tensor with $U_{M-1}$ to get the positive output claim. A loss at zero can only occur at $R=M-1>2$, in which case $U_RQ_R$ has multiplicity one at both two and four. At $i>1$ the possible scalar case has $T_i\succeq Q_{2x}$ with $2x>4$. For $R>4$ one has
$$
             (U_0+U_2)Q_R\succeq0,\qquad (U_0+U_4)Q_R\succeq0.
$$
Indeed for $e=2,4$ the product $U_e Q_R$ is genuine by Clebsch–Gordan and has at least one $U_R$. Taking the trivial multiplicity after multiplying by $E_i^M$ gives (9).

For $2\le h\le22$ the [finite calculation](layers.py) verifies the remaining assertions. At $i=1$ it multiplies by $U_e$ starting at $e=4$ up to one less than the highest weight of $T_i$. Higher $e$ give genuine products since $T_i$ has nonnegative weights, by the weight subtraction formula in Section 4 of the exterior proof. The program also checks $[2]T_i\succeq0$ for all $i<x$, which gives the first inequality in (9) since $[2]^2=U_0+U_2$. For the second it forms the coefficients $c_t=\mu_t((U_0+U_4)T_i)$. For $i=1$ take $c_{M-1}$ and for $i>1$ use (10) to test
$$
                   c_{s+i}+\sum_{j=1}^{\min(i,s)}\min(0,c_{s+i-2j})\ge0 .
$$
The test runs through $s=i+4+\deg T_i$, after which all entries are zero. See [output](layers.txt). $\square$

## 4. The signed relation sum

Let $v,w\ge1$, $M=v+w+2$ and $2\le J\le v$. Put
$$
  s=M+J,\quad \rho=w+1+J,\quad k=M-\rho=v+1-J,\quad K=\rho J-2M .
$$
For any $s\le a<b$ write $x=a-s$, $y=b-s$, $D=x+y$ and
$$
           D_h(s)=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$

**Theorem 3.** For all these parameters
$$
  [\max(0,K)] E_\rho^M D_\rho(s)+
    \sum_{h=0}^{\rho-1}(-1)^{\rho-h}
           [h(J+1)-2M-\rho] E_h^M D_h(s)\ \succeq\ 0 .                     \tag{11}
$$

**Proof.** Use the [common-root identity](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference)
$$
  D_h(s)=\sum_{i=1}^{\min(h,y)} E_i^h G(s-i,D+h)T_i,\qquad
                         E_h^M E_i^h=E_i^M E_{h-i}^{M-i}.
$$
In each term of index $i$ put $l=M-h$. Then $E_{h-i}^{M-i}=E_l^{M-i}$ and $h(J+1)-2M-\rho=K-(l-k)(J+1)$. The entire left side of (11) is
$$
         \sum_{i=1}^{\min(\rho,y)} E_i^M T_i R_i(K),                           \tag{12}
$$
where $R_i(K)$ is precisely (1) with
$$
               B=J+1,\qquad n=M-i,\qquad S=s-i,\qquad p=D+\rho .
$$
Indeed $p+k-l=D+h$. Also $n\ge k\ge1$ and $S\ge2$.

By Lemmas 1 and 2 only a loss in the scalar of $V=E_i^M T_i$ needs attention. Such a loss requires odd $i,M$, and the only possible negative output of $V R_i(K)$ is still the scalar since $V$ has at least the corresponding multiplicity at two. At even gap no loss was possible. At odd gap the common parity of the two products in $D_h(s)$ is $ab-s^2+s h\equiv s+s h\bmod2$. This holds term by term in the common-root expansion, since $T_i$ has even parity and $i(h-i)+(s-i)(D+h)\equiv s+s h\bmod2$. Thus the parity at index $h$ of (11) is
$$
      h(J+1)-2M-\rho-1+h(M-h)+s+s h\equiv \rho+1+s\equiv v\pmod2 .
$$

Consequently we need only $v$ even, whence $w$ odd. If $J$ is odd then $J\rho$ is odd, and if $J$ is even then $4$ divides $J\rho$. Since $M$ is odd, $K=0$ is impossible. If $|K|\ge2$ use (2) and the first inequality of (9). If $|K|=1$ use (2a) and both inequalities. Indeed the exception $M=5$ requires $v=2$, $w=1$, $J=2$, giving $K=-2$. This proves (11). $\square$
