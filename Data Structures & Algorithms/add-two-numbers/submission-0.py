# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l1Sum = 0
        l2Sum = 0


        # Formula is l1Sum = (l1Sum * 10) + value -> Keep doing this for each value
        cur1 = l1 
        cur2 = l2
        counter = 0
        while cur1 or cur2:
            if cur1:
                l1Sum += cur1.val * (10**counter) 
                cur1 = cur1.next
            
            if cur2:
                l2Sum += cur2.val * (10**counter) 
                cur2 = cur2.next
            counter += 1

        total = str(l1Sum + l2Sum)

        dummy = ListNode()
        cur = dummy
        for i in total[::-1]:
            print(int(i))
            cur.next = ListNode(int(i))
            cur = cur.next
        return dummy.next

