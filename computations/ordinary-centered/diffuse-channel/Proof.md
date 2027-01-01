# An occupation test for ordinary Foulkes multiplicities at every gap

Research draft, 1 January 2027. Work over the complex numbers. Independent review and formal verification are pending.

## 1. The source test

Let $b=a+g>a$ and let $\Lambda$ be a partition of $ab$ padded to $a$ rows. Write
$$
 S=[s_\Lambda]h_a[h_b],\qquad T=[s_\Lambda]h_b[h_a].
$$
Consider sequences with
$$
     g=a^{o(1)},\qquad
     \sum_{i\le a}|\Lambda_i-a|\le a^{1+o(1)},\qquad
     \#\{i\le a:\Lambda_i=c\}\ge a^{1-o(1)}.                           \tag{1}
$$
Here $c$ is an integer. These conditions give $1+|c-a|=a^{o(1)}$. Let $\omega$ be the partition of positive deficits $c-\Lambda_i$, in decreasing order, and $\nu$ the partition of positive excesses $\Lambda_i-c$. Set absent parts to zero.

Suppose there are cuts $h,j$ such that
$$
 \begin{split}
  500\le h\le a^{o(1)},\quad
      \omega_h\ge .6a,\qquad &\omega_h-\omega_{h+1}\ge a^{1-o(1)},\\
  1\le j\le a^{.003},\quad
      \nu_j\ge a^{.998},\qquad &\nu_j-\nu_{j+1}\ge a^{.997}.
 \end{split}                                                          \tag{2}
$$
No gap above $j$ is required.

Use the [mixed harmonic space](../harmonic-restoration/Proof.md#1-statement). At each of $a$ sites use the deficit letters $(X_1,\ldots,X_h,Z)$ and the excess letters $(Y_1,\ldots,Y_{j-1},y,W)$, where $y=Y_j$ and $Z,W$ are the remaining alphabets. Take row highest vectors of types $\omega,\nu$, killed by all summed deficit-excess contractions, of degree difference $c-b$ at each site and permutation character $\epsilon=(-1)^c$. The resulting space $F$ has dimension $S$ by [determinant twisting and mixed Cauchy](../harmonic-restoration/Proof.md#6-what-remains-for-the-ordinary-comparison). Give monomials the factorial inner product, so a standard monomial has squared norm the product of its exponent factorials.

For a monomial write $x_l$ for the sum of its $X$ exponents at site $l$, and $t_l$ for the exponent of $y$ there. Set
$$
               B=a^{.003},\qquad
         P_{\rm large}={\bf1}_{\{\max_l\max(x_l,t_l)>B\}}.
$$
This is an orthogonal projection onto monomials.

**Theorem.** Suppose (1), (2) hold and $S>0$. If there is a subspace $F_0\subseteq F$ with
$$
       \dim F_0\ge e^{-a^{.55}}S,\qquad
       \|P_{\rm large}f\|^2\le a^{-100}\|f\|^2\quad(f\in F_0),           \tag{3}
$$
then eventually
$$
                                 T\ge e^{a^{.56}} S .                  \tag{4}
$$

There is no bound on the ranks of $Z,W$ besides (1) and the requirement that the rows fit. The test only concerns the original source space. It is equivalent to a lower bound on the number of eigenvalues at most $a^{-100}$ of the compression of $P_{\rm large}$ to $F$.

We give the proof below using [local isometries](Operators.md) and [separated site degrees](Tags.md). The ordered-site estimate in [a separate draft](../site-occupation-bounds/Proof.md) does not imply (3), since it gives up some permutation symmetries. The unrestricted conjecture remains open in this work.

## 2. The space with extra letters

Keep exactly $a$ sites at first. Add $g$ new deficit letters $z_1,\ldots,z_g$. Use the scales
$$
           r=a^{-.10},\qquad p=a^{-.14},\qquad D=r\nu_j .
$$
In particular $D\ge a^{.898}$ and $D\le a^{.90+o(1)}$. Write $X^+=(z_1,\ldots,z_g,X_1,\ldots,X_h)$ for the new leading deficit alphabet. Letters called low below are exactly $Z,W$. For rows $i,l$ of one alphabet let $E_{il}$ denote the operator moving a letter $l$ to $i$, summed over sites. Use the notation $M_{A,B'}=\sum_{i\in A,l\in B'} E_{il}^*E_{il}$ for disjoint alphabets on the same side. For a single alphabet $A$, $M_A$ means the sum over all ordered distinct pairs within it.

The two constructions give a subspace $G$ of dimension at least
$$
                \exp(a^{.58})\dim F_0
$$
at signed site degree $c-a$ with the same site character. Its low types are highest of weights $\omega_{>h},\nu_{>j}$. It is also highest on the first $j-1$ excess letters with their old weights, killed by all raises from $W$ to them and by all $Z,W$ contractions. Its total degree is bounded by $a^{1+o(1)}$. For every unit vector in $G$, the following windows hold except on a part of squared norm $o(1)$, with $w$ denoting letter weights,
$$
 \begin{split}
   w(X_i)&\le \omega_i-.4ap\qquad (1\le i\le h),\\
   w(z_i)&\le a-D/(2g)\qquad (1\le i\le g),\\
   \nu_j-1.3D&\le w(y)\le\nu_j-.7D .
 \end{split}                                                         \tag{5}
$$
For the same vectors the expectations satisfy
$$
 \begin{split}
    M_{X^+}+M_{X^+,Z}&\le a^{1.71},\\
    M_{\{y\},W}&\le a^{1.71},\\
    M_{Y_{<j},\{y\}}&=o(D).
 \end{split}                                                         \tag{6}
$$
Only the final bound requires a loss smaller than a single row gap. We will not require a small norm for contractions involving leading letters.

## 3. Fitting the upper boundaries exactly

We recall the [Casimir bounds](../harmonic-restoration/Cross.md#3-finding-good-site-types). For a single alphabet of weight $w$ and row type $\xi$, the scalar for $M_A$ is at least $\|\xi-w^\downarrow\|^2$, by the Casimir identity and dominance. For leading and remaining alphabets $A,B'$, with subgroup types $\xi,\sigma$ in a full type $\gamma$, put $e=|\gamma_{\le l}|-|\xi|$ for $l=\dim A$. Then
$$
            M_{A,B'}\ge e(\xi_l-\sigma_1+1).
$$
Moreover $\xi\subseteq\gamma_{\le l}$, $\gamma_{>l}\subseteq\sigma$, with $e$ cells in either difference. In particular if $e=0$ the types concatenate. In an empty segment the corresponding conclusions hold without an operator estimate.

Use the nested groups on the deficit and excess alphabets, splitting the latter first after $Y_{j-1}$ and then between $y$ and $W$. Their type projectors, the total degree projectors, diagonal weights and the rational site type projectors commute in this decomposition. The sum $M_{Y_{<j},\{y\}\cup W}$ has expectation $o(D)$ since the raises from $W$ vanish. Use the bounds for these commuting positive operators, taking the first two thresholds $a^{1.715}$ and the last threshold $.2D$. By (5), (6) and Markov's inequality, their joint good part has squared norm $1-o(1)$ on unit vectors of $G$.

Let $A,B'$ be the full row types on a good component. On the leading deficit letters the subgroup type differs from the sorted weight by at most $a^{.8575}=o(ap)$ in Euclidean norm. The gap over the first low part is at least $a^{1-o(1)}$, using the two-sided weight control
$$
        |w(X_i)-\omega_i|\le 2ap,\qquad |w(z_i)-a|\le 2D                \tag{7}
$$
also supplied by the constructions. Include (7) in the good event. Thus at most $a^{.715+o(1)}$ cells can move from the low part to this leading segment. Since $c=a+O(a^{o(1)})$, $\omega_1\le c$ and $D/g\gg ap$, the sorted leading weights in (5) are at least $.3ap$ below the corresponding sorted list $(c^g,\omega_1,\ldots,\omega_h)$. This follows by sorting the two lists of paired entries. We conclude
$$
              A_i\le (c^g,\omega)_i-.2ap\quad(i\le h+g),
            \qquad A_{>h+g}\subseteq\omega_{>h}.
$$

Let $\gamma$ be the intermediate type on $y,W$. By (2) and (5), $w(y)-\nu_{j+1}\ge a^{.997}/2$ eventually. Thus $\gamma_1\le w(y)+2a^{.718}\le\nu_j-.6D$, and $\gamma_{>1}\subseteq\nu_{>j}$. If $j>1$, the gap from $\nu_{j-1}$ to $\gamma_1$ is now at least $.6D$. The threshold $.2D$ therefore forces **zero** cells to move across this cut. This proves $B'=(\nu_{<j},\gamma)$, also valid at $j=1$. Consequently $B'\subseteq\nu$ and at least $.6D$ cells are missing.

## 4. Projecting to site types, then removing sites

Keep every rational site type $(\rho;\tau)$ having at least one such good component. Project onto the whole of each of these site types. The projection retains rank at least $\dim G/2$ and preserves the low highest and low contraction equations. We use the full site types here because projection to particular row components need not preserve the low contraction equations.

Every retained type has $\rho\subseteq A,\ \tau\subseteq B'$ for a good witness by dual Pieri. In particular
$$
              \rho\subseteq\alpha=(c^g,\omega),\qquad
              \tau\subseteq\beta=\nu,\qquad
                     |\beta|-|\tau|\ge .6D.                            \tag{8}
$$
The two total degrees need not yet be fixed. Project to a pair of total degrees retaining at least an inverse polynomial fraction in rank, possible by the total degree bound. Apply [the arbitrary-loss projection estimate](../harmonic-restoration/Cross.md#6-a-version-without-a-bound-on-the-total-loss) with $h+g,j$ leading letters, and with the low highest types as above. Its rank slack follows from (1) after paying $g$ extra rows. It gives some retained pair with
$$
           H_a^\epsilon(\rho,\tau;c-a)
                         \ge \exp(-2a^{.54})\dim G .
$$
The two low skew shapes have column heights at most $h+g+j$. The full skew shapes $\alpha/\rho,\beta/\tau$ thus each have column height at most $2(h+g+j)$. This height control holds even if there were many contractions.

Take $t,J,m$ from the [restoration theorem](../harmonic-restoration/Proof.md#1-statement), and $k=m-g$. Apply [simultaneous removal](../harmonic-restoration/Removal.md#1-a-simultaneous-removal) at $a$ sites to this harmonic multiplicity. The hypotheses follow from (1) and (8). It gives $\rho'\subseteq\rho,\ \tau'\subseteq\tau$ on $b-m$ sites with further loss at most $\exp(a^{.31})$ in multiplicity. The skew shapes $\alpha/\rho',\beta/\tau'$ now have sum of column-height maxima at most
$$
         k(1-2a^{-.006})+4(h+g+j)\le m-2J.
$$
Deleting the first $\lfloor a^{.03}\rfloor$ boxes of every column leaves at most $a^{.29}$ boxes in total, by the removal estimate. Both skew sizes are at least $a^{.875}$, by (8) and
$$
        \left|(|\alpha|-|\rho'|)-(|\beta|-|\tau'|)\right|
             =m|c-a|\le a^{.23+o(1)}.
$$ Restoring both skew shapes gives
$$
   T=H_b^\epsilon(\alpha,\beta;c-a)
           \ge \exp(-3a^{.54}-a^{.31})\dim G
           \ge \exp(a^{.56})S.
$$
This proves (4) subject to the two constructions. $\square$
