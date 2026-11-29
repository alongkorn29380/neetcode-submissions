# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        
        slow, fast = head, head
        prve = None

        while fast and fast.next:
            fast = fast.next.next
            tmp = slow.next
            slow.next = prve
            prve = slow
            slow = tmp
        
        res = 0
        while slow:
            res = max(res, prve.val + slow.val)
            prve = prve.next
            slow = slow.next
        
        return res