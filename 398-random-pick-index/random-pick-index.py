import random
class Solution:
    def __init__(self, nums: List[int]):
        self.nums=nums
        self.freq={}
        for i,val in enumerate(nums):
            if val in self.freq:
                self.freq[val].append(i)
            else:
                self.freq[val]=[i]

    def pick(self, target: int) -> int:
        return random.choice(self.freq[target])


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)