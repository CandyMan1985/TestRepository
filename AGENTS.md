# Project instructions

## Overview
This project implements ISIN (International Securities Identification Number) validation using the Luhn algorithm. The `isin_check.py` module validates ISINs according to international financial standards.

## Code structure and conventions

* The core validation function is `isin_is_valid(isin: str) -> bool` in `isin_check.py`.
* All ISIN strings must be exactly 12 characters: 2 alphabetic country codes, 9 alphanumeric identifier digits, and 1 numeric check digit.
* String input is normalized with `.strip().upper()` before validation.
* Implementation uses the Luhn algorithm variant for securities:
  - Convert letters to digits using base-36: A=10, B=11, ..., Z=35
  - Double every second digit from the right
  - Subtract 9 from doubled digits if they exceed 9
  - Sum all digits; valid if total modulo 10 equals 0

## Development practices

* Always handle input normalization (strip whitespace, uppercase conversion) before validation logic.
* Use type hints for function parameters and return types.
* Keep validation logic clear and maintainable—comments should explain non-obvious algorithm steps.
* When adding tests or examples, include valid ISINs (like `US0378331005`, `LU2128008567`) and invalid cases (malformed strings, wrong check digits).
* Run the module directly with `python isin_check.py` to validate test cases.

## Testing

* Execute the module's main block to verify sample ISINs: `python isin_check.py`
* Add unit tests in a `tests/` directory if creating a formal test suite.
* Test both valid and invalid cases: correct format with valid check digits, malformed input, wrong check digit, edge cases (empty string, special characters).

## Common ISIN patterns

Valid examples by region:
- US: `US` prefix (e.g., `US0378331005`)
- Luxembourg: `LU` prefix (e.g., `LU2128008567`)
- Germany: `DE` prefix
- France: `FR` prefix

Refer to this list when adding examples or test data.
