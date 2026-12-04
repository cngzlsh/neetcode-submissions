# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        res = ListNode(0)
        curr = res

        while head:
            if head.val == 0:
                head = head.next
                prev = curr
                curr.next = ListNode(0)
                curr = curr.next
            else:
                curr.val += head.val
                head = head.next
        
        prev.next = None
        return res.next
        
            
                



        