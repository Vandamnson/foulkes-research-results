# A fixed-tail comparison by transferring to linear sites

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b>a$, $\lambda\vdash ab$, and write
$$
 \mu=(\lambda_2,\lambda_3,\ldots),\qquad
 d=|\mu|,\quad h=\ell(\mu),\quad M=\mu_1>a,\qquad
 G=\min(b,M)-a .
$$
Here $h$ counts the positive parts **below** the first row. Define
$$
 L=\lfloor a/32\rfloor,\qquad c=\lfloor L/4\rfloor,\qquad
 P=\lfloor d/(c+1)\rfloor,\qquad H_*=M-a-1 .
$$

**Theorem (proposed).** Assume
$$
 \begin{gathered}
     L\ge128,\qquad 3\le h\le L/4,\qquad 12P\le L,\\
     H_*+G-1\le h-2 .
 \end{gathered}                                                     \tag{1}
$$
Then the ordinary Foulkes comparison holds,
$$
                        [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
In particular the last line of (1) follows for **every** $b>a$ from $2H_*\le h-2$. At gap one the last inequality in (1) is just $H_*\le h-2$.

For a simple range with no condition on the individual smaller parts, take
$$
                   h\ge3,\qquad a\ge 50000h,\qquad
                   2(M-a-1)\le h-2 .                                \tag{2}
$$
Indeed $M<129a/128$, $d\le hM$ and $c+1>a/128$, so $P<129h$ and $12P<1548h\le L$. Thus both the height and the excess of the second row can grow linearly in $a$, with arbitrary parts up to $M$ in the rest of the tail. In particular many rows may attain $M$. The constants are large. The unrestricted ordinary conjecture remains open here.

### A path at a fixed tail

Write
$$
        f(n,i)=[s_{(ni-d,\mu)}]h_n[h_i]
$$
with zero for an invalid label. We will prove
$$
              f(n,i)\le f(n+1,i-1)                                 \tag{3}
$$
at each pair $(n,i)=(a+r,a+G-r)$ for $0\le r<G$. All labels here are valid by the estimates below. This compares opposite sides of the rectangle by steps that add one site and reduce the cap by one. The first part of the partition changes at the intermediate steps. The argument also works on the part of the path where $n\ge i$.

The centered description in [Adding sites](../polarized-quotient/Comparison.md), Section 1, gives monotonicity in either argument and shows that $f(n,i)$ is constant in $i$ for $i\ge M$. In fact the highest type $\mu$ occurs in the simultaneous translation kernel on $n$ vector arguments, symmetric in the sites and of degree at most $i$ at each site. Dehomogenization in the first letter gives the model. Horizontal Pieri excludes degrees above $M$. Adding an empty site is injective by multiplication by the constant bracket. Thus (3) gives
$$
       f(a,b)=f(a,a+G)\le f(a+G,a)\le f(b,a).
$$

The proof of (3) compares the increments from $(n,i-1)$ to its two neighbors. A transfer uses an entire symmetric power of degree $i$ as a donor. Linear sites in the target together form one symmetric power. We first separate different placements of the donor using a Koszul complex on powers of commuting transfers. We also give a direct estimate on the angles of the images in a smaller range. With many nonlinear sites, passing to the graded spaces for the number of linear sites makes a quadratic insertion possible. The independence test then lets us count only one of two new high degrees when bounding the number of inputs with a common output.

Fix one step of (3). For the rest of the proof put
$$
 N=n+1,\qquad \delta=i-N,\qquad H=M-i .
$$
In particular
$$
 |\delta|\le G-1\le (h-2)/2<L/8,\quad
 H\le H_*\le h-2-|\delta|,\quad 32L\le a<i<33L .
$$
For use in the cohomology estimates we have
$$
        d+M\le2d<2(P+1)(c+1)\le (L-P-h-2)c.                         \tag{4}
$$
The last inequality follows from $c\ge32$, $P\le L/12$ and $h\le L/4$.

## 2. The linear sites and a lifting argument

Take a letter space $V$ of dimension $h$, sufficient for the multiplicity of $\mu$. Put $V_x=\operatorname{Sym}^x V$, with $V_0=\mathbb C$. Juxtaposition of modules indicates tensor product. In the symmetric algebra on brackets $[f]$ with $f$ a one-site polynomial, put
$$
 P_{v,c}=\operatorname{Sym}^v\Big(\bigoplus_{x=0}^c V_x\Big),\qquad
 Q_v=\operatorname{Sym}^v\Big(\bigoplus_{x=1}^c V_x\Big),\qquad
 Q_v^{(2)}=\operatorname{Sym}^v\Big(\bigoplus_{x=2}^c V_x\Big).
$$
Brackets are linear in $f$. The commuting derivatives $D_j$ differentiate inside brackets and use the product rule, discarding results below the indicated lower degree. Write $L_v$ and $L_v^{(2)}$ for the respective joint kernels in $Q_v$ and $Q_v^{(2)}$. We use $H^p$ for the cochain construction with differential $\sum_j D_j\otimes(e_j\wedge-)$, including the exterior letters in the type.

A profile is a multiset of site degrees. For a profile $\alpha$ with multiplicities $n_x(\alpha)$ let $|\alpha|$ denote its total degree, $\ell(\alpha)$ its count, and put $W_\alpha=\bigotimes_x\operatorname{Sym}^{n_x(\alpha)} V_x$. Call degrees above $c$ high and positive degrees through $c$ low. Write $[U]_\mu$ for the multiplicity of type $\mu$.

### 2.1. The two increments

By the argument of [Height and gaps](../height-and-gaps/Proof.md), Section 2, we have
$$
 \begin{aligned}
 C&=f(n,i)-f(n,i-1)
       \ \le\ \sum_{q,\alpha} [V_i W_\alpha L_q]_\mu ,
       &1+\ell(\alpha)+q\le n,\quad &c<x\le i\ (x\in\alpha),\\
 K&=f(N,i-1)-f(n,i-1)
       \ =\ \sum_\beta[ W_\beta L_{N-\ell(\beta)}]_\mu ,
       &\ell(\beta)\le N,\quad &c<x\le i-1\ (x\in\beta).
 \end{aligned}                                                       \tag{5}
$$
Only profiles with at most $P$ high entries can contribute, by total degree. For $C$, take the coefficient of degree $i$ in one prescribed site in the centered model. Its kernel has cap $i-1$ by symmetry. The top coefficient is invariant under translating the remaining sites since derivatives on the selected site lower its degree. Filter the remaining sites first by the number occupied, then by the sum of degrees above $c$, retaining the largest counts. The associated equations act only on the low positive factors with linear brackets inert. Taking the indicated upper bounds gives the first line of (5).

For $K$ the quotient by multiplication by $[1]$ has only positive sites and cap $i-1$. The positive cohomologies on the two spaces of all brackets in this sequence vanish at $\mu$ by (4) and the Laplacian estimate below. The joint kernel on the quotient therefore gives exactly $K$, and its higher cohomologies vanish. Its alternating cochain character is its bracket character times $\sum_p(-1)^p\operatorname{ch}\Lambda^p V$. Split the bracket character by the high profile $\beta$. On its remaining $N-\ell(\beta)$ sites this same alternating sum computes $L_{N-\ell(\beta)}$ at every needed type, since those types lie inside $\mu$ by Littlewood–Richardson and the positive cohomologies there also vanish. This proves (5).

Here is the vanishing used in both computations. For $v\ge L-P-h$ and type $\xi\subseteq\mu$ we have $H^p(Q_v)_\xi=0$ for $p>0$. Use the sequence
$$
        0\longrightarrow P_{v-1,c}\xrightarrow{[1]}
            P_{v,c}\longrightarrow Q_v\longrightarrow0 .
$$
For a space of all brackets at cap $c'\ge c$ on $v'\ge L-P-h-1$ sites, the Laplacian on $p$-cochains of type $\xi$ in [Adding sites](../polarized-quotient/Comparison.md), Section 3, is bounded below by
$$
 p(v'c'-|\xi|+p)-\left(\sum_{j\in I}(\xi_j-j)+\binom p2\right)
     \ \ge\ p(v'c'-d+p)-p(M-1)>0 .
$$
Here $I$ is any allowed vertical strip of $p$ distinct rows, so $\sum_{j\in I}j\ge p(p+1)/2$. The strict inequality follows from (4), proving the claimed vanishing by the long exact sequence.

### 2.2. A second filtration

Filter $Q_v$ by the subspaces $\mathcal F^tQ_v$ of polynomials having at least $t$ linear sites in every monomial. These are differential submodules, and the $t$-th graded space is $V_t Q^{(2)}_{v-t}$ with derivatives on the second factor only. Hence
$$
 \operatorname{gr}^t L_v\ \subseteq\ V_t L^{(2)}_{v-t}.                     \tag{6}
$$
In the target line of (5), with $v=N-\ell(\beta)$, equality in (6) holds on all required residual types whenever $N-t\ge L+1$.

Here is a proof. It is enough to kill $H^1(\mathcal F^{t+1} Q_v)$ in types $\eta\subseteq\mu$, with $H^\bullet$ the cohomology of simultaneous translations including exterior letters in the type. The ideal of linear brackets to power $s=t+1$ has a free resolution with terms at homological indices $0\le l\le h-1$ of the form $R_l\otimes Q_{v-s-l}$ at site degree $v$. The spaces $R_l$ are polynomial $\mathrm{GL}(V)$ modules of letter degree $s+l$ with trivial translations. Indeed use the linear resolution of the power of the maximal ideal in the polynomial ring on the $h$ linear brackets, then extend freely to all brackets. The lexicographic colon proof is given in [Veronese transfers](../veronese-transfer/Comparison.md), Section 3.1. One can choose this resolution equivariantly by successively taking the homogeneous spaces of minimal generators in the required degrees, using linearity of the resolution. All maps commute with translations since they use only the linear brackets.

By the long exact sequences it therefore suffices to kill $H^{1+l}(Q_{v-s-l})$ for $v-s-l\ge L-P-h$ on types $\xi\subseteq\mu$, by Littlewood–Richardson containment. This is exactly the vanishing proved in Section 2.1.

### 2.3. Separating the target

For an input in (5) write
$$
      j=1+\ell(\alpha)+q,\qquad k=\text{number of linear sites},
      \qquad \ell=j-k,\qquad z=N-j .
$$
The $\ell$ nonlinear positions include the donor. In a contributing profile $\ell\ge h-1$, since all $k$ linear sites give just one symmetric power $V_k$ and there are $\ell$ other one-row factors. This follows from Pieri. Before grouping the linear sites the same argument gives $j\ge h$.

On the target side of (5) we use two disjoint parts of the filtration.

* The subspace with at most $L$ nonlinear sites is given at each $\beta$ by $\mathcal F^{N-L} L_{N-\ell(\beta)}$ with its factor $W_\beta$.
* For $N-t\ge L+1$ the full graded spaces $W_\beta V_t L^{(2)}_{N-\ell(\beta)-t}$ are available by (6).

Call an input small when $j<4L$, $\ell<L$ and $\alpha$ contains no $i$. For fixed $q,\alpha$ satisfying the first and last conditions, take the whole subspace $\mathcal F^{\max(0,j-L+1)} L_q$ for these inputs. All remaining inputs are bounded using (6) at fixed $k$. We never assume that a particular profile coefficient satisfies the original translation equations by itself.

## 3. Independence of labelled placements

Use the labelled factors of a tensor product of symmetric powers, with $E_{AB}=y_A\cdot\partial_{y_B}$ on separate variables. We use two facts about transfers. First a transfer of $v$ letters from a donor of degree $p$ into a receiver of degree $q$ is injective if $0\le v\le p-q$. Indeed $\operatorname{Sym}^p V\otimes\operatorname{Sym}^q V$ has the multiplicity-free Pieri decomposition into types $(p+q-l,l)$, $0\le l\le\min(p,q)$. The two-position weight strings reach all these types after the transfer. This also shows that polarization into two labelled factors is injective, as one sees directly by multiplication back.

Second, on type $\mu$ consider a common output with one distinguished slot of degree $t=i-r$ and $m$ candidate positions of degrees $x_A\ge r$. There may be arbitrary polynomial spectator factors. At candidate $A$ the input degrees in the distinguished position and at $A$ are $i,x_A-r$ respectively. Transfer $r$ letters from the first to the second of these positions. Write
$$
             x=\max_A x_A,\qquad R_0=r+H,\qquad
                         s_0=(R_0-1)/(r-1).
$$
By the [Koszul appendix](Koszul.md), the images are independent and the maps injective on type $\mu$ if
$$
     r\ge2,\qquad H<r,\qquad
     (2s_0-1)(R_0+m-2)+2s_0(x-1)<M .                                \tag{7}
$$
This test works with any subset of candidate labels. For $x_A\le i$ one may equivalently transfer $i-x_A$ letters into the old factor of degree $x_A-r$ and put the resulting degree-$t$ factor in the distinguished position. Both maps are injective and their two-row images coincide by Pieri.

### 3.1. A second proof in a smaller range

We include a norm estimate also used in the finite checks. This part is independent of (7).

Work on type $\mu$ of a labelled product
$$
           V_t^{(0)}\otimes\bigotimes_{A=1}^{l} V_{x_A},
                 \qquad t=i-r,\qquad r\ge3 .
$$
Use any set of at most $4r/3$ candidate positions $A$ satisfying
$$
             r\le x_A\le i/7,\quad H\le r/3
       \qquad\text{or}\qquad r\le x_A\le i/5,\quad H\le r/8 .
$$
The other factors are spectators. Define $U_A$ as the image of the transfer $E_{A0}^{(r)}$ from the product with degrees $i,x_A-r$ in positions $0,A$, leaving all other positions fixed. Here $E_{AB}=y_A\cdot\partial_{y_B}$ on separate polynomial variables, and $(r)$ indicates divided powers.

**Claim.** These $U_A$ form a direct sum on type $\mu$. They also describe the images of transferring $i-x_A$ letters from a donor of degree $i$ to an old linear aggregate of degree $x_A-r$, placing the result of degree $t$ at $0$ and the remaining donor of degree $x_A$ at $A$. Indeed both two-factor maps are injective by the $\mathfrak{sl}_2$ strings, and their images coincide by two-row multiplicity-free Pieri.

Use the unitary factorial inner product, so $E_{AB}^*=E_{BA}$. Let $F_A$ be an input for $U_A$. The two-position strings give
$$
     \|E_{A0}^{(r)}F_A\|^2\ge \binom{i-x_A+r}{r}\|F_A\|^2.
$$
Indeed for degrees $p,q$ in the donor and receiver, the squared norm multiplier on two-row type $(p+q-s,s)$ for transfer $p'$ is
$\binom{p-s}{p'}\binom{q-s+p'}{p'}$. This follows from the standard weight strings, or directly on $(y_{1,1}y_{2,2}-y_{1,2}y_{2,1})^s y_{1,1}^{p-s}y_{2,1}^{q-s}$.

For distinct $A,B$, the commutator $[E_{0A},E_{B0}]=-E_{BA}$ commutes with both operands. Hence
$$
 E_{0A}^{(r)}E_{B0}^{(r)}
   =\sum_{b=0}^r(-1)^{r-b}
        E_{B0}^{(b)}E_{BA}^{(r-b)} E_{0A}^{(b)}.
$$
In the pairing with $F_A,F_B$ only $b\le H$ can contribute, since a site cannot exceed $M=i+H$ on type $\mu$. On $F_B$, raising at $0$ from $A$ with $E_{0A}^{(b)}$ has squared norm multiplier at most
$$
          \binom H b\binom{i-x_A+H+b} b .
$$
Indeed in the string formula $x_A-s\le H$ by the same first-row bound on the two-factor type, which is contained in $\mu$. The corresponding estimate holds on $F_A$ with $B$. The middle transfer has squared norm multiplier at most
$\binom{x_A-b}{r-b}\binom{x_B-b}{r-b}$ by the string formula at $s=0$. Divide the absolute value of the inner product by both image norms. The $b$-th summand is bounded by the geometric mean, at $x=x_A,x_B$, of
$$
 R_b(x)=
  \frac{\binom H b\binom{i-x+H+b} b\binom{x-b}{r-b}}
       {\binom{i-x+r}r}.
$$
Cauchy–Schwarz bounds the sum of these geometric means by the larger of $\sum_b R_b(x_A)$ and $\sum_b R_b(x_B)$.

For $b\le H$, bound the two binomial numerators after $\binom H b$ by $(i-x+H+b)^b/b!$ and $x^{r-b}/(r-b)!$, and bound the denominator below by $(i-x)^r/r!$. In both ranges $H+b\le2r/3\le(i-x)/6$. For $x\le i/7$ and $H\le r/3$ this gives
$$
 R_b(x)\le\binom H b\binom r b(7/6)^b6^{b-r},
 \qquad
 \sum_b R_b(x)\le 6^{-r}2^r 8^H\le(2/3)^r .                           \tag{8}
$$
For $x\le i/5$ and $H\le r/8$ the factor $6^{b-r}$ can be replaced by $4^{b-r}$. This gives a sum at most $2^{-r}(1+14/3)^H\le (2/3)^r$. Thus the last bound in (8) controls the absolute normalized inner product between two different images. Expanding the squared norm of a sum and using $2uv\le u^2+v^2$ proves the claim, since
$$
           (4r/3-1)(2/3)^r\le 8/9 <1\qquad(r\ge3).
$$
This last bound follows by taking the ratio of consecutive terms. The same proof applies with symmetric spectator factors by inclusion in the ordered product.

## 4. The small inputs

Set $x=j+\delta$, so $z=N-j=i-x$. Here $x\ge h-(h-2)/2\ge 5/2$, hence $x\ge3$, by $j\ge h$. Use separate donor letters $u$ and the commuting operators
$$
  A_v=\sum_{|\gamma|=v}\frac{v!}{\gamma!}[X^\gamma]\partial_u^\gamma,
                        \qquad Z_v=A_v/v\quad(v\ge1).
$$
Each application of $Z_v$ creates one bracket of degree $v$ using $v$ donor letters. At threshold one $[D_l,Z_v]=(v-1)Z_{v-1}\partial_{u_l}$ for $v>1$ and $[D_l,Z_1]=0$, by differentiation in the created bracket.

If $x>c$, apply $Z_1^z$ to the donor of degree $i$. Put the remaining slot $V_x$ among the high slots by ordinary symmetric multiplication, giving $\beta=\alpha\sqcup\{x\}$. This has the required cap because $\alpha$ has no $i$ and $z\ge1$. There are at most $L-1$ nonlinear positions since the linear brackets do not increase this count and the nonlinear donor is retained.

If $x\le c$, use three formal variables and the polynomial
$$
       \sum_{\sigma=1}^3 (y_\sigma-\bar y)^{x-1},
                     \qquad \bar y=(y_1+y_2+y_3)/3 .
$$
Replace $y_1^l y_2^v y_3^w$ by $Z_{l+1}Z_{v+1}Z_{w+1}$ and multiply by $Z_1^{z-2}$, using $z=i-x\ge2$. This operator respects the translation equations by the commutator formula and simultaneous translation invariance of the polynomial. All $i$ letters are used and $z+1$ low sites are created, giving $\beta=\alpha$. The largest generated profile by lexicographic counts from $c$ down has operator a nonzero multiple of $Z_x Z_1^z$, since $2^{x-1}+2(-1)^{x-1}\ne0$. Every term has at most $j+2\le c+L/8+2\le L$ nonlinear sites.

In each small subspace take leading low profiles in this lexicographic order and choose equivariant sections there. Perform each construction on the full section. Adding the same multiset preserves the profile order, so any smaller input profile or lower term of the operator gives a strictly smaller output profile.

At fixed $\beta$ and a fixed leading low profile label all nonlinear positions, representing symmetry by averaging. With $t$ output linear brackets we have
$$
       \ell=N-t,\quad r=i-t=\ell+\delta\ge h-1-|\delta|\ge H+1,\qquad
                 r\ge h/2,\qquad r+H=\ell+M-N<5L/4 .
$$
Each candidate position $A$ of the newly created nonlinear slot has degree $x_A=j+\delta=k+r\le4L+L/8$. There are at most $\ell<L$ candidates. Thus $r\ge2$, $s_0\le2$ and (7) applies, since
$$
             3(5L/4+L)+4(4L+L/8)<32L\le M .
$$
Removing this slot and $z=i-x_A$ linear brackets recovers the input profile including its high data. Its labelled coefficient before averaging is, up to a nonzero scalar, the transfer from $V_i V_{x_A-r}$ to $V_t V_{x_A}$ in Section 3. This holds for the leading $Z_{x_A}Z_1^z$ as well, by polarization followed by multiplication of all linear brackets. Equal old slots are already symmetric. Averaging the new slot with any equal old factors sums the corresponding labelled placements with equal nonzero coefficients. Section 3 makes the placements independent, including across different $j$ at the same output. Taking the greatest requested output profile at each $\beta$ proves joint injectivity on the original small subspaces in the first target region.

## 5. The remaining inputs

Take the upper bound $V_i W_\alpha V_k L^{(2)}_{q-k}$ for each such profile using (6). The number $p$ specifies how many new quadratic sites to create, and $\ell'$ counts the final nonlinear sites.
$$
\begin{array}{c|l|c|c|c|c}
 &\text{conditions}&p&R&\ell'=N-t& y\\\hline
 A&\ell\ge L&0&j+\delta+1&\ell+1& y\in I_R\\
 B&\ell<L,\ j\ge4L&L&j+\delta+1-p&\ell+p+1&y\in I_R\\
 C&\ell<L,\ j<4L,\ \max\alpha=i&8L&j+\delta+i-p&\ell+p&5L\le y\le6L
\end{array}
$$
For A and B the interval $I_R$ is $(L/4,5L/8]$ when $R\le2L$, and $(5L/8,L]$ when $R>2L$.

In C polarize one old slot of degree $i$ out of $W_\alpha$, retaining $\widetilde\alpha=\alpha\setminus\{i\}$. Else put $\widetilde\alpha=\alpha$. In all cases $L+1\le\ell'\le N$. Write $r=i-t=\ell'+\delta$.

Choose a threshold $u$ among the $D=c$ integers in $[i-D,i-1]$ with $u+1\notin\widetilde\alpha$. In $\widetilde\alpha$ lower every level above $u$ by one to obtain $\alpha'$. The total decrease is $\Delta\le P$. Choose the integer $y$ in the table and put $x=R-y$, $X=x+\Delta$. Demand only $X\notin\alpha'$ and $X\ne y$. Put $\beta=\alpha'\sqcup\{X,y\}$.

Both added levels lie in $(c,u]$. For A and B we have $7L/8<R\le i$. At $R\le2L$ we have $x>(7/8-5/8)L\ge c$ and $X\le2L+P<u$. At $R>2L$ we have $x>L$ and $X<i-5L/8+P\le u$. For C we have $i-8L<R<i-3L$, so $x>i-14L>c$ and $X<i-8L+P\le u$.

For each assignment construct an injection on type $\mu$ into $V_t W_\beta L^{(2)}_{N-\ell(\beta)-t}$. We will prove simultaneous injectivity for all assignments with fixed
$$
                 (\beta,t,u,X,\text{case}).
$$
In such a group every level of $\beta$ above $u$ is an old shifted one, so $\Delta$ and $x$ are fixed. The low nonlinear count $q-k+p=N-\ell(\beta)-t$ is fixed too. For each candidate $y$, the values $R=x+y$, $\ell'=N-t$ recover $j,\ell$ by the table, then $k,\alpha,q$ uniquely. Multiple old equal $y$'s are permitted.

**Cases A and B.** Insert $p$ quadratic slots by $A_2^p$ from $V_k$, giving $L^{(2)}_{q-k+p}$ and $V_{k'}$ with $k'=k-2p$. This is the identity in A. In B one has $k>3L$, so $k'>L>q-k$ guarantees injectivity by [Veronese transfers](../veronese-transfer/Comparison.md), Theorem 1. Indeed one can fix all brackets of degree above two, leaving at most $q-k$ old quadratic factors. At threshold two insertion commutes with translation derivatives since each quadratic bracket is killed by them.

Here
$$
  k'=t+x+y-i,\qquad
  r_0=\max(\lfloor L/4\rfloor+1,r-x)
       \le \min(y,r,i-x).
$$
Indeed $k'\ge0$ gives $r-x\le y$, $r\le i$, $i-x\ge y$ and $r\ge 7L/8$. In particular $r_0$ is common to the group.

Polarize $V_{k'}$ into $V_{y-r_0}\otimes V_{t+x-i+r_0}$. Use the labelled transfer
$$
       V_i\otimes V_{y-r_0}\longrightarrow V_{i-r_0}\otimes V_y .
$$
In (7) with $r_0$ in place of $r$ all candidates have $y\le L$, $m\le P$, $H\le h-2<r_0$, and $s_0\le2$. Thus (7) holds since
$$
                 3(5L/4+P)+4L<32L\le M .
$$
Next use one common injection
$$
      V_{i-r_0}\otimes V_{t+x-i+r_0}\longrightarrow V_t\otimes V_x
$$
by transferring $i-r_0-t$ letters into the second slot. This is injective since $i-r_0\ge\max(t,x)$.

**Case C.** Insert the $p$ quadratics from the separated $V_i$ of $W_\alpha$, leaving $V_{i-2p}$ with $i-2p\ge16L>q-k$. Again Veronese transfer applies. Now
$$
        r_0=2i-2p-t-x=y-k,\qquad
        L\le r_0\le6L\le r\le2p .
$$
Indeed $k<4L$, $8L<r=\ell+\delta+8L<10L$. Apply the same labelled transfer, since $k=y-r_0$. All candidates have $y\le6L$ and $H\le L/4-2<r_0$. Thus $s_0=1+H/(r_0-1)\le5/4$, and (7) holds with $r_0$ in place of $r$ because
$$
             \tfrac32(6L+L/4+P)+\tfrac52(6L)<32L\le M.
$$
The common final injection is
$$
     V_{i-r_0}\otimes V_{i-2p}\longrightarrow V_t\otimes V_x .
$$
Again $i-r_0\ge\max(t,x)$ by $r_0\le r\le2p$.

**Joint independence.** At the labelled transfer stage every unaffected factor, including the second input to the common injection and the low kernel after quadratic insertion, is a spectator. In the old high slots, before shifting levels, the output of this stage has exactly the multiset $\widetilde\alpha\sqcup\{y\}$. This is independent of the choice of $y$ in the fixed group, since one recovers it by removing $X$ from $\beta$ and undoing the shifts. It has at most $P$ entries by total letter degree. To average a newly formed $V_y$ with equal old entries, sum its labelled placements with a nonzero common coefficient. Distinct placements for the same $y$ as well as placements for different $y$'s are independent, by (7) with at most $P$ candidates, as checked above. Hence all maps in the fixed group are jointly injective up to this stage. The common injection into $V_t V_x$ preserves independence.

Finally transfer one letter from each of the high slots above $u$ into $V_x$, obtaining $V_X$. Each transfer is injective since donor ends above $u$, receiver ends at most $u$, and all donors of each level move together. Transfers from different donors into the same receiver commute, so they respect every equal-degree symmetry. The exclusion of $u+1$ prevents distinct old levels from becoming equal. This common injection preserves independence and $X$ is a separate high slot, as required.


## 6. Counting the images

Each remaining input has at least $D-P$ threshold choices. At any one threshold it has at least $3L/8-2-P$ possible values of $y$. The shorter interval in the table has length $3L/8$, and the exclusions on $X$ remove at most $P+1$ integers. Old occurrences of $y$ cost nothing. On the other hand, a fixed output $(\beta,t)$ occurs in at most $2PD$ groups of Section 5. Indeed there are at most $P$ choices for $X$ and $D$ choices for $u$. Cases B and C cannot both occur at fixed $\ell'=N-t$ since B has $\ell'\le2L$ and C has $\ell'>8L$.

Now $P\ge100$ follows from $d\ge a$, $L\ge128$ and $c+1\le L/4+1$. In particular
$$
      D\ge3P,\qquad 3L/8-2-P\ge7P/2-2>3P.
$$
Consequently
$$
                  (D-P)(3L/8-2-P)>2PD .
$$
Sum the input multiplicities over all choices. Each contributes at least the left-hand factor times its multiplicity. The joint injection within each group bounds the same sum by the right-hand factor times the multiplicity in the second target region. This proves the desired comparison on the remaining inputs. It uses no independence between different groups at the same output.

Together with the injection for the small inputs this gives $C\le K$ in (5), proving (3) at every step. The comparison of Section 1 follows. $\square$
