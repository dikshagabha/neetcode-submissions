# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortLinkedList(self, head: ListNode) -> ListNode:
        def reverse(head):
            prev = None
            while head:
                nxt = head.next
                head.next = prev
                prev = head
                head = nxt
            return prev

        negative = prevneg = ListNode()
        positive = prevpos = ListNode()
        c = 0
        while head:
            if head.val<0:
                prevneg.next = ListNode(head.val)
                prevneg = prevneg.next
                c+=1
            else:
                prevpos.next = ListNode(head.val)
                prevpos = prevpos.next
            head = head.next
                
      
        if c<1:
            return positive.next

        fr = r = reverse(negative.next)
        while r and r.next:
            r = r.next
        r.next = positive.next
        
        return fr