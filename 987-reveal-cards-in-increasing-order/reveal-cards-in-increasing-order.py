from collections import deque
class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        n=len(deck)
        deck.sort()

        que=deque(range(n))
        ans=[0]*n
        
        for card in deck:
            i=que.popleft()
            ans[i]=card
            if que:
                que.append(que.popleft())
        
        return ans