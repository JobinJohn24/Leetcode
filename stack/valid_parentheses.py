"""LeetCode 20: Valid Parentheses.

Overview: Check that every opening bracket is closed by the correct type of
bracket and in the correct order.
Approach: A stack stores opening brackets. Each closing bracket must match
the most recent opening bracket.
Implementation: If a close has no matching opener, return False; otherwise,
all openers must be consumed by the end.
"""

from typing import Dict, List


class Solution:
    def isValid(self, s: str) -> bool:
        opening_for: Dict[str, str] = {
            ")": "(",
            "]": "[",
            "}": "{",
        }
        stack: List[str] = []

        for character in s:
            if character in opening_for:
                if not stack or stack.pop() != opening_for[character]:
                    return False
            else:
                stack.append(character)

        return not stack