# A comparison in terms of the width and distance to a rectangle

Local research draft, 14 December 2026. No priority claim. Independent review and formal verification are outstanding. This is a partial theorem for arbitrary positive gaps.

Let $a<b$, $\lambda\vdash ab$, $\ell(\lambda)\le a$, padded with zeros. Write
\[
     H=\max\{2,\,2\lambda_1/a,\,(\log b)^4\},\qquad
     \Delta=b^{-1}\sum_{i=1}^b |\lambda_i-a|.
\]
For all sufficiently large $a$, if
\[
                              \Delta\ge 16 H^{200},                  \tag{1}
\]
then
\[
 \boxed{\displaystyle
     [s_\lambda]h_b[h_a]\ge
       e^{\,a(b-a)/(2H)} [s_\lambda]h_a[h_b],\qquad
                         [s_\lambda]h_b[h_a]>0 .}                  \tag{2}
\]
In particular for $\lambda_1=O(a)$, the ordinary comparison holds outside a region with $O(a(\log a)^{800})$ boxes moved from the rectangle $(a^b)$. This statement has no effective onset, and the exponent of the logarithm is deliberately large. It places no restriction on row repetitions. It applies for example at $b=a+1$ with $\lambda_1=O(a)$ whenever at least $a^\epsilon$ rows among positions $1,\ldots,a$ are zero, for any fixed $\epsilon>0$. Neither the remaining distances nor unrestricted widths are settled by (1).

## Proof

Set $q=b-a$, $D_j=\dim\mathbf S_\lambda(\mathbb C^j)$ and $M_j=[s_\lambda] h_j[h_{ab/j}]$ for $j=a,b$. Use $B_j,v_j$ of [Chain.md](Chain.md) in each dimension. We have $B_j\le H$, $b\le\lambda_1$ and $v_b\ge \Delta/2$ by (1) of Chain. Thus the [halving theorem](Halving.md) applies at $b$, and gives
\[
        \log M_b=\log D_b-\log b!-\tfrac b2\log(2\pi v_b)
                                    +O(b/H^6),                     \tag{3}
\]
in particular positivity. Weyl's dimension formula gives
\[
 \log (D_b/D_a)=\sum_{j=a+1}^b\sum_{i=1}^a
               \log(1+\lambda_i/(j-i))
          \ge q\,ab/(b+\lambda_1)\ge q a/H.                        \tag{4}
\]
For the last inequality one can use $b+\lambda_1\le 2\lambda_1\le aH$. Also $H^{200}\le a/8$ by (1), since $\Delta\le 2a$. In particular $v_b=O(bH^2)$ is polynomially bounded.

For $q\ge H^3$, use $M_a\le D_a$ and $\log M_b\ge\log D_b-O(b\log b)$ from (3). Since $b\le aH/2$ and $\log b\le H^{1/4}$, the error is $o(qa/H)$. This proves (2) in that range.

For $q<H^3$ we have $b/a=1+o(1)$ and $|v_b-v_a|=O(q H^2)$. Indeed in padding by a zero the sum of squares of the parts is fixed, the centering term changes by $O(b^2)$, and the linear term $R$ changes by $ab$. The denominator change costs $O(H^2)$ in $v$ per step. Hence $v_a\ge 2H^{200}$ for large $a$, so (3) also holds at $a$. The difference between the terms $j\log(2\pi v_j)$ is $O(q\log b+a q/H^{198})$. The logarithm of $b!/a!$ is $O(q\log b)$, and the total error in (3) is $O(a/H^6)$. Their sum is $o(qa/H)$. Apply (4) to conclude.

