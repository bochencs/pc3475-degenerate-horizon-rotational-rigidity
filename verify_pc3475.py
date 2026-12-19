"""Exact local checks, using only the standard library.

Compute Ricci from metric jets at a Gaussian null section in intrinsic
normal coordinates. Check all mixed and tangential entries in several
dimensions, then check the weighted identity and operator eliminations.
No numerical quadrature or frequency cutoff is used.
"""
from collections import defaultdict
from functools import lru_cache


class Poly(dict):
    """Sparse multivariate polynomials with integer coefficients."""
    def __add__(self, other):
        out = Poly(self)
        for k, v in lift(other).items():
            out[k] = out.get(k, 0) + v
        return Poly((k, v) for k, v in out.items() if v)

    __radd__ = __add__

    def __neg__(self):
        return Poly((k, -v) for k, v in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        out = defaultdict(int)
        for a, b in self.items():
            for c, d in lift(other).items():
                out[tuple(sorted(a + c))] += b * d
        return Poly((k, v) for k, v in out.items() if v)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = lift(1)
        for _ in range(n):
            out = out * self
        return out


def lift(x):
    if isinstance(x, Poly):
        return x
    if not isinstance(x, int):
        raise TypeError(x)
    return Poly({(): x}) if x else Poly()


def sym(*key):
    return Poly({(str(key),): 1})


def check(lhs, rhs):
    residual = lift(lhs) - rhs
    if residual:
        raise ArithmeticError(residual)


def ricci(n):
    # Index 0 is u, 1 is r. At the point, raising exchanges 0 and 1.
    full = range(n)
    space = range(2, n)

    def dual(i):
        return 1 - i if i < 2 else i

    def t(i, j, *k):
        return sym("T", min(i, j), max(i, j), *k)

    def w(i, *k):
        return sym("omega", i, *k)

    def alpha(*k):
        return sym("alpha", *k)

    @lru_cache(None)
    def dg(i, j, *dirs):
        i, j = sorted((i, j))
        if 1 in (i, j):
            return lift(0)
        if i == 0:
            # g_uu = -2 r alpha, g_ui = -2 r omega_i
            if 1 not in dirs:
                return lift(0)
            rem = list(dirs)
            rem.remove(1)
            return -2 * dirs.count(1) * (alpha(*rem) if j == 0 else w(j, *rem))
        if 1 in dirs:
            rem = list(dirs)
            rem.remove(1)
            return 2 * t(i, j, *rem)
        if len(dirs) == 1 or 0 in dirs:
            return lift(0)
        return sym("metric", i, j, *sorted(dirs))

    @lru_cache(None)
    def lower(i, j, k, *d):
        # Twice the connection of the first kind.
        return dg(i, k, j, *d) + dg(i, j, k, *d) - dg(j, k, i, *d)

    def conn(i, j, k):
        return lower(dual(i), j, k)

    @lru_cache(None)
    def deriv(i, j, k, d):
        return lower(dual(i), j, k, d) - sum(
            dg(dual(i), b, d) * conn(b, j, k) for b in full
        )

    def four_ric(i, j):
        return sum(
            2 * (deriv(k, i, j, k) - deriv(k, i, k, j))
            + sum(conn(k, k, b) * conn(b, i, j) - conn(k, j, b) * conn(b, i, k)
                  for b in full)
            for k in full
        )

    for i in space:
        check(four_ric(0, i), 4 * (w(i, 0) - alpha(i)))
        for j in space:
            intrinsic = sum(
                lower(k, i, j, k) - lower(k, i, k, j) for k in space
            )
            # intrinsic is twice the intrinsic Ricci tensor.
            expected = (2 * intrinsic - 8 * (t(i, j, 0) + alpha() * t(i, j))
                        - 4 * (w(i, j) + w(j, i)) - 8 * w(i) * w(j))
            check(four_ric(i, j), expected)


def conjugate():
    p, a, b, w, z, d, e, k, t, alpha = map(sym, "pabwzdektc")
    # d is the log Hessian, a,b the log gradient.
    st = alpha * t + e + d + (w + a) * (z + b) - k
    check((-alpha * p) * t + p * st,
          p * (d + a * b) + w * (p * b) + z * (p * a) + p * (e + w * z - k))


def operator_check():
    # Work in the free additive module of operator words.
    # A projects to the fixed space. S differentiates. B is elliptic.
    # Q is the weighted trace, P the normalized positive function.
    rules = {"AS": "", "SA": "", "AA": "A", "AP": "I", "AI": "I",
             "SI": "", "BI": "", "AB": "BA", "BS": "SB",
             "AC": "CA", "Bx": "Q+cI", "ScI": "", "AcI": "cI"}

    def reduce_word(word):
        for pat, repl in rules.items():
            if pat in word:
                if not repl:
                    return lift(0)
                return sum((reduce_word(word.replace(pat, r, 1))
                            for r in repl.split("+")), lift(0))
        return sym(word)

    # Applying A to SQ = BP + CP leaves only C(1).
    check(reduce_word("ASQ"), 0)
    check(reduce_word("ABP") + reduce_word("ACP"), sym("CI"))
    rules["SQ"] = "BP"  # C is a multiplication, C(1)=0.
    # Bx = Q+cI. The difference Sx - P is in ker B, hence fixed.
    check(reduce_word("BSx") - reduce_word("BP"), 0)
    check(reduce_word("ASx") - reduce_word("AP"), -sym("I"))
    # Therefore Sx = P-I and U = Ax-x has SU = I-P.
    check(reduce_word("AAx") - reduce_word("Ax"), 0)
    check(reduce_word("SAx") - (sym("P") - sym("I")), sym("I") - sym("P"))


if __name__ == "__main__":
    for dim in (5, 6, 7, 9):
        ricci(dim)
    conjugate()
    operator_check()
    print("PASS: horizon Ricci jets in D = 5, 6, 7, 9, conjugation and operator identities")
