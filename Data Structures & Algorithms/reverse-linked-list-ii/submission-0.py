# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # 0 -> 1 -> 2 -> 3 -> 4
        # b.   s.        
        prev = None
        curr = head
        dummy = head
        index = 1
        beforeReversal = None
        while curr:
            temp = curr.next
            if index >= left and index <= right:
                if index == left:
                    beforeReversal = prev
                    startReversal = curr
                curr.next = prev
                if index == right:
                    if dummy == startReversal:
                        dummy = curr
                    startReversal.next = temp
                    if beforeReversal:
                        beforeReversal.next = curr
            prev = curr
            curr = temp
            index += 1
        return dummy
            
                
            
        
        