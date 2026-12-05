# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast:
            if fast.next:
                fast = fast.next
                if fast.next:
                    fast = fast.next
                else:
                    return False
            else:
                return False
            if fast == slow:
                return True
            slow = slow.next
        return False