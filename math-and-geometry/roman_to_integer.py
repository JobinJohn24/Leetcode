"""LeetCode 13: Roman to Integer.

Overview: Convert a valid Roman numeral to its integer value.
Approach: Normally add each symbol's value. If a smaller value comes before a
larger one, subtract it instead (for example, IV is 5 - 1).
Implementation: Compare each symbol with the next; add the final symbol
because it has no following symbol.
"""

from typing import Dict


class Solution:
    def romanToInt(self, s: str) -> int:
        values: Dict[str, int] = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        total = 0

        for index, symbol in enumerate(s):
            current_value = values[symbol]
            if index + 1 < len(s) and current_value < values[s[index + 1]]:
                total -= current_value
            else:
                total += current_value

        return total