class Solution:
    def romanToInt(self, s: str) -> int:
        res=0
        roman={'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
        for i in range(len(s)-1):
                    res+=roman[s[i]] if roman[s[i]]>=roman[s[i+1]] else -roman[s[i]]
        return res+roman[s[len(s)-1]]