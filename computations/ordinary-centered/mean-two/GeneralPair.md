# Comparing the relations at varying starting degrees

Work over the complex numbers. Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j]=(z^j-z^{-j})/(z-z^{-1})$, $G(n,p)=\operatorname{Sym}^p U_n$, $E_i^M=G(i,M-i)=\bigwedge^i U_{M-1}$. Negative Gaussian arguments give zero. For $j>0$ we have $[j]=U_{j-1}$. We write $A\succeq B$ for a genuine character difference, allowing nonnegative rational multiplicities in intermediate estimates.

## 1. The binary comparison

Take integers
$$
  2\le r<M\le R\le m,\quad m\ge5,\quad
  s=m+1+r,\quad B=s-M+1,\quad K=r(B-1)-R.
$$
Take $1\le x<y$ with $D=x+y$ odd. Define
$$
   D_h=G(s+x,y)G(s,x+h)-G(s+y,x)G(s,y+h),\qquad
   Z_i=G(x+i,y-i)-G(y+i,x-i).
$$

**Proposition.** We have
$$
  [\max(K,0)]E_r^M D_r+
           \sum_{h=1}^{r-1}(-1)^{r-h}[hB-R-r]E_h^M D_h \succeq0.            \tag{1}
$$

We use the [common-root identity](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference)
$$
   E_h^M D_h=
       \sum_{i=1}^{\min(y,h)}
          E_i^M E_{h-i}^{M-i}G(s-i,D+h)Z_i.                               \tag{2}
$$
For $K\ge r-1$, [the Gaussian cancellation](../shared-row/Proof.md#3-cancelling-the-alternating-sum) applies unchanged. In its formulas (5) and (11) replace $2v$ by $R$ and $\rho$ by $r$, keeping the indicated $M$. It gives
$$
 \sum_{i=1}^{\min(y,r)} E_i^M Z_i
  \sum_{j=0}^{r-i}
  [K-r+i+j(M+D+1)] E_{r-i-j}^{M-i-1-j}G(s-i-j,D+r).                       \tag{3}
$$
All lengths are nonnegative. For clarity, the product estimate (10) of [the boundary argument](../boundary-generators/Proof.md#4-signs-of-the-occupied-terms) uses only $n=s-i-j\ge5$, $2\le r\le M-1\le n-2$ and $P=D+r$. At $D=3$ use $[M](U_2-U_0)\succeq0$ for $i=1$, and for $i>x$ there is no subtraction. When $D\ge5$ the cases $r\ge3$ are exactly in the stated parameter range of its product calculation. At $r=2$ we use the direct sign argument below when $K\le B$, and otherwise explain the remaining case separately.

At $r=2$, $K\le B$, the two terms in (1) are separately genuine. Indeed $D_2$ is genuine by [positive twists](../odd-exterior/Proof.md) and [adjacent twists](../adjacent-twists/Proof.md). At twist one, $[M]D_1$ is genuine by the [first twist comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist) and $[M](U_2-U_0)\succeq0$ at the adjacent gap. For $K>B$, use (3). For $r=2$ the product argument just cited applies with the same parameters, including $M-1\le n-2$ in the endpoint estimate and $n+P<280$ if $n\le8$ and $D\le257$. The check on the 40 exceptional Gaussian pairs there starts at $r=3$. For $r=2$ we give the corresponding small supplement in [general_pair.py](general_pair.py), testing $6\le n$, $3\le M\le n-1$, $P=2x+3$ at every such pair with $x\ge2$.

We can thus assume
$$
   r\ge3,\qquad K\le r-2,\qquad B\ge r+2,\qquad
   \delta=m-R\in[0,B-r-2],\qquad R\ge r(B-2)+2 .                            \tag{4}
$$
If $D\le11$ and $s+D<54$, [general_pair.py](general_pair.py) sums (1) by direct evaluation in the two orientations with weight subtraction. The ranges are exactly (4) with $r<M\le R$, $s=R+\delta+1+r$, $M=s+1-B$, $D=3,5,\ldots,11$, $1\le x\le(D-1)/2$, $s+D<54$. All [11,451 comparisons](general_pair.txt) pass. Henceforth $D\ge13$ or $s+D\ge54$.

## 2. Consecutive twists

Follow [the paired comparison](../all-occupied/Proof.md#2-separating-the-pairs-of-twists). Pair $h$ with $h-1$ for $h=r-1,r-3,\ldots$ down to $h\ge2$. An unpaired $h=1$ is positive as in the $r=2$ case. For a pair the positive bracket length at $h$ is
$$
                 k=R+r-hB=(r-h)B-K\ge B-r+2\ge4 .
$$
On applying (2), any isolated $i=h$ gives a genuine contribution by the estimates below. For $1\le i\le\min(h-1,y)$ set
$$
 \begin{gathered}
  d=h-i,\quad n=M-i,\quad S=s-i=n+B-1,\quad P=D+h,\quad N=S+P,\\
  e=n-d+1,\qquad T=n+1,\qquad m_*=k+B+i-1,\\
  F=G(S,P)Z_i,\quad V=G(S,P-1)Z_i,\quad Y=G(S-1,P)Z_i,\quad
  F_+=G(S,P+1)Z_i .
 \end{gathered}
$$
After factoring out $E_i^M$ the pair gives
$$
        [k] E_d^n F-[k+B]E_{d-1}^n V .                                     \tag{5}
$$
Only at $h=r-1$ can we also use $[\max(K,0)]E_{d+1}^n F_+$ at index $i$ from the top twist. We will never use a top summand twice.

The products $F,Y,F_+$ admit all symmetric shifts through the sum of their two Gaussian indices. This also holds for $G(S-1,P+1)Z_i$, $G(S-2,P+1)Z_i$ and, if $h\ge3$, for $V$. Indeed apply [Theorem 2 of the shift argument](../folded-products/Proof.md#1-claims). For $i>x$ use the result with no exterior difference, then multiply by the genuine $Z_i$. For $i\le x$, $Z_i$ sums the successive exterior differences from $x-i+1$ through $\min(x+i,y-i)$ on $U_{D-1}$. The first Gaussian index is at least $m\ge r(B-2)+2\ge11$. The second exceeds $D$ and is at least five. Their sum is at least $s+D-1$, and either that is at least 53 or $D\ge13$. This verifies also the claims on isolated positive terms by taking $i=h$ or the top twist individually.

## 3. The large lengths and the third site

Suppose
$$
                         k\ge B+2d-2 .
$$
Put $k_0=B+2d-2+\epsilon$ with $\epsilon=0,1$ chosen so $k_0\equiv k\bmod2$. Since $k+B=M-(h-2)B-2-\delta<S$, the shift estimate gives $[k]F\succeq[k_0]F$. Keep the first and last $d$ monomials of $[k_0]$ and use $[d]E_d^n=[e]E_{d-1}^n$. Thus (5) is genuine if
$$
            (z^t+z^{-t})[e]F\succeq[k+B]V,\qquad t=k_0-d .
$$
Apply [the Pascal matching rule](../folded-products/Proof.md#51-matching-weights). The two translated copies of $[e]$ cover their parity through radius $e-1+t=S-1+\epsilon$. Indeed $e\ge t$, since
$$
              n=R+\delta+r+2-B-i\ge(r-1)B-r-i+4 ,
$$
and $i\le r-2$, $d\le r-2$. Assign each weight $\mu$ of $[k+B]$ to $\mu-\operatorname{sgn}(\mu)S$, splitting zero equally between $\pm S$. There is no overlap since $k+B<S$. The parities agree, and $\mu=0$ can occur only for $\epsilon=1$. The bracket has length at least three, so the weight-two test of that rule holds. This gives the assertion.

For $r=3$ the sole remaining case is $h=2$, $i=d=1$, $k=B-1$, $K=1$. Now $n=2B+\delta$ and $S=n+B-1$. The coefficient $[k][n]$ covers its parity through $S-2$. The same assignments from $[k+B]=[2B-1]$ work except at zero, which requires $(z^S+z^{-S})/2=c_S$. The top term $E_2^n F_+$ supplies $c_S F$. Indeed $F_+=c_S F+c_{P+1}G(S-1,P+1)Z_i$ by centered Pascal. The latter summand is genuine, and $E_2^n$ contains $U_0$ for even $n$ and $U_2$ for odd $n$, by the two-factor decomposition. In the latter case $c_S(U_2-U_0)=c_{S-2}+c_{S+2}$ has genuine product with $F$ by the shift estimate. This finishes $r=3$ as well.

## 4. Shorter lengths

Assume $r\ge4$, $k<B+2d-2$. In particular $h\ge3$ except possibly when $h=2$ and $r\ge5$. That possibility would give $k\ge3B-r+2>B+2d-2$, so $h\ge3$. The hypotheses for the estimates in [Sections 5 and 6 of the paired comparison](../all-occupied/Proof.md#5-a-comparison-using-one-step) are therefore available. Those estimates are character inequalities in $n,S,B,d,h,i,k$ using only the stated shifts, $n=M-i$, $h=d+i$, $S=n+B-1$, and for two steps $K=B-k$ at $h=r-1$. In particular they are independent of any prior parametrization of $M$. We check their remaining numerical hypotheses.

Write
$$
    n\ge(r-1)B-r-i+4,\qquad
    m_*\le 2B+2h-i-4\le2B+2r-i-6 .                                         \tag{6}
$$

**One step.** If $k\ge d$, the criterion (12) there asks for $u,q$ with
$$
 \begin{gathered}
 d+u-1\le k\le S,\qquad d+u-1\equiv k\bmod 2,\quad 1\le u\le e,\quad
 L=n-h+3-u\ge1 ,\\
  1\le q\le q_0=L+T-S,\qquad q\equiv q_0\bmod2,\quad
  q+m_*\le S-1,\qquad c q\ge m_* ,
 \end{gathered}
$$
where $c=1$ for $u\le2$ and $c=u/d$ otherwise. When $r\ge6$ or $r=5,B\ge11$, take $u=1,2$ as prescribed by parity. By (6),
$$
 q_0-m_*\ge (r-4)B-4r+16-u,\quad S-1-2m_*\ge(r-4)B-5r+i+14.
$$
Both are at least one. Thus $q=m_*$ or $m_*+1$ works and $L>0$, $e\ge2$.

When $r=4,B\ge11$, $h=3$, take $u=4,5$ if $i=1$ and $u=3,4$ if $i=2$, according to the same parity. We have $k\ge B-2$ and $c\ge2$. Here $n\ge3B-i$, $q_0\ge 2B-6$, $S-1-m_*\ge 2B-5$ by (6). Thus one of $q=2B-7,2B-6$ suffices since $m_*\le2B+1$. For $r=4,5$ and $B\le10$, [general_pair.py](general_pair.py) checks all $r+2\le B\le10$, $0\le\delta\le B-r-2$, the stated $h,i$, and $(r-h)B-r+2\le k<B+2d-2$. The certificate routine in [ranges.py](../all-occupied/ranges.py) verifies (12) for all 240 possibilities.

**Two steps.** Suppose $k<d$. Then $h=r-1$ since otherwise $k\ge3B-r+2>d$. Also $r\ge7$, since $4\le k< d\le r-2$. Take $u=2$ or $3$ so $i+u-1\equiv K\bmod2$. We have $K=B-k\ge B-r+2+i\ge4+i$ and $K\le r-2$. For criterion (14) there put
$$
 A=T-u+1-d,\quad J=e-d,\quad
 q_1=A+J-S,\qquad q_2=q_1+e-(S-1).
$$
Then
$$
 q_2=n-4d+7-u-2B
       \ge (r-3)B-5r+3i+15-u \ge(r-3)^2.
$$
Thus $u q_2\ge d(d+1)$. The formulas give $e\le S-1$, $q_2\le S-4$, $q_2<q_1\le S-1$ and $A,J\le S$, with $A,J$ positive since their sum exceeds $S$. Finally $m_*\le S-1$ follows from (6). This proves (14), covering the negative part of (5) by the top term. The positive part is genuine by the shifts.

This finishes (1) in every case.
