"""Exact counts and stability-free growth ratios for straight Ferrers tableaux."""
from fractions import Fraction
from math import factorial, prod
from typing import Iterable


def _shape(row_lengths: Iterable[int]) -> tuple[int, ...]:
    rows = tuple(row_lengths)
    if any(type(x) is not int or x < 0 for x in rows):
        raise ValueError("row lengths must be nonnegative integers")
    if any(a < b for a, b in zip(rows, rows[1:])):
        raise ValueError("row lengths must be nonincreasing")
    n = len(rows)
    while n and rows[n-1] == 0:
        n -= 1
    return rows[:n]


def count(row_lengths: Iterable[int]) -> int:
    """Count injective increasing labelings by consecutive integers."""
    rows = _shape(row_lengths)
    alpha = tuple(r+len(rows)-i-1 for i, r in enumerate(rows))
    num = factorial(sum(rows))*prod(a-b for j, b in enumerate(alpha) for a in alpha[:j])
    den = prod(factorial(a) for a in alpha)
    value, rem = divmod(num, den)
    if rem:  # Guards future changes to the product.
        raise ArithmeticError("nonintegral tableau count")
    return value


def corner_growth(before: Iterable[int], after: Iterable[int]) -> Fraction:
    """Return count(after)/count(before) when new cells form an antichain.

    At most one cell is added per row/column. Empty padding is ignored.
    The number of arithmetic factors is O(R B), where R is the number
    of rows and B the number of added corners.
    """
    a, b = _shape(before), _shape(after)
    r = len(b)
    if len(a) > r:
        raise ValueError("shape deletion")
    a += (0,)*(r-len(a))
    delta = tuple(y-x for x, y in zip(a, b))
    if not all(d in (0, 1) for d in delta):
        raise ValueError("expected at most one addition per row")
    changed = tuple(i for i, d in enumerate(delta) if d)
    if len({b[i] for i in changed}) != len(changed):
        raise ValueError("additions must also use different columns")
    m, n = sum(a), sum(b)
    alpha = tuple(w+r-i-1 for i, w in enumerate(a))
    ans = Fraction(prod(range(m+1, n+1)), prod(alpha[i]+1 for i in changed))
    same = tuple(i for i, d in enumerate(delta) if not d)
    for i in changed:
        for j in same:
            d = abs(alpha[i]-alpha[j])
            ans *= Fraction(d+1 if i < j else d-1, d)
    return ans
