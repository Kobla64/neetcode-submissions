# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        
        h1 = list1
        h2 = list2

        hr = dummy = ListNode()

        while h1 and h2:
            if h2.val < h1.val:
                hr.next = h2
                h2 = h2.next 
            else:
                hr.next = h1
                h1 = h1.next 
            
            
            hr = hr.next 

        hr.next = h1 or h2

        return dummy.next
