"""LeetCode 9: Palindrome Number.

Overview: Return True if an integer reads the same forward and backward.
Negative numbers and numbers ending in zero (except zero itself) are false.
Approach: Reverse only the second half of the digits, without converting to a
string. For odd lengths, ignore the middle digit when comparing halves.
Implementation: Stop when the reversed half is at least as long as the rest.
"""


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x != 0 and x % 10 == 0):
            return False

        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10

        return x == reversed_half or x == reversed_half // 10