# A fixed interval independent of the number of bottom rows

Research draft of 25 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification of the proposed proof and its project inputs are pending. Work over $\mathbb C$.

## 1. Statement

Fix the gap $g\ge1$, the number $r\ge0$ of omitted rows, and integers $m_0,K\ge0$. Let $b=a+g$, $p_0=b+m_0$, and $\lambda\vdash ab$ with at most $a$ rows, padding with zeros. Write
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
$$
Longer partitions have $S=0$.

**Theorem 1.** Suppose $m_0+g\ge2$. For some $\eta>0$ and all sufficiently large $a$,
$$
       \boxed{\quad
       \sum_{i\le a-r}\big((p_0-\lambda_i)_+
                              +(\lambda_i-p_0-K)_+\big)\le\eta a
                       \quad\Longrightarrow\quad S\le T .\quad}               \tag{1}
$$
The allowance and onset can depend on all four fixed integers. They are nonexplicit.

In particular at **every fixed gap $g\ge2$** one can take the interval $[b,b+K]$ with any fixed number of bottom rows omitted. At gap one one may take $[b+1,b+1+K]$ at either parity. The [preceding result](../odd-support/Proof.md#1-statement) and the [even comparison](../bottom-weights/Proof.md#1-a-one-sided-bound) used lower endpoint $b+r-2$, with constants uniform in the allowed gaps. Here one can fix the lower endpoint offset independently of $r$. The unrestricted conjecture remains open.

## 2. Choosing the interval

Take a sequence of failures with $a\to\infty$ and cost $o(a)$, as would follow by negating the uniform constants. Pass to limits for the bottom parts divided by $a$. Each limit is at most one since a larger limit forces excess of order $a^2$ above the interval. Move all leading bottom rows with limit one into the counted rows. This costs $o(a)$. Let $t$ be the remaining number, with bottom $\delta$ and $\Delta=|\delta|$. If $t\le1$ then the full deficit from $(b^a)$ is at most $b+o(a)$, covered by [the uniform increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities), Corollary 2. Hence $t\ge2$ and $\delta_1/a$ has limit strictly below one.

For each of the $K$ columns above $p_0$ in the counted rows take limits of their lengths divided by $a$. Increase $p_0$ by the number of leading columns with limit one. This gives $p=b+m$, still with total deficit $o(a)$, and with upper endpoint unchanged. Put $f=t+g$, $s=m+g$. If $m\ge t-1$ the [higher one-sided result](../rotation-sites/Proof.md#1-a-one-sided-bound-for-every-gap) applies. If $m=t-2$ and $s\ge3$, then $f=s+2\ge5$ and the two preceding interval results cited after (1) apply. We may thus take
$$
              (s\ge3,\ f\ge s+3)\quad\text{or}\quad(s=2,\ f\ge4) .                   \tag{2}
$$
Take $m$ and the parity fixed on a subsequence.

Let $\alpha,\beta$ list the positive excesses and deficits from $p$ in the counted rows in decreasing order, $J=|\alpha|$, $E=|\beta|$. Write
$$
        \alpha'=(\gamma,\sigma),\qquad |\sigma|=H,\qquad E+H=o(a),
        \qquad \gamma/a\to\tau,\quad 1>\tau_1\ge\cdots\ge\tau_k>0,
$$
splitting after the $k$ columns with positive limits and allowing $k=0$. Write $\bar\delta=\lim\delta/a$. We have
$$
                      ma+J-E+\Delta=tp,\qquad sb+J-E+\Delta=fp .              \tag{3}
$$

## 3. The parity inequalities

Use [the odd model](../odd-support/Proof.md#2-a-fixed-dimensional-statement) or [the even model](../paired-sites/Proof.md#2-the-two-families) with the shifts given by (3). In source and target take $(v,n)=(t,m),(f,s)$ at $a,b$ sites, respectively. A site has space
$$
      \operatorname{Sym}^{n+i-j}\mathbb C^v\otimes
          \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^j W,
             \qquad\text{parity }p+i\bmod 2 .                                  \tag{4}
$$
Only nonnegative degrees occur. Use row blocks $U,V$ and deficit alphabet $W$ with labels $\gamma,\sigma,\beta$, of dimensions their lengths. Impose replacements $A$ of $W$ by core letters, contractions $B,C$ of core and deficit letters respectively against the row letters, and additions $D$ from $V$ to $U$. Use highest types on the indicated blocks. These highest conditions with the additions give the original transposed excess label. The core highest type is
$$
                \mu_v=(p-\delta_v,\ldots,p-\delta_1)
$$
by (3), padding the bottom by zeros. Indeed $\delta_1<p$ eventually, the length conditions are unchanged, and transposing the excess alphabet at shift $p$ gives the sign in (4). Pairing with $\mathbb S_\delta\mathbb C^v$ for special linear invariants is equivalent to imposing $\mu_v$. We use this equivalence before applying any free-space bound.

An initial site uses only $U$ and core letters. All noninitial sites together have total count and degrees $O_{t,m,k}(E+H)=o(a)$ in the source, and the exterior initial sites have bounded total cost. The rest have row subsets of the same parity as $p$, with each index used at most once per site. On a source weight monomial, summing the distances of these subsets from any opposite-parity subset gives
$$
             d(A)=\sum_{i\in A}(1-\tau_i)+
                        \sum_{i\notin A}\tau_i\ge1 .                         \tag{5}
$$
Indeed every distance is at least one and the normalized incidence sums tend to $\tau$.

At $s=2$ use [the endpoint modifications](Quadratic.md) in every interior and edge argument below. In particular the first row sector with positive row degree can now consist of cubic forms.

If every inequality is strict and $k\ge3$, use [the odd interior comparison](../odd-support/Proof.md#2-a-fixed-dimensional-statement) at odd $p$ and [the even interior comparison](Even.md#1-the-interior) at even $p$. For $k=0$ a positive source requires even $p$ and [the empty-site case](Even.md#2-no-long-columns) applies. At $k=1$ one of (5) fails. At $k=2$ the two opposite-parity subsets are complementary and their distances sum to two. Thus it remains to treat equality.

## 4. All equality cases

For a given size $j$ the least distance occurs at the first $j$ indices since the weights are decreasing. Thus equality holds at some initial segment. Its distance is the limit of the total absolute deviation divided by $a$ at the **odd** width $p+j$, since the finite cost there is
$$
                      J+E+j(a-t)-2\sum_{i=1}^j\gamma_i .                     \tag{6}
$$

Give priority to $j=0$ in case of ties.

* If $j=0$, then $p$ is odd and $J/a\to1$. The [single-site argument](Edges.md#2-odd-width-and-no-shift) applies.
* If $j=1$, then $p$ is even and $J/a\to2\tau_1$. The [empty and pair argument](Edges.md#3-even-width-and-one-shift) applies.
* If $s=2$ and $j=2$, then $p$ is odd. Use [the two-matrix comparison at the endpoint](Two.md).
* In all other cases with $j\ge2$ put $m'=m+j$. The deficit at $p+j-1$ divided by $a$ has positive lower limit since it is at least $(a-t-\gamma_1)/a$ after normalization. If $m'\ge t$, omit $m'$ bottom rows, which can only decrease the absolute cost at $p+j$. Now [the two-sided comparison](../odd-dual/Proof.md#1-statement) applies with $r=m'$ since $m'+g=s+j\ge5$. If $m'<t$ and $m'\ge4$, use [Theorem 2 of the padding argument](../moment-padding/Proof.md#1-result). For $m'=2,3$ use its [fixed-gap extension](Edges.md#4-shifts-of-two-or-more).

These alternatives exhaust (5), proving Theorem 1. $\square$

## 5. Positive source and a growing outlier

Here is a family to which the strict interior argument applies. Fix $r\ge4$, $g\in\{2,4\}$ and an even $K\ge4$. For $v\ge1$ integral set
$$
        b=2K(r-1)v,\quad a=b-g,\quad q=3(r-1)v,\quad w=2\lfloor\sqrt v\rfloor.
$$
Take the padded partition
$$
       \lambda=\big(b+K+w,\ (b+K)^{q-1},\
                        b^{a-r-q-1},\ b-w,\ (b-Kv)^{r-1},\ 0\big).          \tag{7}
$$
There are enough rows since $a-r-q=(2K-3)(r-1)v-g-r\ge1$. The excess above $b$ is $Kq+w$, equal to $b+(r-1)Kv+w$. Thus the area is $ab$. At $m_0=0$ the cost in (1) is $2w=o(a)$. In contrast the following three costs are linear.

* Including one more bottom row at width $b$ adds $Kv$ deficit.
* At width $b+r-2$ the deficit through row $a-r$ is at least $(r-2)(a-r-q)$.
* The total excess above $b$ divided by $a$ tends to $3/2$.

The largest part exceeds $b$ by an unbounded amount.

**Positivity.** Every part is even and $b$ is even. Pair adjacent columns of equal height. In each pair of height $h$ put the next $h$ distinct slot indices in the cyclic list $1,\ldots,a,1,\ldots$ and use the square of the minor on those slots and the first $h$ letters. Each slot occurs in $b/2$ pairs because there are $ab/2$ positions. This product of squares is highest of type $\lambda$ on $a$ slots of degree $b$. Its permutation sum stays highest and is nonzero. At a real matrix with all these flag minors nonzero, for example a matrix of powers starting at power zero of distinct real numbers in the slots, every summand is positive. This gives $S\ge1$.

**Growth.** We have $t=r$, $m=0$, $s=g$, $f=r+g$, $k=K$ and $\tau_i=3/(2K)$ for every long column. For odd sets the smallest distance is at a singleton, with value $5/2-3/K>1$. Write
$$
  B(v_0,n)=\sum_{0\le i\le K,\ i\ {\rm even}}
                 \binom{v_0+n+i-1}{n+i}\binom Ki .
$$
The two estimates in [the even interior](Even.md#1-the-interior) give, for all sufficiently large $v$,
$$
 \frac{T}{S}\ \ge\ c_{g,r,K}\, a^{B(f,g)-B(r,0)-3-K/2-f^2-K^2-\binom r2},
                      \qquad c_{g,r,K}>0 .                                  \tag{8}
$$
The exponent is positive. At $r=K=4$ it equals $1080$ for $g=2$ and $16874$ for $g=4$.
The constants in (8) need not be effective or uniform in $r,K$. The example permits $w=0$ throughout, in which case the counted rows have exactly the two lengths $b,b+K$.

## 6. Consecutive powers

For an example at the adjacent gap, let $v\ge3$ and put
$$
   b=12v,\quad a=b-1,\quad r=7,\quad q=6v+4,\quad w=2\lfloor\sqrt v\rfloor.
$$
Use
$$
      \lambda=\big(b+6+w,\ (b+6)^{q-1},\ (b+2)^{a-8-q},\
                         b+2-w,\ (6v)^6,\ 0\big).                           \tag{9}
$$
Indeed $a-8-q=6v-13\ge0$ and $2(a-7)+4q=48v=6(b-6v)+b$. Again $S\ge1$ by the product of squares. The cost for $[b+2,b+6]$ is $2w$. The limiting four column lengths are all $1/2$, so every distance in (5) equals two. At the earlier lower endpoint $b+r-2=b+5$ the deficit is at least $3(a-7-q)$, asymptotic to $3a/2$. Even after omitting six rows the deficit at $b$ is at least $6v$.

Here $f=8$, $s=3$ and the same estimates give
$$
       T/S\ \ge\ c\,a^{B(8,3)-B(7,2)-3-2-64-16-21}
$$
for a positive constant $c$ and all sufficiently large $v$, with $K=4$ in $B$. No assertion about the rank of a particular comparison map is used in either example.
