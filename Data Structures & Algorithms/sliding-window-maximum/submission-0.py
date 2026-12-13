
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()

        l = 0
        r = 0

        while r < len(nums):

            # Remove smaller elements from the back
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r)

            # Remove elements outside the window
            if l > q[0]:
                q.popleft()

            # Window size is k
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1

            r += 1

        return output
