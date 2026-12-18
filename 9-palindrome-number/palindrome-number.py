class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        dum=x
        y=0
        while dum:
            y=y*10+dum%10
            dum//=10
        return x==y