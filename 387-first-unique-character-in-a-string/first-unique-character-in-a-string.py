from collections import deque, Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans=-1
        que=deque(s)
        freq=Counter(s)

        for i in range(len(s)):
            val=que.popleft()
            if freq[val]==1:
                ans=i
                break

        return ans