# Allowing a sparse set of high excess occupations

Use [the deficit isometry](XChannelSharp.md) with unchanged parameters $r=a^{-.44},P=a^{-.45},D=r\nu_j$. Retain all hypotheses there except (1). Replace its cap assumption by small norm $a^{-50}$ on the union of either of these events
$$
    \max_p K_p>a^{.54}, \qquad
            \#\{p:t_p>a^{.437}\}>a^{.17} .                            \tag{S1}
$$
Here $K_p$ is the total occupation at site $p$ across both alphabets and $t_p$ counts the selected excess letter $y=Y_j$ there.

We obtain the same conclusions (2), (3) of XChannelSharp with the sole change
$$
                         M_{\{y\},W}\le a^{1.54+o(1)} .               \tag{S2}
$$
The right side remains sufficient since dividing a Markov threshold $a^{1.541}$ by the row gap $.5a^{.997}$ gives $O(a^{.544})=o(D)$.

Make no exact projection on $K_p$ in the construction. For example one may project just to the second requirement and to $t_p,\sum x_{ip}\le a^{.54}$, which preserve all equations involving only untouched letters. In estimates one can always restrict to both good events of (S1), then add back the omitted tails with polynomial operator costs as in XChannelSharp §1. Thus the untouched equations hold exactly, including the low-low contractions. All estimates below are on the retained terms.

## 1. Freezing the primary amplitudes

Choose $T_y=\lceil a^{.437}\rceil+3$. Construct the primary amplitudes $a_t,b_t,c_t$ of [the three-power isometry](LongChannel.md) through $T_y$, then **hold all three complex amplitudes fixed** at their boundary values for every larger $t$. This defines an isometry, since the input is recovered from the two occupations as before. The conditional probability of $s=0$ on these sites is $O(rT_y)$, that of $s=4$ is $O(r^2 T_y^2)$, and the omitted contribution to the previous expected loss is at most $O(ra^{.17+.54})=O(a^{.27})$. Consequently all the weight estimates continue to hold.

For $t>T_y$ the compressed $y$ derivative is now the usual old derivative times
$$
      |a_{T_y}|^2\sqrt{1-1/t}+|b_{T_y}|^2
                 +|c_{T_y}|^2\sqrt{1+3/t}=1+O(r) .
$$
Thus the difference from the old scalar $\gamma$ is $O(r)$. The discarded squared derivative is
$$
  t\,\operatorname{Var}\big(\sqrt{1+(s-1)/t}\big)=O(1/t),
$$
using the three probabilities at the boundary. The compressed $z$ multiplication remains a multiple of the old $\partial_y$ with coefficient $\overline{b_{T_y}}a_{T_y}/\sqrt t=O(\sqrt r)$ for $t>T_y$. The error multipliers in both derivative identities are supported only at $t>T_y$. In particular, both the input and output occupation in each such lowering transition exceed $a^{.437}$, which is the threshold of (S1).

## 2. A local norm bound

On a fixed earlier row $i<j$, consider the compressed error in $\sum_pY_{ip}\partial_{y_p}$ coming from the frozen part. On input monomials satisfying (S1)'s good conditions each nonzero matrix element has magnitude $O(r a^{.54})$, and there are at most $a^{.17}$ nonzero entries in each column and each row. For a column one uses the high $t_p$ condition. For a row one uses the same condition at the **output** monomial, where the number of high $t_p$ is unchanged for every contributing term by the final observation in §1. Each site determines at most one preimage. Hence by the row-column norm bound the squared norm of this error over all earlier rows is at most
$$
                O(j r^2 a^{2(.54+.17)})\le O(a^{.543})=o(D).
$$
The discarded $y$ costs over the previous range are unchanged and those over the new range are bounded by
$$
            O(a^{.17} a^{-.437}(a^{.54}+j))=O(a^{.273}).
$$
This gives the same earlier raising estimate as before, including the unchanged unit branch effects from the second channel.

The extra compression error for raising $W$ to $y$ has squared norm at most $a^{2+o(1)}r^2=a^{1.12+o(1)}$ by the general column bound, and the local multiplication cost now uses $a^{.54}$ in place of $B_y$, giving (S2).

## 3. New letters

The additional error in the raises $E_{z_g,X_i}$ has the form of a contraction $\sum_p\partial_{X_{ip}}\partial_{y_p}$ with multiplier bounded by $O(\sqrt r)$ supported at $t_p>T_y$. This uses that the final multiplier of XChannelSharp (7) is bounded and depends only on the $X$ occupations. The same row-column counting argument as in §2 now gives total squared norm at most
$$
                      O(h r a^{2(.54+.17)})=a^{.98+o(1)} .
$$
The reverse root uses the commutator as before.

For $E_{z_g,Z_i}$ the error has the analogous form, now summed in squares over all low $i$. Factor it through the column of high-occupation $y$ derivatives, which has squared norm bounded by $a^{.17+.54}$ on our input, and the entire matrix of low annihilations $(\partial_{Z_{ip}})_{i,p}$, of squared norm at most $a^{1+o(1)}$ by Operators §1. Hence these errors have total squared norm at most
$$
                      O(r)a^{1+.17+.54+o(1)}=a^{1.27+o(1)} .
$$
All remaining deficit estimates hold verbatim. This proves (S2) and the asserted extension.
