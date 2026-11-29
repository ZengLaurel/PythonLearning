"""
Unit tests for Task 3: Parking Fee Calculator

Specification (README.md, Task 3):
    1. Hours must be a positive number (int or float, not bool).
       Invalid input returns None.
    2. The first hour is free.
    3. Each additional hour (including partial hours) is charged at
       $10.00/hr, with partial hours rounded up.
    4. Fee for any 24-hour period is capped at $80.00.
    5. For parking longer than 24 hours: charge the daily cap for each full
       day, plus the fee for the remaining hours.
    6. Return the fee rounded to 2 decimal places.

Fee examples from the README: 1 -> 0.00, 1.5 -> 10.00, 2 -> 10.00,
9 -> 80.00, 26 -> 90.00.

Running the tests:
    python -m unittest test_parking_fee.py -v
"""

import unittest

from parking_fee import ParkingFeeCalculator


class TestParkingFeeCalculator(unittest.TestCase):

    def setUp(self):
        """Set up the object under test before each test method."""
        self.calculator = ParkingFeeCalculator()

    @staticmethod
    def _fee(calculator, hours):
        return calculator.calculate_fee(hours)

    def assertFee(self, hours, expected):
        self.assertEqual(
            self._fee(self.calculator, hours), expected,
            msg=f"fee for {hours!r} hours",
        )

    def assertNoFee(self, hours):
        self.assertIsNone(
            self._fee(self.calculator, hours),
            msg=f"{hours!r} hours should be rejected",
        )

    # ------------------------------------------------------------------
    # 1. README examples
    # ------------------------------------------------------------------
    def test_readme_examples(self):
        self.assertFee(1, 0.0)
        self.assertFee(1.5, 10.0)
        self.assertFee(2, 10.0)
        self.assertFee(9, 80.0)
        self.assertFee(26, 90.0)

    # ------------------------------------------------------------------
    # 2. Invalid input returns None
    # ------------------------------------------------------------------
    def test_invalid_hours_return_none(self):
        for hours in (0, 0.0, -1, -0.5, True, False, "5", None, [1], {}):
            with self.subTest(hours=hours):
                self.assertNoFee(hours)

    def test_invalid_input_does_not_raise(self):
        for hours in (None, "abc", [], object()):
            with self.subTest(hours=hours):
                try:
                    self._fee(self.calculator, hours)
                except Exception as exc:                        # noqa: BLE001
                    self.fail(f"calculate_fee({hours!r}) raised {exc!r}")

    # ------------------------------------------------------------------
    # 3. The first hour is free
    # ------------------------------------------------------------------
    def test_first_hour_is_free(self):
        self.assertFee(0.1, 0.0)
        self.assertFee(0.5, 0.0)
        self.assertFee(1, 0.0)
        self.assertFee(1.0, 0.0)

    # ------------------------------------------------------------------
    # 4. Additional hours, partial hours rounded up
    # ------------------------------------------------------------------
    def test_partial_hours_are_rounded_up(self):
        self.assertFee(1.01, 10.0)      # ceil(0.01) = 1 hour
        self.assertFee(1.5, 10.0)       # ceil(0.5)  = 1 hour
        self.assertFee(2.0, 10.0)       # ceil(1.0)  = 1 hour
        self.assertFee(2.1, 20.0)       # ceil(1.1)  = 2 hours
        self.assertFee(3.9, 30.0)       # ceil(2.9)  = 3 hours
        self.assertFee(4.0, 30.0)       # ceil(3.0)  = 3 hours

    def test_hourly_rate(self):
        for extra_hours in range(1, 8):
            hours = 1 + extra_hours
            with self.subTest(hours=hours):
                self.assertFee(hours, float(extra_hours * 10))

    # ------------------------------------------------------------------
    # 5. Daily cap of $80 per 24-hour period
    # ------------------------------------------------------------------
    def test_daily_cap(self):
        # 8 paid hours x $10 = $80, the ninth paid hour would exceed the cap.
        self.assertFee(9, 80.0)
        self.assertFee(12, 80.0)
        self.assertFee(20, 80.0)
        self.assertFee(23.5, 80.0)
        self.assertFee(24, 80.0)

    def test_cap_is_not_exceeded_within_a_day(self):
        for hours in (8.5, 9, 15, 23.99, 24):
            with self.subTest(hours=hours):
                self.assertLessEqual(self._fee(self.calculator, hours), 80.0)

    # ------------------------------------------------------------------
    # 6. Parking longer than 24 hours
    # ------------------------------------------------------------------
    def test_multi_day_parking(self):
        self.assertFee(25, 80.0)        # 1 day + 1 hour remaining (free)
        self.assertFee(26, 90.0)        # 1 day + 2 hours remaining
        self.assertFee(48, 160.0)       # 2 full days
        self.assertFee(49, 160.0)       # 2 days + 1 hour
        self.assertFee(72.5, 240.0)     # 3 days + 0.5 hour
        self.assertFee(24 * 4, 320.0)   # 4 full days

    def test_full_days_use_the_daily_cap(self):
        calculator = self.calculator
        for days in range(1, 5):
            with self.subTest(days=days):
                self.assertFee(days * 24, days * calculator.DAILY_MAX)

    def test_partial_remainder_is_charged_on_top_of_full_days(self):
        self.assertFee(24 + 9, 160.0)      # 80 for the full day + capped remainder
        self.assertFee(50, 170.0)          # 2 days (160) + 2 h remainder (10)
        self.assertFee(48 + 3.5, 190.0)    # 2 days (160) + ceil(2.5) * 10

    # ------------------------------------------------------------------
    # 7. Return value contract
    # ------------------------------------------------------------------
    def test_result_is_rounded_to_two_decimals(self):
        for hours in (1.5, 2.1, 9, 26, 49):
            with self.subTest(hours=hours):
                fee = self._fee(self.calculator, hours)
                self.assertEqual(fee, round(fee, 2))

    def test_result_is_float(self):
        self.assertIsInstance(self._fee(self.calculator, 2), float)
        self.assertIsInstance(self._fee(self.calculator, 26), float)

    def test_rates_are_class_constants(self):
        self.assertEqual(ParkingFeeCalculator.HOURLY_RATE, 10.0)
        self.assertEqual(ParkingFeeCalculator.DAILY_MAX, 80.0)


if __name__ == "__main__":
    unittest.main()
