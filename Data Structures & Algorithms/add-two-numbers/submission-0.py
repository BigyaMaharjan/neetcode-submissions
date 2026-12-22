# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() # Created dummy in Linked List case for edge case
        cur = dummy
        
        carry = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0 # Get current values
            v2 = l2.val if l2 else 0 # if one list has ended use 0 instead

            # new digit
            val = v1 + v2 + carry
            carry = val // 10 # calculate carry using int division
            val = val % 10 # get actual digit we need to put
            cur.next = ListNode(val)

            # update pointers
            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next