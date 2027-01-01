# An infinite family beyond the one-letter excess

Take three labelled donors in two variables, each of degree $2d$, and transfer $d$ letters from each into one common receiver. The total order is $3d$. The output still has degree $d$ in each donor. Every input type $\lambda$ has at most two rows and size $6d$, so $\lambda_1\ge3d$. Thus none is excluded by the width required for the receiver.

**Proposition.** For every $d\ge2$ this transfer has a nonzero kernel. It contains a highest vector of type
$$
 \lambda=
 \begin{cases}
        (3d,3d),&d\ \text{odd},\\
        (3d+1,3d-1),&d\ \text{even}.
 \end{cases}
$$
Both witnesses alternate in the donors. In particular the even case at $d=2$ is a failure of the width criterion at total order $b+2$, where $b=4$ is the donor degree. These are examples for the labelled map only.

**Proof.** Write the donor coordinates as $(x_i,y_i)$, put $[ij]=x_i y_j-x_j y_i$, and define
$$
 \Delta=[12][23][31],\qquad
 H=x_1^2[23]^2+x_2^2[31]^2+x_3^2[12]^2 .
$$
Here $\Delta$ is alternating and $H$ is symmetric. Both have multidegree $(2,2,2)$ and are killed by $\sum x_i\partial_{y_i}$. Neither vanishes identically, as one sees at $(1,0),(0,1),(1,1)$. Take $\Delta^d$ for odd $d$ and $\Delta^{d-1}H$ for even $d$. Counting first and second letters proves the asserted highest weights. Their binary special linear highest weights are respectively zero and two.

The transfer commutes with both the letter group and permutations of the three donors. On alternating inputs the target is
$$
                   S^{3d}\mathbb C^2\otimes\bigwedge^3 S^d\mathbb C^2
$$
in the polynomial-letter convention. The highest possible weight of the exterior factor is $d+(d-2)+(d-4)=3d-6$, by choosing three distinct monomials. Clebsch–Gordan therefore gives no constituent of highest weight below six in the target. This kills both witnesses.

For $d=1$ the total order is $b+1$ but there are $b+1$ donors. The alternating input $\Delta$ is killed then as well and has rectangular type. The [positive-order theorem](Proof.md) assumes at most $b$ donors.
