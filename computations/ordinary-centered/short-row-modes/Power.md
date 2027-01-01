# A fixed positive exponent for the exceptional rows

The argument of [the main proof](Proof.md) can be quantified in the rank. The following exponent is chosen to allow generous margins in every estimate.

**Theorem.** Let $\kappa=10^{-20}$. For all sufficiently large $a$, all $b>a$ and all partitions $\lambda\vdash ab$ of length at most $a$ padded with zeros, we have
$$
     \boxed{\quad c>b\text{ even},\quad
              \#\{i\le a:\lambda_i\ne c\}\le a^\kappa
             \quad\Longrightarrow\quad
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}
$$
The threshold on $a$ is unspecified. The exponent is small even by the standards of the preceding estimates. The purpose of the bound is to make the dependence on the number of exceptional rows explicit.

## 1. Reduction

Suppose we have a sequence of failures. Use the notation and the two earlier research inputs in [Section 1](Proof.md#1-result). We have $g=a^{o(1)}$, and $k\le rb/(a-r)\le 2r$ eventually. Thus
$$
              H\le a^{2\kappa},\qquad \omega_{500}\ge a/20
$$
eventually. If $M\ge a^{10^{-14}}$ then $M^{1/100000}\ge a^{10^{-19}}\ge H$ and $\log a\le M^{0.003}$ eventually. The [large excess proposition](LargeReverse.md#1-statement-and-notation) rules this out. Hence we may take
$$
                 M<a^{10^{-14}},\qquad d\to\infty.
$$
The last conclusion follows as in the main proof from $\omega_i\sim a$ for every fixed $i$. Also $\beta_d\ge a^{0.99}$ eventually by the same total mass argument, since $H\le a^{2\kappa}$.

For clarity we verify every use below of the subpower hypotheses in the small excess proposition. In the ground estimate of [Section 3](Proof.md#3-ground-multiplicities-with-a-prescribed-minimum-row), the same proof of (4)–(5) works whenever $100(h+d)\le R$ and $\gamma_h\ge R^{200}$. In fact the smallest $q_j$ is then at least $\tfrac12 R^{170}$, the residue correction is at most $d$, and the block jumps before rounding are at least $R^{-30}\gamma_{h_j}/(4h)$ when there is another block. Thus rounding and the trace tolerance have the same bounds. A larger $R$ strengthens the final approximation required in the prefix lemma. In the two uses of (3) we take $R=100(h+d)\le a^{3\kappa}$, $\eta\ge0.19$, $\rho+\tau\le\eta-0.01$. These imply $dLa^\tau=o(\gamma_h)$ and $a^\tau+h=o(\gamma_h R^{-160})$. All label and dimension losses remain $\exp(O(h^3\log a))$ or smaller.

## 2. Many modes

Use [Wide](Wide.md) if $N(s,d)\ge a^\epsilon$, where
$$
                    \epsilon=10^{-8},\qquad \zeta=10^{-12}.
$$
In its two cuts, at $\nu=0.2$ and $\nu=100\zeta$, the combined costs $(16H)^{41}(1+M)+h^2d$ are at most $a^{0.02\zeta}$ eventually, and $H+1\le a^{3\kappa}$. Thus the two lower bounds on $\gamma_h$ of $a^{0.19},a^{99\zeta}$ still hold. In the second ground estimate $R=a^{\zeta/10}$ meets the requirements just given. In the first, $h^3\le a^{6\kappa}$ is negligible compared with $a^{\epsilon/2}$. This proves (2) and (3) there with the same exponents.

For recording a type, $H\log a\le a^{3\kappa}$ suffices. The deterministic deletions remove at most $a^{121\zeta}$ types, whereas $J\ge a^{4000\zeta}$. Chebyshev and the union bound for a margin $a^{-\zeta}/4$ cost $O((H+1)(k+2)a^{-29\zeta})=o(1)$. The altered multiplicities satisfy the same cap since $h\le a^{2\kappa}$ and $w_i\ge a^{98\zeta}$. Both the record and the projection losses are $o(J/H)$ in logarithm, using
$$
          H^2 a^{-\zeta}\log a=o(1),\qquad
          (H^2 a^{121\zeta}+H^4)\log a=o(J).
$$
These estimates also justify the small-list count and $J/(20H)\gg a^{0.39\epsilon}$. This gives the contradiction in the many-mode case.

## 3. Fewer modes

In [Narrow](Narrow.md) use $N(s,d)<a^{10^{-8}}$. With $A=\log a$ and $V$ as there, (1) is replaced by
$$
       d V\le d(1+\log(s/d))
           \le 3\cdot10^{-8}A,\qquad
              A^{-1/2}\le\varepsilon=(dV/A)^{1/2}
                                \le 2\cdot10^{-4} .
$$
Indeed $d\le1+(\log N(s,d))/\log 2$ and $d\log(s/d)\le\log N(s,d)$. The exceptional intervals in Section 1 have total triple length at most $6\varepsilon A<0.1 A$. This gives the same weighted cut. The integral estimate remains below $4\varepsilon h B/d$, including the term $Ha^{0.4}$, since $d\le h$ and $B\ge a^{0.55}$. The bound for $\beta_h-\theta_1$ follows from $h\le a^{2\kappa}$.

At the second cut $2R^{150} B<a^{0.7}<\beta_d$ eventually. Replace the last estimate of (4) by
$$
      \log(h/t)\le(1+1/t)\varepsilon\log(2R^{150})/d
                        \le \tfrac1{10}(\log h)/d ,
$$
since $R\le200h$ and $h\to\infty$. Thus $t\ge h^{1-1/(10d)}$, giving the required $h$ pivots. The polynomial normalization and its degree bound remain valid since $M=o(B)$ and $W\le 4\varepsilon h B/d+M$.

For $h\ge d^2$, the retained mode fraction is at least $h^{-1/10}$, still larger than $h^{-1/2}$ by a factor tending to infinity. The second mode choice at $h<d^2$ is unchanged. For (10), when $i>q-m$ use $(d+1)M=o(a^{0.53})$. For the other positions use
$$
   \frac{\zeta_i}{\beta_{t+i}}
      \le e^{-w/\varepsilon}
             +80\varepsilon e^{-(1/\varepsilon-21)w}
             +(d+1)M/B<1/2
$$
eventually, since $w\ge(\log 2)/20$. Here $\zeta_i$ has the local meaning from Narrow. This supplies (10) without needing $\varepsilon$ to tend to zero.

Finally $N(h,d)\le a^{10^{-8}}$ permits the same ground estimate with $\rho=0.05,\tau=0.4,\eta=0.53$. The correction inequality uses only $R^{16}B$ versus the reserve $\lfloor R^{60}B\rfloor$, well inside the gap from Section 1 of Narrow. All spaces there have weights of polynomial size in $a$, and $N(h,d)/h^3\to\infty$ since $d\to\infty$. The final comparison of dimensions is therefore unchanged. This rules out the last case. $\square$
