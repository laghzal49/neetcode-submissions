# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None
        t = []
        while list1:
            t.append(list1.val)
            list1 = list1.next
        while list2:
            t.append(list2.val)
            list2 = list2.next
        t.sort()
        print(t)
        g = ListNode()
        c = g
        for i in range(len(t)):
            g.val = t[i]
            print(g.val)
            if i != len(t) - 1:
                g.next = ListNode()
            g = g.next
        return c