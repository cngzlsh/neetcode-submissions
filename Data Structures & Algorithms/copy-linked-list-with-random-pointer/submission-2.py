"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return head
        clone = Node(head.val)
        clonehead = clone
        curr = head
        orig2clone = {head:clone}
        orig2clone[None] = None
        
        # create all clones
        while curr.next:
            newNode = Node(curr.next.val)
            orig2clone[curr.next] = newNode
            clone.next = newNode

            clone = clone.next
            curr = curr.next
        
        clone = clonehead
        while head:
            clone.random = orig2clone[head.random]

            head = head.next
            clone = clone.next
        
        return clonehead
            