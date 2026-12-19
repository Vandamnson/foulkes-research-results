# Why splitting one high degree into two cannot suffice

Research note, 19 December 2026. Characteristic zero. Independent review is pending.

## 1. A limitation of the transfer argument

Fix $b=i=a+1$. A pair transfer in the [height-independent trace argument](../outer-scale/Comparison.md) has a constraint. If the low sites of the input are all linear, the low sites of the output are all linear too. The final transfer creates two additional high sites, counted relative to the unmarked high sites. We prove that even the full multiplicity space with these constraints can be too small by an unbounded factor. This remains true for arbitrary assignments of the inputs, including fractional assignments. Improving the trace estimate alone cannot remove this obstruction.

There are examples in a range where the ordinary comparison follows from [redistribution](../redistribution/Comparison.md). The obstruction concerns a restricted proof strategy. It gives no counterexample to Foulkes.

As in the preceding paper, for $\mu\vdash d$ put
$$
 \begin{aligned}
     f(j,t)&=[s_{(jt-d,\mu)}]h_j[h_t],\\
     C_i&=f(a,i)-f(a,a),\qquad K_i=f(i,a)-f(a,a).
 \end{aligned}
$$
The full comparison is $K_i\ge C_i$. Take
$$
        \mu=(d-a,a),\qquad \lambda=(a(a+1)-d,d-a,a).
$$
Thus $\lambda$ has three rows. Use a two-dimensional transverse letter space $V$ and $V_v=\operatorname{Sym}^v V$. Write $[U]_\mu$ for Schur multiplicity. Put $c=\lfloor a/4000\rfloor$. A high site has degree in $[c+1,a]$. For any multiset $\alpha$ of such degrees set
$$
    W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v ,
$$
where $n_v$ counts repetitions. Write $\ell(\alpha)$ for the number of sites and $|\alpha|$ for their total degree.

Use integers
$$
 a\ge10^{12},\qquad 10000\le n\le a/10^7,\qquad
                    2\le L\le a/10 .
$$
Let $\mathcal Q$ consist of the even integers in $[a/2,3a/4]$. Vary $d$ over the finite set $\mathcal D$ of all $i+q+|\alpha|$ with $q\in\mathcal Q$ and $\ell(\alpha)=n$. Define
$$
 \begin{aligned}
 X_d&=\sum_{\substack{q\in\mathcal Q,\ \ell(\alpha)=n\\ i+q+|\alpha|=d}}
                 [V_i\otimes W_\alpha\otimes V_q]_\mu,\\
 Y_d&=\sum_{\substack{0\le l\le n+L,\ \ell(\beta)=l\\ i-l+|\beta|=d}}
                 [W_\beta\otimes V_{i-l}]_\mu .
 \end{aligned}                                                       \tag{1}
$$
All high multisets are allowed, including equal entries. In $X_d$ the distinguished degree $i$ is separate. In $Y_d$ the low factor is the entire space on $i-l$ linear sites.

**Proposition.** For every $d\in\mathcal D$ one has $X_d\le C_i$ and $Y_d\le K_i$. For at least one such $d$,
$$
            \boxed{\qquad \frac{X_d}{Y_d}\ \ge\
                   \frac a{20}\left(\frac n{7a}\right)^{2L},
                   \qquad Y_d>0 .\qquad}                            \tag{2}
$$
In particular, take $L=2$ and $n=\lfloor a^{4/5}\rfloor$ for sufficiently large $a$. The lower bound grows at least as a constant times $a^{1/5}$. Every output of a final pair transfer on these inputs occurs in $Y_d$.

## 2. Both sides count actual summands

For $d\in\mathcal D$ we have $2a\le d\le(n+2)a$ and $d+\mu_1\le ac$. All first rows are legal. We use the [first-letter calculation](../degree-shift/Comparison.md) with
$$
 P_{j,t}=\operatorname{Sym}^j\Big(\bigoplus_{v=0}^t V_v\Big),\qquad
 Q_{j,t}=\operatorname{Sym}^j\Big(\bigoplus_{v=1}^t V_v\Big).
$$
In $P$ the simultaneous derivatives differentiate inside each bracket, and in $Q$ they drop constant brackets. Denote their joint kernels by $H^0$.

For $C_i$, first-letter Weyl alternation multiplies the character of $P_{a,i}-P_{a,a}$ by $\prod_{j=1}^2(1-x_j)$ before extracting $s_\mu$. Split this difference by the multiset $\sigma$ of degrees above $c$. It includes exactly the multisets with at least one entry $i$ and all entries at most $i$. For each such term the residual space is $P_{a-\ell(\sigma),c}$. Every residual type $\eta$ contributing after alternation lies in $\mu$ and has size $d-|\sigma|$. Consequently
$$
       |\eta|+\eta_1\le d-|\sigma|+\mu_1\le(a-\ell(\sigma))c .
$$
Thus alternation gives actual $H^0$ multiplicities separately for every $\sigma$, with no negative contributions.

Take exactly one degree $i$ and the remaining high multiset $\alpha$ of size $n$. In the residual $a-1-n$ sites, which number at least $q$, there is a copy of $V_q$ for every $q\in\mathcal Q$. For scalar coordinates $x_j$ sum the products
$$
                        \prod_{\{s,t\}\in M}(x_s-x_t)^2
$$
over matchings $M$ of $q/2$ disjoint pairs. This is nonzero, symmetric, translation invariant, of degree at most two per site, and highest of weight $(q)$. Each matching also has a positive-support component on $q$ linear sites with coefficient $(-2)^{q/2}$, so this contribution survives at that support. At fixed $d$ each $\alpha$ determines $q$. This proves $X_d\le C_i$.

For $K_i$ use equation (3) of the [height-independent proof](../outer-scale/Comparison.md). At fixed high multiset $\beta$ of length $l$, the remaining space is $H^0(Q_{i-l,c})$. If $d-|\beta|=i-l$, the only possible brackets are linear and every derivative is zero. This gives precisely the summands used in $Y_d$.

Every input of positive multiplicity can individually reach such an output. Take the cutoff $t=a$ in the final pair step. There are no high degrees to lower. Put $k=i-n-2$ and $D=q+n+2$. The transfer from $V_i\otimes V_q$ to $V_D\otimes V_k$ is injective since $q\le D\le i$ and $k=i+q-D$. Equivalently every two-row Pieri type of the first product occurs in the second. Split $D=x+y$ into distinct unused degrees above $c$. This is possible since $D<a$ and $D-2c-1>2n+1$. Polarization is injective and gives a summand with high count $n+2$. For any other allowed cutoff the changes in existing high degrees preserve this count and all residual low sites remain linear. The obstruction is in the simultaneous dimension count.

## 3. A binary count with repeated degrees

Let $F_s(w)$ count multisets of $s$ pairs $(v,t)$ with $c<v\le a$, $0\le t\le v$ and $\sum t=w$. Set it to zero for negative $w$. Thus
$$
              \sum_{s,w} F_s(w)u^s z^w
                      =\prod_{v=c+1}^a\prod_{t=0}^v(1-u z^t)^{-1}.             \tag{3}
$$
Here $t$ counts occurrences of the second letter. The total degree in the two letters is left free, which allows a sum over $d$.

For a binary product of total degree $d\ge2a$, multiplicity at $(d-a,a)$ is its weight at second degree $a$ minus the preceding weight. The factor $V_i$ cancels this difference through degree $a$. Hence
$$
          \sum_{d\in\mathcal D} X_d
             =\sum_{q\in\mathcal Q}\sum_{j=0}^q F_n(a-j)
             \ \ge\ \frac a{10} F_n(a).                            \tag{4}
$$
Every $\alpha,q$ is included exactly once in this sum. For $Y_d$, the factor $V_{i-l}$ turns the difference into multiplication by $1-z^{i-l+1}$. Drop the negative term and include all multisets, even those giving degrees outside $\mathcal D$. This gives
$$
                  \sum_{d\in\mathcal D}Y_d\le\sum_{l=0}^{n+L}F_l(a).           \tag{5}
$$
In particular the calculation treats symmetries at repeated high degrees exactly.

### 3.1. The cost of one more site

Let $M=a-c$. Differentiating (3) logarithmically in $u$ and in $z$ gives
$$
 \begin{aligned}
  sF_s(w)&=\sum_{r=1}^s\sum_{v,t} F_{s-r}(w-rt),\\
  wF_s(w)&=\sum_{r=1}^s\sum_{v,t} tF_{s-r}(w-rt).
 \end{aligned}                                                       \tag{6}
$$
In particular $sF_s(w)\ge M F_{s-1}(w)$ using $r=1,t=0$. Throughout $s\le n+L$ one has $s/M\le1/2$. It follows that
$$
          F_{s-r}(w)\le (s/M)^{r-1} F_{s-1}(w)\qquad(1\le r\le s).
$$

We claim that for $n\le s<n+L$,
$$
                   F_{s+1}(a)\le 40(a/s)^2 F_s(a).                 \tag{7}
$$
First sum the first identity in (6) over $0\le w\le a$. At fixed $r,v$, the coefficient of $F_{s-r}(a-h)$ in that sum is at most $h+1$, since $rt\le h$. Sum the geometric bound over $r$ to get
$$
       s\sum_{w=0}^a F_s(w)
                \le 2M\sum_{h=0}^a(h+1) F_{s-1}(a-h).             \tag{8}
$$
The sequence $F_{s-1}(w)$ is nondecreasing through $w=a$. Indeed each underlying high multiset has total degree at least $(s-1)(c+1)\ge2a$, so its binary character is nondecreasing through that weight by the two-letter strings.

Hence the sum on the right of (8), before the factor $2M$, is at most four times its part through $h=\lfloor a/2\rfloor$. Compare the weighted averages of the decreasing sequence $F_{s-1}(a-h)$ and use $\sum_{h=0}^a(h+1)\le4\sum_{h=0}^{\lfloor a/2\rfloor}(h+1)$. In that first half at least $M/2$ choices of $v$ permit $t=h$. Add the two identities (6) at $w=a$ and keep just $r=1$ and $t\le a/2$. This gives
$$
           s\sum_{w=0}^a F_s(w)\le16(a+s) F_s(a).
$$
Finally apply the first identity of (6) at $(s+1,a)$. For fixed $r,v$ each nonnegative $a-rt$ occurs at most once. The geometric bound gives
$$
        (s+1)F_{s+1}(a)\le 2M\sum_{w=0}^a F_s(w).
$$
Together these imply (7), since $s\le a/4$.

## 4. Consequences for possible proofs

By (6) the right side of (5) is at most $2F_{n+L}(a)$. By (7) this is at most $2(7a/n)^{2L}F_n(a)$. Compare with (4), using $F_n(a)>0$. Every positive $X_d$ has positive $Y_d$ by Section 2. Thus at least one $d$ satisfies (2).

For example, take $a=10^{120}$, $n=10^{96}$ and $L=2$. Some $d$ gives $X_d/Y_d\ge10^{24}/48020>10^{19}$. Yet for every $d$ in this set the [earlier area theorem](../redistribution/Comparison.md) gives the full inequality, since $d\le(n+2)a$ and $(n+2)10^{14}(\log a)^2<a$. Thus the missing dimension is available elsewhere in the target. This argument proves existence without locating that particular $d$.

The proof also yields a logarithmic requirement. Set
$$
                   L=\left\lfloor\frac{\log a}{4\log(7a/n)}\right\rfloor .
$$
Whenever this choice satisfies the hypotheses, the lower bound in (2) is at least $\sqrt a/20$. For $n=\lfloor a/10^7\rfloor$ the allowed increase $L$ grows proportionally to $\log a$. Even this many extra high positions can fail if the other positions must stay linear. For $n=\lfloor a/(\log a)^4\rfloor$ it grows on the order of $\log a/\log\log a$, while $d\le(n+2)a$ is eventually within the earlier redistribution theorem.

Thus a proof using the spaces in (1) must relax at least one restriction. It could access target summands with nonlinear low sites, permit a larger change in high count, or use a different comparison altogether. The argument does not exclude a map that mixes the target summands outside $Y_d$.
