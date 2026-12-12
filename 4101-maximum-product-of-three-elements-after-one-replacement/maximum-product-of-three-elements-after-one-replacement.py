class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(reverse=True,key=abs)
        cou=0
        curr=1
        i=0

        while cou!=2 and i<len(nums):
            if abs(curr*nums[i])>=curr:
                curr*=nums[i]
                cou+=1
            i+=1
        if cou!=2:
            return 0
        else:
            return abs(curr)*100000
