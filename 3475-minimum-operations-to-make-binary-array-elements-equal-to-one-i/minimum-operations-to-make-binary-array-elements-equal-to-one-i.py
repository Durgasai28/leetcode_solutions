from collections import deque
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        ans=0
        i=0

        while i<len(nums):
            if nums[i] == 0:
                if i+2<len(nums):
                    for j in range(i,i+3):
                        if nums[j]==0:
                            nums[j]=1
                        else:
                            nums[j]=0
                    ans+=1
                else:
                    return -1
            i+=1
        return ans


