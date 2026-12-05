class Solution:
    def resultingString(self, s: str) -> str:
        sta=[]

        for i in range(len(s)):
            if sta and (abs(ord(sta[-1])-ord(s[i]))==1 or abs(ord(sta[-1])-ord(s[i])) == 25):
                sta.pop()
            else:
                sta.append(s[i])

        return ''.join(sta)