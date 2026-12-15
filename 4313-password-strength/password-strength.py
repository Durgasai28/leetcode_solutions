class Solution:
    def passwordStrength(self, password: str) -> int:
        ans=0
        seen=set()

        for ch in password:
            if ch not in seen:
                if ch>='A' and ch<='Z':
                    ans+=2
                elif ch>='a' and ch<='z':
                    ans+=1
                elif ch>='0' and ch<='9':
                    ans+=3
                else:
                    ans+=5
                seen.add(ch)
        return ans