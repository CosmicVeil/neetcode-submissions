# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        visited = {head: True}

        if head == None or head.next == None:
            return False

        while head.next != None:
            if head.next in visited:
                return True
            head = head.next
            visited[head] = True
        
        return False
        