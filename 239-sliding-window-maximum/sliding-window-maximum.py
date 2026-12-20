from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q=deque()
        ans=[]
        left=0

        for right in range(len(nums)):
            while q and nums[q[-1]]<nums[right]:
                q.pop()
            q.append(right)

            if right-left+1 == k:
                ans.append(nums[q[0]])

                if q and q[0]==left:
                    q.popleft()
                left+=1
        return ans