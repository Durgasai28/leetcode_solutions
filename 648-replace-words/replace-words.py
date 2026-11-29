class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        freq={}
        temp=sentence.split()
        for word in temp:
            for val in dictionary:
                if word not in freq:
                    if val==word[:len(val)]:
                        freq[word]=val
                    else:
                        freq[word] = word
                else:
                    if val == word[:len(val)] and len(val)<len(freq[word]):
                        freq[word]=val

        print(freq)
        ans=""
        n=len(temp)
        for i,word in enumerate(temp):
            if i<n-1:
                ans+=freq[word]+" "
            else:
                ans+=freq[word]
        
        return ans