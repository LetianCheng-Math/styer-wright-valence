"""Exact checks of the constants in Section 2, using only the standard library.

The analytic proof is in paper.tex. This script is not a formalization.
"""

from fractions import Fraction as Q


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)
    print("OK   " + description)


# Pairs (x, y) denote x + i y sqrt(3).
def norm2(p):
    x, y = p
    return x * x + 3 * y * y


def parameter(p):
    x, y = p
    n = norm2(p)
    return (1 - x / n, y / n)


u = Q(4, 7), Q(4, 7)
v = Q(4), Q(-4)
a, b = parameter(u), parameter(v)
check(u[0] == u[1] > 0 and v[0] == -v[1] > 0, "angles of u,v are pi/3,-pi/3")
check((Q(7, 4) - Q(1, 4)) / 3 == Q(1, 2), "phase of F'(1) is pi/2")
check(tuple(7 * x + y for x, y in zip(u, v)) == (8, 0), "F''(1) vanishes")
rho = Q(19, 20)
check(norm2(a) == norm2(b) == Q(57, 64) < rho**2, "both poles lie outside the disk")
check((1 - rho) / (1 + rho) > Q(1, 40), "initial convexity margin")
check((1 + rho) ** -2 > Q(1, 4) and (1 - rho) ** -2 == 400, "bounds for |F'|")
check(2 * rho / (1 - rho) < 40, "bound for |F''/F'|")
check(2 * (rho / (1 - rho)) ** 2 < 800, "bound for |(F''/F')'|")

# pi/2 < 8/5. From the x^4/4! term on, ratios in cosh(x) are at most x^2/30.
x = Q(8, 5)
check(1 + x**2 / 2 + (x**4 / 24) / (1 - x**2 / 30) < 3, "sine and cosine bounds")
# Square the estimates to avoid irrational arithmetic. For q'' the coefficients
# multiplying sine and cosine are (5/2)(3/2)-1 and 5-1.
check(2**5 * 3**2 < 18**2, "bound for |q|")
check(2**3 * (3 * Q(7, 2)) ** 2 < 30**2, "bound for |q'|")
check(2 * (3 * (Q(11, 4) + 4)) ** 2 < 30**2, "bound for |q''|")
check(2 * 18 + 30 < 200 and 2 * 18 + 4 * 30 + 30 < 200, "both h derivative bounds")

eps = Q(1, 10**7)
check(Q(1, 4) - 200 * eps > Q(1, 8), "nonvanishing of f'")
loss = 8 * eps * (200 + 40 * 200)
check(loss < Q(1, 40), "strict convexity after perturbation")
# Use pi > 3 and e > 5/2. For j >= 24 the exponent in sqrt(x_j) is below -36.
check((Q(1, 4) + Q(24, 2)) * 3 > 36, "exponential decay starting at j=24")
error = Q(400 * (40**2 + 800), 6)
check(error == 160000, "Taylor remainder coefficient")
check(Q(2, 5) ** 36 < eps / (4 * error) < Q(1, 2), "alternating signs for all j >= 24")
