import unittest
from functools import cache
from fractions import Fraction
from itertools import combinations
from math import factorial

from ferrers_growth import corner_growth, count


@cache
def recursive_count(rows):
    if not rows:
        return 1
    return sum(
        recursive_count(tuple(x for x in (*rows[:i], r-1, *rows[i+1:]) if x))
        for i, r in enumerate(rows) if i+1 == len(rows) or r > rows[i+1])


def partitions(n, bound=None):
    if not n:
        yield ()
    else:
        for i in range(min(n, n if bound is None else bound), 0, -1):
            for rest in partitions(n-i, i):
                yield (i, *rest)


class FerrersGrowthTests(unittest.TestCase):
    def test_all_small_shapes(self):
        for n in range(12):
            for rows in partitions(n):
                self.assertEqual(count(rows), recursive_count(rows), rows)

    def test_all_small_batches(self):
        cases = 0
        for n in range(9):
            for after in partitions(n):
                corners = [i for i, r in enumerate(after)
                           if i+1==len(after) or r>after[i+1]]
                for k in range(len(corners)+1):
                    for removed in combinations(corners,k):
                        before = tuple(r-(i in removed) for i,r in enumerate(after))
                        ratio = corner_growth(before, after)
                        reduced = tuple(r for r in before if r)
                        self.assertEqual(ratio,Fraction(recursive_count(after),recursive_count(reduced)))
                        self.assertGreaterEqual(ratio,factorial(k))
                        cases += 1
        self.assertEqual(cases, 257)

    def test_roundtrip_and_padded(self):
        self.assertEqual(count([3,2,0,0]),5)
        self.assertEqual(corner_growth([], [1,0]),1)
        self.assertEqual(corner_growth([3,1,0],[3,2,1]),Fraction(16,3))
        self.assertEqual(corner_growth([2,1], [2,1,0]),1)

    def test_bad_inputs(self):
        for a in ([1,2], [-1], [True], [1.]):
            with self.assertRaises(ValueError):
                count(a)
        for a,b in (([3,1],[2,1]),([1],[3]),([3,1],[3,1,1,1]),([2,2],[3,3])):
            with self.assertRaises(ValueError):
                corner_growth(a,b)


if __name__ == "__main__":
    unittest.main()
