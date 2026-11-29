# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        values = []
        curr = head

        while curr:
            values.append(curr.val)
            curr = curr.next

        reordered = []
        l = 0
        r = len(values)-1

        while l <= r:
            reordered.append(values[l])
            l += 1

            if l <= r:
                reordered.append(values[r])
                r -= 1
        
        curr = head

        for value in reordered:
            curr.val = value
            curr = curr.next

         


        



        

        