# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        node_set = set()

        while head.next:
            if head.next in node_set:
                return True
            node_set.add(head)
            head = head.next


        return False