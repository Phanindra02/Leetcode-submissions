class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        limit = (1 << 31) if sign < 0 else (1 << 31) - 1
        res = 0

        while x > 0:
            digit = x % 10
            x //= 10

            if res > limit // 10 or (res == limit // 10 and digit > limit % 10):
                return 0

            res = res * 10 + digit

        return res * sign