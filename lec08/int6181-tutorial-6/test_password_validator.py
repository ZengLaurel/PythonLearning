"""
Unit tests for Task 1: Password Validator

Specification (README.md, Task 1):
    validate_password(password) must return True only when ALL of the
    following hold, otherwise it must return False:

      1. The input is a str.
      2. The length is between 8 and 20 characters (inclusive).
      3. The password contains no whitespace (spaces, tabs, or newlines).
      4. The password contains at least one uppercase letter (A-Z), one
         lowercase letter (a-z), one digit (0-9) and one special character
         (any non-alphanumeric character).

The function signals failure by returning False (and printing a reason), it
never raises. Tests assert the return value and keep printed diagnostics
visible in the test output.

Running the tests:
    python -m unittest test_password_validator.py -v
"""

import unittest

from password_validator import validate_password


class TestPasswordValidator(unittest.TestCase):
    """Unit tests for validate_password."""

    @staticmethod
    def _validate(password):
        """Call validate_password and display its printed diagnostics."""
        return validate_password(password)

    def assertValid(self, password):
        self.assertIs(
            self._validate(password), True,
            msg=f"expected {password!r} to be valid",
        )

    def assertInvalid(self, password):
        self.assertIs(
            self._validate(password), False,
            msg=f"expected {password!r} to be invalid",
        )

    # ------------------------------------------------------------------
    # 1. Happy path
    # ------------------------------------------------------------------
    def test_valid_passwords(self):
        """Every rule is satisfied -> True."""
        valid = [
            "Abcdef1!",                        # exactly 8 characters
            "Abcdefg1!",                       # 9 characters
            "Aa1!" + "x" * 16,                 # exactly 20 characters
            "!Abcdefg1",                       # special char at the start
            "Abcdefg1_",                       # '_' counts as special
            "Aa1@" + "z" * 16,                 # '@' is special, 20 chars
            "A" * 5 + "b" * 5 + "1" * 5 + "!" * 5,   # 20 chars, mixed
        ]
        for password in valid:
            with self.subTest(password=password, length=len(password)):
                self.assertValid(password)

    # ------------------------------------------------------------------
    # 2. Non-string input
    # ------------------------------------------------------------------
    def test_non_string_input_returns_false(self):
        """Anything that is not a str must be rejected without raising."""
        for value in (12345678, 3.14, None, True, False,
                      ["Abcdef1!"], ("Abcdef1!",), b"Abcdef1!", {"a": 1}):
            with self.subTest(value=value):
                self.assertInvalid(value)

    # ------------------------------------------------------------------
    # 3. Length boundaries (8 and 20 valid, 7 and 21 invalid)
    # ------------------------------------------------------------------
    def test_length_boundaries(self):
        self.assertValid("Aa1!" + "x" * 4)       # 8  -> valid
        self.assertValid("Aa1!" + "x" * 16)      # 20 -> valid
        self.assertInvalid("Aa1!" + "x" * 3)     # 7  -> too short
        self.assertInvalid("Aa1!" + "x" * 17)    # 21 -> too long

    # ------------------------------------------------------------------
    # 4. Whitespace is forbidden anywhere
    # ------------------------------------------------------------------
    def test_whitespace_is_rejected(self):
        cases = [
            "Abcdef1! ",        # trailing space
            " Abcdef1!",        # leading space
            "Abc def1!",        # space in the middle
            "Abcdef1!\t",       # tab
            "Abcdef1!\n",       # newline
            "Abcde\r\n1!",      # CRLF
        ]
        for password in cases:
            with self.subTest(password=repr(password)):
                self.assertInvalid(password)

    # ------------------------------------------------------------------
    # 5. Each mandatory character class must be present
    # ------------------------------------------------------------------
    def test_missing_required_character_class(self):
        self.assertInvalid("abcdefg1!")    # no uppercase
        self.assertInvalid("ABCDEFG1!")    # no lowercase
        self.assertInvalid("Abcdefgh!")    # no digit
        self.assertInvalid("Abcdefg1")     # no special character

    # ------------------------------------------------------------------
    # 6. Passwords made of a single character class
    # ------------------------------------------------------------------
    def test_single_character_class_is_invalid(self):
        for password in ("11111111", "aaaaaaaa", "AAAAAAAA", "!!!!!!!!"):
            with self.subTest(password=password):
                self.assertInvalid(password)

    # ------------------------------------------------------------------
    # 7. Special characters may appear anywhere, not only at the end
    # ------------------------------------------------------------------
    def test_special_character_position_does_not_matter(self):
        self.assertValid("!Abcdefg1")
        self.assertValid("Ab!cdefg1")
        self.assertValid("Abcdefg1!")

    # ------------------------------------------------------------------
    # 8. Specification says A-Z, a-z and 0-9, i.e. ASCII only
    # ------------------------------------------------------------------
    def test_non_ascii_letters_and_digits_do_not_count(self):
        cases = [
            "Ａbcdefg1!",                                        # fullwidth 'A'
            "Abcdefg١!",                                        # Arabic-Indic digit
            "Abcdefg²!",                                        # superscript two
            "ΑΒΓΔΕΦΓ" + "1!",     # Greek uppercase
            "абвгдеж" + "1!",     # Cyrillic lowercase
        ]
        for password in cases:
            with self.subTest(password=repr(password)):
                self.assertInvalid(password)

    # ------------------------------------------------------------------
    # 9. The function must never raise
    # ------------------------------------------------------------------
    def test_never_raises(self):
        for value in (None, "", "x", 0, [], object()):
            with self.subTest(value=value):
                try:
                    self._validate(value)
                except Exception as exc:                        # noqa: BLE001
                    self.fail(f"validate_password({value!r}) raised {exc!r}")


if __name__ == "__main__":
    unittest.main()
