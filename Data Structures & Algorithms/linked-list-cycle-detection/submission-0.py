# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# There IS a cycle in the linked list when the tail node connects to the Index-th node 
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()

        cur = head
        count = 0
        while cur:
            if cur in seen:
                return True
            seen.add(cur)
            cur = cur.next
        return False