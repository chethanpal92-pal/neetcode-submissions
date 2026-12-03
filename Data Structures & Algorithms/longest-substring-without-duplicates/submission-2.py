class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset=set()
        left=0
        right=0
        length=len(s)
        maxp=0
        for res in range(0,length):
            while s[res] in charset:
                charset.remove(s[left])
                left+=1
            charset.add(s[res])
            maxp=max(maxp,res-left+1)
        return maxp
        
        