# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Iterate through linked list keeping track of indexes for each node visited
# Once completed the counter should give us the total length of the list
# Re-iterate through the list and find the index of the element for length + 1 - n 
    # Perform the removal:
        # previous node.next is node.next.next 
    # return head
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = dummy.next

        while n > 0 and right:
            right = right.next
            n -= 1
        
        while right:
            left = left.next
            right = right.next

        left.next = left.next.next
        return dummy.next