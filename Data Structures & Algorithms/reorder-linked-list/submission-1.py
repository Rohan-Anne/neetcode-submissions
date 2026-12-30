# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def reverseList(self, head):
        if head is None:
            return head
        prev = None
        curr = head
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6
        
        # then just merge the 2 lists
        length = 0
        root = head
        while root:
            length += 1
            root = root.next
        # reverse the second half of the list
        split = length // 2
        if length % 2 == 0:
            split -= 1
        index = 0
        first = head
        traversal = head
        while index < split:
            traversal = traversal.next
            index += 1
        second = traversal.next
        traversal.next = None
        second = self.reverseList(second)

        builder = ListNode(None, None)
        while first and second:
            tempFirst = first.next
            tempSecond = second.next
            builder.next = first
            builder.next.next = second
            builder = builder.next.next
            first = tempFirst
            second = tempSecond
        builder.next = first or second
            
        
        
        






        