# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        #[1, 2, 3]
        # slow=1, fast = 1
        # slow = 2, fast = 3
        # exit, return slow
        #[1, 2, 3, 4]
        # slow=1, fast = 1
        # slow = 2, fast = 3
        # slow = 3, fast = None
        # exit, return slow
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow