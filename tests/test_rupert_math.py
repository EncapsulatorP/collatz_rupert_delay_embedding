"""Finite checks for the Rupert README and docs/INVARIANT_MEASURE.md.

Run python3 -m unittest discover -s tests -v from the repository root.
No external packages or network access required.
"""
import math
import unittest
from collections import Counter
from fractions import Fraction


def step(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def valuation(n):
    return (n & -n).bit_length() - 1


def trace(n):
    values = [n]
    for _ in range(1000):
        if values[-1] == 1:
            return values
        values.append(step(values[-1]))
    raise AssertionError("finite test exceeded its step budget")


class TestCountsAndObservations(unittest.TestCase):
    def test_exact_and_at_least(self):
        for k in range(1, 17):
            counts = Counter(valuation(3*n + 1) for n in range(1, 2**k, 2))
            for j in range(1, k + 1):
                with self.subTest(k=k, j=j):
                    tail = sum(c for v, c in counts.items() if v >= j)
                    self.assertEqual(tail, 2**(k-j))
                    if j < k:
                        self.assertEqual(counts[j], 2**(k-j-1))

    def test_distinguishing_example(self):
        a = [n for n in range(1, 33) if valuation(3*n + 1) == 2]
        b = [n for n in range(1, 33) if valuation(3*n + 1) >= 2]
        self.assertEqual(a, [1, 9, 17, 25])
        self.assertEqual(b, [1, 5, 9, 13, 17, 21, 25, 29])

    def test_order_and_orbit_are_separate(self):
        self.assertEqual(math.gcd(2, 24), 2)
        self.assertEqual(math.gcd(2, 27), 1)
        self.assertEqual(next(j for j in range(1, 28) if 2**j % 27 == 1), 18)
        path = trace(27)
        self.assertEqual((len(path)-1, max(path)), (111, 9232))
        self.assertEqual(next(i for i, n in enumerate(path) if n < 27), 96)
        lengths = {n: len(trace(n))-1 for n in range(1, 101)}
        self.assertEqual(min(n for n, t in lengths.items() if t > 100), 27)
        self.assertEqual(max((t, n) for n, t in lengths.items()), (118, 97))
        self.assertEqual([step(n) for n in (1, 4, 2)], [4, 2, 1])


class TestInvariantMeasure(unittest.TestCase):
    def test_inverse_branches_and_first_return(self):
        for j in range(1, 11):
            # j+7 bits retain seven bits after the j halvings.
            modulus = 2**(j+7)
            for y in range(1, 128, 2):
                start = (2**j * y - 1) * pow(3, -1, modulus) % modulus
                self.assertEqual(valuation(3*start + 1), j)
                x = step(start)
                for ell in range(j, 0, -1):
                    self.assertEqual(valuation(x), ell)
                    x = step(x)
                self.assertEqual(x % 128, y)

    def test_pushforward_on_every_class(self):
        # C(x) mod 2^k requires k+1 input bits because of the even branch.
        # Integer weights 4 and 2 represent the two densities in thirds.
        for k in range(1, 14):
            m = 2**k
            counts = [0] * m
            haar_even = 0
            for x in range(2*m):
                y = step(x) % m
                counts[y] += 2 if x % 2 else 4
                haar_even += int(y % 2 == 0)
            self.assertEqual(Fraction(haar_even, 2*m), Fraction(3, 4))
            self.assertEqual(counts, [8, 4] * (m//2))

    def test_occupation_law_with_infinite_tail_summed_exactly(self):
        # Start each block uniformly on odd inputs. One odd visit and
        # P(j >= ell) = 2^(1-ell) visits in expectation at each ell >= 1.
        for k in range(1, 11):
            m = 2**k
            law = [Fraction(0)] * m
            for ell in range(k):
                level_mass = Fraction(1, 3) if ell == 0 else Fraction(2, 3*2**ell)
                classes = range(2**ell, m, 2**(ell+1))
                for x in classes:
                    law[x] = level_mass / len(classes)
            law[0] = Fraction(4, 3*m)  # all ell >= k form a geometric tail
            self.assertEqual(sum(law), 1)
            self.assertEqual(law, [Fraction(4, 3*m), Fraction(2, 3*m)] * (m//2))

    def test_weighted_blocks_have_a_stationary_parameter(self):
        for q in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            total_weight = q / (2 * (1-q))
            for j in range(1, 11):
                phi = 2**(j-1)
                weight = phi * (q/2)**j
                self.assertEqual(weight, q**j / 2)
                if q == Fraction(1, 2):
                    self.assertEqual(weight/total_weight, Fraction(1, 2**j))
                elif j == 1:
                    self.assertNotEqual(weight/total_weight, Fraction(1, 2))


if __name__ == "__main__":
    unittest.main()
