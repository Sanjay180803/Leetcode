class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        dic={}
        longest=0
        for r in range(len(s)):
            dic[s[r]]=1+dic.get(s[r],0)
            while r-l+1 - max(dic.values())>k:
                dic[s[l]]=dic[s[l]]-1
                l=l+1
            longest=max(longest,r-l+1)
        return longest