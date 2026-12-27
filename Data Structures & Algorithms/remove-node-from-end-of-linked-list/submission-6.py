# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        while n:
            curr = curr.next
            n -=1

        if not curr:          # removing the head
            return head.next
        
        start = head

        while curr.next:
            curr = curr.next
            start = start.next
        
        start.next = start.next.next
        return head
