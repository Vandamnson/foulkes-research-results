# Placing unit rows alongside longer rows

Local mathematical research draft for independent review, 16 December 2026. Notation and hypotheses on multiplicities are those of [Columns](Columns.md). In particular $m=\lambda_2$, $\nu$ is the tail below the first two rows, $s=\ell(\nu)$, $w=\nu_1$, $p=|\nu|$ and $u$ is the number of rows of $\nu$ of length one.

**Theorem for review.** Fix $0<\epsilon<1/8$. With a sufficiently small constant $c_\epsilon>0$, suppose $a\to\infty$ and
\[
 \begin{gathered}
    b\ge a,\qquad a\le m\le a^{2-2\epsilon},\qquad
    s,w\le a^{1-\epsilon},\qquad
             p\le c_\epsilon\,a\log a/\log\log a,\\
                u w s^2(\log a)^8=o\big(a^2(m-a+a/\log a)\big).    \tag{1}
 \end{gathered}
\]
Then $T\ge S$ eventually, with strict inequality if $b>a$ and $p\ge a/200$. The same relative estimate as in Columns holds for $b>a$ and $w\ge2$.

A direct consequence, uniformly over the whole interval $a\le m\le a^{2-2\epsilon}$, is the following. For any fixed $\delta>0$ one may use
\[
            s,w\le a^{3/4-\delta},\qquad
                   p\le c_\epsilon\,a\log a/\log\log a              \tag{2}
\]
with **no separate condition on the unit rows**. Indeed $u\le s$ and $ws^3\le a^{3-4\delta}$. The earlier condition $u(u+1)/2\le m-a$ in Columns is an alternative sufficient condition retaining $s,w\le a^{1-\epsilon}$.

## 1. Reserving a variable number of columns in each row

As in [Columns](Columns.md), it suffices to obtain the lower bound on $L_{a+1}$ when $p\ge a/200$. Put $h=s-u$ and $D=\log a$. In the first $h$ rows reserve
\[
         \eta_i=\min\{\nu_i,2+\lfloor\nu_i/D^4\rfloor\},
\]
and put $\eta_i=1$ on the final $u$ rows. Both $\eta$ and $\nu^-=\nu-\eta$ are partitions, since the rule for $\eta_i$ is nondecreasing in $\nu_i$ with increments at most one. Its size is bounded by
\[
                |\eta|\le2s+p/D^4=o(a/D).
\]
Hence $p^-=|\nu^-|\ge a/400$ eventually. The tableau estimate $f^{\nu^-}\ge f^\nu p^{-|\eta|}$ holds also here, by keeping the **leftmost** $\nu^-_i$ boxes in each row and recording all other entries. Apply [Levels](Levels.md) on the remaining shape $\nu^-$ as in [Columns, Section 2](Columns.md). We obtain $W,\rho$ as in (4) there and the same bound
\[
       [s_{\nu^-}]s_\rho W\ge
               f^\nu\exp\{-C_\epsilon p\log\log a-o(a\log a)\}.
\]
Restoration now gives an inequality
\[
             [s_\nu]s_{\rho+\eta} W\ \ge\ [s_{\nu^-}]s_\rho W.     \tag{3}
\]
For each Schur constituent of $W$, slide row $i$ of any Littlewood–Richardson tableau on $\nu^-/\rho$ to the right by $\eta_i$. Its reading word and row counts are unchanged. The column inequalities recorded in [Columns, Section 1](Columns.md) persist since $\eta_{i-1}\ge\eta_i$. The operation is injective for fixed content. This proves (3) without a loss in multiplicity.

## 2. A supply of even degrees

Let
\[
     K=\left\lfloor\frac{a}{sD^6}\right\rfloor,\qquad
         R_i=\left\lfloor\frac{\eta_i-2}{2K}\right\rfloor
                     \quad(1\le i\le h).
\]
Here $s>0$ and $K\to\infty$. For large $a$ the first $h$ rows have $\eta_i=2+\lfloor\nu_i/D^4\rfloor$, also true at $\nu_i=2$. Therefore
\[
 \sum_{i\le h} R_i\ge \frac{(p-u)/D^4-h}{2K}-h
            \ \ge\ u
\]
eventually. Indeed $p-u\ge a/400$, $h\le s\le a^{1-\epsilon}$ and $K\le a/(sD^6)$, so the first term is at least a fixed positive multiple of $sD^2$. Choose integers $0\le r_i\le R_i$ summing to $u$.

Set $x_i=\rho_i+\eta_i$ and let $t_0\ge3$ be larger than every level used for $W$, with $t_0=O(\log a)$ by Levels. Use the ordered list of slots
\[
      (j_l,t_l)=
         \left(2+2((l-1)\bmod K),\quad t_0+\lfloor(l-1)/K\rfloor\right),
                   \qquad l=1,2,\ldots .
\]
They have even degrees at most $2K$, and all pairs are distinct. In row $i$ take the first $r_i$ slots. Put
\[
                     b_i=x_i-\sum_{l=1}^{r_i}(j_l-1)\ \ge2 .
\]
By Pieri the hook $(x_i,1^{r_i})$ occurs in $h_{b_i}\prod_{l=1}^{r_i}h_{j_l}$. At each step add one box as a new bottom row, and the other $j_l-1$ to the end of the first row. The new boxes lie in distinct columns.

Take the sorted union of these occurrences, using the rule of Columns, Section 1. The resulting output is $\rho+\eta$. The base input is the partition $\beta$ with sorted rows $b_i$, and slot $l$ has input $(j_l^{c_l})$ with $c_l=\#\{i:r_i\ge l\}$. Missing inputs contribute the empty partition. Thus
\[
            [s_{\rho+\eta}]\,s_\beta
                    \prod_{l\le\max_i r_i}s_{(j_l^{c_l})}\ge1.
\]
For each slot the required rectangle occurs in $h_{c_l}[h_{j_l}]$ since $j_l$ is even. Indeed the $j_l$th power of a determinant on $c_l$ columns is a nonzero highest vector of multidegree $j_l$ in those columns and is invariant under their permutations. Place this factor at level $t_l$ in $\mathcal A$. Realize $\beta$ by [Columns, (2)](Columns.md) using levels $0,1,2$ of $h_2$ and at most one linear generator at level one. These do not meet the slots or any batch of $W$ since the latter have degrees greater than two and levels below $t_0$.

## 3. The total grade

The cost for $\beta$ is $O(|\rho|+|\eta|+1)=o(a/D)$, with $|\rho|\le2a^{1-\epsilon/2}$. The grade of all the slots together is at most
\[
 \begin{aligned}
       \sum_l c_l t_l
        &\le u\left(t_0+\frac{\max_i r_i}{K}\right)
           \le O(uD)+O\left(\frac{uw}{K^2 D^4}\right)\\
        &= O(uD)+O\left(\frac{uws^2D^8}{a^2}\right)
                       =o(m-a+a/D).
 \end{aligned}
\]
We used $\sum_l c_l=u$, $\eta_i-2\le w/D^4$ and (1). The levels for $W$ contribute at most $-c'a/D$ for a fixed $c'>0$ by Levels, using $p^-\ge a/400$. Hence the remaining index of $Q$ in $L_{a+1}$ tends to infinity. More explicitly it is bounded below by
\[
          m-a-1+c'a/D-o(m-a+a/D).
\]
The level $-1$ is occupied in $W$. The order-one term therefore receives all the multiplicity in (3), with the same lower bound as in Columns. The rest of the argument there applies unchanged. This proves (1).

## 4. A family outside the earlier height tests

Take $m=2a$, $b=a+1$. Include $\lfloor a^{2/3}\rfloor$ rows of length $\lfloor a^{1/3}\sqrt{\log a}\rfloor$, followed by $\lfloor a^{7/10}\rfloor$ rows of length one. Complete the first row to area $ab$. The resulting $p\sim a\sqrt{\log a}$, $s\sim a^{7/10}$ and $w=a^{1/3+o(1)}$ satisfy (2) for a fixed small $\delta>0$. Here $u^2/m$ tends to infinity. In particular the strict comparison from (1) does not require $m-a$ to pay for a separate linear level for each unit row.

