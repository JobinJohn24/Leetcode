"""LeetCode 141: Linked List Cycle.

Overview: Return True if following next pointers revisits a node; otherwise,
the list eventually reaches None and the result is False.
Approach: Floyd's two-pointer algorithm moves one pointer one node and the
other two nodes at a time. They meet if a cycle exists.
Implementation: The ListNode class supports local runs; LeetCode provides the
same node structure in its test harness.
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True

        return False