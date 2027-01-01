# The first excluded transverse width

Use the notation of [Flags](Proof.md). Here the width assumption $b\ge\nu_1+j-1$ is weakened by exactly one. There is a correction, which can invalidate comparison even when all labels in the difference are legal.

## 1. A signed correction

Assume $2\le j<a$, $b\ge j$, $\nu_1=b-j+2=v$ and the gap conditions (1) of Flags. Write $c=b-j=v-2$ and $t=\#\{i:\nu_i=v\}$. Let $F_j^\circ$ denote the formal right side of (3) of Flags, at the present parameters. Then
$$
 F_j^S=F_j^\circ+
 \sum_{r=1}^{\min(t,a)}
   (-1)^{j+r+1}\epsilon_r(v)\,
      [s_{(A-aj+c_j+r,\ B-c_j+r,\ \nu_{r+1},\ldots)}]h_{a-r}[h_c],
                                                               \tag{1}
$$
where $\epsilon_r(v)=1$ for $r=1$ or $v$ odd, and is zero otherwise. Invalid labels contribute zero.

In the proof of (3) of Flags only the full subset of size $j$ can now produce a discrepancy. At that subset the formal replacement for $h_c(1,z,Y)$ is its actual value minus $z^{-1}h_v(Y)$, through transverse width $v$. Indeed the coefficient at $h_{c+2}(Y)$ in the replacement is $(1-z^{-1})/(1-z)=-z^{-1}$. All higher rows are too wide. Consequently the difference between the actual and formal $a$th symmetric powers is
$$
             \sum_{r=1}^a (-1)^{r+1} z^{-r}
                         e_r[h_v(Y)]\,h_{a-r}[h_c(1,z,Y)]
$$
in the required transverse types. As before, the formal exterior term with $a$ excluded factors cannot contribute. The extra excluded row $z^{-1}h_v(Y)$ also has total $W$-degree $c+1$, so the same total-degree argument applies.

Inside $e_r[h_v]$ only the rectangle $(v^r)$ can contribute, since all types have size $rv$ and height at most $r$. Its multiplicity is $\epsilon_r(v)$. Indeed in the tensor product of $r$ rows the rectangle has multiplicity one by Pieri, and permuting factors acts on the determinant to power $v$ by the sign to power $v$. Removing this rectangle from $\nu$ requires $r\le t$ and leaves the straight shape $(\nu_{r+1},\ldots)$. After the second Weyl extraction the scalar exponent is $B-c_j+r$, giving (1). The residual first gap is $m-aj+2c_j\ge-1$ and the residual second gap is nonnegative. Thus singular residual labels give zero and no nonsingular straightening is needed.

If $t<j$ then a sufficient condition for $F_j^\circ=0$ is
$$
                   B+\sum_{i<j}\nu_i<jb-c_j.                        \tag{2}
$$
Indeed the $k$th summand of (3) of Flags has smallest possible scalar exponent at least
$$
                 k(b-j+1)-c_j-\sum_{i<j+k}\nu_i.
$$
This follows from the height bound $j+k-1$ and the scalar coinvariant degree bound $c_{j+k}$ for $Z_{j+k}$. The displayed lower bound is nondecreasing in $k$ since $\nu_j\le v-1=b-j+1$.

For example, if $\nu_2<\nu_1$ and $j$ is odd, (2) implies $F_j^S\le0$ and therefore $G_j\ge0$ by the target quotient. For even $j$ the same correction has the opposite sign.

## 2. An adjacent infinite family

Take any even $j\ge8$ and put
$$
     a=2j+3,\qquad b=2j+4,\qquad
     \nu=(p),\quad p=j+6,\qquad B=c_j+p,\qquad A=ab-B-p .
$$
Here $b=\nu_1+j-2$, $B-\nu_1=c_j$, and
$$
                  m=3j^2+12j-6,\qquad M_j=j(j+4).
$$
In particular every label in the alternating difference is dominant. Nevertheless
$$
 \boxed{\quad F_j^T=0,\qquad
 F_j^S=[q^{j+7}]\prod_{i=2}^{j+4}(1-q^i)^{-1}>0 .\quad}          \tag{3}
$$

Indeed $T/J_j$ has no monomial of the indicated weight. At most $p$ factors can contain a transverse letter, leaving at least $b-p=j-2$ pure binary factors of $y$-degree at least $j$. But $B<j(j-2)$. This proves the first assertion using Proposition 1 of Flags.

For the source, (2) is satisfied and (1) contributes only $r=1$ with positive sign. The resulting binary coefficient is in $h_{2j+2}[h_{j+4}]$ at second part $p+1=j+7$. The multiplicity is the first difference of partition counts in a $(2j+2)$ by $(j+4)$ rectangle. The number-of-parts bound is inactive here. Taking a first difference removes the part one and gives exactly (3). This quantity is unbounded already by using only parts two and three.

Both numerical bounds for the comparison in Flags and Paired are satisfied in this family apart from the hypothesis on transverse width. Indeed
$$
 x+\Omega_j(\nu)=(-j^2+7j+24)/2,\qquad
 x+\left\lfloor(p+3p_-)/2\right\rfloor+R_j+2c_j+1
                       =(-j^2+j+74)/2 ,
$$
and each is at most $b$. This is an obstruction to unrestricted higher differences. It is not a counterexample to ordinary Foulkes.
