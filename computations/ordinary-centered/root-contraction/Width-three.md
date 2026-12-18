# Full length with third part at most three

Local research draft, 13 December 2026. This is an ordinary multiplicity result in characteristic zero, pending independent review. It does not settle Foulkes in general.

**Proposed theorem.** Suppose $3\le a\le b$ and $\lambda\vdash ab$ has exactly $a$ parts and $\lambda_3\le3$. Then
\[
                     [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].
\]

Write $\lambda=(A,B,\nu)$ and $m=|\nu|$. The main step here is to compare generators **in two consecutive degrees** for the tails
\[
                 \nu=(3^{a-3},3-e),\qquad e=1,2.             \tag{1}
\]
One extra degree allows the argument to work even if the diagonal space does not generate the source. The target calculation uses an integer certificate for all $a$ in Section 5.

## 1. Reduction

We may take $a\ge5$ by the known small cases, see [Ikenmeyer on McKay's propagation theorem, introduction and Corollary 1.4](https://arxiv.org/pdf/1509.04957#page=2). Write $U_j=\mathrm{Sym}^j\mathbb C^2$ and $S_j=\mathrm{Sym}^j U_a$, with $S_j=0$ for negative $j$. Use $K_{n,c}=K_{n,c}^\nu$ as in [Incidences.md](Incidences.md). Its multiplicity of $U_{A-B}$ for $A+B=nc-m$ equals the corresponding plethysm multiplicity, by the parabolic highest-vector argument in [Many.md, Section 2](../common-roots/Many.md).

The tails consisting entirely of ones or entirely of threes are covered by [Constant-tail.md, Sections 1 and 3](../marked-line/Constant-tail.md). In these cases the source is $S_{b-a+1-q}$ for $q=\lambda_3$, and one nonzero invariant at $a+q-1$ target sites suffices. For $q=2$ and $m<a$ use [Free.md, Section 5](../deficit-comparison/Free.md). For $q=2$ and $m\ge a$ use the first bound of [Incidences.md](Incidences.md). The same bound works for $q=3$ with at least two tail parts below three, since $t=\#\{\nu_i=3\}\le a-4$. Thus (1) is all that remains.

For $d=b-a\ge0$ we will prove
\[
  K_{a,a+d}\ \preceq\ K_{a,a}S_d+T_eS_{d-1}
                         \ \preceq\ K_{a+d,a},                \tag{2}
\]
where the order is by binary multiplicity, products denote tensor products and
\[
                   T_1=U_{a-1},\qquad T_2=U_{a-2}+U_a .
\]
These can overestimate what the source needs.

## 2. The dual model

For clarity, in this section the number of sites is $n=a$ or $a+1$. Pad $\nu$ by zeros to length $n-2$ and reverse its complement in width three. The resulting dual weight is $\beta=(e)$ or $(3,e)$ respectively. On binary columns $X$ and dual columns $Z$ use the equations $XZ^{\mathsf t}=0$, with as many rows of $Z$ as parts of $\beta$. Take dual highest type $\beta$, site degree in $X$ minus site degree in $Z$ equal to $c-3$ everywhere, and the **alternating** character on sites.

This gives $K_{n,c}$ compatibly with binary multiplication. To justify the model, use a square matrix on $n$ rows, with any extra rows beyond the original letters having weight zero. Substitute its first two rows for $X$ and the bottom rows of its inverse transpose in reverse order for $Z$, and multiply by the cube of its determinant. A highest vector in the dual rows is a combination of products of initial minors in those rows, with binary coefficients. Complementary minors make the substitution polynomial, providing the required transverse weight and invariance. Conversely, on simultaneous binary and transverse highest vectors replace the first three columns of the initial-minor products by complementary minors. The remaining columns are purely binary. Binary translates give all vectors. The determinant cube switches site sign and shifts site degree by three. This is the complementary-minor argument of [Many.md, Section 4.1](../common-roots/Many.md) with odd power.

The equations form a regular sequence and define the reduced incidence ring. The open set with $X$ of rank two is a vector bundle over the full-rank matrices. It is dense since the annihilator of the rows of $Z$ has dimension at least two and one can vary $X$ there. The codimension equals the number of equations and this open set is smooth. Thus this is a generically reduced complete intersection with a single component and no embedded primes. Generic independent rows of $X,Z$ satisfying the equations arise by basis completion. This also verifies injectivity of the substitution on the incidence ring. All projections used here are exact in fixed degrees by semisimplicity.

## 3. An upper bound on source generators

At $n=a$ there is just one dual row. Work first before imposing the incidence equations, since passing to the quotient preserves the claimed generation bound. Fix a dual monomial of site degrees $f_x$ summing to $e$. Its binary coefficients have site degrees $c-3+f_x$. Under the stabilizer of the monomial take the alternating character, and then induce the alternating sum on all sites. One representative of each orbit suffices.

Consider the cokernel of multiplication from degree $c-1$ by symmetric multilinear binary forms $U_a$. By the bundle Koszul complex as in [Incidences.md, Section 1](Incidences.md), its character is bounded above by the sum of the corresponding alternating parts of
\[
       \bigwedge^{v+1}U_a\ \otimes\
       H^v\big((\mathbb P^1)^a,\mathcal O((c-4+f_x-v)_x)\big),
                       \qquad 1\le v\le a .                  \tag{3}
\]
Indeed successive connecting maps bound the cokernel by subquotients of these groups. A contributing first-cohomology site has $v\ge c-2+f_x$. For $c\ge a+2$ this requires $v=a$ and every $f_x=0$, impossible here.

At $c=a+1$ only $v=a-1,a$ can occur.

* For $v=a$, every $f_x\le1$, so there is one possible orbit. A zero site contributes $H^1(\mathcal O(-3))=U_1$ and a one site contributes $H^1(\mathcal O(-2))=U_0$. The cohomological sign cancels the required alternating sign, leaving $\mathrm{Sym}^{a-e} U_1=U_{a-e}$. The exterior factor is trivial.
* For $v=a-1$ there must be $a-1$ zero sites, giving $H^1(\mathcal O(-2))$, and a site with $f_x\ge2$ for zeroth cohomology. This occurs only for $e=2$, with one double site and $H^0(\mathcal O)=U_0$. The exterior factor is $\bigwedge^a U_a=U_a$.

This proves the bound $T_e$ at the extra degree. The multiplication action is commutative, so induction from these two degrees gives the first inequality of (2).

## 4. The available target generators

The projection $P_{n,c}$ retains strictly positive transverse degree at every site. In the target the pure binary variables form a polynomial subalgebra with degree-$j$ part $S_j$. As $m\ge a+1$ for $a\ge5$ in (1), the shuffle proof of [Incidences.md, Section 2](Incidences.md), applied with the *upper site count* $a+1$ and $L=a$, gives
\[
                P_{a,a}=K_{a,a},\qquad
                P_{a+1,a}=K_{a+1,a}-U_a K_{a,a}.              \tag{4}
\]
The needed counts are $z=a-3\ge2$ and at least $a-3$ tail parts at least two. This use of the shuffle proof only involves the counts, with no restriction on the gap or parity. Lifts of bases of these two projected spaces are jointly independent over the pure binary polynomial algebra. In a relation take the lowest degree in the binary generators and reduce the lifted coefficients modulo those generators. Independence then follows by separating monomials of that degree, as in [Many.md, Section 2](../common-roots/Many.md). Hence it suffices that $P_{a+1,a}\succeq T_e$.

Use the abbreviations
\[
 V=U_{a-3},\quad W=U_{a-2},\quad X=U_{a-1},\quad Y=U_a,\quad H=U_1,
 \qquad W_j=\bigwedge^j W.
\]
At $n=a$, a free alternating term must have at least two dual-positive sites since $\dim V=a-2$. Thus $K_{a,a}=0$ for $e=1$, and $K_{a,a}=W_2$ for $e=2$ by the two singleton sites. Equation terms have smaller dual degree and vanish.

At $n=a+1$ a free term needs at least three dual-positive sites. Write $F_\rho$ for the type $\rho$ before imposing the equations. The needed characters are
\[
\begin{array}{ll}
 F_3=W_3,&F_{21}=\mathbf S_{21}W,\\
 F_{31}=X W^2+V\,\mathbf S_{211}W,&
 F_{22}=X W_2+V\,\mathbf S_{22}W,\\
 F_{32}=Y W_2+X^2 W+V X W W_2+
                      (\bigwedge^2 V)\,\mathbf S_{221}W .
\end{array}                                                     \tag{5}
\]
Here powers without $\mathrm{Sym}$ are tensor powers. To see the enumeration, unmarked sites carry $\bigwedge^{a+1-l}V$ for $l$ marked sites. A collection of $j$ singleton sites contributes $\bigwedge^j(W\otimes Z_0)$, with $Z_0$ the two-dimensional dual-letter representation, so transposition of the dual partition gives the Schur factor on $W$. A single double or triple site contributes $X\,\mathrm{Sym}^2 Z_0$ or $Y\,\mathrm{Sym}^3 Z_0$. Removing a horizontal strip by Pieri gives the factors in (5). Explicitly a double site for $31$ leaves $2$ or $11$, for $22$ leaves $2$, and for $32$ leaves $3$ or $21$. A triple site for $32$ leaves $2$. For the pattern of two double sites and one singleton, decompose $\bigwedge^2(X\otimes\mathrm{Sym}^2 Z_0)$. The symmetric and alternating squares of $\mathrm{Sym}^2 Z_0$ have types $4,22$ and $31$, respectively. Tensoring with the singleton, each square supplies type $32$ once, yielding $X^2W$. These exhaust the patterns with at least three markings.

Use the Koszul resolution of the incidence equations, of letter type $H\otimes Z_0$ and zero site degree difference. Only terms through order two can survive. At first order remove one box by Pieri. At second order a vertical strip of two has coefficient $\mathrm{Sym}^2 H$ and a horizontal strip of two has coefficient $\bigwedge^2 H=1$. For $32$ the vertical strip leaves $21$, and the horizontal ones leave $3$ or $21$. Using $W W_2=W_3+\mathbf S_{21}W$, (4) therefore reads
\[
 \begin{split}
 P^{(1)} &= F_{31}-H W W_2,\\
 P^{(2)} &= F_{32}-H(F_{31}+F_{22})+H^2\mathbf S_{21}W+W_3-Y W_2 .
 \end{split}                                                    \tag{6}
\]
Here $P^{(e)}$ denotes $P_{a+1,a}$ for the tail (1).

## 5. An all-parameter integer certificate

The three multiplicities we require are
\[
        [U_{a-1}]P^{(1)},\quad [U_{a-2}]P^{(2)},\quad [U_a]P^{(2)} .
\]
Here brackets refer to highest-weight multiplicity. We give details of the finite reduction so the verification is reproducible without an assumption of eventual positivity.

Use the elementary identities from exterior Pieri,
\[
 \mathbf S_{21}W=W W_2-W_3,\quad
 \mathbf S_{211}W=W W_3-W_4,\quad
 \mathbf S_{22}W=W_2^2-W W_3,\quad
 \mathbf S_{221}W=W_3 W_2-W_4 W.
\]
For the last identity, $W_3 W_2$ contains the shapes $221,2111,11111$ and $W_4 W$ contains the latter two. Expand each $\bigwedge^j U_{a+d}$ by grouping the signed permutation projector by cycle type $\rho\vdash j$. Its term is
\[
 \frac{(-1)^{j-\ell(\rho)}}{\prod_r r^{m_r}m_r!}
       \prod_{k\in\rho} z^{k(a+d)}
            \frac{1-x^{k(a+d+1)}}{1-x^k},
 \qquad x=z^{-2},
\]
where $m_r$ is the multiplicity of $r$ in $\rho$. The constant $H$ has character $z(1+x)$. For each term, take the coefficient at the desired weight after multiplying the character by $1-x$. This subtracts the weight two higher, giving the multiplicity.

After clearing denominators by $7!$, each result is a sum of integer multiples of
\[
 B_{\mathbf k}(s a+t)=[x^{s a+t}]\prod_{k\in\mathbf k}\frac{1}{1-x^k},
                                                               \tag{7}
\]
where a negative index gives zero, $1\le\#\mathbf k\le7$, every $k$ divides 60, and $s,t$ are integers. To see the shifts explicitly, if there are $c$ factors $H$, and the target is $U_{a-l}$, the initial index is
\[
       \tfrac12\left((\sum k-1)a+\sum k d+c+l\right).
\]
Subtract $k(a+d+1)$ for each chosen nonconstant numerator term, then the chosen exponent from $(1+x)^c(1-x)$. The script verifies integrality, the length and divisibility bounds term by term.

For nonnegative index $N$, (7) is a polynomial of degree at most six in $N$ on each residue class modulo 60. Indeed its proper rational function has poles of order at most seven at 60th roots of unity. Partial fractions give the claim for **every** $N\ge0$. The threshold in the table is obtained by requiring all positive-slope indices in (7) to be nonnegative and all negative-slope indices to be strictly negative thereafter. Constant indices require no test. Thus for $a$ from the threshold on, each multiplicity is a polynomial of degree at most six along each progression of step 60.

For each row of the table take the 60 starts beginning at its threshold. The entries are the minima over these starts of the forward differences of orders zero through six with step 60. Each minimum is taken separately.

| Required weight | Threshold | Minima |
|---|---:|---|
| $U_{a-1}$ in $P^{(1)}$ | 5 | 4, 16125, 85950, 81000, 0, 0, 0 |
| $U_{a-2}$ in $P^{(2)}$ | 6 | 16, 7689410, 191385850, 882651000, 1343250000, 648000000, 0 |
| $U_a$ in $P^{(2)}$ | 7 | 44, 8456110, 200389725, 903985500, 1356750000, 648000000, 0 |

The exceptional $a=5$ in row two gives 5, and $a=5,6$ in row three give 5 and 17. All three multiplicities are positive by Newton interpolation in the binomial basis. This proves the second inclusion of (2) and completes the argument conditional only on the indicated draft lemmas and the finite arithmetic.

Run [width_three.py](width_three.py) with assertions enabled to reproduce [width_three.txt](width_three.txt). The implementation uses $B_{\mathbf k}(N)=B_{\mathbf k\setminus\{k\}}(N)+B_{\mathbf k}(N-k)$, removing one occurrence, with the empty list giving the Kronecker delta at zero. It also checks the seventh differences as an arithmetic consistency check. The proof of the degree bound above is essential to the inference for all parameters.
