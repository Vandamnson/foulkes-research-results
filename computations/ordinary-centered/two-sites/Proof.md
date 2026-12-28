# A single remaining site for threes followed by twos

Research draft, 28 December 2026. Work over the complex numbers in characteristic zero. The argument uses finite exact calculations. Independent review and formal verification are pending.

## 1. The ordinary comparison

Take $1\le a\le b$ and
$$
 \lambda=(A,B,3^v,2^w)\vdash ab,\qquad A\ge B\ge3,\quad v\ge1,\quad w\ge2,\qquad M=v+w+2 .
$$
We consider
$$
                 [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].              \tag{1}
$$

**Theorem 1.** The comparison (1) holds if $a\le M$, or $b-a$ is even, or
$$
             a-M\le w-3\qquad\text{and}\qquad (b\ne a+1\ \text{or}\ A>B).
$$
In particular the third criterion applies at every gap when $v$ is odd and $a-M\le w-3$.

At arbitrary $b>a\ge M+1$ with odd gap we give a sufficient condition using just the first site count. Use binary special linear characters
$$
  U_j=\operatorname{Sym}^j\mathbb C^2,\quad [j+1]=U_j,\quad
  G(n,p)=\operatorname{Sym}^p U_n,\qquad E_j^N=G(j,N-j)=\bigwedge^j U_{N-1}.
$$
Take $G=0$ for a negative argument unless explicitly using an Euler characteristic. Use $[j]=(z^j-z^{-j})/(z-z^{-1})$ also for nonpositive $j$. Write $\mu_i$ for the multiplicity of $U_i$ and $V\succeq W$ for nonnegativity of all multiplicities of $V-W$. We call such a difference genuine.

For $0\le x<y$ set
$$
 D_h(n;x,y)=G(n+x,y)G(n,x+h)-G(n+y,x)G(n,y+h).
$$
For this section only, put $X=a-M,\ Y=b-M$. The single sufficient test is
$$
          R_0=\sum_{j=0}^w(-1)^{w-j}[w+1-j] E_j^M D_{j-2}(M;X,Y)
                                \ \succeq\ 0.                                  \tag{2}
$$
One can also use the test just at the desired output $U_{A-B}$. The unrestricted conjecture remains open here.

**Reduction.** Use [Theorem 2 of the two-site calculation](../end-twos/Proof.md#1-results). At $b>a\ge M+1$ the ordinary difference, collected over all leading rows on $U_{A-B}$, is bounded below by $R_0+R_1$, where
$$
 \begin{split}
 R_1&=\sum_{h=-2}^w(-1)^{w-h}K_h D_h(M+1;X-1,Y-1),\\
 K_h&=[w+2] E_{h+2}^{M+2}-[2M+w+2-2h]E_h^M .
 \end{split}                                                                  \tag{3}
$$
We prove $R_1\succeq0$ at every odd gap in Sections 2–5. The cases $a\le M$ and even gap in Theorem 1 are [already covered](../end-twos/Proof.md#1-results). At $1\le X\le w-3$, expression (2) is the comparison for a torsion-free module over $\operatorname{Sym}(U_M)$ with a linear resolution starting in degree $M-w+2\le M-X-1$. Its construction is given below. Apply [Theorem 2 on exterior differences](../exterior-drops/Proof.md#2-binary-modules). Only the scalar at gap one is left out. At that gap $ab$ is even, so a scalar requires even $v$. This proves Theorem 1 given the assertion about (3).

### The modules for both expressions

For $k=w,w+1$ and $c=2,1$ respectively there is a torsion-free module with resolution
$$
  \text{position } k-j,\quad \text{shift } M-j+c,\quad
                 \text{coefficient } [k+1-j]E_j^M,\qquad 0\le j\le k .         \tag{4}
$$
Indeed let $l=M-k-1\ge1$. Use the graded module with components $U_{Mp+l-1}$ for $p\ge0$ and ordinary binary multiplication. It is finite by surjectivity of this multiplication. To compute Tor in internal degree $i$ use the Koszul complex of the evaluation $U_M\mathcal O\to\mathcal O(M)$ on the projective line with twists $Mp+l-1$ at module degree $p$. All terms have vanishing first cohomology. The only sheaf homology is at homological index $i$ and equals
$$
            E_i^M\mathcal O(l-1-i).
$$
This follows by splitting evaluation locally, with kernel $U_{M-1}\mathcal O(-1)$ by divisibility. Thus for $i<l$ the homology of sections is in index $i$, for $i=l$ it vanishes, and for $i>l$ it is $[i-l]E_i^M$ in index $i-1$. Take the $l$th syzygy, the image of the free term in position $l$, and increase all degrees by $c$. It is torsion-free as a submodule of a free module. Putting $i=M-j$ gives (4). The length is $k\le M$. For $k=w,c=2$ the character in degree $M+X$ is the sum in (2) with $G(M,X+j-2)$ in place of $D_{j-2}$, as required.

## 2. Shifting the second site

Now write
$$
             s=M+1,\quad x=a-s,\quad y=b-s,\quad D=x+y,\quad L=s+D.
$$
We claim
$$
              R_1=[L]\sum_{j=0}^{w+1}(-1)^{w+1-j}
                    [w+2-j] E_j^M D_{j-1}(M;x,y).                            \tag{5}
$$
Use
$$
 K_h=[w-h+1][M-h+1]E_{h+1}^M-[w-h][h+1]E_{h+2}^M .
$$
For $0\le h\le w$ this follows by dividing by $E_h^M$ and multiplying by $[h+1][h+2]$, using the Gaussian product formula and expanding the brackets. For $h=-2,-1$ it follows immediately with the signed bracket convention. Collect the two terms with index $j$. Since
$$
 [M-j+2]G(s,x+j-1)+[j-1]G(s,x+j-2)=[s+x]G(M,x+j-1),
$$
the claimed identity follows from $[s+x]G(s+x,y)=[L]G(M+x,y)$ and the same formulas with $x,y$ exchanged. The displayed recurrence reduces for $p=x+j-1\ge0$ to
$[M-j+2][s+p]+[j-1][p]=[s][s+x]$, and for $p=-1$ both sides of the recurrence vanish.

Assume $y-x$ odd. Put
$$
              T_i=E_{x+i}^D-E_{x-i}^D.
$$
By [the common-root identity (3) with its Euler extension](../common-roots/Binary.md#1-the-calculation-with-free-coefficients),
$$
 D_h(M;x,y)=\sum_{i=1}^{\min(M,y)}
           G(M-i,D+h)\,\overline G(i,h-i)\,T_i,\qquad h\ge-1,                 \tag{6}
$$
where $\overline G(i,h-i)=E_i^h$ for $h\ge0$, and $(-1)^i$ for $h=-1$. The $i=0$ terms cancel. At the left side the lowest possible degree $-1$ gives zero in both conventions.

For $i\le w$ in (6) the coefficient of $[L]T_i$ in (5) is a genuine character $V_i$. To see this use the module (4) with $k=w+1,c=1$, whose first shift is $g=M-w$. Pull its sheaf back by multiplication
$$
           \mathbb P^{M-i}\times\mathbb P^i\longrightarrow\mathbb P^M
$$
and twist by $(M+D,M-i)$. The map is finite flat by [the common coefficient calculation](../common-roots/Binary.md#2-the-common-coefficient-space). As $M-i\ge g$, each twist after subtracting a shift in position $j'$ is at least $-j'$. Thus positive cohomology at heights at least $j'$ vanishes, with all positive cohomology vanishing at position zero. The Euler sum gives the sections, exactly $V_i$ by (4) and (6).

At $i=1$ we further have $\mu_2 V_1\ge\mu_0 V_1$. Indeed push onto the last projective line first with twist $(M+D,g)$. The resulting sheaf is torsion-free and generated by its sections. For generation, in the pulled-back resolution all first twists are at least $-j'$ so positive direct images of index at least $j'$ vanish. Hence the degree-zero direct image is a quotient of the direct image in position zero, which is trivial. As in [the splitting calculation](../exterior-drops/Proof.md#4-applying-the-classification), filtering by maximal line degrees and restoring the remaining twist $w-1$ gives
$$
                        V_1=\sum_{j\ge0} W_j U_{w-1+j}
$$
with genuine $W_j$. This proves the inequality since $(U_2-U_0)U_e\succeq0$ for $e\ge1$ and $w\ge2$.

### Signs at the first $w$ indices

For $i=1$ use [Lemma 2 for the exterior product](../end-twos/Syzygies.md#3-a-layer-comparison) with exterior dimension $L$ and $E_1^L=[L]$. Here $L\ge7$. Any deficit of $[L]T_1$ occurs at zero and is compensated at two. Thus $V_1[L]T_1\succeq0$.

For $2\le i\le w$ we claim $[L]T_i\succeq0$. At $i>x$ this is immediate. At $i=x$, $G(2i,y-x)$ contains $U_{2i}$ by multiplication with powers of the quadratic invariant, and $[L]U_{2i}\succeq[L]$ since $L-1\ge i$. For $i<x$ and $D\ge45$ use [the exterior classification and Lemma 4](../exterior-drops/Proof.md#3-the-exterior-differences) with indices $\min(x+i,y-i)$ and $x-i$. Their difference is $\min(2i,y-x)$. At gap one the larger index is at most $(D-3)/2$. Any loss therefore belongs to a summand $U_{R-2}+U_{R+2}-U_R$ with $2\le R\le D-1$. Tensoring that summand by $U_{L-1}$ gives a genuine character by Clebsch–Gordan since $L-1>R$. At $D\le43$ the [exact test](exterior.py) checks nonnegative weights and the product at $D<L\le\deg T_i$. At larger $L$ all multiplicities are weights or zero. In detail if the weight coefficients of $T_i$ in descending steps of two are $f_j$, the multiplicities are $f_j-f_{j-L}$ up to the midpoint of the product, with out-of-range indices zero.

Only $j=0$ survives at $i>w$ in (5)–(6). Hence the entire remaining sum is $[w+2][L]H_w(M;x,y)$, where
$$
 H_t(M;x,y)=\sum_{i=t+1}^{\min(M,y)}(-1)^{i-t-1}G(M-i,D-1)T_i .             \tag{7}
$$
We prove the required sign next.

## 3. A hook comparison

We allow $t\ge0$, $M\ge t+3$, $0\le x<y$ and odd $D=x+y$. Put
$$
 r=M-t-1,\qquad N=r+D,\qquad L=N+t+2=M+D+1 .
$$

**Theorem 2.** For the tail (7), $[L]H_t(M;x,y)\succeq0$.

Let
$$
 A_j=E_j^N G(r,D-j-1),\qquad 0\le j<D,\qquad A_j=0\quad(j<0).
$$
Then
$$
                    H_t=A_{y-t-1}-A_{x-t-1}.                                \tag{8}
$$
Indeed the two exterior terms in (7) can be written with indices $y-i,x-i$. Each endpoint with $j\ge0$ in (8) gives
$$
           \sum_{l=0}^r (-1)^l G(D-1,r-l) E_{j-l}^D .
$$
By exterior duality and the hook Pieri rule this is $\mathbf S_{(r+1,1^{D-j-1})} U_{D-1}$. Equivalently, the product $A_j$ satisfies
$A_j(r)+A_{j-1}(r-1)=G(D-1,r)E_j^D$ by the Gaussian product formula, with $A_j(0)=E_j^D$.

There is nothing to prove if $x\le t$. Otherwise put
$$
            b_0=x-t-1,\qquad a_0=\min(y-t-1,x+t-1).
$$
If $y-x>2t$ first subtract $A_{a_0}$ from the larger-index term in (8). With $m=r+1$, $P=x+t$, $Q=y-t$ one has
$$
            A_{Q-1}-A_{P-1}= C(m+P,m+Q,m),
$$
using [the sign theorem for hooks](../hook-classification/Proof.md#2-the-criterion-at-every-gap). This identity follows from $[Q][m+Q]-[P][m+P]=[Q-P][m+D]$ by clearing the Gaussian denominators. Its product with $[L]$ is genuine since $L>3$. It remains to prove
$$
                       [L] (A_{a_0}-A_{b_0})\succeq0.                         \tag{9}
$$

For a step $b_0<u\le a_0$ use local variables
$$
        v=D-u,\quad p=N-u=r+v,\quad S=u+\min(r,v).
$$
We have $v-u\ge3$ odd, by the definition of $a_0$. Two estimates will be used.

* **Lemma 3.** If $N\le150$ or $S\le30$, then $A_u-A_{u-1}$ is genuine at positive output weights and $\mu_0+\mu_2$ is nonnegative. In particular $[e] (A_u-A_{u-1})\succeq0$ at every $e\ge2$.
* **Lemma 4.** If $B\ge130$ and $15\le i\le B-15$, then
$$
              (z^h+z^{-h})E_i^B\succeq0\qquad(0\le h\le2B).
$$

Their proofs follow in Sections 4 and 5. We say a character allows shifts through $H$ when the assertion of Lemma 4 holds with that character at all $0\le h\le H$. This suffices for multiplication by any symmetric Laurent polynomial with nonnegative coefficients supported on $[-H,H]$, by pairing opposite exponents. Nonnegative rational multiplicities are allowed in intermediate sums.

### A step with unequal multipliers

Take $N>150$ and $S>30$. Let $\delta\ge0$ satisfy $\delta-1\le v-u$. For $\epsilon=\delta$ or $\epsilon=\delta\bmod2$ we claim
$$
                        [N+\epsilon]A_u\succeq[N+\delta]A_{u-1}.              \tag{10}
$$
Put $\alpha=-(\delta\bmod2)$, $X_0=E_u^N G(r,v)$ and $Y_0=E_{u-1}^N G(r,v-1)$. The Gaussian cancellations are
$$
 \begin{array}{ll}
  [p]A_u=[v]X_0, & [p+1]A_{u-1}=[u]X_0,\\
  [u]A_u=[p+1]Y_0, & [v]A_{u-1}=[p]Y_0.
 \end{array}
$$
Split the brackets of (10) at lengths $p$ and $p+1$ respectively, placing the first block at the lowest weights. Their difference is
$$
 \begin{aligned}
   &z^{-u-\epsilon}\big([v]-z^{1+\epsilon-\delta}[u]\big) X_0\\
   &\quad+z^p\big([u+\epsilon]-z^\alpha[u]\big) A_u\\
   &\quad+z^{p+1}\big(z^\alpha[v]-[u+\delta-1]\big) A_{u-1}
        +z^\alpha Y_0 .                                                       \tag{11}
 \end{aligned}
$$
Indeed $z^p[p+1]-z^{p+1}[p]=1$. Each bracket difference in parentheses has nonnegative Laurent coefficients. The first uses $|1+\epsilon-\delta|\le v-u$, the second uses $|\alpha|\le\epsilon$ and the third uses $u+\delta-1+|\alpha|\le v$. Parities match in each case.

Average (11) with its inversion $z\mapsto z^{-1}$. All shifts have magnitude at most $H=N+v-u=p+v$. For $u\ge16$ the factors $E_u^N,E_{u-1}^N$ allow those shifts by Lemma 4. For $u\le15$ we have $\min(r,v)\ge16$, hence $G(r,v)$ and $G(r,v-1)$ suffice by the same lemma since $p-1\ge135$ and $H\le2(p-1)$. This proves (10).

### Telescoping

For $t=0$ the two endpoints in (9) coincide. For $t\ge1$ start with $\delta=t+2$ and put
$$
                       u_*=\left\lfloor\frac{D-t-1}{2}\right\rfloor.
$$
The condition $\delta-1\le v-u$ holds up to $u_*$, including the first step $u=x-t$ since $D-2(x-t)=y-x+2t$. The value $S=\min(u+r,D)$ is nondecreasing. Thus if $N\le150$ or $S\le30$ through the last step, use Lemma 3 at each step.

Otherwise use Lemma 3 while $S\le30$ and (10) with equal multipliers thereafter, as long as $u\le u_*$. If $a_0\le u_*$ this suffices. If $a_0>u_*$, the step $u_*$ has $S>30$. Indeed $D>30$, and $u_*+r\le30$ would give $D-u_*\ge121$ and $u_*\le28$, incompatible with $u_*\ge(D-3)/4$ since $t\le(D-3)/2$. At that step use (10) with $\epsilon=\delta\bmod2$. Use the new common multiplier $[N+\epsilon]$ through $a_0$, since $\epsilon-1\le v-u$ there.

Finally $([N+t+2]-[N+\epsilon])A_{a_0}$ is genuine. The difference of brackets has nonnegative Laurent coefficients of radius at most $N+t+1$. For $a_0\ge16$ use Lemma 4 on $E_{a_0}^N$. For $a_0\le15$ the condition $a_0>u_*$ gives $D<4a_0-1$ by $t\le(D-3)/2$, so $N+t+1\le2(N-a_0-1)$. Apply Lemma 4 on $G(r,D-a_0-1)$ as before. This finishes (9) and the proof of Theorem 2 subject to the estimates.

## 4. The coefficient calculation for Lemma 3

In descending steps of two use $q=z^{-2}$ and $P_i=\prod_{j=1}^i(1-q^j)$. The weight polynomial of $A_u$ with its leading monomial removed is
$$
 F_0=\frac{P_N}{P_r P_u P_{v-1}(1-q^{r+v})}.
$$
Write $F_1$ for the same formula at $u-1,v+1$. The degree of $F_0$ is $d=u(r+v)+r(v-1)$. The two top weights differ by $2g=v-u+1$. The quantities to compare are therefore
$$
             f(k)=[q^k] (1-q)(F_0-q^g F_1),\qquad 0\le2k\le d.               \tag{12}
$$
At $2k=d$ require $f(k)+f(k-1)\ge0$ and at all other indices require $f(k)\ge0$. This proves the desired result since $[e]U_2\succeq[e]$ for $e\ge2$.

### The finite range

The [integer check](check.cpp) covers all $N\le150$ and $151\le N\le500$ with $S\le30$. It constructs the Gaussian of top parameter $N$ and lower index $\min(r,D)$, multiplies successively by the Gaussians of top parameter $D$ and lower indices $u$, and applies the ratio $(1-q^v)/(1-q^{r+v})$. The updates use series division through the midpoint and reflection. Each new polynomial is reciprocal of the degree supplied by the product formula.

The final coefficients compared are exact. The arithmetic uses $64k'$ bits, with $k'=2,4,5$ through $N=60,120,500$ respectively. For $N\le150$ both dimensions are at most $2^{2N}$. For larger $N$ with $S\le30$ both are at most $N^{30}$. Indeed when $r\le v$ bound the two binomial coefficients by $N^u N^r$, and when $r>v$ use $N^u N^{v-1}$ for $A_u$ and $N^{u-1}N^v$ for $A_{u-1}$. The program checks nonnegative weight differences before comparing consecutive differences. At the scalar index it compares instead with the coefficient two positions earlier. The [driver](check.py) checks the counts and recomputes samples directly from the two Gaussian products. See the [output](check.txt).

### One unbounded parameter

Let $N\ge501$, $S\le30$, $L_0=501-S$ and $L'=N-S\ge L_0$. Put $B=S-u$ and use two cases numbered 0 and 1. For $e=0,1$ write
$$
       F_e=\frac{\prod_{i\in I_e}(1-q^{L'+i})}{\prod_{a\in J_e}(1-q^a)} .
$$
Here is the list notation, with $\sqcup$ denoting multiset union and $[a,b]_{\mathbb Z}$ denoting all integers from $a$ through $b$.

* In case 0, $L'=v,B=r$, take
$$
 I_e=[e,S]_{\mathbb Z}\setminus\{B+e\},\qquad
 J_e=[1,B]_{\mathbb Z}\sqcup[1,u-e]_{\mathbb Z}.
$$
Then $d=nL'+\alpha$ with $n=S$ and $\alpha=B(u-1)$.
* In case 1, $L'=r,B=v$, take
$$
 I_e=[1,S]_{\mathbb Z}\setminus\{B+e\},\qquad
 J_e=[1,B+e-1]_{\mathbb Z}\sqcup[1,u-e]_{\mathbb Z}.
$$
Then $n=S-1$ and $\alpha=uB$.

In each case put $n_e=|I_e|=|J_e|$ and $h_e=\alpha-\sum I_e+\sum J_e$. Let $H_e(z)$ be the coefficient at $q^z$ of $(1-q)/\prod_{a\in J_e}(1-q^a)$, zero at negative arguments. Each subset of $I_e$ of size $i$ and sum $s'$ contributes to (12)
$$
 (-1)^{i+e} H_e\left(k-\frac{mL'+h_e}{2}-s'\right),
               \qquad m=2i+n-n_e.                                           \tag{13}
$$
The arguments are integral at the allowed values of $L'$.

For $k<L'$ only the two empty subsets need to be compared. The inequality $H_0(k)\ge H_1(k-g)$ follows by counting partitions with colors for the repeated parts, after canceling a common part of size one. In case 0 the available parts on the left include all those on the right plus one extra part of size $u$. In case 1 one part of size $v$ is replaced by a part of size $u$. If $u\ge2$, replace each use of the distinguished $v$ by a distinguished $u$ in case 1, and fill the remaining weight by ones in either case. This is injective since the number of replaced parts is recoverable. When $u=1$ the right has no ones. Fill the left by ones to account for the shift and any replaced parts of size $v$. The number replaced is again recoverable.

### Three small families

For $(\mathrm{case},u,B)=(0,1,2),(0,2,2),(1,1,4)$ the [calculation](rays.py) checks (12) including the modified scalar inequality by quasipolynomials. Each $H_e$ is polynomial of degree at most $n_e-2\le2$ on each nonnegative progression modulo $P=\operatorname{lcm}(J_0\sqcup J_1)$. Indeed after canceling a part of size one the poles have order at most $n_e-1$ and are $P$th roots of unity. The rational function is proper.

Write $L'=\ell+2Pa,\ k=k_0+Pi$ with $L_0\le\ell<L_0+2P$, $0\le k_0<P$, $a\ge0$. Use all admissible residues. The cuts in $i$ occur at the first integer where an argument in (13) is nonnegative, also for $k-1$, and at the first integers giving $2k\ge0,d,d+1$. They are affine with integral slopes in $a$. The program checks that their order at zero, sorting ties by slope, persists for all $a$. Between consecutive cuts $p+ma\le i<q+sa$ the required expression is a polynomial in $a,i$ of degree at most two.

For $p\le j<q$ substitute $i=j+ma$. For the rest substitute
$$
          a=1+x+y,\qquad i=q+ma+j+(s-m)x,\qquad 0\le j<s-m,\quad x,y\ge0 .
$$
These cover the strip by division with remainder. The program verifies nonnegativity of the constant and all forward differences through total order two at the origin after each substitution. This suffices by Newton expansion. The sampled values use direct series arithmetic. See [counts](rays.txt).

### The other bounded pairs

The [strip calculation](strips.py) uses the [partial fraction bounds](../hook-coefficients/Proof.md#2-finite-range-and-two-small-parameters) implemented in [narrow.py](../hook-coefficients/narrow.py). These give $|H_e(z)-P_e(z)|\le R_e(z)$ at $z\ge0$, with $P_e$ the polynomial from the pole at one and $R_e$ a polynomial with nonnegative coefficients bounding the other poles. Their degrees are at most $n_e-2$. The lists here have at least one part of size one as required.

Take strips starting at $2k=jL'$, with $j=2,3,\ldots,n-1$ in case 0 and $j=2,4,\ldots,n-2$ in case 1. The upper endpoint is the start of the next strip or $d$ at the last one. Both endpoints can be included. Denote them by $l,h$ in the variable $2k$. For each group of subsets in (13) the program uses the following polynomial lower bounds.

1. For $m\le j$ sum the signed $P_e$ terms and subtract the number of subsets times $R_e$ at $(h-mL'-h_e)/2-\min s'$. This argument is nonnegative as checked at $L_0$ and by slope. When a subset argument might be negative at $l$, also subtract a bound on the absolute polynomial value there. For each subset use the maximum of $|P_e(-a)|$ over $1\le a\le\lfloor h_e/2\rfloor+s'$ or zero for an empty range. This suffices because $2k\ge mL'$.
2. For $m>n$ the terms vanish by the endpoint check at $L_0$ and the slope. For $j<m\le n$ use $h\le mL'+c$, where $c=0$ for $m<n$ and $c=\alpha$ for $m=n$. Subtract an absolute bound per subset, the coefficient at $\lfloor(c-h_e)/2\rfloor-s'$ in $1/\prod_{a\in J_e}(1-q^a)$. These coefficients are nondecreasing since there is a part of size one. This bound may be omitted when all arguments are negative, checked at $L_0$ and by slope.

Set $L'=L_0+X$, $2k=(l+Yh)/(1+Y)$. The code clears $(2+2Y)^{n-2}$ and positive common denominators. It verifies that every coefficient in $X,Y$ of the resulting lower bound is nonnegative. This suffices on the full strip by $X,Y\ge0$ and continuity at the right endpoint. It gives (12) even at the scalar without the modification for these pairs. See [counts](strips.txt). This proves Lemma 3.

## 5. Double-width shifts

Here we prove Lemma 4. For $130\le B<350$ the [calculation](shifts.py) uses the Gaussian recurrence as in Section 4. Write $\mu_j=\mu_j(E_i^B)$ and $H=2B$. The [shift test](../folded-products/Proof.md#2-the-shift-test) requires monotonicity up to $H-1$ on each parity and $\mu_k\le\mu_{2H-2-k}$ for $k<H-1$. It follows by subtracting adjacent weights after shifting. Both tests pass in the [finite range](shifts.txt).

Let $B\ge350$, $m=\min(i,B-i)\ge15$, and put
$$
 \gamma=m(B-m)(B+1)/B^2,\quad
 F(\theta)= E_i^B(e^{\mathrm i\theta})/\binom Bm,\quad
 \rho=53/100,\quad t=B\sqrt\gamma\,\theta .
$$
We have $15(1-15/350)\le\gamma\le m$, so $2/\sqrt\gamma\le\rho$. At $U_u$ with $u\ge h$ the shifted multiplicity is $\mu_{u+h}+\mu_{u-h}$. For $0\le u<h\le2B$ on the supported parity its sign is that of
$$
 I=B^3\gamma^{3/2}\int_0^{\pi/2}
       \sin^2\theta\,\cos(h\theta)
       \frac{\operatorname{sinc}((u+1)\theta)}{\operatorname{sinc}\theta}
                  F(\theta)\,d\theta .
$$
Here $\operatorname{sinc}t=\sin(t)/t$ with value one at zero. This is [Fourier inversion for the shifts](../folded-products/Proof.md#3-both-gaussian-indices-at-least-nine). The absolute cost for $\theta\ge\pi/B$ is less than $1/30$ by [Lemma 4 on the outer interval](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin), since the ratio of sinc functions has modulus at most one.

On $0\le\theta\le\pi/B$ the product of the ratios of sinc functions at $(B-m+j)\theta$ and $j\theta$, $1\le j\le m$, gives $0\le F\le e^{-t^2/6}$. Moreover for $t\le29/10$,
$$
                       F\ge e^{-t^2/(6\cdot0.93)} .
$$
Indeed the negative derivative of $\log\operatorname{sinc}\sqrt x$ is $\sum_{k\ge1}(\pi^2 k^2-x)^{-1}$ by the sine product, between $1/6$ and $1/(6(1-x/\pi^2))$. On this shorter interval the squared arguments are at most $t^2/\gamma<0.07\pi^2$. Integrate between the squared arguments of each pair, whose differences sum to $t^2$.

In the variable $t$, after accounting for the Jacobian and $\sin^2\theta$, the integrand is
$$
           t^2\operatorname{sinc}\theta\,\cos(h\theta)
                   \operatorname{sinc}((u+1)\theta) F(\theta).
$$
Both $h\theta,(u+1)\theta$ are at most $\rho t$. Thus the gain through $29/10$ is at least
$$
             \frac{999}{1000}\int_0^{29/10}
               t^2\operatorname{sinc}(2\rho t)e^{-t^2/(6\cdot0.93)}\,dt
                  >\frac32 .
$$
Here we used $\operatorname{sinc}\theta\ge999/1000$ and $\cos x\operatorname{sinc}x=\operatorname{sinc}(2x)$. The [rational check](shifts.py) uses the nonnegative Taylor lower bounds through powers five and nine in $t^2$ for the two functions under the integral.

Put $b_*=2.96$, so $\rho b_*<\pi/2$. The negative part vanishes up to $b_*$ and the absolute cost thereafter on the principal interval is at most
$$
 \rho\int_{b_*}^\infty t^2(t-b_*)e^{-t^2/6}\,dt
 \ \le\ 3\rho\left(6-\frac{b_*^2}{1+b_*^2/3}\right)e^{-b_*^2/6}<\frac75.
$$
Indeed the negative part of the cosine is bounded by $\rho(t-b_*)$, and if the sinc becomes negative this bound already exceeds one. Integration by parts gives the upper estimate using
$\int_b^\infty e^{-t^2/6}\,dt\ge 3b e^{-b^2/6}/(3+b^2)$, obtained by integrating $(1/t)t e^{-t^2/6}$. The final inequality uses the first twelve terms for the positive exponential in the denominator.

Consequently $I>3/2-7/5-1/30>0$, proving Lemma 4. This finishes Theorem 2, the sign of (3) and Theorem 1. $\square$
