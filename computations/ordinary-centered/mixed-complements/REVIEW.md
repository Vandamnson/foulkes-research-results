# Internal review of the mixed complement comparison

31 December 2026. The argument was developed and checked using OpenAI Codex, including separate reviewer passes. Independent mathematical review and formal verification are pending.

* Formula (5) takes the typical part before applying the two correction factors. The $Z$ degree bounds horizontal and vertical additions, so the southeast skew factor splits off under (3).
* In (9) the unitary matrices can fail to commute with the tilt. The Gaussian moment and Schur complement arguments in §4 compare diagonal entries in arbitrary eigenbases. The estimate for $1-|f|$ is uniform in the two rotations.
* The quotient is regular on the disks in §4 by typical factorization. We checked the losses for dual factors, the phase and the tail of the integral. The correction sum in (16) leaves $5/162$. The insertion counts remain valid at a fixed multiplicity of $S_\zeta Z$.
* A reviewer proposed the paired monomial calculation in (18). Identical pairs supported on odd letters can have no neighbouring split and are explicitly removed. The source comparison uses $w\le\min(r,p_*)$. The estimate $N_g\ge 4^g/(2g)$ starts at four. We checked the three lower gaps individually.
* The examples preserve the size of the complement when the remainder is inserted. The positive source uses the general lower bound in §6 with the old rank and degree and the same choice of sign.

The three scripts and their saved transcripts test finite character identities, estimates and numerical margins as specified in [§9](Proof.md#9-finite-checks). The large examples are tests of hypotheses and parameter arithmetic. They do not compute the large plethysm coefficients. The unrestricted conjecture remains open.
