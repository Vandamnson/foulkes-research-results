# A spinor transfer for all exterior indices

Research draft, 28 December 2026. We work over the complex numbers. Independent review and formal verification are pending.

## 1. The comparison and the extra factor

Write $U_i=\operatorname{Sym}^i\mathbb C^2$, $[j]=U_{j-1}$ for $j>0$, and $G(i,j)=\operatorname{Sym}^j U_i$, taken to be zero for $j<0$. Use binary special linear characters with torus variable $z$. Products denote tensor products. Write $X\succeq Y$ when the irreducible multiplicities in $X-Y$ are nonnegative. Put
$$
     S_h(z)=\prod_{i=1}^h(z^i+z^{-i}),\qquad
     M_D=\begin{cases}1 & D\text{ even},\\ S_{(D-1)/2}&D\text{ odd}.\end{cases}
$$
Here $S_0=1$. In particular $S_1=U_1$, $S_2=U_3$ and $S_3=U_6+1$.

Fix integers $s\ge1$, $0\le x<y$, and set
$$
        a=s+x,\quad b=s+y,\quad d=y-x,\quad D=x+y,\quad
        R=\operatorname{Sym}(U_s^*).
$$
For an integer $t$ put
$$
               D_{s,t}=G(a,y)G(s,x+t)-G(b,x)G(s,y+t).                       \tag{1}
$$

**Theorem 1.** For all $x,y$ as above,
$$
   M_D D_{s,t}\succeq0\quad(t\ge0),\qquad
   M_D D_{s,t}\preceq0\quad(t\le0).
$$
The comparison extends to an equivariant graded $R$-module $N$ with $R_j N_s=N_{s+j}$ for every $j\ge0$. Namely
$$
            M_D\big(G(a,y)N_a-G(b,x)N_b\big)\succeq0.                         \tag{2}
$$
All graded pieces under consideration are finite dimensional.

The even case is the [symplectic transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). For odd $D$ a single operator of degree one realizes the tests at all indices $x$ for fixed $D$ and $s$. We use [Slupinski's action on spinor valued forms](https://www.numdam.org/article/ASENS_1996_4_29_1_23_0.pdf#page=3) and the polynomial interpolation from the even case. Sections 2 and 3 give the construction and proof.

Section 5 applies (2) to the **ordinary** characteristic-zero Foulkes multiplicities. The result at arbitrary gap is an explicit family of nonnegative weighted sums of differences. It includes all tails with parts at most two, all tails of threes followed by at least two smaller parts, and some wider tails. There is no asymptotic threshold. The factor in (2) cannot in general be cancelled, even for the signed free comparisons in (1). The unrestricted conjecture remains open here.

## 2. A commuting action

Suppose $D=2h+1$. Take $V=U_{2h}^*$ with its invariant nondegenerate symmetric pairing $(\, ,\, )$, induced from the determinant pairing in dimension two. Choose paired weight vectors $v_i,v_{-i}$ of weights $2i,-2i$ with pairing one for $1\le i\le h$, and a vector $v_0$ of norm one at weight zero. Let
$$
       S=\bigwedge\langle v_1,\ldots,v_h\rangle .
$$
On this space take $\gamma(v_i)$ to be exterior multiplication by $v_i$ for $i>0$, $\gamma(v_{-i})$ twice the corresponding coordinate contraction, and $\gamma(v_0)$ the parity operator. These satisfy
$$
             \gamma(u)\gamma(v)+\gamma(v)\gamma(u)=2(u,v)\,1.
$$
To see the equivariance explicitly, lift $u(v,-)-v(u,-)\in\mathfrak{so}(V)$ to $[\gamma(u),\gamma(v)]/4$. Its commutator with $\gamma(w)$ is $\gamma(u(v,w)-v(u,w))$. This defines a Lie action since any discrepancy in the Lie brackets centralizes all the multiplications and contractions, hence is scalar, and has trace zero. Indeed a commuting operator preserves the vacuum line and is determined there. Restrict to the binary Lie algebra and integrate to $\mathrm{SL}_2$. The weight on the wedge indexed by $I$ is
$$
                  -\sum_{i=1}^h i+2\sum_{i\in I}i .
$$
This follows from the commutators and trace zero. Thus $S$ has character $S_h$.

With $e_i$ any orthonormal basis of $V$, on $\bigwedge V\otimes S$ use
$$
      E=\sum_i\iota_{(e_i,-)}\otimes\gamma(e_i),\qquad
      F'=\sum_i e_i\wedge\,\otimes\gamma(e_i).
$$
Both operators commute with the binary action. In $[E,F']$ the off-diagonal terms cancel since the two anticommutations give a plus sign. The $i$th diagonal term is $1-2e_i\wedge\iota_{(e_i,-)}$. Hence on exterior degree $k$ the commutator is $D-2k$. These are the relations of a second $\mathfrak{sl}_2$, and
$$
             E^{y-x}:\bigwedge^y V\otimes S
                       \longrightarrow\bigwedge^x V\otimes S                  \tag{3}
$$
is an isomorphism by the strings of that action. This also proves that
$S_h(G(k,D-k)-G(k-1,D-k+1))$ is genuine for $1\le k\le h$, by surjectivity of $E$ there.

## 3. The linear operator on binary forms

Let $W=U_{s+D-1}^*$. Given $F\in U_s$ let $\pi_F:W\to V$ be transposed multiplication by $F$. Define a matrix $A$ with entries linear in $F$ by
$$
  A(F)(w_1\wedge\cdots\wedge w_k\otimes\psi)=
  \sum_{i=1}^k(-1)^{i-1}
     w_1\wedge\cdots\widehat{w_i}\cdots\wedge w_k
             \otimes\gamma(\pi_F w_i)\psi .
$$
It is equivariant and decreases exterior degree by one. On the sum over $0\le k\le D$ the maps
$$
  J_k:\bigwedge^k W\otimes R_{D-k}\longrightarrow
                \bigwedge^k V\otimes R_D,\qquad f(F)\longmapsto
                                       (\bigwedge^k\pi_F)f(F)
$$
are isomorphisms. In fact, choose $s+D$ distinct points of the binary projective line with fixed representatives and use their evaluations as a basis of $W$. For each $s$-subset $T$ take a form $F_T$ with exactly these roots. The evaluations outside $T$ map to a basis of $V$ and the others to zero. Thus for each exterior index set $I$ of size $k$, a kernel coefficient vanishes on all $F_T$ disjoint from $I$. These evaluations form a basis of $R_{D-k}^*$ by counting and the interpolating products $\prod_{j\notin I\cup T} F(j)$. This gives injectivity, and the dimensions agree by the binomial formula.

With identity factors understood, $J_{k-1}A=E J_k$ on this sum. Thus it carries the whole commuting action by conjugation. In particular $A^d$ gives maps
$$
      \Phi_e:\bigwedge^y W\otimes S\otimes R_e
                 \longrightarrow \bigwedge^x W\otimes S\otimes R_{e+d}         \tag{4}
$$
that are invertible at $e=x$ by (3). For $0\le e<x$ a nonzero kernel element could be multiplied by a nonzero polynomial to give such an element at $x$. For $e>x$, multiplication by $R_{e-x}$ on the right proves surjectivity. For $e<0$ the source vanishes.

Binary Vandermonde division gives $\bigwedge^y W=G(a,y)$ and $\bigwedge^x W=G(b,x)$ as characters. Taking $e=x+t$ gives (1) with the asserted signs. Multiplying (4) at $e=x$ by $N_s$ on both sides proves surjectivity on the corresponding degrees of $N$ by the module hypothesis. This proves (2). When $D$ is even the same argument uses the power $d/2$ of contraction by the pulled-back alternating form on $V$, with trivial $S$, as in the cited even case. $\square$

## 4. One degree later

For $W'>H\ge r\ge1$ define
$$
        C(H,W',r)=G(W',H-r)G(r,W'-r-1)-G(H,W'-r)G(r,H-r-1).
$$
Thus $C(a,b,s)=-D_{s,-1}$, so Theorem 1 gives
$$
                   M_{a+b-2s} C(a,b,s)\succeq0 .                             \tag{5}
$$

**Lemma 2.** Suppose $N$ is generated by $N_s$ in degree $s$ and the image of a space $T$ in degree $s+1$. Then
$$
           M_D\big(G(a,y)N_a-G(b,x)N_b+T C(a,b,s)\big)\succeq0.               \tag{6}
$$
Here $T$ may be an upper bound in character order for the necessary extra generators.

**Proof.** The submodule generated by $N_s$ satisfies (2). The quotient is an image of $T\otimes R(-s-1)$, whose difference in (2) is $-M_D T C(a,b,s)$. The kernel is a submodule of this free module, so the map (4) on it at $e=x-1$ is injective, with zero source at $x=0$. Its difference in (2) is nonpositive. Subtracting the kernel gives (6). An enlargement of $T$ is allowed by (5). $\square$

There is an exact match to this cost in the next site count. For $s\ge2$ one has
$$
                  D_{s,1}=C(a,b,s-1)+C(a,b,s).                               \tag{7}
$$
For example, divide by $G(a,y)G(s,x)=G(b,x)G(s,y)$. The left side becomes
$[a+1]/[x+1]-[b+1]/[y+1]=[s][d]/([x+1][y+1])$.
The last term on the right becomes $[s][d]/([a][b])$. The other term follows by cancelling the Gaussian factorials and using
$[a][b]-[x+1][y+1]=[s-1][s+x+y+1]$.
Consequently a free copy of $T$ starting one degree early at the next site count can pay the extra term in (6) if both comparisons have a common multiplier. Character inclusion at just one degree does not imply such freeness.

## 5. Ordinary multiplicities

Let $b>a\ge1$ and $\nu$ be a nonempty partition, with $m=\ell(\nu)$, $p=|\nu|$, $q=\nu_1$ and $L=m+2$. Set
$$
    K_{n,c}=\sum_{\substack{A+B=nc-p\\A\ge B\ge q}}
                    [s_{(A,B,\nu)}]h_n[h_c]\, U_{A-B},\qquad
    \Delta=K_{b,a}-K_{a,b}.
$$
When $a<L$ the source vanishes, so suppose $a\ge L$.

**Theorem 3.** Suppose either of the following holds.

1. $q=2$.
2. $q\ge3$, $q\le L-1$, and
   $$
           q+\sum_i(\nu_i-2)_+\le L-1
               \quad\text{or}\quad p+q+\binom q2<3(L-1).
   $$
   Use the list in [the exact correction, (4)](../third-width-transfer/Proof.md#2-the-criterion). Require either at most one pair or $a<\ell(\rho)+1+r$ for every pair. Here $\nu_{m+1}=0$, the pairs are $1\le t\le m$, $\nu_{t+1}\le h<\nu_t$, and we retain them when
   $$
          \rho=(\nu_1-1,\ldots,\nu_t-1,h,\nu_{t+1},\ldots,\nu_m),\qquad
          |\rho|\ge 2\ell(\rho)+\#\{i:\rho_i=1\}.
   $$
   Ignore zero parts and take $r=t+1$.

Then $J\Delta\succeq0$ with $J$ specified below. In particular the second case covers all $\nu=(3^v,2^w,1^f)$ with $v\ge1$, $w+f\ge2$. Indeed the first generation inequality becomes $3+v\le v+w+f+1$. The only retained pairs are $(v,2)$ if $f=0$ and $(m,0)$ if $w=0$, by substitution at each drop.

**The factor.** Make a list of dimensions $D$ by these rules.

* Include $a+b-2s$ for $L\le s\le\min(p,a)$.
* At $q=2$ with $p\le a$ include $a+b-2p$.
* In case 2 with exactly one pair, if the strict inequality on $a$ does not hold for it, include $H+W'-2r$ for each term with $e_M>0$ in (9) below.

If there are no odd dimensions, put $J=1$. Otherwise let $u,v'$ be the smallest and largest indices $(D-1)/2$ among the odd dimensions and put
$$
            J=[k]S_{v'},\qquad
            k=\max\left(1,\binom{v'+1}2-\binom{u+1}2\right).                 \tag{8}
$$
This is a genuine multiple of each $M_D$ on the list. For an odd dimension the quotient is $[k]$ times a product of factors $z^i+z^{-i}$ whose indices sum to at most $k$. Grouping the expanded weights into opposite pairs suffices, since
$[k]\,(z^j+z^{-j})=[k+j]+[k-j]$ for $1\le j\le k$, with $[0]=0$. For even dimensions genuineness of $J$ follows from Section 2. If desired, $u=0$ and $v'=\lfloor(a+b-1)/2\rfloor$ give a common choice for all these tails. The individual list often yields much smaller factors.

**Proof.** Use the projection $P_{s,c}$ of the transverse highest and shear-invariant space onto monomials with positive transverse degree at each of $s$ sites. Write
$$
                  Y_{n,c}=\sum_{s=L}^{\min(n,p)}G(c,n-s)P_{s,c}.
$$
By [generation in width two](../even-gap-transfer/Proof.md#4-the-modules-obtained-by-keeping-occupied-sites) and [the incidence criterion in larger width](../third-width-transfer/Proof.md#3-the-part-generated-by-occupied-sites), $R_jP_{s,s}=P_{s,s+j}$ for every $j\ge0$. These arguments use no parity assumption on $b-a$. Theorem 1 therefore compares the terms in $JY_{b,a}$ and $JY_{a,b}$ separately for $s\le a$. The terms with $s>a$ occur only on the target.

For $q=2$ write $\nu=(2^l,1^{m-l})$. By [the single hook decomposition](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area) the difference beyond $Y_{b,a}-Y_{a,b}$ is $[m-l+1]C(a,b,p)$ for $p\le a$, and zero for $p>a$. Thus (5) suffices.

For case 2 with the strict inequality for all pairs, [the Koszul calculation](../third-width-transfer/Proof.md#51-which-part-of-the-koszul-resolution-contributes) gives $K_{a,b}=Y_{a,b}$ and $K_{b,a}\succeq Y_{b,a}$. Otherwise we have only one pair, and by [the exact formula (13)](../third-width-transfer/Proof.md#5-the-exact-formula) the remaining difference is
$$
  \begin{aligned}
        \Delta-(Y_{b,a}-Y_{a,b})
         &=\sum_{M=1}^b e_M \sum_{H=\max(a-M+1,r)}^{\min(a,b-M)}
                            [E]\, C(H,W',r),\\
       W'&=a+b-M+1-H,\qquad E=ab-p-2(h-t)+1-HW'.                             \tag{9}
  \end{aligned}
$$
The nonnegative $e_M$ are the successive increments of
$\dim (\mathbf S_\rho E_M)^{\mathfrak S_M}$, with $E_M$ the sum-zero representation and initial value zero at $M=0$. Only terms with $e_M>0$ are used, where $W'>H\ge r$ and $E\ge1$. Apply (5) to each with the indicated dimension. This proves the theorem. $\square$

For clarity, if $J=\sum c_i U_i$ and $\Delta=\sum\delta_j U_j$, the conclusion at every $k'\ge0$ is the ordinary multiplicity inequality
$$
             \sum_i c_i\!\!
             \sum_{\substack{|i-k'|\le j\le i+k'\\j\equiv i+k'\pmod2}}
                          \delta_j\ \ge0 .
$$
This is the Clebsch–Gordan rule. Also $\Delta(z)\ge0$ at every positive real $z$ by dividing numerical values. In particular taking $z=1$ weights each difference by $A-B+1$.

## 6. Why the unweighted problem remains

For $a=4$, $b=7$, $s=3$ one has $D=5$ and $M_D=U_3$. The hook $C(4,7,3)$ has one negative trivial multiplicity, yet $U_3 C(4,7,3)$ is genuine. The ordinary comparison has additional structure here, as illustrated by [the single-two recurrence](../hook-recurrence/Proof.md). Thus cancellation in the character ring loses the sign information required to pass from Theorem 3 to individual differences. Direct transfers with smaller factors are possible for some indices, as in [odd contractions](../odd-contractions/Proof.md).
