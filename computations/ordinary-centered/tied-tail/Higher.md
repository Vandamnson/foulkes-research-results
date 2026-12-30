# Higher exterior markers by a three-dimensional radical

This is the higher-marker step of the [tied-row argument](Proof.md). The [profile lemma](Profiles.md) and the transposition in the main proof supply the invariant templates. The symbol $m$ here indexes the exterior powers, independently of the size parameter in those files.

Let $b=2s+1$, $a=2s$, $q=b+1$, $E=H\oplus\mathbb C u$, $\dim H=b$. Use the old site algebra $\mathcal A$ and universal forms $X,\chi$ as in [Small.md](Small.md). Thus the coefficients of $X$ are the independent commuting doubletons, the coefficients of $\chi$ are exterior triple symbols, and $D_\alpha\chi=\alpha\wedge X$. Forms and the coefficient algebra are combined by ordinary tensor product. In all formulas multiply the template coefficients on the left of the active coefficients.

Take $3\le j\le a-3$ and put $k=a-j=2s-j$. The active input
$$
                   f\in\bigwedge^j H\otimes\mathcal A
$$
has site count $k$ and active letter degree at least $2k$. Assume the terms with fewer markers have already been eliminated. The two coefficients to be read in a relation have marked sizes $q-j$ and $q-j-1$. We assume that the contribution at the latter size from the $(j+1)$-marker family is the leading exterior map, up to scale, or that this family is absent.

## 1. Mixed exterior notation and the two prescribed coefficients

Use the exterior algebra of $H_I^*\oplus H_O^*$, for a marker copy $I$ and an output copy $O$. The forms from the two copies anticommute. Pull back $X$ and $\chi$ by the sum map and write the bidegree components as
$$
 X(I+O)=P+Q+R,\quad \deg_I(P,Q,R)=(2,1,0),\qquad
 \chi(I+O)=\sum_{i=0}^3\chi_i,\quad\deg_I\chi_i=i .
$$
In particular $Q(v_I,y_O)=X(v,y)$. To evaluate a biform on a marker, place its input vectors first, followed by all output vectors. Thus $Q^j$ represents $\epsilon_j j!\bigwedge^j X^\flat$, with $\epsilon_j=(-1)^{j(j-1)/2}$ and $X^\flat(v)=\iota_vX$.

For signs put the marked symbol first, with $u$ last inside the symbol. If it is represented by $z\wedge u$ with $z\in\bigwedge^h H$, use $\iota_z\Omega$ for its complementary form where $\Omega$ is a fixed volume form on $H$ and $\iota_{v_1\wedge\cdots\wedge v_h}=\iota_{v_h}\cdots\iota_{v_1}$. The marked derivative is represented by
$$
           \iota_{\iota_\alpha z}\Omega=(-1)^{h-1}\alpha\wedge\iota_z\Omega.
$$
This follows by checking basis wedges. On the next marked size, the derivative on old coefficients has the sign $(-1)^h$ since the marked symbol there has size $h$. Consequently if $A_j,B_j$ denote the two coefficients in the complementary identification, invariance requires $(D_\alpha B_j)[v]=\alpha\wedge A_j[v]$ for every marker $v$.

Set $n=j-1$. The prescribed profiles in these conventions are
$$
\begin{aligned}
 A_j&=(-1)^j Q^j,\\
 M&=(\chi_1 Q-\chi_2 R+\chi_0P)Q^{j-2},\\
 S&=-n(n-1)(\chi_1 P R-\chi_0P Q-\chi_3 R^2)Q^{j-3},\\
 B_j&=M\quad\text{or}\quad M+S .
\end{aligned}                                                         \tag{1}
$$
Both $M,S$ have bidegree $(j,j+1)$, one triple and $j-1$ doubletons. The derivative replaces $\chi_0,\ldots,\chi_3$ successively by
$$
 \alpha_O R,\quad\alpha_I R+\alpha_O Q,\quad
 \alpha_I Q+\alpha_O P,\quad\alpha_I P .
$$
Since $P,Q,R$ have even degree, direct substitution gives $D_\alpha M=\alpha_O Q^j$ and $D_\alpha S=0$. Here $\alpha_O$ is wedged on the left in the combined exterior algebra. Passing across the $j$ input covectors gives
$$
          (\alpha_O Q^j)[v]=(-1)^j\alpha\wedge (Q^j[v])=\alpha\wedge A_j[v].
$$
This proves the required relative normalization.

Before marked restriction on $E$ use the complementary identification
$$
             c_t(z)=(-1)^{q-t}\iota_z(\Omega\wedge u^*)
                       \qquad(z\in\bigwedge^t E).
$$
Then $c_t(z_H\wedge u)=\iota_{z_H}\Omega$. Also $c_{t-1}(\iota_\alpha z)=(-1)^t\alpha\wedge c_t(z)$. The old derivative on a term whose distinguished site has size $t-1$ contributes the sign $(-1)^{t-1}$. Thus the compatibility equation on the full $E$ profiles is exactly $(D_\alpha B_j)[v]=\alpha\wedge A_j[v]$ for every marker $v$, and (1) gives these profiles on replacing $H$ by $E$ throughout. The signed identification matters for the relative sign.

## 2. Splitting the kernel at the first profile

Write
$$
 r=2m+1,\qquad d=j-r,\qquad N_m=s+m-j,\qquad
 \iota_{\zeta_r}\Omega=X^{s-m}/(s-m)! ,
$$
where $0\le m\le\lfloor(j-1)/2\rfloor$. A negative site count gives the zero space. We claim that $A_j[f]=0$ gives a unique decomposition
$$
                  f=\sum_m\zeta_{2m+1}\wedge F_m,\qquad
         F_m\in\bigwedge^{j-2m-1}H\otimes\mathcal A_{N_m}.             \tag{2}
$$
Here $\mathcal A_{N_m}$ denotes the stated site count. The determinant factor associated to $\zeta_r$ is understood. In particular $N_m$ is the residual site count because $\zeta_r$ uses $s-m$ sites.

To prove this, fix a monomial of the sites of size $\ge3$. Let $p\le k$ be the doubleton degree in the remaining tensor. Its first-profile kernel is exactly the length-$b$ submodule of
$$
                     \bigwedge^j H\otimes S^p(\bigwedge^2 H).
$$
Indeed for every quotient of dimension $b-1$ the generic symplectic specialization proves vanishing after projection, as in [the projection test](Proof.md#4-independence). Conversely a tensor of length $b$ vanishes after such projections, and a generic $X$ is pulled back from just such a quotient.

The Schur labels $\mu$ of $S^p(\bigwedge^2 H)$ are precisely the paired partitions, each once. The two-marker argument in Small.md gives the highest-weight slice proof. A vertical $j$-strip giving length $b$ adds $r=b-\ell(\mu)$ new bottom boxes, with $r$ odd. Subtracting a column from the resulting shape leaves a vertical $d$-strip added to the paired shape $\mu-(1^{b-r})$ of size $2h$, where $h=p-(s-m)$. Conversely every such addition starting with a paired partition of size $2h$ is valid. In fact
$$
             h\le N_m=s-m-d-1,\qquad 2h+d\le b-r-d-2 < b-r .
$$
Thus the stripped shape fits in the first $b-r$ rows. This proves equality of multiplicities with the direct sum, over $m$, of
$$
        \det H\otimes\bigwedge^d H\otimes S^h(\bigwedge^2H).
$$
All the maps in (2) have image in the kernel since generically $\zeta_r$ contains the radical direction. To see that their sum is injective, take the largest $m$ with a nonzero coefficient in a relation and evaluate $X$ at rank $b-r$. Every term with smaller $m$ vanishes, and $\zeta_r$ is a nonzero volume multivector of the radical $L$. Therefore the projection of $F_m(X)$ to $\bigwedge^d(H/L)$ vanishes for every such $X$. The same statement holds whenever $L\subset\operatorname{rad}X$ has dimension $r$, by limits with $L$ fixed. At rank $2h$ the radical has dimension at least $r+d$, so one can choose $L$ avoiding each given set of $d$ basis indices in a basis adapted to the radical. Every coefficient of $F_m(X)$ is zero. Polarizing sums of $h$ decomposable forms proves $F_m=0$, a contradiction. This establishes (2).

Now $D_\alpha f=0$ implies $D_\alpha F_m=0$ separately, since the doubletons are derivative-invariant and the direct-sum argument still applies at unchanged total site count, regardless of letter degree. Each summand of (2) is itself highest if $f$ is highest, by equivariance for $H$ and by absence of the last letter $u$. For $d=0$ we have $j=2m+1$ and $N_m=s-m-1>0$ since $j\le a-3$. For $d>0$ we allow zero residual sites.

On the leading kernel use the template $B_j=M$ for $d>0$ and $B_j=M+S$ for $d=0$. On any linear complement of that kernel in the highest inputs use either template. This defines one linear output construction on the input space. All summands use the same first profile, and in a relation the first-profile equation restricts the input to (2).

## 3. Inverse on a symplectic quotient

Take $H=\langle w\rangle\oplus V$ and $X$ symplectic on $V$, zero on $w$. In (2) write $f=w\wedge G$, with $G\in\bigwedge^n V\otimes\mathcal A$ after evaluation of the doubletons. In the outputs restrict to $V$ and pull back by
$$
                  K=-(X^\flat|_V)^{-1}\colon V^*\longrightarrow V .
$$
Thus the output forms become multivectors on $V$. Set
$$
       A=K^*X,\quad B=(\iota_w\chi)|_V,\quad
       B^\#=K^*B,\quad T=(X^\flat|_V)^{-1}B^\flat.
$$
For $X=x^*\wedge y^*$ on a Darboux pair, $A=x\wedge y$. The notation $T^{[n]}$ means the sum of the actions on the $n$ individual wedge factors. Let $\iota_X$ on multivectors denote pair contraction, with $\iota_X(v_1\wedge v_2)=X(v_1,v_2)$ and the signs from moving the selected ordered pair to the front.

Divide all template evaluations on $w\wedge G$ by $\epsilon_n n!$. After the output pullback, the two operators in (1) give
$$
\begin{aligned}
 M'G&=B^\#\wedge G-\frac1n A\wedge T^{[n]}G,\\
 S'G&=B^\#\wedge A\wedge\iota_XG-A^2\wedge\iota_B G .               \tag{3}
\end{aligned}
$$
Indeed contracting $w_I$ into $P,Q$ gives zero, and into $\chi_1,\chi_2,\chi_3$ gives the output, mixed and input parts of $B$, respectively. On a marker $v$ and output covector $\gamma$, the pulled-back $Q$ evaluates to $X(v,K\gamma)=\gamma(v)$ and the pulled-back mixed part of $B$ gives $\gamma(Tv)$. Hence the $n$-th power of the first pairing gives $\epsilon_n n!$ times the identity, by commuting each output covector past the remaining input covectors. Replacing one of these $n$ identical factors by the second pairing gives the same scalar times $T^{[n]}/n$, by polarization. This proves the formula for $M$. For $S$ the input pair factors $P$ and $B$ give $\iota_X$ and $\iota_B$. The output pair factors have even degree and the ratio $\epsilon_{n-2}(n-2)!/(\epsilon_n n!)=-1/(n(n-1))$ cancels the scalar in $S$. This proves (3).

The next family's leading map $(-1)^{j+1}Q^{j+1}$ becomes a nonzero constant times projection of its input to $\bigwedge^{j+1}V$, since its $Q$ pairing is the identity on $V$ and ignores $w$. Thus for polynomial inputs this part is regular in any one-parameter family $X$ with fixed $V$ and fixed kernel line for nonzero parameter.

## 4. The simple pole in the two weak directions

Write
$$
 H=W\oplus U,\qquad W=\langle w,x,y\rangle,\qquad
 V=\langle x,y\rangle\oplus U,\qquad
 \Omega=w^*\wedge x^*\wedge y^*\wedge\Omega_U .
$$
Take $X=Y+\delta x^*\wedge y^*$ with $Y$ symplectic on $U$ and $Y^{s-1}/(s-1)!=\operatorname{Pf}_U(Y)\Omega_U$. Put $L=x\wedge y$, $A=A_U+\delta^{-1}L$, $D_i=A_U^i/i!$ for $i\ge0$, and $D_{-1}=0$. Here $D_i$ denotes a divided power only in §§4–5. The old derivatives will not be used there. By the defining volume identity for $\zeta_r$ the summand with index $m$ has
$$
     G=\operatorname{Pf}_U(Y)\big(L\wedge D_{m-1}+\delta D_m\big)
                            \wedge\overline F_m(X),                    \tag{4}
$$
where the bar projects the marker to $V$ along $w$. This follows by expanding $X^{s-m}/(s-m)!$ and using the Darboux identity
$$
 \operatorname{Pf}_U(Y)\,\iota_{D_i}\Omega_U
                       =Y^{s-1-i}/(s-1-i)! .
$$

Read the component containing both $x,y$ of the coefficient of $\delta^{-1}$ in (3). Write $\beta=\chi(w,x,y)$. Only the part $B=\beta x^*\wedge y^*$ contributes to this component. Here are details to check this assertion and the possible powers of $\delta$.

* In $G$, the piece with two weak directions has constant term $\operatorname{Pf}_U(Y)L D_{m-1} F$, where $F$ denotes the projection of $F_m(Y)$ to $\bigwedge^d U$. The pieces with zero or one weak direction are divisible by $\delta$, and the one with zero weak directions is $\delta\operatorname{Pf}_U(Y)D_m F+O(\delta^2)$.
* The components of $B^\#$ with $i$ weak directions have order at least $-i$. A mixed component in $B^\#\wedge G$ needs one weak direction from $G$ and hence is regular. The same holds in $B^\#\wedge A\wedge\iota_X G$ because $\iota_X$ removes zero or two weak directions, and the term $\delta^{-1}L$ in $A$ cannot accompany a mixed component of $B^\#$. The component of $B^\#$ on $U$ is regular. If $\delta^{-1}L$ is used with it, the zero-weak part of $\iota_XG$ is already divisible by $\delta$.
* In $A\wedge T^{[n]}G$, a map from $U$ to the weak pair can have order $-1$ but then needs the one-weak part of $G$ and $A_U$. A map in the other direction is regular and needs the one-weak part of $G$ and $\delta^{-1}L$. Maps within $U$ give regular contributions. In $A^2\wedge\iota_B G$, the pole term of $A^2$ is $2\delta^{-1}LA_U$. For it to give a pole, the contraction must remove both weak directions from the constant term of $G$.

For the remaining $B=\beta x^*\wedge y^*$, we have $B^\#=\beta\delta^{-2}L$ and $T=\beta\delta^{-1}$ times projection to the weak pair. The first term of $M'$ gives $\beta\operatorname{Pf}_U(Y)L D_m F$ as the coefficient of $\delta^{-1}$. The second gives $-2/n$ times $\beta\operatorname{Pf}_U(Y)L A_U D_{m-1}F$, since $T^{[n]}$ acts twice on the two weak directions. The total is therefore
$$
                   \frac{d}{n}\,\beta\operatorname{Pf}_U(Y)L D_m F
             \qquad(d=n-2m).                                         \tag{5}
$$

We need $S'$ only for $d=0$, in which case $m\ge1$ and $F$ has no marker. The zero-weak part of $\iota_XG$ is
$$
 \delta\operatorname{Pf}_U(Y)
          (\iota_Y D_m+D_{m-1})F+O(\delta^2)
   =\delta\operatorname{Pf}_U(Y)(s-m+1)D_{m-1}F+O(\delta^2).
$$
Indeed $\iota_Y D_m=(s-m)D_{m-1}$ by counting pairs in dimension $2(s-1)$. Thus the first term in $S'$ gives $m(s-m+1)$ times $\beta\operatorname{Pf}_U(Y)L D_m F$, and the second gives $-2m$ times that same tensor. The total pole coefficient for $M'+S'$ when $d=0$ is
$$
                    m(s-m-1)\,\beta\operatorname{Pf}_U(Y)L D_m F .     \tag{6}
$$
This is a nonzero scalar multiplier because $N_m=s-m-1>0$ in this case by §2. In the other cases (5) has nonzero scalar multiplier. In particular no unexamined higher-order pole affects these coefficients.

## 5. Isolating the largest index

The $(j+1)$-marker leading term has no pole by §3. Thus (5)–(6), with $L$ removed, give
$$
         \chi(w,x,y)\sum_m c_m\operatorname{Pf}_U(Y)
               D_m\wedge\pi_U F_m(Y)=0,                               \tag{7}
$$
where all relevant $c_m$ are nonzero and $\pi_U$ is marker projection along $W$. Since $\operatorname{Pf}_U(Y)D_m$ is volume-dual to $Y^{s-1-m}/(s-1-m)!$, this is polynomial in $Y$ and valid for all skew forms on $U$. Scale $Y$ to separate the components of original doubleton degree $p$. Indeed the factor from $F_m$ has degree $h=p-s+m$ and the product has degree $p-1$. At fixed $p$, the number of non-doubleton active sites is $\ell=k-p=N_m-h$, independent of $m$.

At the fixed original degree $p$, take the largest $m$ for which the degree-$h$ component of $F_m$ is nonzero as a polynomial before specialization. Specialize $Y$ to rank $2(s-1-m)=b-r-2$. Terms with smaller indices disappear, and the remaining volume-dual factor is a nonzero top multivector of the $2m$-dimensional radical of $Y$ on $U$. Wedging this multivector tests precisely the projection of the marker modulo that radical. Hence for every skew form $X_0$ on $H$ with radical $Z$ of dimension $r+2$, and every ordered independent triple $w,x,y$ in $Z$,
$$
          \chi(w,x,y)\,\pi_{H/Z} F_m(X_0)=0.                          \tag{8}
$$
Indeed one can choose the decomposition $H=W\oplus U$ for any such triple and restrict $X_0$ to $U$. Keeping $Z$ fixed and taking limits shows that (8) holds whenever $Z\subseteq\operatorname{rad}X_0$ has dimension $r+2$.

Now take $X_0$ of rank $2h$. Choose a basis adapted to its radical and fix any one of the $d$-index marker coordinates of $F_m(X_0)$. The number of radical basis vectors outside these indices is at least
$$
         b-2h-d = j+2+2\ell \ge r+2 .
$$
Any triple of these vectors extends to a basis of an $(r+2)$-space $Z$ avoiding the chosen marker indices. By (8) that marker coefficient is killed by each of the corresponding triple generators. These are independent exterior generators, and there are at least $\binom{j+2+2\ell}{3}>\ell$ of them. An element killed by each must be divisible by their exterior product, impossible for an element on $\ell$ non-doubleton sites unless it is zero. This holds for every marker coordinate, so $F_m(X_0)=0$ at rank $2h$. By closure it vanishes on all ranks $\le2h$. Polarizing sums of $h$ decomposable forms again gives $F_m=0$, a contradiction.

This eliminates the entire current family. Iterating in increasing $j$ proves independence, in the range under consideration. $\square$
