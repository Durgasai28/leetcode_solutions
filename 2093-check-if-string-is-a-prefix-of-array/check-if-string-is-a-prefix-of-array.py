class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ans=False
        pre_str=""

        for ch in words:
            pre_str+=ch
            if pre_str == s:
                ans=True
                break

        return ans