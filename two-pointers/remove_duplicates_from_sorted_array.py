"""LeetCode 26: Remove Duplicates from Sorted Array.

Overview: Remove repeated values from a sorted list in place and return the
number of unique values. The first returned-count positions hold the result.
Approach: A read pointer scans values while a write pointer marks where the
next distinct value belongs.
Implementation: Copy a value forward only when it differs from the last value
written, preserving sorted order and using constant extra space.
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """Remove duplicates in place and return the count of unique values.

        The first returned-count elements of nums contain the unique values
        in their original sorted order. Runs in O(n) time and O(1) space.
        """
        if not nums:
            return 0

        write_index = 1
        for read_index in range(1, len(nums)):
            if nums[read_index] != nums[write_index - 1]:
                nums[write_index] = nums[read_index]
                write_index += 1

        return write_index