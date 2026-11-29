class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        freq={}
        for i in range(len(s)):
            freq[s[i]]=i
        print(freq)
        ans=[]
        temp=0
        last=-1
        for i in range(len(s)):
            last=max(last,freq[s[i]])
            if i!=last:
                temp+=1
            else:
                ans.append(temp+1)
                last=freq[s[i]]
                temp=0

        return ans