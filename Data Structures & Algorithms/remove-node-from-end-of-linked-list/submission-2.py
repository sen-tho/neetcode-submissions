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
        cur = head
        length = 0
        
        while cur:
            cur = cur.next
            length += 1

        print(f"{length} length")

        removeIndex = length - n 
        if removeIndex == 0:
            return head.next
        
        cur = head
        for i in range(length - 1):
            if i + 1 == removeIndex:
                cur.next = cur.next.next
                break
            cur = cur.next
        return head

        # cur = head
        # while cur:
        #     if counter == ( length - n):
        #         cur.next = cur.next.next
        #         break
        #     cur = cur.next
        #     counter += 1
        return head