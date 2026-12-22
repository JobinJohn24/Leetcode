"""LeetCode 17: Letter Combinations of a Phone Number.

Overview: Return every letter string represented by digits 2 through 9. An
empty input produces an empty list.
Approach: Backtracking tries each letter for the current digit and undoes the
choice so the next letter can be tried.
Implementation: path stores the partial answer; recursion advances one digit
at a time until a complete combination is formed.
"""

from typing import Dict, List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        digit_to_letters: Dict[str, str] = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        combinations: List[str] = []
        path: List[str] = []

        def backtrack(index: int) -> None:
            if index == len(digits):
                combinations.append("".join(path))
                return

            letters = digit_to_letters[digits[index]]
            for letter in letters:
                path.append(letter)
                backtrack(index + 1)
                path.pop()  # Undo this choice before trying another letter.

        backtrack(0)
        return combinations