"""LeetCode: Remove Duplicates from Sorted Array."""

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