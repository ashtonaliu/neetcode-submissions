# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        slow = head
        fast = slow
        while fast.next is not None:
            fast = fast.next
            if fast.next is not None:
                fast = fast.next
            slow = slow.next
        second = slow.next
        prev = slow.next = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        cur1 = head
        cur2 = prev
        while cur2:
            nxt1 = cur1.next
            nxt2 = cur2.next
            cur1.next = cur2
            cur2.next = nxt1
            cur1 = nxt1
            cur2 = nxt2

