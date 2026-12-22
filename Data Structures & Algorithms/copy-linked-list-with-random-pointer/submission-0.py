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
        oldToCopy = { None : None} #initializes original to copy

        cur = head
        while cur:
            copy = Node(cur.val) 
            oldToCopy[cur] = copy # copy every thing to new hash and values
            cur = cur.next
        
        cur = head
        while cur:
            copy = oldToCopy[cur]
            copy.next = oldToCopy[cur.next] # connect next and randoms
            copy.random = oldToCopy[cur.random]
            cur = cur.next
        
        return oldToCopy[head] # return new head not original head