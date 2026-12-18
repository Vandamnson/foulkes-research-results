# A balanced form and a projection onto a prescribed core type

Assume $h\ge4$, $d\ge3$. Work over $\mathbb C$. Put $H=\mathbb C^h$ with its standard unitary structure and give $V=(\operatorname{Sym}^d H)^*$ the induced invariant norm. All Lie algebra actions on $V$ below are the differentials of the indicated representations.

## 1. A form with only scalar unitary symmetries

There are norm-one forms $F$ arbitrarily close to the normalized Fermat form $F_0$ with the following properties:
\[
 \langle F,XF\rangle=0\quad\text{for every traceless Hermitian }X,
 \qquad
   g\in U(h),\quad gF\in\mathbb C F\quad\Longrightarrow\quad
                                    g\text{ scalar}.                \tag{1}
\]
The infinitesimal stabilizer of $F$ in $\mathfrak{gl}_h$ is zero.

In dual variables $F_0$ is proportional to $\sum_i x_i^d$. Its infinitesimal orbit spans the $h^2$ independent monomials $x_i^{d-1}x_j$, including $i=j$, hence the infinitesimal action map at $F_0$ is injective. This persists on a neighborhood. Its exact linear stabilizer consists of permutations with diagonal $d$th roots of unity. Indeed the determinant of its Hessian is a nonzero multiple of $\prod x_i^{d-2}$. A stabilizer element preserves the union of the coordinate hyperplanes by the Hessian transformation law, so it is monomial and the remaining condition follows from $F_0$ itself.

Let $W$ be the orthogonal complement of the infinitesimal orbit. It is spanned by monomials whose largest exponent is $\le d-2$. The only elements of the finite exact stabilizer acting trivially on $W$ are scalars. For $d=3$ use all squarefree triples. A permutation fixing each triple is the identity for $h\ge4$, and comparing triples differing by one index forces all phases equal. For $d\ge4$ the monomials $x_i^{d-2}x_j^2$ for $i\ne j$ force the permutation to preserve every two-element support, hence be the identity. For diagonal phases compare $x_i^{d-2}x_j^2$ and $x_i^{d-2}x_jx_k$ for distinct indices. This again forces equal phases. Choose $w\in W$ fixed by no nonscalar element of the stabilizer, possible by avoiding finitely many proper subspaces.

The first condition of (1) holds at $F_0$ by equal diagonal weights and the absence of off-diagonal inner products. For small real $t$ choose a traceless Hermitian $A(t)$ so that $\exp(A(t))(F_0+t w)$ has this condition. In fact the derivative in $A$ at zero paired with a traceless Hermitian $X$ is $2\operatorname{Re}\langle A F_0,X F_0\rangle$. This form is positive definite by injectivity. The derivative in $t$ vanishes by orthogonality. The real implicit function theorem gives $A(t)=O(t^2)$. Normalize to get $F(t)=F_0+t w+O(t^2)$.

Suppose nonscalar unitary symmetries of the line exist at $t_n\to0$, $t_n\ne0$. Change their scalar phases to arrange $g_n F(t_n)=F(t_n)$. By compactness take $g_n\to g$ in the finite exact stabilizer of $F_0$. Then $g_n-g=O(|t_n|)$ since $\|g_n F_0-F_0\|=O(|t_n|)$ and the orbit map has injective derivative at $g$. Projecting the stabilizing equality onto $W$, the part $g_n F_0-F_0$ is $O(t_n^2)$ after projection by the tangent space calculation. Dividing by $t_n$ gives $g w=w$, hence $g$ is scalar. Now $g^{-1}g_n$ stabilizes $F(t_n)$ and tends to the identity. Uniform injectivity of the infinitesimal action on a small compact neighborhood, followed by the Taylor bound in the unitary logarithm, excludes nonidentity stabilizers near the identity. This contradiction proves (1).

## 2. Projection using a large ground power

In the setting of [Seed](Seed.md) let $P$ have core degree $D$ and be nonzero at a dual point $z$ with ground coordinate $F$. Given a fixed core partition $\nu$ and a positive integer $J$ divisible by $d$, suppose
\[
                         D\equiv|\nu|\pmod d .
\]
Let $Q$ be the linear polynomial in the ground generators corresponding to the functional $F'\mapsto\langle F,F'\rangle$ with inner product linear in the second variable. For large $t$ divisible by $J$, put
\[
                         N=(|\nu|+ht-D)/d .
\]
We claim $Q^N P$ has nonzero $GL(H)$ projection of type $\nu+(t^h)$.

It is enough to project to the $SU(h)$ type of $\nu$, since the total core degree fixes the determinant shift. By compact character orthogonality the value of that projection at $z$, up to the positive dimension of the type, is
\[
             \int_{SU(h)}\overline{\chi_\nu(g)}
                    \langle F,g^{-1}F\rangle^N P(g^{-1}z)\,dg .    \tag{2}
\]
The modulus of the middle matrix coefficient is at most one, attaining one precisely at the scalar elements by (1). Each of the $h$ central neighborhoods contributes equally by the scalar degree identity $dN+D-|\nu|=ht$. The integral away from them is exponentially small by compactness.

Near the identity use exponential coordinates $g=\exp X$, $X$ traceless skew-Hermitian. The balanced condition also holds in these directions by complex linearity. The expansion is
\[
             \langle F,\exp(-X)F\rangle
                          =1-\tfrac12\|XF\|^2+O(\|X\|^3),
\]
with strictly positive quadratic form by injectivity. Therefore after scaling $X$ by $1/\sqrt N$ the powers converge to the corresponding real Gaussian and are dominated locally by $e^{-\kappa\|X\|^2}$ in the scaled variable. Haar density is smooth and positive at the origin. The leading coefficient of (2) after multiplication by $N^{(h^2-1)/2}$ is a positive real constant times $\chi_\nu(1)P(z)\ne0$. This proves the claim.
