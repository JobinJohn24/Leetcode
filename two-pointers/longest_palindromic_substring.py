"""LeetCode 5: Longest Palindromic Substring.

Overview: Return the longest contiguous substring that reads the same forward
and backward. Return an empty string when the input is empty.
Approach: Expand outward from every character and every gap between characters.
Implementation: Compare the outer characters and remember the best start and
length found so far.
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        best_start = 0
        best_length = 1

        def expand_around_center(left: int, right: int) -> None:
            nonlocal best_start, best_length

            while left >= 0 and right < len(s) and s[left] == s[right]:
                current_length = right - left + 1
                if current_length > best_length:
                    best_start = left
                    best_length = current_length
                left -= 1
                right += 1

        for center in range(len(s)):
            expand_around_center(center, center)      # Odd-length center.
            expand_around_center(center, center + 1)  # Even-length center.

        return s[best_start:best_start + best_length]