"""LeetCode 14: Longest Common Prefix.

Overview: Return the longest starting string shared by every string. Return
an empty string if there is no shared prefix or the input list is empty.
Approach: Compare characters at each position against the first string.
Implementation: Stop at the first mismatch or when any string ends; the part
of the first string before that position is the common prefix.
"""

from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        for index, character in enumerate(strs[0]):
            for word in strs[1:]:
                if index >= len(word) or word[index] != character:
                    return strs[0][:index]

        return strs[0]