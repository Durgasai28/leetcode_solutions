from collections import Counter
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        ans=""
        freq=Counter(s)
        heap=[]

        for ch,count in freq.items():
            heapq.heappush(heap, (-count,ch))

        while heap:
            count1=0
            count,ch=(heapq.heappop(heap))
            ans+=ch
            count+=1

            if heap:
                count1,ch1=heapq.heappop(heap)
                ans+=ch1
                count1+=1
            else:
                if count<0:
                    return ""

            if abs(count)>0:
                heapq.heappush(heap,(count,ch))
            if abs(count1)>0:
                heapq.heappush(heap,(count1,ch1))

        return ans if len(ans)==len(s) else ""