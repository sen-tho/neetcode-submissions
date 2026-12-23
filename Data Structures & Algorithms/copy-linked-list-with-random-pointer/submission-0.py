"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

# Deep copy means that no no node should be linked (referenced to any existing nodes of the original linked list)

# To achieve this:
# Iterate through linked list starting from head and following along the next pointers:
    # At each node (beginning with head) we want to have a dummy head that we can start attaching each copy of the node we're at to:
    # - Along with copy of next node (from next pointer)
        # - need to check if not None first
    # - And copy of random next node 
        # need to check if not None first
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToCopy = { None: None }

        cur = head
        while cur:
            oldToCopy[cur] = Node(cur.val)
            cur = cur.next
        
        cur = head
        while cur:
            copy = oldToCopy[cur]
            copy.next = oldToCopy[cur.next]
            copy.random = oldToCopy[cur.random]
            cur = cur.next
        
        return oldToCopy[head]
