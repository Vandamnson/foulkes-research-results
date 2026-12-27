# Splitting marked factors in the binary restriction

[Proof](Proof.md) · [Internal review](REVIEW.md)

Take a plane $U$, a space $X$ and $b>a\ge1$. Write $U_i=\operatorname{Sym}^i U$ and let $F$ be the ordinary Foulkes difference $h_b[h_a]-h_a[h_b]$. For $P=a+\mathbf1_{b=a+1}$ this draft proves the following comparison, subject to independent review.
$$
            \left(\bigotimes_{r=a}^{b-1} U_r\right)\otimes
                     F(U\oplus X)_p\ \ge0,\qquad 0\le p\le P .
$$
Here $p$ is the degree in $X$ and the inequality compares multiplicities of $\mathrm{GL}(U)\times\mathrm{GL}(X)$. Each discrete step in the interpolation is positive with this factor. A projective-line construction turns the terms of mixed sign into the character of a space of sections. Its input is a graded module generated in degree zero, obtained from multiplication of binary forms on a product of projective spaces.

The [trace comparison](Proof.md#1-a-comparison-with-an-auxiliary-factor) removes the tensor factor at every positive diagonal value on $U$. [Corollary 4](Proof.md#6-multiplying-the-ordinary-difference) compares ordinary Schur coefficients after a specified Schur multiplication. The [example at the end](Proof.md#7-what-does-not-follow) shows a loss of positivity if one divides the character of an individual group. The unrestricted ordinary conjecture remains open here.

## Exact checks

* [Binary characters](strings.py) tests the groups in (7), including a failure outside the proposed range. [Output](strings.txt).
* [Steps](steps.py) verifies (3) after telescoping against full enumeration of site monomials, with two transverse letters. It separately tests the Schur sign of each step. [Output](steps.txt).
* [Multiplication](brackets.py) constructs the homogeneous multiplication matrices of Section 5 and verifies surjectivity by modular rank. It checks the numerical cohomology bounds separately. [Output](brackets.txt).
* [Schur multiplication](charts.py) computes both sides of Corollary 4 in four letters by Jacobi–Trudi and Weyl alternation. It also tests the obstruction in Section 7. [Output](charts.txt).

## Reproduction

With Python 3.11 or newer and its standard library run the following in this directory.

```sh
set -eo pipefail
for name in strings steps brackets charts
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
