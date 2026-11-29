# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        if head.next is None:
            return None

        curr = head

        index_hm = {}
        counter = 0

        while curr:
            index_hm[counter] = curr
            counter+=1
            curr = curr.next

        if counter == n:
            return head.next

        target = index_hm[counter - n]

        curr = head
        while curr.next and curr.next!=target:
            curr = curr.next
        
        if curr.next.next:
            curr.next=curr.next.next
        else:
            curr.next = None

        return head
        

        