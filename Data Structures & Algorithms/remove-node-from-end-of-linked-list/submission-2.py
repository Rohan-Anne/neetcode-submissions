# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        first = head
        prev = ListNode(None, first)
        second = head
        returnHead = head
        while n > 0:
            second = second.next
            n -= 1
        while second:
            prev = first
            first = first.next
            second = second.next
        
        if first == returnHead:
            returnHead = returnHead.next
        prev.next = first.next
        return returnHead

        
    
        
        


        