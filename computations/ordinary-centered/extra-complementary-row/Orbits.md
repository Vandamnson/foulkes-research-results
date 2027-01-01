# Regrouping scalar exponents under the cap

Use the finite hypotheses and notation of [the main note](Proof.md), with $K\ge a/4$. We prove its inequality (6). Thus $N=a-1$, $W_j=S_\nu V_j$ with $V_j$ the centered permutation space, and $U_j$ is the full permutation space. The source pairing is
$$
       Z=\langle U_N\otimes P_{d_*}(N),W_N\rangle_N,\qquad
                   d_*=K+1-\lfloor E/2\rfloor .
$$
By (4) of the main note, $0\le d_*\le K+1-5T$. Recall that
$$
   T=\lfloor E/10\rfloor,\quad D=8\lceil K/T^2\rceil,\quad
   R=3T+\lceil K/T\rceil,\quad m_0=\lfloor\sqrt T/4\rfloor .
$$
We have $512DR\le a$, $m_0\ge32J^2\log(2a)$, $T\ge1024$, $K+2\le a^2$.

## 1. A comparison of stabilizers

The source counts orbits of scalar monomials of degree $d_*$ on $N$ positions with one marked position. Each orbit contributes $\dim W_N^H$ for its stabilizer $H$, by Frobenius reciprocity. On the target an unmarked monomial orbit on $a$ positions contributes $\dim W_a^{H'}$ for its stabilizer $H'$.

Retain $l$ nonempty classes of unmarked source positions, each taken from a different scalar exponent. We allow removing some positions from these classes. Let $H_0\le H$ be the product of the symmetric groups on the retained classes. The other positions beside the mark consist of $s'$ singletons and $r$ more positions to regroup. The target keeps each retained class, gives distinct exponents to the $s'$ singletons, the old mark and one new position, and groups the $r$ positions into blocks of size $D$ with a possible last smaller block. All blocks and retained classes get their own exponents, distinct also from the singleton values.

Thus $H'=H_0\times G$, with $G$ acting on the new blocks. Put $m=l+s'+r$. If
$$
               m_0\le l+s',\qquad m\le R ,
$$
then
$$
         \dim W_a^{H'}\ \ge\
           e^{-m}(a/m)^m D^{-r}\,\dim W_N^H .                        \tag{1}
$$

Indeed put $\omega=(q-\nu_{a-2},\ldots,q-\nu_1)$. Complementing in width $q$ and using the invariant metrics gives
$$
             W_N\simeq\operatorname{sgn}^q S_\omega V_N,\qquad
             W_a\simeq\operatorname{sgn}^q S_{(q,\omega)}V_a .
$$
The underlying spaces split as
$$
       V_N=Y\oplus\mathbb C^m,\qquad V_a=Y\oplus\mathbb C^{m+1},
$$
where $Y$ is the sum of the centered spaces of the $l$ retained classes and $H_0$ fixes their complements. The $G$-action on $Y$ is trivial. On $\mathbb C^{m+1}$ it is equivalent to the displayed block permutations with the remaining directions fixed. Indeed removal of the all-ones line removes just one trivial direction. There are at least $l+s'+1\ge J$ fixed directions outside these blocks.

Decompose the two Schur functors along their direct sums. A source term $S_\theta Y\otimes S_\eta\mathbb C^m$ before the sign twist has a target term $S_\theta Y\otimes S_{(q,\eta)}\mathbb C^{m+1}$ with the same multiplicity. In fact
$$
                c_{\theta,\eta}^{\omega}
                      =c_{\theta,(q,\eta)}^{(q,\omega)}
$$
by the equality up to translation of the skew diagrams obtained on deleting $\eta$ and $(q,\eta)$. Different pairs remain distinct.

For every contributing pair $\eta\subseteq\omega$. Thus $\eta_J\le q-a/2$ by the definition of $J$. By the Weyl dimension formula,
$$
 \frac{\dim S_{(q,\eta)}\mathbb C^{m+1}}{\dim S_\eta\mathbb C^m}
     =\prod_{i=1}^m\left(1+\frac{q-\eta_i}{i}\right)
       \ge \left(\frac a{2m}\right)^{m-J+1}\ge e^{-7m/8}(a/m)^m .
$$
For the last inequality use $J\log(2a)\le m/32$ and $\log 2<0.7$. Apply [the flag lemma](Flags.md) on the target's second factor for the required sign power, using $|G|\le D^r$. The condition on $Y$ is unchanged. Summation gives (1) since $\dim W_N^{H_0}\ge\dim W_N^H$.

## 2. Finding a cutoff with enough space

The unmarked source exponents have multiplicities $b_i$, $i\ge0$, with $\sum b_i=a-2$ and $\sum i b_i\le d_*$. Put
$$
                r(t)=\sum_{i\ge t} b_i,\qquad
                S(t)=\sum_{i\ge t}(i-t)b_i .
$$
There is an integer $T\le t<2T$ with
$$
                 r(t)\le D\qquad\text{or}\qquad
                         S(t)\ge r(t)^2/D .                          \tag{2}
$$
Otherwise $r=r(t)>D$ and $S(t)<r^2/D$ at every such index. Since $S(t-1)=S(t)+r$,
$$
 \sqrt{S(t-1)}-\sqrt{S(t)}
   =\frac{r}{\sqrt{S(t)+r}+\sqrt{S(t)}}
         > \frac{\sqrt D}{1+\sqrt2}.
$$
Summing would give $\sqrt K>T\sqrt D/(1+\sqrt2)$, impossible as $D\ge8K/T^2$.

## 3. Assignment to the target

Take the least $t$ in (2). The $r=r(t)\le K/T$ high positions will be put into the new blocks. Let $l$ count the occupied exponents below $t$. Keep each such class at its exponent, with a possible removal as follows. Set
$$
      s=\left\lfloor \frac{\min(T,\sqrt{T(r+1)})}{4}\right\rfloor .
$$
If $l<s$, remove $s'=s$ positions from the low classes, keeping each nonempty. Otherwise set $s'=0$. This is possible since $a-2-r-l\ge s$ by (2) of the main note. We have
$$
              m_0\le s\le l+s',\quad
              m=l+s'+r\le 2T+T/4+K/T\le R .
$$
Give the mark and the new position exponents $\lfloor9T/4\rfloor,\lfloor9T/4\rfloor+1$.

* If $l\ge T/4$ then $s'=0$. Give the high blocks the successive exponents starting at $t$, filling each block before the next. The number of blocks is $\lceil r/D\rceil\le T/8+1$, so all these exponents are below $\lfloor9T/4\rfloor$. Above the baseline $tr$, the cost is zero for $r\le D$ and otherwise at most $r^2/D$. This is at most the available $S(t)$.
* If $l<T/4$, place the $s'$ singletons at the lowest unused nonnegative exponents. This costs at most $2s^2\le T(r+1)/8$ since, when $s'>0$, $l<s$. Use the next unused exponents for the high blocks. They can all be taken below $3T/4$, since there are at most $l+s'+T/8+1<3T/4-1$ occupied or required levels. The high positions save at least $Tr/4$ compared with their original cost.

Take the first available labels or exponents whenever a choice is needed. The output is unmarked, has all exponents at most $4T$, and has total degree at most
$$
               d_*+9T/2+1+T/8\le K-2 .
$$

## 4. How much can land at one target?

Fix an output monomial orbit and parameters $t,l,r,s'$, hence $m$. The marked exponent of a source orbit has at most $K+1\le a^2$ possibilities. The $l$ retained exponents can be indicated among at most $l+s'+r/D+3$ output classes. Restoring the $s'$ removed positions to these classes amounts to a weak composition. Together these cost at most $2^{l+s'+r/D+3}2^{s'+l}$. Only multiplicities need to be recovered.

For $r>0$, sort the high exponents and add $1,\ldots,r$ in order. This gives distinct positive integers of sum at most $K+r(r+1)/2$. Counting ordered positive lists and dividing by $r!$ bounds the number of choices by
$$
     \frac1{r!}\binom{K+r(r+1)/2}{r}
                 \le \big(e^2(1+K/r^2)\big)^r .
$$
Here $\log^+ x=\max(0,\log x)$. Since $K\le RT$ and $r\le m\le R$,
$$
 \begin{aligned}
   r\log^+(K/r^2)
       &\le r\log(R/m)+r\log(m/r)+r\log^+(T/r)\\
       &\le r\log(R/m)+3(m-r)+(2\log4-2)r+2 .
 \end{aligned}
$$
Indeed $r\log(m/r)\le m-r$. For $1\le r<T$, put $u=\sqrt{T/r}/4$. Then $ru\le s+1\le m-r+1$, and
$$
       r\log(T/r)=2r(\log4+\log u)
            \le 2(m-r+1)+(2\log4-2)r .
$$
For $r\ge T$ the term $r\log^+(T/r)$ vanishes. At $r=0$ the high list is empty and all its log costs are zero. Altogether at most
$$
                         a^2 e^{4.5m}(R/m)^r                       \tag{3}
$$
source orbits occur at this output and these parameters. Indeed after extracting $a^2(R/m)^r$ the logarithm of the bound is at most
$$
 (3+2\log2)(m-r)+(5+1/8)(\log2)r+2+3\log2\le4.5m
$$
by $D\ge8$, $\log2<0.7$ and $m\ge m_0> 42$.

Multiply (3) by the reciprocal of the factor in (1). The contributions of all these sources are bounded by the target contribution times
$$
       a^2 e^{5.5m}(DR/m)^r(m/a)^m
        \le a^2 e^{5.5m}(DR/a)^m\le a^2 e^{-0.7m}
$$
since $9\log2>6.2$. This conclusion also holds if the target contribution vanishes by (1). There are at most $a^4$ parameter tuples since each of the four indices is in $[0,a-1]$, and $m\ge32\log(2a)$. Thus the sum over each output orbit uses at most $a^{-10}$ times its contribution. Writing $P_j^{\le4T}(a)$ for the degree $j$ space of scalar monomials with each exponent at most $4T$, we obtain
$$
                 a^{10} Z\le
        \sum_{j=0}^{K-2}\langle P_j^{\le4T}(a),W_a\rangle_a .         \tag{4}
$$

## 5. Centering without exceeding the cap

Let $R_u^{\le c}(a)\subseteq P_u^{\le c}(a)$ be the space of simultaneous-translation-invariant polynomials. The scalar spaces at cap $4T$ are the weight spaces of $(\operatorname{Sym}^{4T}\mathbb C^2)^{\otimes a}$ by homogenizing at each position. The raising operator is the sum of scalar derivatives. Since $2K<4Ta$, the binary strings give a permutation module identity
$$
              P_j^{\le4T}(a)\simeq\bigoplus_{u=0}^j R_u^{\le4T}(a)
                                   \qquad(0\le j\le K-2).
$$
The permutations commute with the binary action. In each string through degree $j$ we count the highest line at its initial degree $u$.

For each $u\le K-2$, multiply by a nonzero symmetric translation-invariant polynomial of degree $K+1-u\ge3$. For even degree $2v$ distribute $v$ squares of scalar differences among $\lfloor a/2\rfloor$ disjoint pairs as evenly as possible and average their product over permutations. This is nonzero on distinct real inputs. For odd degree use this construction in degree three less and multiply by $\sum_i(x_i-\bar x)^3$, with $\bar x=a^{-1}\sum_i x_i$. The cubic is nonzero for $a\ge3$. The increase in the cap is at most $4(K+1)/a+5$, since $\lfloor a/2\rfloor\ge a/4$. By (4) of the main note,
$$
                      4T+4(K+1)/a+5\le E .
$$
Hence multiplication embeds each summand separately into $R_{K+1}^{\le E}(a)$. No disjointness of these images is assumed. There are fewer than $(K+1)^2$ summands over the degrees $j$ in (4). As $(K+2)(K+1)^2\le a^{10}$, this yields
$$
           (K+2) Z\le\langle R_{K+1}^{\le E}(a),W_a\rangle_a ,
$$
which is (6) of the main note. $\square$
