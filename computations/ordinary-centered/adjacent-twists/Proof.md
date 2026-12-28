# Adjacent transfers and the equal-row obstruction

Research draft, 28 December 2026. Work over the complex numbers. This proof includes finite exact calculations. Independent review is pending.

## 1. The result

Let $U_j=\operatorname{Sym}^j\mathbb C^2$, $[r]=U_{r-1}$ for $r\ge1$, and $G(s,n)=\operatorname{Sym}^n U_s$ with negative powers zero. Use binary special linear characters, writing $C\succeq0$ when all irreducible multiplicities are nonnegative. Put
$$
 D_{s,t}(x)= G(s+x,x+1)G(s,x+t)-G(s+x+1,x)G(s,x+1+t).
$$

**Theorem 1.** Let $s\ge5$, $1\le t\le s-2$, $x\ge0$. Then
$$
                            D_{s,t}(x)\succeq0
$$
except possibly for $t=1$ and one of the following.

- At $x=1$ the exact character is $G(s-1,4)(U_2-U_0)$.
- At $x=2$, $s=5,7,9$ the trivial multiplicity is $-1$, and all others are nonnegative. The multiplicity of $U_2$ is at least one.

In both exceptions, after multiplication by **any genuine character** the only possible negative multiplicity is the trivial one.

**Corollary 2.** For any of the three tail families of the [free decomposition](../occupied-splitting/Proof.md#1-ordinary-comparison) the ordinary comparison
$$
    [s_{(A,B,\nu)}]h_a[h_b]\ \le\ [s_{(A,B,\nu)}]h_b[h_a]
$$
holds at every $a\le b$ when $A>B$. It also holds without the strict inequality for odd $|\nu|$. The only cases left by this argument have
$$
    b=a+1,\quad A=B,\quad |\nu|\ \text{even},\quad
    L+1\le a\le|\nu|+1,
                                                                            \tag{1}
$$
where $L=\ell(\nu)+2$. The bound on $a$ includes both exceptional site counts.

Indeed at the adjacent gap [Theorem 2 of the free decomposition](../occupied-splitting/Proof.md#1-ordinary-comparison) gives the difference as a sum of genuine target-only terms and $M_{s,g}D_{s,s-g}(a-s)$, $L\le s\le\min(a,|\nu|)$, with $M_{s,g}$ genuine. If $a<L$ the source is zero. The twist $s-g=0$ gives zero identically. Theorem 1 thus leaves only binary highest weight $A-B=0$, which requires even $|\nu|$ since $a(a+1)$ is even. A contribution from $s=a-1$ requires $L\le s\le|\nu|$. The second possible site $s=a-2$ must be odd and at most $|\nu|$, hence at most $|\nu|-1$ when the area is even. Either possibility gives the range (1). All greater gaps follow from that draft and the diagonal is equality. In particular this applies to tails of threes, twos and ones with each present. The unrestricted ordinary conjecture remains open here.

## 2. Successive exterior powers

For $x=0$ the result follows from surjectivity of $U_s\otimes\operatorname{Sym}^t U_s\to\operatorname{Sym}^{t+1}U_s$. Henceforth put
$$
  x\ge1,\quad L_0=2x+1,\qquad h=x+1,\qquad P=L_0+t,\qquad
  B_j=G(j,L_0-j),\quad Z_j=B_j-B_{j-1}\quad(1\le j\le x).
$$
In the [common-root product formula](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) one can take $y=x+1$. This gives
$$
 D_{s,t}(x)=
  \sum_{i=1}^{\min(x,t)}G(n,P)G(i,k)Z_j
   +{\bf1}_{t\ge x+1} G(s-x-1,P)G(x+1,t-x-1),                                \tag{2}
$$
where inside the sum
$$
          n=s-i,\qquad k=t-i,\qquad j=x+1-i,\qquad 0\le k\le n-2 .
$$
Indeed the $i$th difference of exterior powers is $B_{x+1-i}-B_{x-i}$ by complementary degrees. At $i=x+1$ only the scalar from exterior degree zero remains. We always have $n\ge2$.

The proof compares the terms of (2) with one allowance. In the last term of the sum, meaning $i=t\le x$, a trivial copy can be missing. For $t\ge2$ we will exhibit another index that supplies it. The two variables $n$ and $j$ control the estimates. We use short character calculations for $x\le128$, then handle the unbounded range.

For a symmetric Laurent polynomial $Y$ denote by $c_e(Y)$ its multiplicity at $U_e$ and by $w_e(Y)$ its weight at exponent $e$. We use $c_e=w_e-w_{e+2}$. Introduce
$$
    Q_0=U_2-U_0,\quad Q_r=U_{r-2}+U_{r+2}-U_r\quad(r\ge2\ \text{even}),\qquad
    T=U_2+U_6-U_0-U_4 .
$$
Here $Q_r$ is local notation for a three-term difference. For $Q_r U_d$, $r\ge2$, the only possible losses are one copy of $U_r$ at $d=0$ and one copy of $U_0$ at $d=r$. This follows by covering the Clebsch–Gordan interval for $U_rU_d$ by the two intervals for $U_{r\pm2}U_d$. A positive output $U_r$ is present in $Q_r U_2$ and a trivial copy in each $Q_r U_{r\pm2}$. For $Q_0$ the only loss occurs at $d=0$, there at $U_0$. For $T$ a loss requires both input and output in $\{0,2,4\}$, by the same rule. In detail $T U_1=U_7$, $T U_3=U_9+U_5$, and for $d\ge5$ the expansion is $U_{d+6}+U_{d+2}+U_{d-2}+U_{d-6}$ with $U_{-1}=0$.

In particular $[2]Q_r$ and $[2]T$ are genuine, including $r=0$. Finally $Z_1=U_{2x}-U_0$ has only one possible loss on multiplication by $U_d$, at output $U_d$ when $d<x$.

## 3. The range $1\le x\le128$

### 3.1. A finite list of small pieces

For $2\le j\le x$ the [exterior check](spectrum.py) proves that $Z_j$ is a genuine remainder plus a nonnegative integer sum of $Q_r$ and $T$. The following properties of the list matter.

- $T$ is used only when $j=x=5$ or $6$.
- All $r\le2x$ when $j<x$. For $j=x$, no $r$ is a multiple of $2x+2$ with quotient at least five.

To reproduce the list, expand $B_j$ by the [Gaussian recursion](../two-column-splitting/binomial.py), subtract weights to get multiplicities, then subtract $B_{j-1}$. In the two indicated cases remove one $T$. For every remaining negative multiplicity $-c$ at $U_r$ remove $c$ copies of $Q_r$. The program checks that the remainder is genuine and verifies the index bounds. This gives 469 copies of $Q_r$ and two of $T$ in 8,128 decompositions.

### 3.2. Indices $n\ge5$, bounded total

Consider first $n\ge5$ and $P\ge5$. Put $N=n+P$, $p_0=\max(n,P)$, $Y=G(n,P)$, $\mu_e=c_e(Y)$. For $N<280$ use the following sufficient conditions at supported weights,
$$
 \begin{aligned}
  \mu_{e+2}&\ge\mu_e &&(0\le e,\ e+2\le p_0),\\
  \mu_e&\le\mu_{e-2}+\mu_{e+2} &&(2\le e\le nP-2,\ nP\ \text{even}).
 \end{aligned}                                                               \tag{3}
$$

For $Z_1Y$ a loss at $e<x$ is covered by the copies at $2x-e$, by the first condition since $p_0\ge2x+2$. For $Q_0Y$ use $\mu_2\ge\mu_0$. For $Q_rY$ with $r>0$ use both conditions to cover the two possible losses of Section 2. If $nP$ is odd there are no losses for $Q_r$, and if $r>nP$ only the input at zero needs attention. At $r=nP$ we necessarily have $i=1$ and $t\ge2$ by Section 3.1. Use $G(1,t-1)=[t]$ first, since $t-1<r$ gives $[t]Q_r\succeq0$. For $T$ only even $nP$ needs attention. Pair all copies of $U_0$ in $Y$ with copies of $U_2$, then all remaining $U_2$ with $U_4$, then all remaining $U_4$ with $U_6$. This is possible by (3) since $T$ requires $P\ge12$. Each pair has the form $[2]U_l$, so multiplication by $T$ works.

The [finite calculation](spectrum.txt) evaluates (3) on all 18,360 unordered pairs with both indices at least five and sum below 280 by Gaussian Pascal recursion and consecutive weight subtraction. For the 40 pairs outside the test, both orientations are considered. At a fixed $n,P$, take $1\le x\le\min(128,\lfloor(P-2)/2\rfloor)$, $t=P-2x-1$ and $\max(1,t-n+2)\le i\le\min(t,x)$. The 525 products of (2) are checked in full. The only losses are a single trivial copy at $x=2,t=i=1,n=6,8$.

### 3.3. Indices $n\ge5$, unbounded total

Let $N\ge280$, $P\ge5$, $r_0=\min(n,P)$. The first line of (3) holds throughout this range. Indeed the [single-factor cosine estimate](../long-strings/Proof.md#the-two-single-factor-estimates) for $r_0\ge9$ uses only $(e+2)/N\le1$ and $N\ge258$. For $5\le r_0\le8$ the [small-index calculation](../long-strings/Proof.md#completing-the-proof-of-8) works through $p_0$, since $p_0\ge272$.

It follows that $Y Z_j$ is genuine for $j<x$. For $j=1$ use the same reflection as above. Otherwise every $Q_r$ has $r\le2x$, so pair constituents of successive even highest weights up through $2x$ as in the argument for $T$, with partners up through $2x+2$. This uses only the first line of (3). Constituents with odd highest weight have no loss for $Q_r$.

For $j=x$, use the long-string argument with its short-output estimate. We include the details of its extension to small $L_0$. One has
$$
                 [h]Z_x=G(x,2h-x)
$$
by direct cancellation. Moreover $c_v([E]Z_x)\ge0$ for $E,v+1\ge h$, since in Section 3.1 all losses have an input or output of weight zero, except those of $T$ where both weights are below $x$. For $x=1$ use $Z_1=Q_0$ directly. By monotonicity in (3), remove $\mu_e-\mu_{e-2}$ copies of $[h]U_{h-1-e}$ for each $0\le e<h-1$, using zero multiplicities at negative indices. These strings use precisely $\mu_e$ at each such $e$ and at most $\mu_{2h-2-v}\le\mu_v$ at $h-1\le v\le2h-2$. The remaining constituents have length at least $h$, so the comparison follows at outputs $v\ge h-1$.

For $v<h-1$ use the [principal integral for products at short outputs](../long-strings/Proof.md#the-product-at-short-outputs) with $W=2h$, $R=r_0+x(W/N)^2$. Its proof of the positive contribution $>4/R^{3/2}$ needs only $W\le N$, $v+1\le W/2$, $N\ge258$ and $r_0\ge5$. In particular the normalized $Z_x$ is the normalized $G(x,2h-x)$ times $\operatorname{sinc}(\theta)/\operatorname{sinc}(h\theta)$, at least the same Gaussian on the principal interval. On the outer interval use simply $|Z_x(e^{\mathrm i\theta})|\le Z_x(1)$. Indeed $[h]Z_x$ is genuine, so $w_j(Z_x)\ge w_{j+2h}(Z_x)$ for $j\ge0$. For $r_0\ge9$, [the Gaussian tail bound (10)](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin) gives a cost below
$$
            \frac{(1+128/9)^{3/2}}{30R^{3/2}}<\frac4{R^{3/2}}.
$$
For $r_0\le8$ we must have $r_0=P$. Indeed $i=1$ implies $t\le n-1$, so $n\le8$ would give $N\le272$. Consequently $W\le8$ and $x\le3$, and the cost is at most
$$
              \frac3{R^{3/2}}\left(1+\frac35(8/280)^2\right)^{3/2}
                         <\frac4{R^{3/2}}.
$$
This proves the sign. The omitted case $P=4$ forces $x=t=1$, giving the first exception in the theorem.

### 3.4. Indices $2\le n\le4$

Here all parameters are bounded since $0\le k\le n-2$. In [short.py](short.py) use the decompositions of Section 3.1 to restrict the outputs requiring a check. For $j\ge2$ these are zero, two, four and the negative primitive indices of $Z_j$. Indeed the removed $Q_r$ with $r>4$ all correspond to negative indices of the original $Z_j$. For $j=1$ check all outputs below $x$. With $g=G(n,P)G(i,k)$ the coefficient at $U_e$ is
$$
                 \sum_{a\ge0}c_{2a}(Z_j)
                        \big(w_{|e-2a|}(g)-w_{e+2a+2}(g)\big).              \tag{4}
$$
This is weight subtraction for $gU_{2a}$.

The [results](short.txt) at $t=1$ are the single losses at output zero for $n=4,x=1,2$. At $t\ge2$ there are 127 losses, each a single trivial copy at $i=t$. For each the script applies (4) at $i-1$ in the same sum and verifies a positive trivial multiplicity there. Since there is at most one loss per sum, this proves the comparison.

## 4. All $x\ge129$

For $n\ge5$ the [long-string theorem](../long-strings/Proof.md) applies to $G(n,P)Z_j$ since $L_0\ge259$, $P\ge L_0+1$. For $2\le n\le4$ and $j\ge8$ use [the small-index extension, Lemma 3](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices), since $t=i+k\le x+n-2$ gives
$$
        P+n\le3x+2n-1\le31(2x+2)/20.
$$
For $5\le j\le7$ the same reference proves $Z_j$ genuine in its equation (6).

It remains to take $j\le4$, $2\le n\le4$. Keep $k=t-i$ so that $0\le k\le n-2$ and $P=3x+2-j+k$. Write $\mu_e=c_e(G(n,P))$.

**Lemma 3.** On these ranges the following estimates hold.

1. At $j=3,4$, $Z_j$ contains $U_{36}+U_{38}$ plus a genuine remainder, with one possible additional term $Q_2$. Moreover $\mu_{36}+\mu_{38}\ge\mu_0+\mu_2$.
2. At $j=2$, $\mu_4\ge\mu_0$, and for $n\ge3$ also $\mu_{2x-2}+\mu_{2x+2}\ge\mu_{2x}$.
3. At $j=1$ and $n\ge3$,
$$
          \mu_{2x}\ge\mu_0,\qquad
          \mu_{2x-e}+\mu_{2x-e+2}\ge\mu_e\quad(1\le e<x).
$$

The proof by polynomials on residue classes is in Section 5. First we finish the deduction.

At $j=3,4$ the only potential negative contributions from $G(n,P)Q_2$ are bounded by $\mu_0$ at two and by $\mu_2$ at zero. The two reserved terms supply at least $\mu_{36}+\mu_{38}$ at both outputs. At $j=2$,
$$
                  Z_2=\sum_{l=0}^{x-1}U_{4l+2}-U_{2x}.
$$
For odd $x$ this is genuine. For even $x$ retain the neighbors of $2x$, giving $Q_{2x}$. Its product with $U_4$ contributes a copy at $2x$ by Clebsch–Gordan, so $\mu_4\ge\mu_0$ handles that output. The output zero is covered for $n\ge3$. At $n=2$ it can lose at most one copy since $G(2,P)$ is multiplicity free.

At $j=1$, for $e<x$ we need
$$
                        \sum_{r=0}^e\mu_{2x-e+2r}\ge\mu_e.
$$
This follows from Lemma 3 for $n\ge3$. For $n=2$ the weights with multiplicity one in $G(2,P)$ are $2P,2P-4,\ldots$ down through zero or two. Thus a positive $e<x$ of supported parity has a partner in the displayed sum. Again the only possible loss is one trivial copy.

In both remaining cases $n=2$ forces $i=t$, $k=0$, so we have identified at most one loss in (2). Use $i=1$ to cover it. Here $t=x$ or $x-1$, $s=t+2$, and the first summand is
$$
                          [t]G(s-1,P)Z_x .
$$
The [short-output integral](../long-strings/Proof.md#the-product-at-short-outputs) gives strictly positive multiplicity at $U_{t-1}$ in $G(s-1,P)Z_x$ since $s-1\ge5$, $t-1<h-1$, and the parity is correct. Indeed $(s-1)P=(t+1)(2x+1+t)\equiv t-1\bmod2$. Thus this distinct summand supplies a trivial copy. This proves the large range.

For the first exception of Theorem 1 note that multiplying $U_2-U_0$ by any genuine character can have a loss only at zero. For the second, the [three multiplicities at two](short.txt) are $7,13,22$, so we may remove $U_2-U_0$ with genuine remainder. This proves the last assertion as well.

## 5. Polynomial certificates for Lemma 3

We give details for [verify.py](verify.py). They account for the unbounded domains in this step. At $n=2,3,4$ let $f_n(b)$ be the number of partitions of $b$ into parts $2,\ldots,n$, zero at negative $b$. For $P>0$, $e\ge0$ and $nP-e$ even,
$$
   c_e(G(n,P))=f_n(a)-\sum_{i=1}^n f_n(a-P-i),\qquad a=(nP-e)/2.                \tag{5}
$$
Indeed adjacent weight subtraction cancels the part one in the Gaussian product, and $a\le2P$ prevents simultaneous use of two numerator factors. At the other parity the value is zero.

The reciprocal product for $f_n$ has poles at roots of order dividing 12 with multiplicities at most $n-1$. By partial fractions, on each residue modulo 12 the value is a polynomial of degree at most $n-2$. Its continuation vanishes at integers strictly between $-\sum_{a=2}^n a$ and zero. Indeed the coefficient at negative exponent $b$ in the expansion at infinity of $(1-\alpha q)^{-k}$ is the negative of the continuation $\alpha^b\binom{b+k-1}{k-1}$. The reciprocal product at infinity has order $\sum_{a=2}^n a$ in $q^{-1}$.

Use modulus 24 in the integer variables, covering the division by two in (5) and the supporting parity. For each univariate inequality at $x\ge129$ the calculation checks nonnegativity of the value and its first and second forward differences, with step 24, starting at each of $129,\ldots,152$. For two variables $u,v$ with $u\ge u_0,v\ge v_0,u+v\ge129$, take the first $24$ possible values in each variable. For each starting pair add the least total number of steps making the sum at least 129, split in all possible ways between the two variables. The translated quadrants from these starting points cover the domain. Check all six forward differences of total order at most two including order zero at every resulting point. These are the coefficients in the binomial basis for nonnegative step counts, proving each inequality on its quadrant.

Here are the polynomial domains used in the checks.

- For the exterior assertion set $b(r)=c_{2r}(Z_j)$ for $j=3,4$. Check $b(1)\ge-1$, $b(r)\ge0$ and $b(r)+b(1)\ge0$ at $r=0,2$, and $b(r)\ge1$ at $r=18,19$. To check $b(r)\ge0$ for the rest, we need only $2\le r\le (j-1)x-\binom{j-1}2$, the support limit of the subtracted power. Set $r=q x+u$ with $0\le q\le j-2$ and $x=u+v$. Take $u_0=2$ at $q=0$ and zero otherwise, $v_0=\binom{j-1}2$ at $q=j-2$ and one otherwise. The linear indices in (5) for either power of order $l=j,j-1$ are
$$
       (l-q)x-u-\binom l2,\qquad
       (l-2-q)x-u-\binom{l-1}2-i .
$$
The first is nonnegative. In the second index a nonpositive coefficient of $x$ gives an identically omitted term. With positive coefficient the index is at least $1-\binom{l-1}2-l>-\sum_{a=2}^l a$. Thus the continuation applies throughout. The fixed $r$ tests use $q=0$ and the same formulas. This proves the assertion about $Z_j$, taking $Q_2$ precisely if $b(1)=-1$.
- For the products use $P=3x+2-j+k$ as above, taking all six pairs $n,k$. At $n=2$ the subtracted terms of (5) vanish. For $n=3,4$ the tested weights are at most $2x+2$, and all indices in (5) are nonnegative. The last test uses $u=e$, $v=x-e$, $u_0=v_0=1$. All other product inequalities use only the variable $x$.

In each domain the degree is at most two by (5). The [verification counts](verify.txt) include the two-variable tests on their full boundary. This proves Lemma 3 and completes the comparison.
