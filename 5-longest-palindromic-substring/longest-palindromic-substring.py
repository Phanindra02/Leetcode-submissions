class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) < 2:
            return s
        a=m=i=0
        while i<len(s):
            l=r=i
            while r<len(s)-1 and s[r]==s[r+1]:
                r+=1
            i=r+1
            while r<len(s)-1 and l>0 and s[r+1]==s[l-1]:
                l-=1
                r+=1
            if m<r-l+1:
                a=l
                m=r-l+1
        return s[a:a+m]