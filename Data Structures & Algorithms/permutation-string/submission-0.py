class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need={}
        window={}
        for ch in s1:
            need[ch]=1+need.get(ch,0)
        i=0
        for j in range(0,len(s2)):
            ch=s2[j]
            window[ch]=1+window.get(ch,0)

            if j-i+1>len(s1):
                window[s2[i]]-=1
                if window [s2[i]]==0:
                    del window [s2[i]]
                i=i+1
            
            if window==need:
                return True
        
        return False