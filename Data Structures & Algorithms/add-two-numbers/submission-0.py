# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1.val == 0:
            return l2
        if l2.val ==0:
            return l1
        carry = 0
        res = ListNode()
        ptr = res
        while l1 or l2 or carry > 0:
            val1 = 0 + carry
            val2 = 0
            if l1:
                val1 += l1.val
            if l2:
                val2 = l2.val
            resval = val1 + val2
            nextNode = ListNode(resval % 10)
            carry = resval // 10
            ptr.next = nextNode
            if l1:
                l1 = l1.next 
            if l2:
                l2 = l2.next 
            ptr = ptr.next
        return res.next
            

