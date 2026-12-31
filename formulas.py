"""First-semester macroeconomics formulas, kept apart from the screen."""


def gdp_production(output, intermediate, vat, duties):
    return output - intermediate + vat + duties


def gdp_expenditure(c, g, gfcf, stocks, x, m):
    return c + g + gfcf + stocks + x - m


def classical_labour(a, s):
    """Y = a*sqrt(N), labour supply N = s*w. Returns (real wage, employment, output)."""
    w = (a ** 2 / (4 * s)) ** (1 / 3)
    n = s * w
    return w, n, a * n ** 0.5


def classical_interest(s0, s1, i0, i1):
    """S = s0 + s1*r and I = i0 - i1*r. Returns (interest rate, savings)."""
    r = (i0 - s0) / (s1 + i1)
    return r, s0 + s1 * r


def price_level(money, velocity, output):
    return money * velocity / output


def keynes(c0, c, i, g, t0=0.0, t=0.0, tr=0.0, x=0.0, m0=0.0, m=0.0):
    """Equilibrium income and multiplier."""
    k = 1 / (1 - c * (1 - t) + m)
    return k * (c0 - c * t0 + c * tr + i + g + x - m0), k
