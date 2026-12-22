"""LeetCode 1: Two Sum.

Overview: Return indices of two different values that add to target.
Approach: Store previously visited values in a dictionary for fast lookup.
Implementation: For each value, check its complement before saving its index
so the same element cannot be used twice.
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """Return indices of two numbers that add up to target.

        Assumes exactly one valid pair exists. Runs in O(n) time and O(n)
        additional space.
        """
        seen = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index

        return []