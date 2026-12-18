# An exact polynomial identity under balanced restriction

Local research draft. At rank $n$ let $\lambda\vdash nd$ have at most $n$ parts, with $d$ integral. Let $K_n$ be the multiplicity of the balanced weight $(d^n)$ and $D_n$ the full Schur dimension. A balanced restriction to $j$ sites deletes fixed sites one by one, retaining weight $d$ each time. For a single step the child $\mu$ has probability
\[
       \Pr_{\rm bal}(\mu)=
         \mathbf1_{\mu\prec\lambda,\ |\mu|=(n-1)d}\,
                  K_{n-1}(\mu)/K_n(\lambda).
\]
This is the branching law conditional on **all** the weights being $d$. Denote the label at rank $j$ by $\lambda^{(j)}$.

Define the shifted elementary polynomials and their generating polynomial by
\[
 c_h(\lambda)=\sum_{i_1<\dots<i_h}\prod_{p=1}^h(\lambda_{i_p}+h-p),
 \qquad P_\lambda(z)=\prod_{i=1}^n(z+\lambda_i+n-i).
\]
Empty products have value one. For every $0\le h\le j\le n$ and $n\ge2$,
\[
 \boxed{\displaystyle
 \mathbb E_{\rm bal}\frac{c_h(\lambda^{(j)})}{\binom jh}
                   =\frac{c_h(\lambda)}{\binom nh},\qquad
       \mathbb E_{\rm bal} P_\mu(z)=
                         \frac{P_\lambda(z)-P_\lambda(z-1)}{n}.}   \tag{1}
\]
The first identity holds conditionally starting at any current label. Ordinary dimension restriction gives exactly the same averages, even though the two distributions generally differ.

## 1. The central minor calculation

Use the principal Capelli operators $C_I$ on $h$ coordinates from [Minors, Section 1](../logarithmic-traces/Minors.md). Their definition, proof of the eigenvalue and the central sum are given there. For background see [Okounkov and Olshanski, Shifted Schur Functions](https://arxiv.org/abs/q-alg/9605042). They preserve every weight. The sum over all $h$-subsets acts on the ambient representation by $c_h(\lambda)$, and the sum over subsets of a specified set of $j$ coordinates acts on each local type $\nu$ by $c_h(\nu)$. All individual $C_I$ have equal trace on the balanced space by conjugating with permutation matrices. Take normalized traces on that space. Branching on the chosen $j$ coordinates gives precisely the balanced law, proving the first identity. Taking the full trace instead proves the ordinary version.

For the second identity expand
\[
             P_\lambda(z)=\sum_{h=0}^n c_h(\lambda)(z)_{n-h},
               \qquad (z)_m=z(z+1)\cdots(z+m-1).
\]
Indeed when prepending a part $L$ to a shorter list the new coefficient at $h$ is the old one plus $(L+h-1)$ times that at $h-1$, agreeing with multiplication by $z+L+n-1$. Use $(z)_m-(z-1)_m=m(z)_{m-1}$ and the first identity at $j=n-1$. This proves (1).

## 2. The quadratic statistic

For $s\ge2$ use
\[
 v_s(\nu)=\frac{\sum_i(\nu_i-d)^2+\sum_{i<l}(\nu_i-\nu_l)}{s^2-1}
                    \qquad(|\nu|=sd).
\]
Then
\[
             \mathbb E_{\rm bal}v_j(\lambda^{(j)})
                         =\frac{j(n+1)}{n(j+1)}v_n(\lambda)
                                      \quad (j\ge2).               \tag{2}
\]
Indeed on the balanced space the sum of the pair operators
$(E_{pq}E_{qp}+E_{qp}E_{pq})/2$ over all ordered distinct pairs is $(n^2-1)v_n$. This follows by subtracting the diagonal squares from the quadratic Casimir. The same equal-trace argument gives the fraction $j(j-1)/(n(n-1))$ of this sum in the first $j$ coordinates. Division by $j^2-1$ yields (2). Equivalently this is the degree-two part of (1). In particular $(1+1/j)v_j$ is a martingale in decreasing rank. The one-coordinate variance in the dimension law of the current label is $(1-1/j)v_j$ and has decreasing expectation along this balanced chain.

## 3. What the identity does and does not give

Equation (1) controls the expected polynomial, including its value at positive real arguments. [Transport](Transport.md) uses small changes of its logarithm on the interlacing box. It does not require an order comparison for the two measures on the child box. [polynomial.py](polynomial.py) compares (1) with exact recursive branching on 3,324 labels and all smaller ranks, and tests (2) for each first step. [Recorded output](polynomial.txt).

