"""LeetCode 12: Integer to Roman.

Overview: Convert an integer from 1 through 3999 into its Roman numeral.
Approach: Greedily consume the largest Roman value that fits. The value list
includes subtractive forms such as 900 (CM) and 4 (IV).
Implementation: divmod returns how many times each value fits and the
remainder that remains to convert.
"""

from typing import List, Tuple


class Solution:
    def intToRoman(self, num: int) -> str:
        values: List[Tuple[int, str]] = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
        ]
        roman_parts: List[str] = []

        for value, symbol in values:
            count, num = divmod(num, value)
            roman_parts.append(symbol * count)

        return "".join(roman_parts)