"""
Index of First Occurrence in a String

Rules:
- Given two strings `needle` and `haystack`
- Return the index of the first occurence of `needle` in `haystack`, or -1 if `needle` is not part of `haystack`.

Constraints:
- 1 <= haystack.length, needle.length <= 10^4
- `haystack` and `needle` consist of only lowercase English characters.
"""

class Solution: 
    def strStr(self, haystack: str, needle: str) -> int:
        """Return the index of the first occurrence of needle in haystack."""
        if not needle:
            return 0

        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i + len(needle)] == needle:
                return i

        return -1