class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=list(s)
        i=0
        n=len(s)

        while i < n:
            if not self.alphanumeric(s[i]):
                del s[i]
                n-=1
            else:
                i+=1
        
        l=0
        r=n-1;

        while l<r:
            if s[l].lower() != s[r].lower():
                return False
            l+=1
            r-=1

        return True

    def alphanumeric(self,c):
        if(c>='A' and c<='Z') or (c>='a' and c<='z') or (c>='0' and c<='9'):
            return True
        else:
            return False
