# The next height in the critical Foulkes transfer

Research draft of 22 December 2026. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. What the transfer detects

Let $d\ge2$ and write $W_j=S^j V$ for a finite dimensional vector space $V$. Define
$$
 \begin{aligned}
 \mathcal K_d(V)&=\{P\in S^{d+1}W_d:
             P(uQ)=0\ \text{for all }u\in V^*,\ Q\in S^{d-1}V^*\},\\
 D&=\prod_{i=1}^{d+1} E_{u v_i},\qquad
 E_{ij}=i\cdot\partial_j .
 \end{aligned}
$$
Slot names in a subscript denote covector variables. If $F$ is the polarization of $P$ evaluated on $v_1^d,\ldots,v_{d+1}^d$, then $F$ is symmetric of degree $d$ in each old slot and initially independent of $u$. The kernel condition is precisely $D F=0$. Indeed the derivatives replace each pure power by $d u v_i^{d-1}$, and polarization in $Q$ allows independent arguments in place of the repeated $Q$.

**Theorem 1.** No Schur type of length exactly $d$ occurs in $\mathcal K_d(V)$. Equivalently, in $d$ letters every equation of degree $d+1$ on degree-$d$ forms having a linear factor is a linear combination of equations obtained from fewer letters by linear substitutions.

The equivalence uses polynomial functoriality. A highest vector of length $h$ uses only the first $h$ letters, and its translates generate a copy of its Schur module. Taking dimension $d$ therefore detects exactly the multiplicities needed here.

There is a more precise statement before imposing any symmetry. Regard $D$ as an operator on $(S^dV)^{\otimes(d+1)}$, so that the old slots are labeled. Its kernel in length exactly $d$ is
$$
 \boxed{\displaystyle
        \begin{cases}
          \mathbf S_{((d+1)^d)}V \text{ with the alternating slot character},
                                                      &d\text{ even},\\
          0,                                          &d\text{ odd}.
        \end{cases}}                                                    \tag{1}
$$
The multiplicity in the first line is one. This proves the symmetric assertion as well. The [four-slot theorem](../four-slot-transfer/Four.md#1-statements) already gives $\mathcal K_d=0$ at all heights for odd $d$. Here we use two derivative minors of size $d$ and a separate test on a product of maximal minors.

## 2. Two omissions

Use exactly $d$ letters. Let $F$ be any polynomial of degree $d$ in each of the $d+1$ old slots, initially independent of $u$. Write the old slots as $x,y,Z$ with $Z=(z_1,\ldots,z_{d-1})$. For an ordered list of $d$ slots let $\delta^*$ with that list as subscript denote the determinant of the columns of derivatives, taken in the given order. Set
$$
 \begin{aligned}
  f&=\delta^*_{y,Z} F,\qquad W=\prod_{z\in Z}E_{uz} f,\\
  A&=E_{ux} W,\qquad B=E_{uy}\prod_{z\in Z}E_{uz}\,\delta^*_{x,Z} F .
 \end{aligned}                                                        \tag{2}
$$
The degrees of $f$ are $d$ in $x$ and $d-1$ in $y,Z$. We have
$$
      \delta^*_{y,Z} DF=E_{uy} A,\qquad
      \delta^*_{x,Z} DF=E_{ux} B,\qquad
      \delta^*_{u,Z} DF=A+B.                                         \tag{3}
$$
The first two identities use commutation of the old derivatives with $D$. In the third identity the $u$ column differentiates one of the coefficients of the transfers. Choosing a coefficient from $E_{uz}$ for $z\in Z$ gives a determinant with two identical columns of derivatives. Choosing the coefficient from $E_{uy}$ gives $A$, and choosing it from $E_{ux}$ gives $B$. Both replace the first column in place, accounting for the plus sign.

In the Fischer product the squared norm of each monomial is the product of its exponent factorials. The adjoint of $E_{ij}$ is $E_{ji}$, and their commutator gives
$$
             \|E_{ij}H\|^2-\|E_{ji}H\|^2
                           =(\deg_j-\deg_i)\|H\|^2 .                 \tag{4}
$$

**Lemma 2.** If $DF=0$, then $E_{xy} f=0$ and $E_{xz} f=0$ for every $z\in Z$.

**Proof.** By (3), $E_{uy}A=E_{ux}A=0$, the latter because $A=-B$. The degrees of $A$ at $u,x,y$ are $d,d-1,d-1$. Thus $E_{ux}E_{xu}A=A$ by the commutator. Since $E_{ux}$ is injective at the degrees of $W$ by (4), we have $W=E_{xu}A$.

Now
$$
                    E_{ux}E_{xy}A=E_{xy}E_{ux}A+E_{uy}A=0 .
$$
The $u,x$ degrees of $E_{xy}A$ are both $d$. Hence $E_{xu}E_{xy}A=0$ by (4). This is precisely $E_{xy}W=0$ since $E_{xy}$ and $E_{xu}$ commute. The transfers from $Z$ also commute with $E_{xy}$ and are injective on $E_{xy}f$, each from degree $d-1$ into degree at most $d-2$. This proves $E_{xy}f=0$. Reordering the determinant columns changes $f$ only by a sign, so the same conclusion holds for every $z$. $\square$

## 3. The only possible type

Take $F$ to be a nonzero highest vector of type $\lambda$ of length $d$ in the kernel. Choose the omitted slot $x$ so that $f$ in (2) is nonzero. Such a choice exists. Otherwise every maximal determinant of derivatives in the old slots would kill $F$. The Fischer adjoints are multiplication by the corresponding maximal minors. Every highest vector of length $d$ belongs to the ideal generated by these minors. To see this, start with the product of leading minors with the column heights of $\lambda$. Its translates by the old slot group span the letter highest space by matrix Cauchy decomposition. Each translate lies in the ideal because a maximal minor is one of the factors and remains a linear combination of maximal minors under slot changes. Orthogonality to the ideal would therefore force $F=0$.

The operator $\delta^*_{y,Z}$ transforms by the inverse determinant on the letter group. Thus $f$ is highest of weight $\nu=\lambda-(1^d)$, of size $d^2$. We claim that $\nu_1=d$. In the convention where a highest polynomial is fixed by adding an earlier coordinate to a later one in every slot, the specialization
$$
                       f(e_1,y,Z)
$$
is nonzero. Otherwise the same simultaneous changes of coordinates would give zero for every $x$ with first coordinate one, and homogeneity would give zero everywhere. By Lemma 2 this specialization is invariant under translating each remaining slot independently by $e_1$. It therefore uses no first coordinate in those slots. Since the $x$ degree is $d$, its first-letter weight before specialization must be exactly $d$, proving the claim.

It follows that $\nu=(d^d)$ and $\lambda=((d+1)^d)$. For this last weight, the highest space is spanned by products of $d+1$ maximal minors by the same slot argument. Write $p_i$ for the minor omitting old slot $i$ with the cofactor sign. To have old degree $d$ at every slot each slot must be omitted exactly once. Hence $F$ is proportional to $\prod_{i=1}^{d+1}p_i$. Permuting the slots permutes the signed minors with a common sign. The slot character is therefore $\operatorname{sgn}^{d+1}$. The product is nonzero on a generic matrix, so this type occurs exactly once in the labeled domain.

## 4. Testing the product of minors

Let $n=d+1$ and $X$ be the matrix of old columns. The operator $D$ takes the coefficient of $t_1\cdots t_n$ after replacing each $v_j$ by $v_j+t_j u$. Write
$$
                 p_i(X+u t^{\mathsf T})=p_i(X)+\sum_j c_{ij}t_j.
$$
Only the linear terms occur in the increment, by multilinearity and repetition of $u$. Here $c_{ii}=0$ and $c_{ij}=-c_{ji}$. Indeed for $i<j$, moving the inserted $u$ past the $j-i-1$ intermediate columns and comparing the two cofactor signs gives the minus sign. Consequently $D\prod_i p_i$ is the permanent of this skew-symmetric matrix $C$. If $n$ is odd the permanent is zero by transposition.

If $n=2q$, choose $X$ of rank $n-2$ with kernel spanned by the indicator vectors of the first and last $q$ positions. Such a map into dimension $n-1$ exists by taking the quotient and then an inclusion. Choose $u$ outside its image. Now $c_{ij}$ is nonzero exactly when one position is in each half. Indeed the remaining $n-2$ old columns must be independent, which is equivalent to independence of the two omitted coordinate functionals on $\ker X$. The cofactor identity
$$
           (X+ut^{\mathsf T})p(X+ut^{\mathsf T})=0
$$
gives $XC=0$ in the linear terms because $p(X)=0$. Thus every column of $C$ is constant on each half. Skew symmetry makes the upper right block constant, say equal to $\alpha\ne0$, with lower left block $-\alpha$. The permanent equals $(-1)^q(q!)^2\alpha^{2q}\ne0$. This proves (1) and Theorem 1. $\square$

## 5. Consequence for the adjacent comparison

In the [two equal omissions identity](../four-slot-transfer/Four.md#5-two-equal-omissions), the critical transfer acts after removing two full columns from the adjacent input. For $\lambda_a=2$ and $\lambda_{a-1}\ge3$, the residual diagram has length exactly $d=a-1$. Thus the first test alone suffices there, including at even $d$. The ordinary inequality on these diagrams was already covered by the earlier two-column argument. The new conclusion is about the kernel of the first test. The classification in (1) makes no assertion about length below $d$.
