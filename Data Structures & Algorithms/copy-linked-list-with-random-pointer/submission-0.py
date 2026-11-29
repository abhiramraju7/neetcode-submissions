"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return
        old_to_new_hm = {None:None}
        curr = head

        while curr is not None:
            old_to_new_hm[curr] = Node(curr.val)
            curr = curr.next

        # copy = old_to_new_hm[curr]
        curr = head
        copy = old_to_new_hm[curr]
        while curr is not None:
            copy = old_to_new_hm[curr]
            copy.next = old_to_new_hm[curr.next]
            copy.random = old_to_new_hm[curr.random]
            curr = curr.next
            # copy = copy.next


        # copy = Node(curr.val, curr.random)

        # while (curr.next is not None):
        #     # copy = Node(curr.val, curr.random)
        #     curr = curr.next
        #     copy.next = Node(curr.val, curr.random)
        #     print(copy.val)
        #     copy = copy.next
        
        return old_to_new_hm[head]


        