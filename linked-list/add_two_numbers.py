"""LeetCode 2: Add Two Numbers.

Overview: Add two non-negative integers stored in reverse digit order in
linked lists. Return their sum in the same format.
Approach: Add one pair of digits at a time, carrying any tens to the next
position, just like grade-school addition.
Implementation: Continue while either list has digits or a carry remains.
Create one output node for each calculated digit.
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self,
        l1: Optional[ListNode],
        l2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        carry = 0

        while l1 is not None or l2 is not None or carry:
            total = carry

            if l1 is not None:
                total += l1.val
                l1 = l1.next
            if l2 is not None:
                total += l2.val
                l2 = l2.next

            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next

        return dummy.next