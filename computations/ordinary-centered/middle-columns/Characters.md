# Normalized characters in two sets of variables

We give the joint version of [the one-diagram estimate](../middle-area/Cycles.md), including a bound when a corner is removed. The argument is needed when both large diagrams occur in [the main proof](Proof.md). This is an internal research draft.

## 1. Statement

Use $\sigma,d$ of [Section 3](Proof.md#3-finding-the-separation-at-the-new-degree). Use one or two colors. For each color $i$ take a diagram $\nu_i$ of size $D_i$ with
$$
    \tfrac13 a^{1-d}\le D_i\le a(\log a)^{10},\qquad
                       \max(\nu_{i,1},\ell(\nu_i))\le a^{1-\sigma} .
$$
Let $f^\nu$ be the dimension of the Specht module. For a tuple $\boldsymbol\lambda$ of cycle types all of whose parts are at least two, let $l_i=|\lambda_i|$, $l=\sum l_i$ and use formal power sums $P_{i,j}$. Put $P_{\boldsymbol\lambda}=\prod_i\prod_{j\in\lambda_i} P_{i,j}$. Write
$$
       \mathcal X(P_{\boldsymbol\lambda})=
            \prod_i\frac{\chi^{\nu_i}(\lambda_i,1^{D_i-l_i})}{f^{\nu_i}}
$$
with value zero if any $l_i>D_i$, extended linearly. Set
$$
      G=\sum_{l\ge2}g_{\boldsymbol\lambda}P_{\boldsymbol\lambda},\qquad
       \sum_{\boldsymbol\lambda:\,|\lambda_i|=l_i}
                        |g_{\boldsymbol\lambda}|
                  \le a^{1+\sigma l/1000}\prod_i (D_i/a)^{l_i}.               \tag{1}
$$
The sum at each multidegree includes the stated restriction for every color.

**Lemma.** Uniformly for complex arrays (1),
$$
            \mathcal X(e^G)=e^{J},\qquad |J|\le a^{1-\sigma/10}.                \tag{2}
$$
The log is holomorphic from the zero array and real on real arrays. For the same array on changing a single diagram by a corner, assuming the size and array hypotheses for both shapes, the quotient of the two scalars in either order has modulus at most two eventually. With zero colors take the scalar one.

## 2. The polynomial

For falling factorials introduce
$$
   Z(v)=\left(\prod_i\frac{D_i!}{f^{\nu_i}}[s_{\nu_i}]\right)
       \exp\left(\sum_i p_{i,1}+
                 \sum_{\boldsymbol\lambda}g_{\boldsymbol\lambda}
                    \prod_i (v_i/D_i)^{l_i}\,p_{\boldsymbol\lambda}\right).
$$
Here the product of extractions uses the corresponding alphabets of ordinary power sums $p_{i,j}$. The series defining the last log is summed over types, with each $p_{\boldsymbol\lambda}$ using all colors. On $|v_i|\le a^{\sigma/100}$ the polynomial is nonzero with
$$
                         |\log Z(v)|\le a^{1-\sigma/6}.                       \tag{3}
$$

We check the parameters in the [two-color recurrence](../fixed-sites/Marks.md#21-the-expansion). Write the array inside the exponential beyond the first power sums as $a^{1-l}c_{\boldsymbol\lambda}$ at each type. The total absolute $c$ at degree $l$ is at most $a^{\sigma l/80}$, absorbing $l+1$ bidegrees. Use
$$
     U=8\max(1,\textstyle\sum D_i/a),\qquad
                      \tau=a^{-\sigma/8},\qquad \alpha_0=a^{-\sigma/3}.
$$
On each subset $A$ of the labels of both colors use the central element $Z_A$ of the product of the symmetric groups on that subset. It sums over disjoint blocks, unused letters fixed. A block has weight $a^{1-l}c_{\boldsymbol\lambda}\prod l_i!$ times the product of the class averages at the specified types. This realizes the polynomial by the Frobenius formula. For an injection pattern $\pi$ with $j$ named positions, possibly one more specified letter outside $A$ and $b(\pi)$ moving letters, the recurrence gives
$$
       \left\|\sum_{\phi}\pi_\phi Z_{A\setminus{\rm im}\phi}Z_A^{-1}\right\|
                               \le(Ua)^j \tau^{b(\pi)} .                     \tag{4}
$$
Here $\phi$ ranges over color-preserving injections into $A$.

To see the uniformity, take the maximum of the normalized ratios and one at subset sizes where inverse ratios for deletions have norm at most two. A ratio above one attaining the maximum can have no fixed positions and must have a moving specified letter, by fixing a named image in a smaller set at cost at most $1/4$ of the maximum. For $j\ge\alpha_0 a$ condition on image sets for the specified cycle and the two remaining colors. The [diagonal-hook estimate](../fixed-sites/Marks.md#1-a-bound-from-diagonal-hooks) bounds the product of the at most three averages by $(3C a^{1-\sigma}/(j+1))^{(j+1)/2}$ using entropy. The factor $2^j$ for deletion ratios and at most $(Ua/8)^j$ injections give a normalized bound below one since $a^{-\sigma}/(\alpha_0\tau^2)=o(1)$. For smaller $j$, shorten the specified cycle as in [the exact recurrence (6)](../fixed-sites/Marks.md#22-a-maximum-argument). The costs against the maximum from contents, collisions and block insertions are at most
$$
       \frac{a^{-\sigma}}{U\tau^2}
         +\frac{\alpha_0}{U\tau}+\frac2{Ua\tau^3}
            +\sum_{l\ge2} l a^{\sigma l/80}(U\tau)^{l-1}=o(1).
$$
Only neighbors of the specified letter can cost three powers of $\tau$ in the collision sum. The spliced cycle is chosen in its own color, and its length multiplier is at most the sum of lengths in that color after summing over choices. Thus (4) follows. On adjoining a label the change from the identity of the forward ratio has norm at most
$$
          \sum_{l\ge2}l a^{\sigma l/80} U^{l-1}\tau^l\le a^{-\sigma/5}.
$$
This closes the induction on the inverse ratios from the empty set. The same bound applies to the change along each branching edge with the coefficients inside the exponential held fixed. Summing the logs gives (3).

## 3. Removing the factorials

For each color integrate independently against $d\Gamma_D(t)=e^{-t}t^D dt/D!$. Then
$$
                       \mathcal X(e^G)=
                   \int Z((D_i/t_i)_i)\prod_i d\Gamma_{D_i}(t_i).              \tag{5}
$$
At each power $v_i^{l_i}$ the inverse moment cancels the extra $(D_i)_{\downarrow l_i}/D_i^{l_i}$. All integrands after including the densities are regular at zero.

Set $D_{\min}=\min D_i$ and $x_i=t_i/D_i$. The complement of $[1/2,2]$ in any one coordinate costs at most $\exp(-cD_{\min})$ absolutely. Indeed Cauchy estimates in (3) bound the coefficient at powers $l_i$ by $\exp(a^{1-\sigma/6})a^{-\sigma l/100}$. Each full inverse moment costs at most $e^{l_i}$ by the geometric mean of the largest $l_i$ factors of $D_i!$. If $l_i>D_i/5$ in an outside coordinate this suffices. Otherwise the relative tail is that of a gamma variable of shape $D_i-l_i+1$ and is exponentially small by its exponential moments. Here $a^{1-\sigma/6}=o(D_{\min})$ even for unequal sizes.

On a complex neighborhood of the central box of fixed small radius put
$$
              L(x)=\sum_i D_i(\log x_i-x_i+1)+\log Z((1/x_i)_i).
$$
The perturbation and its first three derivatives cost $O(a^{1-\sigma/6})$. Its stationary point $x_*$ near the vector of ones is holomorphic and at distance $O(a^{1-\sigma/6}/D_{\min})$ from it. Indeed the equations $x_i=(1-\partial_i\log Z(1/x)/D_i)^{-1}$ are a contraction on a fixed small ball, with the derivative taken in $x_i$. Shift the box by $\mathrm i\Im x_*$, one coordinate at a time. On the joined sides the unperturbed loss is at least a constant times $D_{\min}$, since the imaginary shifts cost $O(\sum D_i\|x_*-\mathbf1\|^2)=o(D_{\min})$. On the final box the real Hessian of the real part is bounded above by $-c\,\mathrm{diag}(D_i)$. Outside a ball of radius $D_{\min}^{-2/5}$ about the point the relative loss is exponential in $D_{\min}^{1/5}$. Inside, the cubic error is $O((\sum D_i)D_{\min}^{-6/5})=o(1)$. Dividing by the unperturbed integrals gives
$$
        \mathcal X(e^G)=e^{L(x_*)}
            \left(\frac{\prod_i D_i}{\det(-L''(x_*))}\right)^{1/2}(1+o(1)).
                                                                                \tag{6}
$$
The determinant factor is $1+o(1)$ with the indicated square root near one. The saddle value is $O(a^{1-\sigma/6})$ in logarithm, so this proves (2).

### 3.1. A corner change

For adjacent diagrams, compare the two polynomial logs at the **same** $x$. At fixed denominators $D_i$ the change is $O(a^{-\sigma/5})$ by branching from Section 2. The effect of changing one denominator by one costs $O(a^{1-\sigma/6}/D_{\min})$ by (3) and Cauchy's estimate since this just rescales $v_i$. The estimates have room for this change even for terms of maximal degree, by the slack in the bound on the $c$ array. Terms requiring too many positions vanish automatically on the smaller set. The same estimates apply to first derivatives on a smaller fixed neighborhood. The change in the unperturbed exponent in $L$ is $\pm(\log x_i-x_i+1)$, which is $o(1)$ at either stationary point. The change in gradient near those points is bounded. Hence the two stationary points are $O(1/D_{\min})$ apart by the contraction equations. Changing the evaluation point then costs $O((\sum D_i)/D_{\min}^2)=o(1)$ in stationary value by Taylor's formula. Thus (6) gives a quotient $1+o(1)$, proving the required bound. $\square$
