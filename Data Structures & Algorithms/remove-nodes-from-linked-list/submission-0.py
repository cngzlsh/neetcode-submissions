# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        stack = []
        while curr:
            while stack and stack[-1].val < curr.val:
                stack.pop()
            
            stack.append(curr)
            curr = curr.next
        
        dummy = ListNode(0)
        curr = dummy
        for n in stack:
            curr.next = n
            curr = curr.next
        
        return dummy.next
