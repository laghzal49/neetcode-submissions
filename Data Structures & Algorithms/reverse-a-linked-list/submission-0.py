# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c = head
        arr = []
        while c:
            arr.append(c.val)
            c = c.next
        b = head

        m = b
        i = len(arr) -1
        while i + 1:
            b.val = arr[i]
            print(arr[i])
            b = b.next
            i -= 1
        return m