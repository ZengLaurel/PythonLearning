"""
Unit tests for Task 2: Triangle Validator

Specification (README.md, Task 2):
    Given three side lengths a, b and c:

    1. Validity (is_valid):
       - All sides must be numbers (int or float, not bool).
       - All sides must be strictly greater than zero.
       - Triangle inequality: a + b > c, a + c > b, b + c > a.
    2. Type (get_type): for a valid triangle return Equilateral, Isosceles
       or Scalene; otherwise return None.
    3. Area (get_area): for a valid triangle compute the area with Heron's
       formula rounded to 4 decimal places; otherwise return None.

Running the tests:
    python -m unittest test_triangle.py -v
"""

import unittest

from triangle import Triangle, TriangleType


def _quiet(func, *args, **kwargs):
    """Call func and display its printed diagnostics."""
    return func(*args, **kwargs)


class TestTriangleValidity(unittest.TestCase):
    """Tests for Triangle.is_valid()."""

    def assertValid(self, a, b, c):
        self.assertTrue(_quiet(Triangle(a, b, c).is_valid),
                        msg=f"({a!r}, {b!r}, {c!r}) should be valid")

    def assertInvalid(self, a, b, c):
        self.assertFalse(_quiet(Triangle(a, b, c).is_valid),
                         msg=f"({a!r}, {b!r}, {c!r}) should be invalid")

    def test_valid_triangles(self):
        cases = [
            (3, 4, 5),                    # classic right triangle, ints
            (3.0, 4.0, 5.0),              # floats
            (3, 4, 5.0),                  # mixed int / float
            (3, 3, 3),                    # equilateral
            (3, 3, 4),                    # isosceles
            (2.0, 3.0, 4.0),              # scalene, non-integer area
            (1.0, 1.0, 1.999),            # just inside the inequality
            (1e-3, 1e-3, 1e-3),           # very small sides
            (1e6, 1e6, 1e6),              # very large sides
        ]
        for a, b, c in cases:
            with self.subTest(a=a, b=b, c=c):
                self.assertValid(a, b, c)

    def test_all_sides_positive(self):
        self.assertValid(0.001, 0.001, 0.001)
        self.assertInvalid(0, 4, 5)
        self.assertInvalid(3, 0, 5)
        self.assertInvalid(3, 4, 0)
        self.assertInvalid(-1, 4, 5)
        self.assertInvalid(3, -4, 5)
        self.assertInvalid(3, 4, -5)

    def test_triangle_inequality(self):
        # Strict inequality: the degenerate cases must be rejected.
        self.assertInvalid(1, 2, 3)       # 1 + 2 == 3
        self.assertInvalid(2, 3, 5)       # 2 + 3 == 5
        self.assertInvalid(5, 5, 10)      # 5 + 5 == 10
        # Genuinely violated.
        self.assertInvalid(1, 1, 3)
        self.assertInvalid(10, 2, 2)
        self.assertInvalid(2, 10, 2)
        self.assertInvalid(2, 2, 10)

    def test_non_numeric_sides(self):
        self.assertInvalid("3", 4, 5)
        self.assertInvalid(3, "4", 5)
        self.assertInvalid(3, 4, "5")
        self.assertInvalid(None, 4, 5)
        self.assertInvalid([3], 4, 5)
        self.assertInvalid(complex(3, 0), 4, 5)

    def test_bool_is_not_a_number(self):
        # bool is a subclass of int, the specification excludes it.
        self.assertInvalid(True, 4, 5)
        self.assertInvalid(3, True, 5)
        self.assertInvalid(3, 4, True)
        self.assertInvalid(False, 1, 1)

    def test_is_valid_does_not_raise(self):
        for sides in [(None, 4, 5), ("a", "b", "c"), (0, 0, 0),
                      (True, False, 1), ([], {}, object())]:
            with self.subTest(sides=sides):
                try:
                    _quiet(Triangle(*sides).is_valid)
                except Exception as exc:                        # noqa: BLE001
                    self.fail(f"is_valid raised {exc!r} for {sides!r}")


class TestTriangleType(unittest.TestCase):
    """Tests for Triangle.get_type()."""

    def test_equilateral(self):
        self.assertIs(_quiet(Triangle(3, 3, 3).get_type),
                      TriangleType.EQUILATERAL)
        self.assertIs(_quiet(Triangle(2.5, 2.5, 2.5).get_type),
                      TriangleType.EQUILATERAL)

    def test_isosceles_all_permutations(self):
        for sides in [(3, 3, 4), (3, 4, 3), (4, 3, 3),
                      (5.0, 5.0, 8.0), (1.0, 1.5, 1.0)]:
            with self.subTest(sides=sides):
                self.assertIs(_quiet(Triangle(*sides).get_type),
                              TriangleType.ISOSCELES)

    def test_scalene(self):
        for sides in [(3, 4, 5), (2, 3, 4), (4.5, 5.5, 6.5)]:
            with self.subTest(sides=sides):
                self.assertIs(_quiet(Triangle(*sides).get_type),
                              TriangleType.SCALENE)

    def test_enum_values(self):
        self.assertEqual(TriangleType.EQUILATERAL.value, "Equilateral")
        self.assertEqual(TriangleType.ISOSCELES.value, "Isosceles")
        self.assertEqual(TriangleType.SCALENE.value, "Scalene")

    def test_invalid_triangle_has_no_type(self):
        for sides in [(1, 2, 3), (0, 4, 5), (-1, 4, 5), ("3", 4, 5)]:
            with self.subTest(sides=sides):
                self.assertIsNone(_quiet(Triangle(*sides).get_type))


class TestTriangleArea(unittest.TestCase):
    """Tests for Triangle.get_area()."""

    def test_known_areas(self):
        cases = [
            ((3, 4, 5), 6.0),                 # right triangle, exact
            ((6, 8, 10), 24.0),               # scaled right triangle
            ((3, 3, 3), 3.8971),              # equilateral
            ((3, 3, 4), 4.4721),              # isosceles
            ((2, 3, 4), 2.9047),              # scalene
            ((1.0, 1.0, 1.5), 0.4961),        # floats
        ]
        for sides, expected in cases:
            with self.subTest(sides=sides):
                self.assertAlmostEqual(_quiet(Triangle(*sides).get_area),
                                       expected, places=4)

    def test_area_is_rounded_to_four_decimals(self):
        area = _quiet(Triangle(2, 3, 4).get_area)
        self.assertEqual(area, round(area, 4))
        self.assertEqual(len(str(area).split(".")[1]), 4)

    def test_invalid_triangle_has_no_area(self):
        for sides in [(1, 2, 3), (0, 4, 5), (-1, 4, 5),
                      ("3", 4, 5), (True, 4, 5)]:
            with self.subTest(sides=sides):
                self.assertIsNone(_quiet(Triangle(*sides).get_area))

    def test_area_matches_heron_for_random_valid_triangles(self):
        import math
        for a, b, c in [(4, 5, 6), (7, 8, 9), (2.5, 3.5, 4.5), (10, 10, 2)]:
            with self.subTest(sides=(a, b, c)):
                s = (a + b + c) / 2.0
                expected = round(
                    math.sqrt(s * (s - a) * (s - b) * (s - c)), 4)
                self.assertEqual(_quiet(Triangle(a, b, c).get_area),
                                 expected)


if __name__ == "__main__":
    unittest.main()
