# All occupied terms for threes followed by ones

Research draft, 28 December 2026. Work over the complex numbers. The argument uses finite exact checks. Independent mathematical review is pending.

## 1. Ordinary multiplicities

Take $v\ge2$, $f\ge1$, $\nu=(3^v,1^f)$,
$$
        p=3v+f,\qquad r=v+f+1,\qquad \beta=f-v .
$$
Let $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $G(s,t)=\operatorname{Sym}^t U_s$, $E_i^M=G(i,M-i)$. These denote binary special linear characters. A negative argument of $G$ gives zero. We use $[j]=(z^j-z^{-j})/(z-z^{-1})$ for arbitrary integers. In $X\succeq Y$ the difference has nonnegative irreducible multiplicities. Rational coefficients are allowed in intermediate steps.

Write $K_{n,c}$ for the binary character collecting the multiplicities of $(A_0,B_0,\nu)$ in $h_n[h_c]$ on $U_{A_0-B_0}$, where $A_0+B_0=nc-p$, $A_0\ge B_0\ge3$. Let $P_{s,c}$ be the image on projecting away pure binary sites at $n=s$, as in [the occupied calculation](../shared-row/Proof.md#1-ordinary-comparison).

**Theorem 1.** For every $b>a\ge r+1$ and $r+1\le s\le\min(p,a)$,
$$
                       G(a,b-s)P_{s,a}\succeq G(b,a-s)P_{s,b}.                \tag{1}
$$
There is no further condition on $v,f$ or the gap.

**Corollary 2.** Let $b\ge a\ge1$, $g=b-a$ and $\lambda=(A_0,B_0,\nu)\vdash ab$ with $A_0\ge B_0\ge3$. Then
$$
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]             \tag{2}
$$
if **any** of the following holds.

- $g\equiv v\bmod 2$.
- $a\le r+v$.
- $g\le v+1$ and $(a-r)(a-r+1)\le va+\beta+1$.
- At every integer $\max(a-v,r)\le H\le\min(a,b-v-1)$ put $W=a+b-v-H$, $E=ab+\beta+1-HW$. One has $E\ge (H-r)\min(H,W-r)$ or $H\le E\le W$ at each such integer.

At $g=1$ and $X=a-r-v\ge0$ it also suffices that $X(X+1)\le v(r+v+1)+\beta+1$.

**Proof of the corollary.** The diagonal is equality, and $a<r+1$ gives zero source by Pieri. Otherwise the [exact formula and correction tests](../boundary-generators/Proof.md#5-a-shifted-schur-formula-for-the-correction) express $K_{b,a}-K_{a,b}$ as the sum of the differences in (1), genuine terms from $s>a$, and
$$
      \sum_{H=\max(a-v,r)}^{\min(a,b-v-1)}
         [E]\big(G(W,H-r)G(r,W-r-1)-G(H,W-r)G(r,H-r-1)\big).                \tag{3}
$$
Each listed test suffices for this last sum. This proves (2). $\square$

Without these tests it remains sufficient to prove nonnegativity of (3). This draft treats all the occupied terms and leaves that further comparison open in general. The unrestricted ordinary conjecture remains open here.

## 2. Separating the pairs of twists

Set $M=v+1$, $s=r+\rho$, $B=f+\rho+1$, $K=\rho(B-1)-2v$. Thus $s=v+B$. Use the [boundary calculation, (5) and Section 4](../boundary-generators/Proof.md#4-signs-of-the-occupied-terms), and [the third site calculation](../folded-products/Proof.md#52-the-third-site-above-the-base). They cover the free part, all even gaps, and all cases except possibly
$$
                   4\le\rho\le v,\quad K\le\rho-2,\quad b-a\text{ odd}.
$$
At $s=a$, generation in degrees at most $s$ gives (1) by multiplication. Hence take
$$
    x=a-s\ge1,\qquad y=b-s>x,\qquad D=x+y\text{ odd},\qquad
    D_h=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
The relation contribution to (1) that we must prove genuine is
$$
     [\max(0,K)]E_\rho^M D_\rho+
          \sum_{h=0}^{\rho-1}(-1)^{\rho-1-h}
                     [2v+\rho-hB] E_h^M D_h .                                 \tag{4}
$$
All brackets in the sum have positive length, since at $h=\rho-1$ the length is $B-K\ge f+3$. We have $D_0=0$. Pair $h$ with $h-1$ at $h=\rho-1,\rho-3,\ldots$ down to the last $h\ge2$. An unpaired positive $h=1$ works by the [first twist argument](../boundary-generators/Proof.md#4-signs-of-the-occupied-terms), using the factor $E_1^M=[M]$.

When $D\le11$ and $s+D<54$ use [direct verification](direct.py) of (4). The program forms each of the two orientations in (4) by the Gaussian product formula, retaining the positive and negative signs separately. It takes the difference and checks the nonnegative weight differences through the middle. Taking $4\le\rho\le v$, $B\ge\rho+2$, $K\le\rho-2$, $v+B+D<54$ and $1\le x\le\lfloor D/2\rfloor$, $3\le D\le11$ odd, gives [5,280 comparisons](direct.txt). In what follows
$$
                        D\ge13\qquad\text{or}\qquad s+D\ge54 .                \tag{5}
$$

Expand each twist by the [common-root identity](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) and cancel factorials in the exterior powers. Thus
$$
  E_h^M D_h=\sum_{i=1}^{\min(h,y)}
         E_i^M E_{h-i}^{M-i} G(s-i,D+h) Z_i,\qquad
  Z_i=G(x+i,y-i)-G(y+i,x-i).
$$
For $1\le i<h$ in a pair, with $i\le y$, write
$$
 \begin{gathered}
   d=h-i,\quad n=M-i,\quad S=s-i=n+B-1,\quad P=D+h,\quad N=S+P,\\
   k=2v+\rho-hB,\qquad T=n+1,\qquad e=n-d+1,\\
   F=G(S,P)Z_i,\quad V=G(S,P-1)Z_i,\quad Y=G(S-1,P)Z_i,\quad
   F_+=G(S,P+1)Z_i.
 \end{gathered}
$$
The pair gives
$$
             E_i^M\big([k]E_d^n F-[k+B]E_{d-1}^n V\big).                      \tag{6}
$$
Only at $h=\rho-1$ may we also use
$$
                       E_i^M[\max(K,0)]E_{d+1}^n F_+.                        \tag{7}
$$
This is exactly the $i$th term of the first summand of (4). Each such term is used at most once.

## 3. Tools for comparing the coefficients

Say a symmetric Laurent polynomial $Q$ admits shifts through $R$ if
$$
                  (z^j+z^{-j})Q\succeq0\qquad (0\le j\le R).
$$
Then $Q$ is genuine, and
$$
                   [a']Q\succeq[b']Q\qquad
       (a'\ge b'\ge1,\ a'\equiv b'\bmod2,\ a'+b'\le2R).                      \tag{8}
$$
This is [the symmetric shift criterion](../folded-products/Proof.md#1-claims).

In the range (5), $F$ admits shifts through $N$, and $Y$ through $N-1$. For $h\ge3$ this also holds for $V$ through $N-1$. Likewise the estimate applies to $G(S',P')Z_i$ at $(S',P')=(S,P+1),(S-1,P+1),(S-2,P+1)$ through $S'+P'$. Indeed when $i\le x$ the factor $Z_i$ is the sum of consecutive differences $E_j^D-E_{j-1}^D$ from $j=x-i+1$ to $\min(x+i,y-i)$. When $i>x$ it is genuine. The shift theorem applies since $S'\ge9$, $P'\ge5$, $P'>D$ and $P'\ge13$ or $S'+P'\ge53$. Here $v\ge\rho(B-2)/2+1$ and $i\le\rho$ give $s-i\ge11$. This argument also proves positivity for the unpaired $i=h$ terms of each positive twist $h\ge2$ and for all unused pieces of the top twist.

Set $C=[2]/2$. We spell out several consequences of (8).

- For $1\le j\le a'\le R$,
$$
                  [a']Q\succeq \frac1j [j][a'-j+1]Q,\qquad
                  [a'-j+1]Q\preceq \frac1j [j][a']Q.
$$
Indeed the first product has at most $j$ lengths, bounded above by $a'$. The second has $j$ lengths, each at least $a'-j+1$ and pairing with that minimum to a sum at most $2a'$.
- In particular $[m_0]Q\preceq [j][m_0+j-1]Q/j$ when $m_0+j-1\le R$. Also $[a']Q\preceq C^\epsilon[b']Q$ for $1\le a'\le b'\le R-1$ and $\epsilon=(b'-a')\bmod 2$. At opposite parities use both neighbors of $b'$.
- For $1\le a',b'\le L_0$ and $q_0=a'+b'-L_0>0$, one has
$$
                [a'][b']\succeq [L_0][q]
        \quad(1\le q\le q_0,\quad q\equiv q_0\bmod2).                         \tag{9}
$$
This is an ordinary Clebsch–Gordan inclusion. The upper endpoint decreases, and $L_0-q\ge |a'-b'|$.

We use repeatedly $[d]E_d^n=[e]E_{d-1}^n$ and $[i]E_i^M=[T]E_{i-1}^M$.

## 4. Large bracket length

Suppose
$$
                               k\ge B+2d-2 .                                \tag{10}
$$
Put $k_0=B+2d-2+\delta$ with $\delta\in\{0,1\}$ chosen so $k_0\equiv k\bmod2$. Since $k=2n+2i-2+\rho-hB$,
$$
        k+k_0=2n+2h-4+\rho-(h-1)B+\delta\le 2n.
$$
Apply (8) to decrease $k$ to $k_0$. Keep the first and last blocks of $d$ monomials in $[k_0]$, leaving a genuine central string $[k_0-2d]$. With $t=k_0-d$, it suffices, after factoring out $E_i^M E_{d-1}^n$, to show
$$
                        (z^t+z^{-t})[e]F\succeq[k+B]V .                       \tag{11}
$$
We use [the Pascal matching argument](../folded-products/Proof.md#51-matching-weights). For every exponent $\mu$ in $[k+B]$, assign it to $j=\mu-\operatorname{sgn}(\mu)S$ in the left coefficient, splitting zero equally between $\pm S$. The right radius is at most $2S$ and the condition at weight two in that argument holds. We verify that the available coefficients suffice.

Indeed $e\ge t$ since
$$
                2(e-t)\ge (h-1)B-2h+6-\rho-\delta>0 .
$$
Thus on its parity the left coefficient covers the interval of radius $e-1+t=S-1+\delta$, twice through radius $e-1-t$. Assigned positions have the correct parity, and $|j|\le S$. At $\delta=0$ the right bracket length is even, so $|j|\le S-1$. If two assignments meet, $|j|\le k+B-1-S=k-n$ and
$$
            e-1-t-(k-n)=(h-1)B-2h+4-\rho-\delta\ge0 .
$$
Both estimates follow from $B\ge\rho+2$, $h\ge2$. This proves (11), hence (6). In particular $h=2$ is covered, since then $d=1$ and $\rho-h\ge3$.

## 5. A comparison using one step

Suppose $d\le k<B+2d-2$ and write $m=k+B+i-1$. Use the following sufficient conditions. Choose $u$ and $q$ positive with
$$
 \begin{gathered}
   d+u-1\le k\le S,\qquad d+u-1\equiv k\bmod2,\qquad u\le e,\\
   L=n-h+3-u\ge1,\qquad q\le q_0=L+T-S,\quad q\equiv q_0\bmod2,\\
   q+m\le S-1,\qquad c q\ge m,\qquad
        c=\begin{cases}1&u\le2,\\ u/d&u>2.\end{cases}                        \tag{12}
 \end{gathered}
$$
Then (6) is genuine.

To see this, by (8) and Clebsch–Gordan,
$$
         [k]F\succeq \frac{c}{u}[u][d]F.
$$
The lengths in the product are at most $k$ of its parity, and there are at most $d$ of them, also at most $u$. Replace $[d]E_d^n$ by $[e]E_{d-1}^n$ and bound $[u][e]F$ below by $u[e-u+1]F$. Now insert $[i]$ using Section 3, lowering $[e-u+1]$ to $[i][L]/i$ on the positive side and raising $[k+B]$ to $[i][m]/i$ on the subtracted side, with the respective Gaussian factors. Here $L=e-u+2-i$. Replace $[i]E_i^M$ by $[T]E_{i-1}^M$. It suffices to prove
$$
                              c[L][T]F\succeq [m][T]V .
$$
Use (9) on the left and replace $[T]$ on the right by $C^\epsilon[S]$, $\epsilon=(S-T)\bmod2$. Since
$$
                        [S]F=[N]Y,\qquad [S]V=[P]Y,                          \tag{13}
$$
we need only show
$$
                       c[q][N]Y\succeq C^\epsilon[m][P]Y .
$$
The right coefficient of $Y$ has total irreducible multiplicity at most $m$, with largest length at most $m+P-1+\epsilon$. On the left there are $q$ lengths from $N-q+1$ to $N+q-1$ before scaling. They have the parity of the lengths on the right since $q\equiv L+T-S$ and $L\equiv n-i+2-k$ give $q\equiv m+\epsilon-S\bmod2$. Each length on the left dominates each length on the right after multiplication by $Y$, since $q+m+\epsilon\le S$ gives both inequalities in (8) for $R=N-1$. This proves the assertion.

## 6. A comparison using two steps

If $k<d$ then $h=\rho-1$, since otherwise $k\ge3B-\rho+2>d$. Here $K=B-k>0$. We compare (7) directly with the negative part of (6). Its positive part is already genuine.

Keep $m=k+B+i-1$. Choose $u\ge1$ and put
$$
      A=T-u+1-d,\qquad J=e-d,\qquad
      q_1=A+J-S,\qquad q_2=q_1+e-(S-1).
$$
The sufficient conditions for this comparison are
$$
 \begin{gathered}
   i+u-1\le K\le S,\quad i+u-1\equiv K\bmod2,\quad m\le S-1,\\
   1\le A,J\le S,\quad 1\le q_1,e\le S-1,\quad
            1\le q_2\le S-4,\qquad u q_2\ge d(d+1).                          \tag{14}
 \end{gathered}
$$

As in Section 5, lower $[K]F_+$ to $[u][i]F_+/i$ and raise $[k+B]V$ to $[m][i]V/i$. Use $[i]E_i^M=[T]E_{i-1}^M$ and lower $[u][T]F_+$ to $u[T-u+1]F_+$. We need
$$
            u[T-u+1]E_{d+1}^n F_+\succeq [T][m] E_{d-1}^n V .
$$
Insert $[d+1]$ in the bracket on the left by Section 3, producing $[A][d+1]/(d+1)$. Replace $[d+1]E_{d+1}^n$ by $[e-1]E_d^n$. Next insert $[d]$ in $[e-1]$, producing $[J][d]/d$. Use $[d]E_d^n=[e]E_{d-1}^n$ and factor out $E_{d-1}^n$. The required comparison follows from
$$
            \frac{u}{d(d+1)}[A][J][e]F_+\succeq [T][m]V .                     \tag{15}
$$
By (9) the three brackets on the left dominate $[S][S-1][q_2]$, first producing $[S][q_1]$. On the right use $[T]V\preceq C^\epsilon[S]V$ as before, apply (13), then $[m]Y\preceq C^\eta[S-1]Y$, $\eta=(S-1-m)\bmod 2$.

Set $Y_2=G(S-2,P+1)Z_i$, which admits shifts through $N-1$. Two factorial cancellations give
$$
     [S][S-1]F_+=[N+1][N]Y_2,\qquad
     [S][S-1]V=[P][P+1]Y_2 .
$$
Thus (15) follows if
$$
             [N+1][N][q_2]Y_2\succeq q_2 C^{\epsilon+\eta}[P][P+1]Y_2 .
$$
Choose $R_0$ from $P,P+1$ of the parity of $N+1$ and call the other $R_1$. By (8), $[N+1]Y_2\succeq[R_0]Y_2$. The $q_2$ lengths of $[N][q_2]$ have the parity of the lengths on the right in $C^{\epsilon+\eta}[R_1]$, since $q_2\equiv1+\epsilon+\eta\bmod2$ by substitution. These right lengths are at most $P+3$ with total multiplicity at most one. Each of the left lengths from $N-q_2+1$ to $N+q_2-1$ therefore dominates each right length after multiplication by $Y_2$, by $q_2\le S-4$ and (8). This proves (15) under (14).

## 7. Coverage of the unbounded ranges

Only $k<B+2d-2$ remains here. Recall
$$
             n\ge \rho(B-2)/2-i+2,\qquad
             m\le 2B+2h-i-4,\qquad B\ge\rho+2 .                              \tag{16}
$$

First suppose $\rho\ge20$.

- If $k\ge d$, take $u=1$ or $2$ as prescribed by parity in (12). Then
$$
 \begin{aligned}
        q_0-m&\ge(\rho/2-3)B-4\rho+12,\\
        S-1-2m&\ge(\rho/2-3)B-5\rho+13 .
 \end{aligned}
$$
Both are at least one by (16). Thus we can take $q=m$ or $m+1$ with the required parity. The remaining bounds in (12) follow since $q_0>0$, $m<S$ and $e\ge2$.
- If $k<d$, we have $h=\rho-1$ and $K\ge B-d+1\ge i+4$. Take $u=4$ or $5$ of the parity in (14). Here
$$
 q_1=n-3d+4-u-B,\qquad
 q_2=n-4d+7-u-2B\ge\rho^2/2-6\rho+7.
$$
Indeed $d=\rho-1-i$, so (16) gives $q_2\ge(\rho/2-2)B-5\rho+3i+8$. Four times the stated quadratic lower bound is at least $(\rho-2)(\rho-1)\ge d(d+1)$ from $\rho=20$ on. Also $q_2\le S-4$, $q_2<q_1\le S-1$, and $1\le e\le S-1$. The two integers $A,J$ are at most $S$ and their sum exceeds $S$, so both are positive. Finally $K\le\rho-2<S$ and $m\le S-1$ by (16). This proves (14).

Next suppose $4\le\rho<20$, $B\ge200$. Then $n\ge 2B-4$ using $i\le\rho-2$, $d\le17$ and $k\ge B-\rho+2$. Use (12) with $u=4d$ or $4d+1$ according to parity. We have $u\le69$, $d+u-1\le k$, $u\le e$ and $m\le2B+31$. Now $q_0\ge B-86$ and $S-1-m\ge B-37$. Take $q$ the largest integer of the required parity below or equal to both bounds $q_0,S-1-m$. Then $q\ge B-87$ and $4q\ge m$. This completes (12) since $c\ge4$.

For $4\le\rho<20$, $\rho+2\le B<200$ the [parameter check](ranges.py) runs through all $h=\rho-1,\rho-3,\ldots$ with $h\ge2$, $1\le i<h$ and
$$
          (\rho-h)B-\rho+2\le k<B+2d-2,\qquad
                     v=(k-\rho+hB)/2\ \text{integral}.
$$
The lower endpoint encodes $K\le\rho-2$. The program searches the choices in (12) or (14), checking all inequalities for each accepted certificate. Of [312,215 choices](ranges.txt), 311,151 use one step and 904 use two. The remaining 160 all have $h=\rho-1$. They still allow unbounded $P$.

## 8. The 160 fixed parameters

Here use (6) and (7) together. Define the genuine coefficients
$$
       A_1=E_i^M[k]E_d^n,\quad B_1=E_i^M[k+B]E_{d-1}^n,\quad
       C_1=E_i^M[\max(K,0)]E_{d+1}^n .
$$
Write $c_j=(z^j+z^{-j})/2$. The centered Pascal identity gives
$$
             F_+=c_S F+c_{P+1}G(S-1,P+1)Z_i .
$$
The last term is genuine by Section 3. Hence it suffices to check
$$
                     (A_1+c_S C_1)F\succeq B_1 V .                           \tag{17}
$$

For a symmetric coefficient polynomial $B_1$ with weights $b_\mu$, denote by $M_t(B_1)$ the polynomial obtained by sending each $\mu$ to $\mu-\operatorname{sgn}(\mu)t$, splitting zero equally between $t$ and $-t$. By the [two orientations of Pascal](../folded-products/Proof.md#51-matching-weights),
$$
           M_S(B_1)F=B_1 V+M_N(B_1)Y .
$$
We detail why $M_N(B_1)Y$ is genuine even with no bound on the radius of $B_1$. We have $b_2\ge b_0/2$, verified for all 160 choices. Use the coefficients $b_0/2$ from weight zero and equal amounts from weights $\pm2$ for the pair of shifts at $N,N-2$. Their sum times $Y$ is genuine by the identity with $[2]$ in the matching proof. At positive distances $j>N$ the remaining weights are $b_{N+j}$, decreasing weakly on the supported parity since $B_1$ is genuine. At $j=N$ the remaining weight is $b_{2N}$, and at $0\le j<N$ it is at least $b_{N+j}$, including at $N-2$. Thus one can subtract complete strings with highest weights at least $N$ until these high coefficients are exhausted. The remainder has nonnegative weights supported on $[-N+1,N-1]$, so the shift estimate for $Y$ finishes the argument.

For the remaining coefficient
$$
                        R=2A_1+2c_S C_1-2M_S(B_1)
$$
we use the same test for $F$. Check that $R$ has nonnegative symmetric weights of one parity. Take $l$ the first index of that parity strictly above $N$. Check that the weights from $l$ on decrease weakly and that each weight of the supported parity below $l$ at a nonnegative index is at least the weight at $l$. Removing complete strings above $N$ again gives the result. These conditions persist as $N$ increases, since every step only enlarges the permitted support of the remainder.

The [matching check](exceptions.py) verifies these tests at $N=S+40$ for all 160 choices. It finds a valid starting $P$ for each, between $h+3$ and 40 inclusive. For smaller $P=D+h$ satisfying (5), take $D\ge3$ odd, $1\le x\le\lfloor D/2\rfloor$, $y=D-x\ge i$. Check the full polynomial $A_1 F+C_1 F_+-B_1 V$ by Gaussian coefficients, without the lower bound (17). The [counts](exceptions.txt) give 240 products before multiplication by $Z_i$ and 1,012 comparisons afterward. Every comparison is genuine.

This finishes (4), hence (1). The proof uses only (5) in the unbounded comparison, the direct computation off (5), and the earlier results named in Section 2. In particular the alternating terms were compared at the common index $i$ before summing over it.
