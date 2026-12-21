from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        q = deque() 
        result = []
        for r in range(len(nums)):
            l = r - k + 1
            if q and q[0] < l:
                q.popleft()
            while q and nums[q[-1]] <= nums[r]:
                q.pop()

            q.append(r)
            if r >= k - 1:
                result.append(nums[q[0]])

        return result
        