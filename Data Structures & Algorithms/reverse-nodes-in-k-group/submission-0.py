class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # Find the kth node after group_prev.
            kth = group_prev

            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next

            group_next = kth.next

            # Reverse the current group.
            previous = group_next
            current = group_prev.next

            while current is not group_next:
                next_node = current.next
                current.next = previous
                previous = current
                current = next_node

            # Connect the previous part to the reversed group.
            old_head = group_prev.next
            group_prev.next = kth

            # The group's original head is now its tail.
            group_prev = old_head