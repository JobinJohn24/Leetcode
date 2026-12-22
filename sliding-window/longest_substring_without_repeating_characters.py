"""LeetCode 3: Longest Substring Without Repeating Characters.

Overview: Return the length of the longest contiguous substring with no
repeated characters. The empty string has answer 0.
Approach: Maintain a sliding window of unique characters. Move its left edge
past a repeated character when that character is inside the current window.
Implementation: last_seen stores each character's latest index; right scans
once while left marks the current window's beginning.
"""

from typing import Dict


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: Dict[str, int] = {}
        left = 0
        longest = 0

        for right, character in enumerate(s):
            if character in last_seen and last_seen[character] >= left:
                left = last_seen[character] + 1

            last_seen[character] = right
            current_length = right - left + 1
            longest = max(longest, current_length)

        return longest