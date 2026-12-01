# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        def reverse(head):
            st = []
            while head:
                st.append(head.val)
                head = head.next
            return st
        s1 = reverse(l1)
        s2 = reverse(l2)
        
        carry = 0
        resstack = []
        while s1 or s2 or carry:
            if s1 and s2:
                curnum = s1.pop()+s2.pop()+carry
            elif s1 and not s2:
                curnum = s1.pop()+carry
            elif s2 and not s1:
                curnum = s2.pop()+carry
            elif not s1 and not s2 and carry:
                curnum = carry

            if curnum>9:
                carry = curnum // 10
                curnum = curnum % 10
            else:
                carry = 0
            resstack.append(curnum)
        
        

        l = res = ListNode()
        while resstack:
            c = resstack.pop()
            res.next = ListNode(c)
            res = res.next
        return l.next
        # def reverselist(head):
        #     r = prev = None
        #     cur = head
        #     while cur:
        #         #print(cur.val, prev.val)
        #         temp = cur.next
        #         cur.next = prev
        #         prev = cur
        #         cur = temp
            
        #     return prev
        # l1 = reverselist(l1)
        # l2 = reverselist(l2)
        
        # carry = 0
        # l = res = ListNode()
        # while l1 and l2:
        #     curnum = l1.val+l2.val+carry
        #     if curnum>9:
        #         carry = curnum // 10
        #         curnum = curnum % 10
        #     else:
        #         carry = 0
        #     res.next = ListNode(curnum)
        #     res = res.next
        #     l2 = l2.next
        #     l1 = l1.next
        # while l1:
        #     curnum = l1.val+carry
        #     if curnum>9:
        #         carry = curnum // 10
        #         curnum = curnum % 10
        #     else:
        #         carry = 0
        #     res.next = ListNode(curnum)
        #     res = res.next
        #     l1 = l1.next
        # while l2:
        #     curnum = l2.val+carry
        #     if curnum>9:
        #         carry = curnum // 10
        #         curnum = curnum % 10
        #     else:
        #         carry = 0
        #     res.next = ListNode(curnum)
        #     res = res.next
        #     l2 = l2.next
        # if carry:
        #     res.next = ListNode(carry)
            
        # return reverselist(l.next)

