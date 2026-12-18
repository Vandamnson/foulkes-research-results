# Relative increments at the count singularity

Use the setting after [Regular](Regular.md). Write the label as $(nf-m-|\theta|-p,m,\theta,\nu)$ with $\theta$ the retained secondary rows, $|\nu|=p$, $d=1+\ell(\theta)$, $C=\binom{d+1}2$. Assume it is a partition. The count and cap $n,f$ lie in $[a,b]$, $b=a^{1+o(1)}$, $m=a^{2+o(1)}$ and $\theta_1=k=a^{1+o(1)}$. Keep the split (2) there. Set
\[
 M_{n,f}=[s_{(nf-m-|\theta|-p,m,\theta,\nu)}]h_n[h_f].
\]
For the retained letters take the homogeneous saddle $(z,1,u,v)$ of Regular with degree $f$ and the current first row, and put
\[
  w=-a\log u,\quad B_0=z h_{f-1}(1,u,v),\quad
  C_+(v)=\prod_{\gamma\ne0}(1-v^\gamma)^{-1},
            \qquad C_0(v)=\prod_i(1-v_i)^{-1}.
\]
Suppose $1-z\le a^{-\eta}$ with fixed $0<\eta\le1/10$. We claim
\[
 M_{n,f}\ge D_\nu B_0^p z^{-n}u^{-m}v^{-\theta}
                       P_f(z,1,u,v)\exp(-a^{o(1)}).                 \tag{1}
\]
For $w\ge c\log a$ with fixed $c>0$, for some fixed $\epsilon'>0$,
\[
 \begin{aligned}
 \frac{M_{n+1,f}-M_{n,f}}{M_{n,f}}
       &= u^{n+1} C_+(v)(1+O(a^{-\epsilon'})),\\
 \frac{M_{n,f+1}-M_{n,f}}{M_{n,f}}
       &= u^{f+1} C_0(v)(1+O(a^{-\epsilon'})).
 \end{aligned}                                                       \tag{2}
\]
In particular the constants use only the retained secondary letters.

## 1. The split in count

Use the notation $P_f=D_f H_f$ of [Axis](../polynomial-height/Axis.md) with $U$ the second letter, $X$ the retained secondary alphabet and $Y$ the suffix. Write $D_f$ for the pure binary product and $H_f(Z,U,X)$ for the product of sites using at least one retained secondary letter and no suffix. Let
\[
 K_f(Z,U,X,Y)=P_f(Z,1,U,X,Y)/P_f(Z,1,U,X),
 \quad F=(1-U)\prod_i(1-X_i)(1-X_i/U).
\]
Define $W^*=(1,U,X)$ and
\[
  \mathcal A=F [s_\nu(Y)]\prod_{i,j}(1-Y_i/W^*_j) K_f .
\]
Then with $\ell_i=\theta_i+d-1-i$ for $1\le i\le d-1$,
\[
 M_{n,f}=[U^m X^\ell]\Delta(X)
       \sum_{j=0}^n G_f(n-j;U)\,[Z^j]\{ H_f(Z,U,X)\mathcal A\}.       \tag{3}
\]
Here $G_f(l;U)=[Z^l]D_f$. This follows by the split Weyl identity in [Extraction](Extraction.md), with all cross factors kept in the amplitude. The count $j$ includes all sites containing a suffix letter. For the site increment use (4) of [Conditional](../polynomial-height/Conditional.md) plus the extra term $j=n+1$. For the cap increment insert $R_{f+1}(Z,U,X,Y)-1$ inside the Schur extraction of $\mathcal A$, using the layer product of [Secondary, Section 3](../polynomial-height/Secondary.md). This marks all the new sites including the pure one.

In Axis use $g=n+(C-p)/f$, $J=\partial_{\log z}\log H_f(z,u,v)$, $L=g-J$. In particular $J$ is computed **without** the suffix. The slopes at $u,v$ are $m+d-1,\ell$. All estimates of Axis hold. Indeed $g=n+o(1)$ and $g=a^{1+o(1)}$ are the only size properties of $g$ in its scale and pure count estimates. The rounding in its (5) still uses $|n-j-h|\le a^{1/2+e}+2$ in the central window, with $h$ a nearest integer to $L$. In particular
\[
 w=a^{o(1)},\quad B_0=a^{1+o(1)},\quad v_1\ge a^{-o(1)},\qquad
 \prod_i(1-v_i)^{-1}=a^{o(1)} .                                    \tag{4}
\]

## 2. The amplitude and the new layer

Put $\tau=\min(\eta,c,\delta)/100$ for (2), omitting $c$ for (1) alone. Set $e=\tau/1000$. Use the chart in Section 2 of Secondary with log scales $\sqrt a,a^{3/2},\sqrt{a v_i}$ for count, axis and the retained secondary letters. Its scaled radius is $a^{\tau/8}$. Every retained secondary exponent is at least $a^\tau$. Here $H_f$ has no fixed short radii. Its derivative and localization estimates use only these retained letters and $v_1$ is retained.

As in (4) of [Regular](Regular.md), with $\mathcal B=Z h_{f-1}(1,U,X)$,
\[
 \mathcal A=(1+O(a^{-\tau/5}))\,\mathcal A_0,\qquad
       \mathcal A_0=F(u,v) D_\nu B_0^p r_\nu(B_0(1,u,v)).             \tag{5}
\]
Indeed $\mathcal B/B_0=1+O(a^{-1/2+\tau/8+o(1)})$ by the first moments in Section 2 of Secondary, so raising to $p$ gives only a relative $O(a^{-\delta/2+\tau/8+o(1)})$ error. The sparse estimate (7) of [Homogeneous](../quadratic-scale/Homogeneous.md) uses no regularity at the pole, so the split gives separation exactly as in Regular. The suffix log of $K_f$ has (4) of Extraction with $A_{k,l}=h_{f-k}(1,U^l,X^l)$. Its absolute sums satisfy (5) there by (4) here and the chart bounds. In particular the series involving suffix letters requires no complex continuation of the pure product $D_f$ on the chart. The value $F(u,v)$ is positive and its relative variation bounded as in Secondary since $1-u=a^{-1+o(1)}$ and $1-v_1/u\ge a^{-o(1)}$. This proves (5) with $\mathcal A_0/(D_\nu B_0^p)$ positive and of absolute log at most $a^{o(1)}$.

For the cap increment the corresponding value in (5) gains the factor $u^{f+1} C_0(v)$. To see this, substitute $Y=L'/\mathcal B$ and take the norm at $2p$ in Extraction. The constant term of $(R_{f+1}-1)/(u^{f+1}C_0(v))$ is $1+O(a^{-3\tau/8+o(1)})$ by the first-power sum of Section 3 of Secondary on the retained alphabet. For positive suffix degrees the absolute log series of $R_{f+1}$ contributes at most
\[
        u^{f+1}a^{o(1)}\sum_{j\ge1}(2p/(|\mathcal B U|))^j
                       \le u^{f+1} a^{-1/2+o(1)}.
\]
Indeed the norm majorant amounts to adjoining the single letter $2p/|\mathcal B|$ to the positive absolute list. Sum over the secondary letters divided by $|U|$, using $|U|^{f+1}/u^{f+1}=1+o(1)$ and $u^{f+1}\le a^{-c}$. Higher log powers are bounded by geometric summation since every argument is small. Exponentiation preserves this upper bound up to a bounded factor. Apply (2) of Extraction to the normalized marked factor. The estimate retains the full multiplier $u^{f+1}$ regardless of its size.

## 3. Tails and local integral

On the entire torus, (7) of Extraction bounds $\mathcal A$ in modulus by $D_\nu B_0^p\exp(a^{o(1)})$. For the marked amplitude include the extra multiplier $u^{f+1}$, by the same real majorant as above. Both bounds also hold on summing absolute count coefficients with weights at the tilted radii $z\exp(\pm a^{-1/2+e/2})$. Indeed the linear majorant changes by the tilt factor and $p a^{-1/2+e/2}=o(1)$. No pure pole occurs in this extraction. The mass of $H_f$ at the tilted radii is bounded by its central mass times $\exp(\pm J a^{-1/2+e/2}+O(a^{e+o(1)}))$, by Secondary, Section 1. Hence in (3), for $|j-J|>a^{1/2+e}$ the tilted saving in log is at least $a^{3e/2}/2$. This includes $j=n+1$. All extra pure factors and multipliers are handled by Axis, (5)–(6) and Section 2 of Conditional, since $n w/a=a^{o(1)}$.

Inside the count window restrict the angles as in Conditional to the box of scaled size $R=a^{\tau/24}$. Outside it use the torus bounds just proved and the loss $R^2 a^{-o(1)}$ in log from $H_f$ alone. Inside use Section 3 of Conditional with precision matrix
\[
             (\log H_f)''+(D^2\log G_f(h;u)) e_U e_U^T ,
             \qquad D=\partial_{\log u}.
\]
All secondary variables in this matrix are retained. The residual phases are exactly $i(J-j)\phi$ and $i(D\log G_f(n-j;u)-D\log D_f(z,u)+d-1)\psi$. Both use the slopes from Section 1 here. The alternate integral over the secondary clusters uses the symmetric holomorphic amplitude (5). For the degree increment it has the additional factor just proved, and for the site increment (8) of Axis and the pure ratio give $u^{n+1}C_+(v)(1+O(a^{-10\tau}))$. Thus (6) of Conditional holds with $\mathcal A_0$ from (5) and no short radii. Its additive error $O(a^{-\tau/50})$ per index gives a relative power saving upon summing the window since $e=\tau/1000$. The only common factor with log possibly larger than subpower after restoring the Gaussian and real weights is $D_\nu B_0^p$. It is retained in every comparison including the discarded terms. Equation (6) of Axis now proves (1) and the two ratios give (2).

## 4. Applying the estimates

At the target $(n,f)=(b,a)$ first suppose $w=o(\log a)$. As in [the polynomial height proof, Section 2](../polynomial-height/Theorem.md), $b/a\to\infty$ and the pressure saving is at least $(b-a)a^{-o(1)}$. Use (1) for the target and (5) of Regular for the source at its interval minimizer $z_S$. Since $z$ is near one, $p\log^+(z_S/z)+O(pd(b-a)/a)\le a^{1/2+o(1)}$. This is negligible compared to the saving. The Riemann errors and optimizer bounds use only the retained list. Thus $S<T$.

For $w\ge c\log a$ use [Propagation](../polynomial-height/Propagation.md). In its direct comparison the upper bound (5) of Regular at $z_0<z$ costs at most $a^{1/2+o(1)}$ extra in log, absorbed by $a^{1-3\epsilon/2}$ there. Otherwise the spatial equations and inverse estimate are on the retained alphabet, with the prescribed slopes unchanged throughout both paths. The unchanged suffix has size $p=o(a)$, so the legal-label conclusion still follows from $m=o(a^2)$. In Section 3 there reinstate count $n+(C-p)/f$ in place of $n+C/f$. The retuned count at $z_1$ is below $a$ by $a^{1-o(1)}$ from that proof, so the $o(1)$ perturbation is allowed. The solutions along both paths still have $1-z'\le a^{-\epsilon/2}$ and $-a\log u'\ge(c/2)\log a$. Formula (2) at each solution can therefore use the original radii with a uniform relative power saving by the derivative estimates of Propagation. This uses the cancellation of the full factor $D_\nu B_0^p$ separately in each ratio. Its variation along an entire path need not be small.

Finally multiply the site ratios plus one and the degree ratios plus one, each starting at $M_{a,a}>0$. For every $a\le j<b$ the site ratio at $(j,a)$ exceeds the degree ratio at $(a,j)$, since the common power is $u^{j+1}$ and
\[
        C_+(v)/C_0(v)\ge(1-v_1^2)^{-1}\ge1+v_1^2,\qquad
                                    v_1^2\ge a^{-o(1)} .
\]
This proves $S<T$ and excludes the last possible failure sequence.

