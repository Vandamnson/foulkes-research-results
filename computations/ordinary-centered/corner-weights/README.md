# Corner identities and a trace test for ordinary Foulkes

[Corner identities](Corners.md) · [Trace and determinant proof](Trace.md) · [Exact trace checks](certificate.txt)

18 December 2026. Research drafts developed with OpenAI Codex. The general characteristic-zero comparison remains open in this work. Independent mathematical review and Lean verification are pending.

The [Pieri rank formula](../pieri-cuts/Pieri.md) measures the best rank available when an arbitrary equivariant map is allowed in the preceding degree. The two notes here address the same family at every tail size.

* **Extraction and multiplication.** [Corners](Corners.md) gives one identity per removable corner on the target and two on the source. The source requires auxiliary representations with a possibly negative last part. The mixed moment detects source vectors using fewer ordinary predecessors under an explicit condition. At last part at least $a-1$ it works separately at every corner.
* **Recovering rank.** [Trace](Trace.md) lets a correction use new equations in the current degree by projecting after multiplication. It gives a sufficient trace inequality and a second formula that recovers the exact optimal nullity as an infimum over positive scalings. A value below one suffices. A uniform estimate of this kind remains missing.

The detection result alone does not enlarge the proved range for ordinary Foulkes. The aim here is to control the two actual arrows without a bound on the tail.

## Reproduction

Use Python 3.10 or newer, with assertions enabled. The scripts need the standard library and the neighboring [Pieri example](../pieri-cuts/example.py). Run the following in this directory.

~~~sh
python3 -B operators.py | diff -u operators.txt -
python3 -B paths.py | diff -u paths.txt -
python3 -B certificate.py | diff -u certificate.txt -
shasum -a 256 -c SHA256SUMS
~~~

* [operators.py](operators.py) compares the signed calculation on paired donor and dual variables with raw extraction in the polynomial ring. It checks every entry of the Gram matrices for the two corner identities, the mixed moment and the scale, including on repeated copies. See [output](operators.txt).
* [paths.py](paths.py) computes the first-removal distribution by multiplying the adjacent-order ratios on all paths for eight families of strips, including labels with equal initial rows. It checks the cutoffs on the extra labels. See [output](paths.txt).
* [certificate.py](certificate.py) computes one certificate on the preceding spaces by the adjoint insertion and multiplication. It checks the fixed-metric obstruction, then uses exact positive integer scalings on two examples. See [output](certificate.txt).

## Internal review

The source calculation uses the negative of the dual cross Casimir. In the polynomial test a donor letter moves in the same direction as its dual exponent, preserving their degree difference. Reversing just one move spoils the spectrum. The Gram checks use a second, independent cross operator on the letter space. The examples use distinct eigenvalues on each list that is separated by interpolation. The scripts assert this condition. The mathematical identities do not require distinct content sums.

The extraction scale uses Fischer norms including the last factor. Multiplication is normalized as a coisometry. The test accounts for orbit sizes and for nonorthogonal bases. In the determinant proof the source uses decreasing weights and the target increasing weights. The two greedy bases therefore count the supported source and the spanned target, respectively. The calculation is a test of the method on selected representations, with no inference from the number of examples to the full conjecture.
