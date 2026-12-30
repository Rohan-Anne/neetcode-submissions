# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2
        merged = ListNode(None, None)
        returnHead = merged
        while p1 or p2:
            if not p2:
                merged.next = p1
                p1 = p1.next
                merged = merged.next
            elif not p1:
                merged.next = p2
                p2 = p2.next
                merged = merged.next
            elif p1.val <= p2.val:
                merged.next = p1
                p1 = p1.next
                merged = merged.next
            else:
                merged.next = p2
                p2 = p2.next
                merged = merged.next
        return returnHead.next

                

                



        