# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 0 -> 1 -> 2 -> 3
        # p.   c
        if head is None or head.next is None:
            return head
        prev = head
        curr = head.next
        firstNode = True
        while curr:
            temp = curr.next
            curr.next = prev
            if firstNode:
                prev.next = None
                firstNode = False
            prev = curr
            curr = temp
        return prev
            
            
            
        