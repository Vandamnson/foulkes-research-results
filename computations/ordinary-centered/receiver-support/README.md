# An order bound for every transverse shape in the adjacent determinant lift

[Main proof](Proof.md) · [Partial transfers](Transfers.md) · [Internal review](REVIEW.md)

Take odd $a\ge7$, $b=a+1$ and a partition $\lambda$ of $a(a+1)$ of length $a$ with $\lambda_a=1$ and $\lambda_{a-1}\ge a+1$. Write $\lambda-(1^a)=(a^{a-1})+(a-p,\tau)$ after omitting the final zero. Thus $p=2a+1-\lambda_1=|\tau|$.

The proposed result gives two bounds for the **two-operator determinant lift**.

* At every such weight, a nonzero kernel vector must have order of coincidence strictly above $(a-1)/2$.
* The entire highest space is detected if $a>p^2+3p$. A sharper sufficient condition is $a>p+q_*(q_*+2)$ for $q_*=\lfloor(p+\tau_1)/2\rfloor$, taking $\tau_1=0$ at $p=0$.

The proof uses a bound on how many sites carry first coordinates and a second argument with partial transfers. When transferring a letter from every higher moment has a kernel, one can select the largest subset giving a nonzero transfer. The constant and linear coefficients in the frame shift distinguish two possible inputs when all higher factors move.

For example at $a=75$, $(a-p,\tau)=(65,5,5)$ the sharper condition gives rank $19\,474\,039\,829$ by the source character. The [ordinary comparison](../one-deficit/Comparison.md) was already obtained here. These statements concern a particular map and leave the unrestricted conjecture open. Independent mathematical review and formal verification are pending.

## Checks

Run with Python 3.10 or later and assertions enabled. Only the direct frame check uses NumPy, tested with version 2.3.1.

```sh
set -eo pipefail
for name in slice operator_check coefficients direct ranks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Method | Output |
|---|---|---|
| [Subsets](slice.py) | Restrict the incidence matrix of low-degree functions to the forbidden sets and check column rank modulo 10009 | [Ranks](slice.txt) |
| [Rank-one substitution](operator_check.py) | Integer coefficient extraction with repeated derivatives, the contraction term, and content factors. A separate test uses nine symmetric inputs with a singular ambient operator | [Results](operator_check.txt) |
| [Loss counts](coefficients.py) | Exact rational sums before the binomial cancellation in the partial transfer calculation | [Ratios](coefficients.txt) |
| [Direct frames](direct.py) | Evaluate both equations on all 52 multilinear power sum products at $r=5$, $a=11$ by inclusion-exclusion and a finite Fourier sum modulo 12289 | [Ranks](direct.txt) |
| [Source dimensions](ranks.py) | Centered character and alternant extraction for examples satisfying the bound | [Counts](ranks.txt) |

The argument does not use a finite list of verified widths. These calculations test the identities and illustrate the conclusions.
