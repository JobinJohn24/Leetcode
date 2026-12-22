"""LeetCode 21: Merge Two Sorted Lists.

Overview: Merge two ascending linked lists into one ascending list and return
its head. Reuse the existing nodes instead of copying values.
Approach: Repeatedly attach the smaller current node to the merged list.
Implementation: A dummy node simplifies the first attachment; tail tracks
where the next selected node should be linked.
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # One list may still have nodes; they are already sorted.
        tail.next = list1 if list1 is not None else list2
        return dummy.next