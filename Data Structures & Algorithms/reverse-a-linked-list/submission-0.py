# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        previous = None
        current = head

        while current:
            next_node = current.next  # Save the next node
            current.next = previous   # Reverse the pointer
            previous = current        # Move previous forward
            current = next_node       # Move current forward

        return previous


        
        