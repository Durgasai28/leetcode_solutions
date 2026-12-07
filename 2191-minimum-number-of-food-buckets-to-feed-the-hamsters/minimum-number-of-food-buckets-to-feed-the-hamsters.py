class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        ans=0
        arr=list(hamsters)
        n=len(arr)

        for i in range(n):
            if arr[i]=='H':
                if i+1 < n and arr[i+1]=='d':
                    continue
                elif i-1 >= 0 and arr[i-1] == 'd':
                    continue
                elif i+1<n and arr[i+1]=='.':
                    ans+=1
                    arr[i+1]='d'
                elif i-1>=0 and arr[i-1]=='.':
                    arr[i-1]='d'
                    ans+=1
                else:
                    return -1
        return ans
                    