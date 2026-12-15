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
        dummyNode = ListNode(0, head)
        length = 0 

        cur = dummyNode.next
        while cur: 
            length += 1
            cur = cur.next
        
        prev = dummyNode
        for _ in range(length - n):
            prev = prev.next 

        prev.next = prev.next.next
        return dummyNode.next

        # cur = head
        # while cur:
        #     if counter == ( length - n):
        #         cur.next = cur.next.next
        #         break
        #     cur = cur.next
        #     counter += 1
        # return head