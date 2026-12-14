# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


def print_ll(head):
    vals = []
    while head:
        vals.append(str(head.val))
        head = head.next
    print(" -> ".join(vals) if vals else "Empty")

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow = fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        print_ll(slow) 

        cur = slow.next
        slow.next = None
        prev = None
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        print_ll(prev) 
        print_ll(head) 

        cur = head
        dummyHead = ListNode()
        res = dummyHead
        while prev or cur:
            if cur:
                res.next = cur
                res = cur 
                cur = cur.next
            if prev:
                res.next = prev
                res = prev 
                prev = prev.next
        return res.next