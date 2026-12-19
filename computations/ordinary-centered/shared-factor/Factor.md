# Relations on pairs with a common factor

Work over $\mathbb C$. Write $V_j=\operatorname{Sym}^j V$. Think of each symmetric power as forms in a separate slot. A minor on slots $0,i$ is a two-by-two determinant using those two slots and any two letters.

## 1. The quotient on labeled slots

**Lemma.** In $V_r\otimes V_{t_1}\otimes\cdots\otimes V_{t_l}$, impose on each pair $0,i$ all the Pieri summands with second part at least two as relations. For $r\ge3$ and $t_i\ge2$, the quotient is

$$
                V_{r+\sum_i(t_i-1)}\otimes V^{\otimes l}.             \tag{1}
$$

The quotient map keeps one letter at each of the $l$ other slots, by polarization, and multiplies all remaining letters in the common slot. If equal sizes $t$ are symmetrized, with $n_t$ occurrences, the last factor in (1) becomes $\bigotimes_t V_{n_t}$.

**Proof.** Let $S=\operatorname{Sym}(V)$ with its usual grading. For size $t$ let $M_t$ be the graded $S$-module obtained from $S\otimes V_t$ by the indicated pair relations, graded by degree at slot 0. It is generated in degree zero with relations generated in degree two. To see this, products containing two minors on the pair have second part at least two by Pieri. Conversely a highest vector of second part $j\ge2$ at degrees $r,t$ is

$$
             (x_0y_i-y_0x_i)^j x_0^{r-j}x_i^{t-j}.
$$

Keep the first two minors and expand the other $j-2$. Each term is an element with two minors and common-slot degree two multiplied by a form of degree $r-2$ at slot 0. The whole relation space follows by equivariance.

The polarization map defines an $S$-linear injection
$M_t\to G_t=S(t-1)\otimes V$, with $(G_t)_u=V_{u+t-1}\otimes V$ and negative symmetric degrees interpreted as zero. The map agrees with the full target in every degree $u\ge1$. Indeed the target has just the two Pieri components of second parts zero and one, each once. The image of the pure $x$ vector is nonzero, and retaining the marked letter in the single minor gives a nonzero second component. At degree zero this is the usual embedding of $V_t$ by polarization.

For any collection of the remaining slots let $N$ be the tensor product of their $M_{t_i}$ over $S$. This too has generators in degree zero and relations generated in degree two. Tensoring the presentations simply imposes all the pair relations on the common polynomial variables. In particular for some vector spaces $H,B$ there is a presentation

$$
                S(-2)\otimes H\longrightarrow S\otimes B
                         \longrightarrow N\longrightarrow0 .
$$

The degree-$r$ part of $M_t\otimes_S N$ is the cokernel of
$(M_t)_{r-2}\otimes H\to(M_t)_r\otimes B$. For $r\ge3$ both terms and the map are unchanged when $M_t$ is replaced by $G_t$. Hence that cokernel is $V\otimes N_{r+t-1}$. Repeat with the other slots. The degree only increases. This proves (1), with the promised map since the successive multiplications commute. The map respects permutations of equal sizes, and taking coinvariants is exact. $\square$

The degree restriction matters. With two letters, $r=2$ and $t_1=t_2=2$, the ambient dimension is $27$. Each pair supplies at most three relations after including the other slot. The proposed right hand side would have dimension $20$, one too small even if all six relations are independent.

## 2. Applying the lemma to the centered site relations

Use [Sum, Section 4](../sum-bound/Sum.md#4-relations-supplied-by-a-largest-slot). In $P_a=\operatorname{Sym}(\bigoplus_{j=2}^a V_j)$ let $K_a$ be the relations on $a$ centered sites. Order products first by fewer factors and then by larger sum of squared sizes, breaking ties among size profiles arbitrarily. Take the initial subspace of $K_a$ in each profile, including cancellations. For a pair of sizes $a,t$ the initial relation space includes every pair summand of second part at least two, multiplied by any other factors. This follows from the star calculation in the cited section. Crucially, the most unequal allowed split comes first here.

Consider a profile with one size-$a$ slot, some additional slots, and a list of other slots of sizes $t_i<a$. Assume the first two groups have total size $r$ and use no size in the last group. Let $B=\bigotimes_t\operatorname{Sym}^{n_t}(V_t)$ for the last group. Write $J$ for the initial relation subspace in this profile.

**Corollary.** The following is a character inequality, with brackets indicating characters.

$$
       [J]\ \succeq\ [V_r\otimes B]
                  -\left[V_{r+\sum_i(t_i-1)}\otimes\bigotimes_t V_{n_t}\right].
                                                                    \tag{2}
$$

Multiply the forms in the first two groups together into a single slot. This defines a surjection onto $V_r\otimes B$, since the sizes do not overlap between this slot and the last group. The image of $J$ includes every product containing two minors between the combined slot and an individual slot in the last group, followed by the equal-size symmetrizations. Indeed, take the two common entries from the size-$a$ slot and distribute the remaining $r-2$ letters among the first two groups in their remaining degrees. The pair lemma applies before the multiplication. These products span the relations of Section 1. Subtracting the quotient (1) proves (2). This proof uses a surjection on the relation space. It needs no lift of the full quotient through a particular polarization.

## 3. Exact initial space when a largest factor occurs

For clarity we give a sharper statement, independent of the use of (2) in [the comparison](Comparison.md). Let a profile consist of $m\ge1$ slots of size $a\ge3$ and $n_t$ slots of each size $2\le t<a$. Put $l=\sum_{t<a}n_t$ and let $d$ be the total degree. Then the profile quotient by its initial site relations has character exactly

$$
                         \left[V_{d-l}\otimes\bigotimes_{t<a}V_{n_t}\right].
                                                                    \tag{3}
$$

First take the relations on pairs of size $a$. Equal-slot symmetry already kills odd second parts, so the remaining quotient on those slots is $V_{ma}$. For example, on labeled tensors imposing full symmetry on every such pair imposes symmetry on all their individual letters. Pass to coinvariants after this observation. Now (1), or the reasoning in (2), gives the upper bound (3).

For the lower bound use the curve evaluation of [Jets, Section 1](../moment-deformation/Jets.md#1-centered-sites-on-a-formal-curve). Here the total deficit need not be less than $a$. Assign a polynomial in $t$ without constant term and of degree at most $a-1$ to each letter, with independent coefficients. Evaluate on the $a$ sites given by substituting $\zeta t$ for all $a$th roots of unity $\zeta$. These sites are centered. A power sum of each positive-degree form starts in $t$-degree at least $a$, with coefficient $a[t^a]$ of that form on the curve. On a product of $m+l$ generators use the product of these coefficients. Higher orders contribute zero to the coefficient of $t^{a(m+l)}$.

Distinguish one letter $x$ with curve $X(t)$ and denote the other curves by $Y(t)$. Over the field where the initial coefficient of $X$ is invertible take $t=T(z)$ inverse to $z=X(t)$ and write

$$
 C(z)=a(z/T(z))^a zT'(z)/T(z),\qquad Z(z)=Y(T(z))/z .
$$

For a slot of size $j$ and a dehomogenized form $f$ at that slot, the curve coefficient is
$[z^{a-j}]C(z)f(Z(z))$ by formal change of variable. Coefficients $C_i,Z_i$ through $i=a-2$ are algebraically independent. Indeed $C_i=a[t^a]X^{a-i}$ give a triangular change beginning with $a([t]X)^a$, and the $Z_i$ are triangular in each of the other curves over the field of $X$.

Give $C_i$ and the entries of $Z_i$ weight $i^2$. A slot with deficit $\delta=a-j$ has maximum weight $\delta^2$. At $\delta=0$ its value is $C_0 f(Z_0)$. At $\delta>0$ the component of weight $\delta^2$ is

$$
                C_\delta f(Z_0)+C_0\,df(Z_0)[Z_\delta].
$$

Every other contribution splits the positive index into two or more positive parts, decreasing the weight strictly. For fixed total degree and order, the sum of squared deficits differs from the sum of squared sizes by a constant. Therefore the maximum-weight test kills initial relations in the selected profile. To check ties, a monomial reaching that maximum records the multiset of positive indices, one $C_\delta$ or one entry of $Z_\delta$ per positive deficit. It therefore identifies the profile even at a tie.

Set $v=(1,Z_0)$. The displayed component for $j<a$ is the original homogeneous form evaluated with $j-1$ copies of $v$ and one copy of

$$
                  u_j=C_\delta v+j C_0(0,Z_\delta),
$$

using normalized polarization. Each size-$a$ factor evaluates at $v$ with the further scalar $C_0$. Thus the test is multiplication into the common slot followed by evaluation of (3) at $v$ and the independent $u_j$, with a common factor $C_0^m$. This map to (3) is surjective by (1) after combining the size-$a$ slots. Evaluation is injective because the $u_j$ are independent over the field of $C_0,Z_0$ and a homogeneous form is determined on the chart $v_1=1$. This proves the lower bound, hence (3).
