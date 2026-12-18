# Site coefficients beyond the square-root scale

Research draft developed with OpenAI Codex on 16 December 2026. This work has not had independent mathematical review or formal verification. No priority claim is intended.

[Statement and proof outline](Theorem.md). For each fixed $\delta>0$ the proposed ordinary comparison in characteristic zero allows $\lfloor a^\kappa\rfloor$ unrestricted leading rows for some $\kappa>0$, followed by any shape of size at most
\[
        a^{-\delta}\min\{a,\sqrt{\max(a,\lambda_2)}\}.
\]
The [scale refinement](Scale.md) uses all the leading rows to give a larger bound, reaching $a^{1-\delta}$ omitted boxes in families with only linearly sized rows below the first. The onset and $\kappa$ are non-effective. The unrestricted conjecture remains open in this work.

## Mathematical dependencies

1. [Factorization](Factorization.md) is a general symmetric-function estimate. Read [Dual](../short-suffix/Dual.md) for the auxiliary coefficient, [Transform](Transform.md) for the rational Poisson transform and [Content](Content.md) for the deletion operators. The central identity in Section 3 of Factorization separates two families of mixed differences. It is important that the two operator factors are multiplied in the order shown.
2. [Sites](Sites.md) and [Stability](Stability.md) apply the estimate to the positive suffix coefficient. Check the separate sparse-coordinate factors in mixed log derivatives and the comparison of adjacent homogeneous degrees at a moving first letter.
3. [Strip](Strip.md) and [Shift](Shift.md) adapt the strip and shifted singleton arguments below quadratic size. The rank condition counts all rows, including the extracted suffix.
4. [Homogeneous](Homogeneous.md) and [Reduction](Reduction.md) handle large second rows and regular count radii. The full count derivative at a saddle with $n$ sites, degree $f$ and retained Vandermonde degree $C$ is $n+C/f$. The pure count can differ from this by as much as the suffix size.
5. [Pole](Pole.md) and [Paths](Paths.md) treat the singular count radius. The shift in the secondary count is included in the central window and its effect on the exponent of the increment is bounded separately.

The archive includes the [preceding proof package](../short-suffix/README.md). The finite reductions used here include [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3), [Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5) and [the quadratic bound](https://hexagonmath.org/pdf/2612.00293v2#page=1). For the eigenvalue theorem used in the mixed difference calculation see the reference in [Content, Section 1](Content.md).

## Reproduction

Extract the archive intact, enter this directory and run `python3 -B reproduce.py --height` using Python 3.10 or newer with assertions enabled. This checks the manifest and runs the new checks and four preceding stages. Omit the flag for the current stage only. The optional `--inherited` asks for the older stages as well and can take much longer. Rebuild the archive with `python3 -B package.py`.

* [Group algebra checks](operators_check.txt) work over the rationals on every subset in $S_3,S_4,S_5$ at three lists of roots. They verify the transform identity by direct multiplication, and the Boolean expansion of Factorization, (7), after multiplication by $J_A$ on the right. The checks also exhibit noncommuting restrictions and verify that the product of the two scalar factors is not an exact identity in general.
* [Site checks](site_check.txt) take $\mathcal K=\prod_i(1-L_i/M)^{-M}$, so the site log after removing $p_1$ starts with $p_2/(2M)$. The hook-content specialization gives the site scalar $\prod_{\square\in\nu}(1+\operatorname{cont}(\square)/M)$. The joint coefficient is computed by the Jacobi–Trudi determinant at a difference of alphabets. The largest test has $p=5184$ and $p^2/M>410$. Its relative discrepancy of about 16 percent is substantial.
* [Column checks](column_check.txt) compare exact multiplicities in the shape $(nf-m-k-p,m,k,1^p)$ with 27 independent binary weight calculations. To see the formula, transpose in the suffix and then specialize to one letter. The suffix product becomes $\prod_{|\alpha|=f-1}(1+t Z X^\alpha)$ by the power-sum involution. The crossing factors become $\prod_{i=0}^2(1+t/X_i)^{-1}$. Thus before the crossing factors the suffix count is exactly $p$. The program enumerates elementary occupations on degree $f-1$ and complete occupations on degree $f$. Packed digits have an upper bound from the product of the two unrestricted total masses. Four additional samples compare the two numerical saddle equations. At $n=f=a$ the pure saddle with the suffix omitted has full count error $p(1-1/a)$, while the revised equations include $Z^p$.
* [Scale checks](scale_check.txt) compare 74,379 greedy strips with the cutoff formula, test the exact root by integer powers and verify the post-strip lower bound under 94,640 truncations.

The finite computations check particular identities, examples and normalizations. They do not establish the asymptotic estimates or a finite onset.

