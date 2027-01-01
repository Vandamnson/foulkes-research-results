# The scalar comparison when the number of labels can be below the degree

All modules are over $\mathbb C$. Use $V_m,R_j(m),J_d(j,m),F_e(m),A_e(m)$ and $\langle-,-\rangle_m$ as in [the earlier budget](../sign-interpolation/Budget.md). Fix $\nu$ of width $q$. Assume
$$
    D\ge2,\qquad 2\le q\le2D,\qquad K\ge\max(2^{18},10D),
    \qquad N=K+q-D,\qquad f=\lfloor K/4\rfloor .
$$
Use the following scalar modules. The first power tested is now four.
$$
 \begin{aligned}
       R&=\bigoplus_{j=0}^{K-1}R_j(N),&
       L&=\bigoplus_{t=0}^K J_{2K+2-D-t}(t,N),\\
       C_e&=\bigoplus_{t=0}^K C_{e,t},&
       C_{e,t}&=\begin{cases}
          R_t(N+1),&K-t+e\le3,\\
          J_{K-t+e+1}(t,N+1),&K-t+e>3 .
       \end{cases}
 \end{aligned}
$$

**Proposition.** One has
$$
    \sum_{e=1}^f\langle C_e,A_e(N+1)\rangle_{N+1}
             +\langle L,F_f(N)\rangle_N
        \le \langle R,F_f(N)\rangle_N.             \tag{1}
$$

## 1. Errors from the finite first row

Work at $1\le e\le f$. The multiplicities in $A_e$ at a Specht tail $\kappa$ of size $c$ agree at $N$ and $N+1$ by [the stability lemma](../simultaneous-powers/Charge.md#2-stability-of-the-transverse-coefficients). Indeed $c\le e$, $e+c\le N$ and $e+q\le N$. Use the [tableau count](../simultaneous-powers/Charge.md#3-the-scalar-inequality) by cost before centering, multiplying by $1-z$ to center. For each ideal in the formulas the threshold $d$ satisfies $2t-1\le m(d-1)$ for the corresponding $m=N$ or $N+1$ and $t\le K$.

Put
$$
                  P=D+c,\qquad V=D+2c,\qquad
                  R_0=N-c-\kappa_1\ge K-V ,
$$
using zero for the first part of an empty tail. Write $p_2(P)$ for the number of ordered pairs of ordinary partitions of combined size at most $P$, including the empty pair.

Consider a fixed standard tableau of $\kappa$. As in [the earlier calculation](../sign-interpolation/Small.md), write $v,h$ for the minimum positive cost and maximum of its lower tableau, with $h\le c\le v\le c(c+1)/2$. Other words add a partition $\gamma$ of length at most $c$, giving cost $v+|\gamma|$ and maximum $h+\gamma_1$. For $c=0$ use $v=h=0$ and empty $\gamma$. First count an arbitrary partition of positive first-row entries independently of the lower tableau. This free count could include a first row with too few zeros. We bound the resulting errors.

* In $R$ the sum over scalar degrees cancels $1-z$. We need nonnegative tableaux of cost $K-1$. A free pair gives a valid tableau if its top partition has at most $R_0$ parts. Among the others, conjugate the top partition and remove its largest part, which is at least $R_0+1$. This leaves a pair of size at most $K-v-R_0-2\le D+c=P$ since $v\ge c$ and the deleted part is recovered from total cost. Hence the loss is at most $p_2(P)$.
* For $C_e$, put $t=K-m$ in a summand. The actual count after centering is bounded above by the free count after centering plus the number of invalid free pairs in the subtracted degree $t-1$. This uses the same entry threshold in both degrees, or no threshold in the first case defining $C_{e,t}$. Every invalid term again has more than $R_0$ positive top entries, hence costs at most $p_2(P)$ choices by the same deletion. Also $m\le P$ is necessary. The total extra cost is at most $(P+1)p_2(P)$.
* For $L$ keep just the positive count before centering and ignore the length restriction on the first row. At $t=K-m$ one of the two maxima must reach $K+2-D+m$. Remove the largest part on a witnessing side (first row first in a tie). The remaining pair has size at most $D-2-2m-v+h\le D-2-2m$. The side, the remainder and $m$ recover the data. This costs at most $D p_2(P)$.

All three errors vanish if $v>V$. Indeed in the first two bounds the positive first row then has length at most $R_0$, while in the third $v-h>D$.

## 2. Comparing the free counts

Let $X=K-v$. Removing first-row ones by the factor $1-z$ in the free count, the cost of $C_e$ is
$$
 m+|\lambda|+|\gamma|=X,\qquad
                 \max(\lambda_1,h+\gamma_1)\ge m+e+1,                \tag{2}
$$
with $\lambda$ having parts at least two and $\ell(\gamma)\le c$. Omit the inequality when $m+e\le3$. Empty first parts are zero. The supply in $R$ is the same count at $X-1$ with no inequality (restore $m$ ones in the first row).

For $c>0$ the baseline exclusions
$$
                   \lambda_1\le m+c,\qquad \gamma_1\le m
$$
reduce the count at $X$ to the unrestricted count at $X-1$, by [the Gaussian identity](../simultaneous-powers/Charge.md#the-unrestricted-top-partition). These fail the displayed inequality in (2). For $c=0$ use the exclusions obtained from partitions of $K$ without ones by deleting a largest part and setting $m$ equal to that part. These have $\lambda_1\le m$ and likewise give exactly the required reduction.

At $m+e\le3$ at most $9(K+1)$ baseline exclusions can be lost. There are at most three values of $m$, at most three choices of $\gamma$ because $m+c\le3$, and at most $K+1$ choices of the twos and threes making up $\lambda$ since their total is prescribed. This also bounds the empty tail. For $c\ge2$ the same bound also includes the additional exclusions from Section 3 below. Indeed at $e=c=2$ and $m=0,1$ the partitions $\gamma$ of length at most two with $\gamma_1\le m+1$ number three and six respectively. At $e=3$, only $m=0$ matters and there are at most four such partitions of length at most $c\le3$. Here $e\le3$ forces $v\le c(c+1)/2\le V$.

The resulting deficit per tableau is bounded by
$$
            B(Y)=(2Y+2)p_2(Y)+9(K+1)\qquad(Y\ge P)
$$
and vanishes for $v>V$. Here the subtracted degree in $C_e$ also satisfies the sharper bound $K-v-R_0-2\le P$ from Section 1. We give extra exclusions when $h<e$ to supply a surplus. They are disjoint from the baseline.

## 3. Small Specht tails

Take $2\le c\le D+4$, $h<e$, and put
$$
        Y=D+\min(e,D+4),\qquad V_*=D+2\min(e,D+4) .
$$
For $v\le V_*$ we construct at least $3B(Y)$ extra exclusions. In addition to the baseline we count triples failing the inequality of (2), including in the omitted degrees already allowed for in Section 2. Take the triples with
$$
                    \lambda_1\le m+c,\qquad \gamma_1=m+1 .
$$
By [the second Gaussian sum, equation (8)](../simultaneous-powers/Charge.md#restoring-the-finite-bound-on-the-first-row) their number equals the number of pairs of partitions of total size $X+1$ in which the first has parts between two and $c-1$, and the second is nonempty with parts at least two. Indeed the generating series in $X$ is
$$
             z^{-1}(1-z)P_{c-1}(z)\big((1-z)P_\infty(z)-1\big),
            \qquad P_j(z)=\prod_{i=1}^j(1-z^i)^{-1}.
$$

Take a pair $(\alpha,\beta)$ of total size at most $Y$. Leave the first output partition empty. In the second start with $2a$ for each part $a$ of $\alpha$ and $2b+1$ for each part $b$ of $\beta$, then replace each value by its image under the increasing bijection of the integers at least two onto those avoiding
$$
                       40,\ 41,\ 128,\ 129,\ldots,137 .
$$
This uses at most $3.2Y$ weight. Indeed an increase by two first occurs at input value $40$, from a part at least $20$. An increase by twelve first occurs at $126$, from a part at least $63$. The increase is at most one fifth of the original part. Thus at least
$$
                 X+1-3.2Y\ge K-3D-7-3.2(2D+4)\ge0.06K-20
$$
weight remains.

Use each of $128,\ldots,137$ with multiplicity from zero through $\lfloor K/50000\rfloor$ to distinguish $30K$ choices. Indeed $(K/50000)^{10}>30K$ at $K\ge2^{18}$. The cost is at most $1325K/50000$. Fill the remaining weight by $40$ and $41$, possible since at least $1600$ remains (choose the number of $41$'s between zero and $39$ by the residue modulo $40$). This encoding is reversible by separating the reserved parts, applying the inverse bijection and reading parity. The construction gives $30Kp_2(Y)\ge3B(Y)$ extra exclusions.

For $c=0,1$ with $h<e$ we use a separate construction because the factor $(1-z)P_{c-1}$ above counts partitions without ones only for $c\ge2$. Here $v\le1$. Use $Y=D+\min(e,2)$ and again aim for at least $3B(Y)$ extra exclusions.

Take any ordered pair $(\alpha,\beta)$ of total size at most $Y$. Encode its parts in $\eta$ by $2a+2$ for each part $a$ of $\alpha$ and $2b+3$ for each part $b$ of $\beta$. The parts have sizes from $4$ to $2Y+3$ and the total is at most $5Y$. Put
$$
      m_0=2Y+3,\qquad T=X-2m_0-1-|\eta|\ge K-1-9Y-7\ge K/10-26 .
$$
For every nonnegative solution $2j+2s+3t=T$, put $m=m_0+j$ and append $s$ twos and $t$ threes to $\eta$ to form $\xi$. For $c>0$ use $\lambda=\xi,\gamma=(m+1)$. For $c=0$ use $\lambda$ formed from $\xi$ by adding a new largest part $m+1$ and take $\gamma$ empty. All these triples have total size $X$. They fail (2) by $h<e$ and lie outside the baseline. The part $m+1$, the twos, the threes and the parities of the other parts recover all the data.

There are at least $T/12-1$ choices of $t\le T/6$ of the required parity, and each gives at least $T/4$ choices of $j,s$. In particular there are at least
$$
             (T/12-1)T/4 \ \ge\  K^2/5000 \ \ge\ 30K
$$
solutions for $K\ge2^{18}$. Since $Y\le K/10+2$ and $p_2(Y)\ge1$, the resulting $30Kp_2(Y)$ exclusions suffice.

## 4. Larger Specht tails

Suppose $c>D+4$. The cost $L$ vanishes since the witnessing entry together with the other positive lower entries costs at least $K+2-D+c-1>K$. No baseline exclusions are lost to omissions. In each of the first two errors of Section 1 deletion of the largest part after conjugation actually leaves a pair of size at most
$$
                        Y=D+c+\kappa_1-v .
$$
If $Y<0$ we are done. Otherwise $Y\le D+c$, and at most $Y+1$ values of $m$ can enter. Thus it suffices to find $(Y+2)p_2(Y)$ additional exclusions. We have $h<e$, since equality requires a column of size $c=e$ and then $v=c(c+1)/2>D+c+1$.

In addition to the baseline we count triples failing the inequality of (2), including in the omitted degrees already allowed for in Section 2. Take the triples with
$$
                    \lambda_1\le m+c,\qquad \gamma_1=m+1 .
$$
By [the second Gaussian sum, equation (8)](../simultaneous-powers/Charge.md#restoring-the-finite-bound-on-the-first-row) their number equals the number of pairs of partitions of total size $X+1$ in which the first has parts between two and $c-1$, and the second is nonempty with parts at least two. Indeed the generating series in $X$ is
$$
             z^{-1}(1-z)P_{c-1}(z)\big((1-z)P_\infty(z)-1\big),
            \qquad P_j(z)=\prod_{i=1}^j(1-z^i)^{-1}.
$$

For a pair $(\alpha,\beta)$ of total size at most $Y$ remove from $\alpha$ its part of size at least $c-1$ if present. At most one exists since $2(c-1)>D+c$. Its value, or its absence, has at most $D+3$ possibilities. Add one to every remaining part of $\alpha$ to make the first partition. Start the second with twice every part of $\beta$. The unused weight is at least
$$
 X+1-2Y=K+1+v-2D-2c-2\kappa_1\ge K+1-2D-3c\ge 0.05K .
$$
In the second partition use multiplicities from $0$ through $\lfloor K/2000\rfloor$ of the six parts $7,9,11,13,15,17$. These record the possible removed part and an index among $Y+2$ choices, since
$$
                (K/2000)^6>K^2\ge(D+3)(Y+2)
$$
under our hypotheses. They use at most $72K/2000=0.036K$ weight. Fill the remainder using threes and fives in any fixed manner, possible because every integer at least eight is such a sum. The second partition now has only the original doubled parts of even size. Its odd parts give the record and padding. Thus both original partitions and the extra index are recovered, proving the bound.

## 5. Pairing the column tail

Any remaining deficit must have $h=e$, hence $c=e\le D+4$ and $\kappa=(1^e)$ with $v=e(e+1)/2\le D+2e$. Its magnitude is at most $B(D+e)$. For every other tableau of size $e$ and every tableau of size $e-1$ the minimal cost is at most $D+2e$ and $h<e$, so Section 3 supplies a surplus of at least $2B(D+e)$. In the separate construction at sizes zero and one we need this conclusion only for $e\le2$, where indeed $Y=D+e$.

The [sign argument](../growing-row-sum/Scalar.md#3-the-column-tail-at-support-e) applies since $q\ge2$ and both stability bounds hold. Its proof uses only these conditions on the width and rank. It pairs the possible deficit with tableaux at size $e$ of other shapes, or with the tail $(1^{e-1})$ at this same support in the determinant case. Thus the comparison holds after adding all Specht multiplicities at each support $e$, proving (1). $\square$
