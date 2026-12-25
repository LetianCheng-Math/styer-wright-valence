# Infinite valence for sums of two convex maps

[Four-page paper](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Proof checks](AUDIT.md) · [Sources and priority search](LITERATURE.md)

**Can the sum of two normalized conformal maps onto convex domains take one value infinitely often?** Styer and Wright raised this possibility in 1973. [Campbell, p. 477](https://doi.org/10.1216/RMJ-1975-5-4-475) describes it as their conjecture. [Goodman, p. 173](https://doi.org/10.1155/S016117127900017X) quotes their suggestion.

The proposed answer is **yes**. The example on page 2 uses a single pair of bounded convex maps. They extend with two continuous derivatives to the closed disk. Their average takes the same value once or more in **each** interval

$$
(1-x_j,1-x_{j+1}),\qquad x_j=\exp(-\pi/2-j\pi),\qquad j\ge24.
$$

The two maps are reflections of one another. Their average is real on the real radius. At its right endpoint, the first two derivatives of the unperturbed average vanish. A term of size $(1-r)^{5/2}$ changes sign infinitely often and dominates the remaining cubic error. Its first two derivatives are small enough to preserve convexity of each map.

## Weighted averages

Write $\mathcal K(\alpha)$ for the normalized maps satisfying $\operatorname{Re}(1+zf''/f')>\alpha$ in the unit disk. For every fixed $0<\lambda<1$ the paper obtains the following dichotomy for $\lambda f+(1-\lambda)g$.

| Common order | Conclusion |
| --- | --- |
| $0\le\alpha<1/2$ | Some pair in $\mathcal K(\alpha)$ gives infinitely many preimages of one value. The pair may depend on the order and the weight. |
| $1/2\le\alpha<1$ | Every pair in $\mathcal K(\alpha)$ gives a univalent average. This direction is classical. |

The original conjecture concerns ordinary convex maps and equal weights. Multiplication by two converts the average into the sum without changing valence.

## Verification and status

Run `python check.py` to check the numerical inequalities in Section 2 with exact fractions. To regenerate the PDF, install pdfLaTeX with the packages in the preamble, install PyMuPDF, pypdf and reportlab, then run `python build.py`.

AI-assisted research draft by [Letian Cheng](https://orcid.org/0009-0000-6761-4654). The argument has been checked internally. It has no independent referee report or formal proof. The search found no earlier resolution of the convex case and cannot establish priority.
