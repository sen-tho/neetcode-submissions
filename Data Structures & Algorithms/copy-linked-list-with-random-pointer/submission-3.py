
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


# Deep copy means that no no node should be linked (referenced to any existing nodes of the original linked list)

# To achieve this:
# Iterate through linked list starting from head and following along the next pointers:
    # At each node (beginning with head) we want to have a dummy head that we can start attaching each copy of the node we're at to:
    # - Along with copy of next node (from next pointer)
        # - need to check if not None first
    # - And copy of random next node 
        # need to check if not None first
class Solution:
    # def show(self, head):
    #     cur = head
    #     while cur:
    #         rand = cur.random.val if cur.random else None
    #         print(f"val={cur.val}, random={rand}")
    #         cur = cur.next

    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        cur = head

        while cur:
            copy = Node(cur.val)
            copy.next = cur.next
            cur.next = copy
            cur = copy.next

        cur = head
        while cur:
            copy = cur.next
            copy.random = cur.random.next if cur.random else None
            cur = copy.next

        cur = head
        copyHead = cur.next if head else None
        while cur:
            copy = cur.next
            cur.next = copy.next
            if copy.next:
                copy.next = copy.next.next
            cur = cur.next
        return copyHead

        







