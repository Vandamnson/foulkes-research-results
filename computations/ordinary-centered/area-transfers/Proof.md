# Two transfers and a bound in the area below the second row

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Range and the unchanged cases

Let $b>a$, $\lambda\vdash ab$ with $\lambda_2>a$, and put
$$
 \mu=(\lambda_2,\lambda_3,\ldots),\quad M=\mu_1,\quad h=\ell(\mu),
 \quad d=|\mu|,\quad D_0=M-a,\quad E=d-M=\sum_{j\ge3}\lambda_j .
$$
We use the [fixed-tail comparison](../singleton-angles/Proof.md) as the main proof throughout. Its last height constraint restricted $D_0$ to be at most linear in $h$. Here low nonlinear counts are treated by creating extra quadratic sites and applying the [Koszul test](../singleton-angles/Koszul.md) twice. In particular $D_0$ can grow proportionally to $\sqrt E$, hence to $\sqrt{ah}$ when the lower rows have average size comparable to $a$.

Define
$$
          c=\left\lceil \frac{640d}{a}\right\rceil,\qquad
                    B=D_0+\max(D_0,c),\qquad L=\lfloor a/32\rfloor .
$$

**Theorem (proposed).** If
$$
                h\le2D_0,\qquad E\ge256B^2 ,                          \tag{1}
$$
then the ordinary comparison $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ holds. There is no restriction on the gap $b-a$.

**Corollary.** A sufficient condition for the same conclusion is
$$
       h\le L/4,\qquad
       \max(2^{31},1024D_0^2)\le E\le 2^{-31}a^2.                       \tag{2}
$$
Indeed $a\ge2^{31}$, $D_0\le\sqrt E/32$ and
$$
     c\le642+640 E/a\le (642+640)2^{-31/2}\sqrt E\le\sqrt E/32
$$
by the bounds involving $2^{31}$. Thus $B\le\sqrt E/16$. If $h>2D_0$, use the main theorem instead, since $H_*+G-1\le2D_0-2\le h-2$, and $d=M+E\le2a+2^{-31}a^2$ gives $12P\le L$ for its original $P<128d/a$.

For example, if $a\ge2^{32}$, $h\le L/4$ and $E\le2^{-31}a^2$, one can use $2048D_0^2\le\max(a,E)$ uniformly. For $E\ge a/2$ this gives (2), and otherwise $d\le2a+1$ so [pairs and triples](../sparse-increments/Blocks.md), equation (1), applies. The constants are large and the unrestricted conjecture remains open here.

### The comparison step

Write $G=\min(b,M)-a$, $n=a+u$, $i=a+G-u$, $N=n+1$, $\delta=i-N$ and $H=M-i$ for $0\le u<G$. The goal at each step is
$$
       f(n,i)-f(n,i-1)\le f(N,i-1)-f(n,i-1),
       \qquad f(v,w)=[s_{(vw-d,\mu)}]h_v[h_w].
$$
Unless specified otherwise, section and equation references below are to the main proof. Use the bracket spaces, increments (5) and linear-site filtration (6) of the main proof. In particular $j$ counts the occupied input positions including the degree-$i$ donor, $k$ counts the linear positions, $\ell=j-k$ counts nonlinear positions, and $\alpha$ is the high profile apart from the donor. The right side has high profile $\beta$ and $t$ linear positions. We work on type $\mu$.

In the proof of (1) use the same staircase with $L=\lfloor a/32\rfloor$ but replace the common low cap by the $c$ above. We have
$$
 \begin{gathered}
  H,|\delta|<D_0,\qquad h\le B,\qquad
  P=\lfloor d/(c+1)\rfloor\le L/20,\\
   a\ge640d/c\ge640\cdot256 B,\qquad L\ge5120B .
 \end{gathered}
$$
Indeed $P<a/640<(L+1)/20$. The analogues of (4) of the main proof and $640\le c\le L/4$ follow at once. Section 2 therefore applies, including all the lifting assertions.

The large cases A, B, C of Sections 5–6 apply without the lower height constraint, keeping the number of possible shift thresholds $D=\lfloor L/4\rfloor$ **independent** of the new smaller cap $c$. Keep $I_R$ of length $3L/8$ and $r_0=\max(\lfloor L/4\rfloor+1,r-x)$ in A and B. In their application of (7) use $H<D_0\le L/4-2$ instead of $H\le h-2$. In C slightly relax the lower bounds to $R>i-9L$ and $r>7L$, since $\ell+\delta$ may be negative. These still give $x>i-15L>c$ and $r>6L$. The upper bound $i<33L$ follows from $i\le a+D_0$, $a\le32L+31$ and $D_0\le L/5120$. The other upper estimates and the proof of simultaneous injectivity are unchanged. In particular $L\le r_0\le6L$ in C uses only $k<4L$. These cases use less than half the capacity of the second target region. Their count ratio is at most
$$
             \frac{2PD}{(D-P)(3L/8-2-P)}<\frac12
$$
by $P\le L/20$ and $D\ge5P$.

The remaining inputs have $j<4L$, $\ell=j-k<L$, $\max\alpha<i$ with the empty list allowed. Filter them by the **least** number $k$ of linear sites, individually at each $j,\alpha$. At each grade, write $q=j-1-\ell(\alpha)$, so $q-k=\ell-1-\ell(\alpha)$. The actual grade is contained in $V_i W_\alpha V_k L^{(2)}_{q-k}$ by (6). Split these grades as follows.

## 2. Ordinary grades, $\ell>B$

Here the single marker $x=j+\delta$ automatically exceeds $c$. Apply $Z_1^{N-j}$ and put $V_x$ among the high slots by symmetric multiplication. This is a genuine map of associated grades. On the full low translation kernel it commutes with translations and increases the linear count by exactly $N-j$. Its output has $t=N-\ell$, nonlinear count $\ell$, and transfer order $r=i-t=\ell+\delta$. On the grade it acts as the two-position transfer of Section 4 followed by averaging.

All these maps are jointly injective in the first target region by (7) of the main proof. Indeed $x\le4L+D_0<5L$, $r>D_0>H$, $r+H<2L$, $s_0\le2$, and the number of candidate positions is at most $P\le L/20$. Thus $3(2L+P)+4\cdot5L<32L\le M$. Removing one candidate and the prescribed number of linear sites recovers the input grade. At fixed output $(\beta,t)$ every ordinary candidate has degree **at least** $r$, a fact we shall use below.

## 3. Exceptional grades, $\ell\le B$

Use the whole $V_i W_\alpha V_k L^{(2)}_{q-k}$ as an upper bound. In what follows, Sections 3.1–3.4 are local to this draft. The old positions besides the distinguished donor have at most $B-1$ nonlinear sites. We insert $p$ quadratic sites by one of the following operations.

* If $k\ge16B$, choose an integer $2k/5\le p\le9k/20$, insert the quadratics from $V_k$, and put $k'=k-2p$, $\alpha'=\alpha$. Thus $k/10\le k'\le k/5$.
* If $k<16B$, the largest old nonlinear degree $v$ satisfies $v\ge 255B$. Indeed their total degree is $d-i-k\ge E-k\ge255B^2$ and there are at most $B-1$ of them. Thus $v$ belongs to $\alpha$. Separate one $V_v$ by polarization. Choose an integer $64B\le p\le96B$, insert the quadratics from $V_v$, and transfer another $\sigma=\lfloor p/8\rfloor$ letters from it into $V_k$, giving $V_{k'}$ with $k'=k+\sigma$. Set $y=v-2p-\sigma$ and $\alpha'=(\alpha\setminus\{v\})\sqcup\{y\}$. Here $y\ge51B>k$, so the transfer is injective. Exclude the at most $B$ choices of $p$ with $y\in\alpha\setminus\{v\}$, using strict decrease of $y$ for fixed $v$.

Each quadratic insertion is injective by the Veronese theorem used in Section 5, since its remaining donor has degree at least $B$ and there are at most $B-1$ old quadratic factors. Each commutes with threshold-two translations. In both cases
$$
     p\ge6.4B,\qquad 0.12p\le k'\le p/2,\qquad
     \ell'=\ell+p+1,\quad t=N-\ell',\quad r=i-t=\ell'+\delta .
$$
Indeed $k'\ge\lfloor p/8\rfloor$ in the second case, with $p\ge64B$ and $k<16B$. In both cases $p-B/2<r\le p+1+3B/2$, so $0.92p\le r\le1.24p$. Also $p<1.8L$ by $k<4L$ and (1). It follows that $t>0$ and $5B<r<2L$.

### 3.1. Two successive labelled transfers

Set
$$
           r_1=\lfloor r/4\rfloor,\qquad r_2=r-r_1 .
$$
Choose an integer $z'$ and put $x=r+k'-z'$ subject to
$$
           0.80r\le z'\le0.83r .
$$
There are no exclusions from old degrees at this step. The argument below allows averaging. Since $0.12/1.24\le k'/r\le0.5/0.92$, we have
$$
       c<r_1\le x<0.75r<z',\qquad c<r_2\le z'<r .
$$
In particular $x,z'$ are distinct and both lie at most $i-1$. Polarize $V_{k'}$ into $V_{x-r_1}V_{z'-r_2}$. Use the two transfers, in order,
$$
 \begin{aligned}
       V_i V_{x-r_1}&\longrightarrow V_{i-r_1} V_x,\\
       V_{i-r_1} V_{z'-r_2}&\longrightarrow V_t V_{z'} .
 \end{aligned}                                                         \tag{3}
$$
These are the divided-power maps of Section 3 with orders $r_1$ and $r_2$. Both labelled maps are injective by the two-position strings. Merge each new slot with equal old high slots by averaging. The target profile is $\beta=\alpha'\sqcup\{x,z'\}$ with $q-k+p$ low nonlinear slots. We have $\ell(\beta)\le B+1$.

### 3.2. Lifting when $\ell'\le L$

The target graded space at $(\beta,t)$ contains all of $W_\beta V_t L^{(2)}_{q-k+p}$ on type $\mu$. To see this, apply Section 2.2 with $v'=N-\ell(\beta)$ and resolution term $0\le l\le h-1$. Then
$$
     m=v'-(t+1)-l=q-k+p-1-l\ge p-h .
$$
After stripping the high factors and the linear resolution module, each required type $\xi$ on $Q_m$ satisfies
$$
          |\xi|=d-|\beta|-t-1-l
               \le (q-k)c+2p\le Bc+2p .
$$
Here $t+1+l$ is the letter degree from the linear resolution term. The inequality uses the actual low nonlinear degree in the image. Consequently $|\xi|+\xi_1\le2Bc+4p\le(p-h-1)c\le(m-1)c$. The same Laplacian computation in Section 2.1 gives the required vanishing. For $\ell'>L$ the global lifting assertion already applies.

### 3.3. Independence modulo the ordinary grades

Fix the output $(\beta,t)$, the value $p$, and either the first exceptional case or the second with the level $y$ specified. Under these restrictions **all** choices of $(x,z')$ are jointly injective, and their sum is independent of the ordinary images in this output. For the latter we only need the assertion at $\ell'\le L$.

First note that $r_1,r_2$ are common throughout the output. Label the high positions. For the second transfer in (3), apply (7) of the main proof with donor degree $i'=i-r_1$, hence first-row allowance $H'=H+r_1<r_2$ because $H\le B/2$ and $r>5B$. The ordinary images also lie in second-stage transfer spaces at their own candidate positions $A$, since the image description in Section 3 and
$$
             E_{A0}^{(r)}
                   =\binom r{r_1}^{-1}E_{A0}^{(r_2)}E_{A0}^{(r_1)}
$$
give this factorization. Their levels satisfy $r\le x_A\le4L+D_0<5L$, so none is an exceptional second-stage candidate $z'<r$. In the application of (7), $R_0=r_2+H'=r+H<3L$, $m\le L/20$ by the high count bound. Thus $s_0\le2$ and $3(3L+L/20)+4\cdot5L<32L\le M$.

By independence and injectivity undo the second transfer at each fixed $z'$. Averaging is harmless because the different labelled placements at equal degrees are themselves independent by (7). After removing the new $z'$, the first transfer has a common spectator $V_{z'-r_2}$. Use (7) again across $x$ with all the same upper estimates since $r_1>H$, $r_1+H<3L$, $x<5L$. This proves independence after averaging the first transfer as well. For the second exceptional case, $y$ was already separate from the remaining old factors. Even if $x$ or $z^{\prime}$ equals $y$, undoing the new placements first restores that separation. The low nonlinear kernel remains a spectator throughout, since for a given output its site count is fixed.

Finally, $p,t$ give $\ell=N-t-p-1$, and $x,z',r$ give $k'=x+z'-r$. Thus we know $k,j$ in the chosen case. Removing $x,z'$ from $\beta$ recovers $\alpha'$, and the second case restores $v=y+2p+\sigma$ in place of $y$. These data determine $\alpha,q$ uniquely.

### 3.4. Counting

Every $p$ allows at least $0.03r-1\ge p/40$ choices of $z'$. In the first case there are at least $k/21$ choices of $p$, with $p/40\ge k/100$, yielding at least $k^2/2100\ge B^2/9$ assignments. In the second case there are at least $31B$ permitted choices of $p$ with $p/40\ge1.6B$, giving at least $49 B^2$ assignments.

At fixed $(\beta,t)$ there are at most $B$ choices of $p$, since $\ell'=N-t=\ell+p+1$ and $1\le\ell\le B$. In the first case this leaves at most $B$ groups. In the second case there are at most $B+1$ choices for $y$ from $\beta$, leaving at most $B(B+1)$ groups. Each group is jointly injective internally, so we need only an individual dimension bound for each group.

For $\ell'\le L$ bound each group by the dimension of the quotient of that target grade by the ordinary sum. For $\ell'>L$ bound each group by the entire corresponding grade. Summing the multiplicity inequalities separately for both cases, the exceptional inputs cost a fraction at most
$$
                        \frac9B+\frac{B+1}{49B}<\frac1{16}
$$
of each of these dimensions, since $B\ge640$. In the second region the previous large cases cost less than half. Hence the complete upper bound on the cap increment is at most the site increment in every staircase step, proving the stated comparison. $\square$
