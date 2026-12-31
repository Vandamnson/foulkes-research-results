# Internal review of the shifted matrix comparison

31 December 2026. The proof was developed and checked with OpenAI Codex, including separate work on the coupling and on the analytic estimates. Independent mathematical review and formal verification are pending.

## Points checked

* Character orthogonality fixes the scalar normalization. Both orbital factors in §3 are necessary to replace the trigonometric Vandermonde by the ordinary one. The orbital formula is derived in the text. The constant in (9) is unchanged as the displacement varies.
* The contour shift is on a ball in a real vector space. The boundary integral is retained in (14). Both the derivative series and the complex matrix norm estimates allow the exterior sign since a nonzero source forces $b/m\le .26$. The shift used far from the origin does not require a saddle point there.
* A first draft used a uniform cubic bound and required $a\ge2^{40}s^6$. The version here averages its square against the Gaussian and estimates the fourth derivative on the complex ball. The sphere area bound, the second moment of the normalized cubic and the uniform fourth remainder were checked with the new $s^4$ hypothesis.
* The variance estimate in (18) is used on an entire module. No lower bound is assumed on each individual remote constituent. In (20) the partial trace is over $E$ before restriction to $GL(U)$. The isotypic projections need not all commute. The one for the total type commutes with each of the others and gives nonnegative trace on its image.
* Both example families use the indicated complement width. The exterior example invokes (15) only in a smaller auxiliary dimension and verifies its hypotheses separately.

## Checks and limitations

The [instructions and transcripts](README.md) reproduce tests of the character, coupling, moment and parameter calculations. In particular an integer flow tests the existence of the required coupling on small supports. The Gaussian calculation integrates the degree-six polynomial by individual coordinate moments. These tests do not verify the analytic proof over all the parameters or compute the example multiplicities at large orders. The unrestricted conjecture remains open.
