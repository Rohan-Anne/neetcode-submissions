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
        while p1 and p2:
            if p1.val <= p2.val:
                merged.next = p1
                p1 = p1.next
            else:
                merged.next = p2
                p2 = p2.next
            merged = merged.next
        merged.next = p1 or p2
        return returnHead.next

                

                



        