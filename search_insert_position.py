"""
Leetcode 35. Search Insert Position

Rules:
- Given a sorted array of ints with a target.
- Returns the index of IF target isn't found.
- IF NOT, return the index where it'd be inserted in order.

Constraints: 
- 1 <= nums.length <= 10^4
- 10^4 <= nums[i] <= 10^4
"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        