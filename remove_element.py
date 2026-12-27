"""
Leetcode 27: Remove Element.

Input:  Input:  Integer array nums and an integer val.
Output: Number of elements in nums which are not equal to val.

Constraints:

0 <= nums.length <= 100
0 <= nums[i] <= 50
0 <= val <= 100

- change array `nums` in place aren't equal to `val`
- return the number of elements in `nums` which are not equal to `val`
Approach: Use two pointers to overwrite elements equal to `val` with elements
not equal to `val`. The first pointer scans the array while the second pointer
marks where the next non-val element belongs.
"""

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        """Remove all instances of val in nums in place and return the new length.

        The first returned-length elements of nums contain the elements which
        are not equal to val."""
        write_index = 0
        for read_index in range(len(nums)):
            if nums[read_index] != val:
                nums[write_index] = nums[read_index]
                write_index += 1

        return write_index