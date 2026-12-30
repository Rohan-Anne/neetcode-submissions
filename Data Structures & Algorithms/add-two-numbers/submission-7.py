# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        returnHead = ListNode(None, None)
        builder = returnHead
        carry = False
        while l1 or l2:
            first = 0
            second = 0
            if l1:
                first = l1.val
                l1 = l1.next
            if l2:
                second = l2.val
                l2 = l2.next
            sumValue = first + second
            if carry:
                sumValue += 1
                carry = False
            if sumValue >= 10:
                carry = True
                sumValue -= 10
            builder.next = ListNode(sumValue, None)
            builder = builder.next
        if carry:
            builder.next = ListNode(1, None)
        return returnHead.next
        
        
            
            
             
            
        