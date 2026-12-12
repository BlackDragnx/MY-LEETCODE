class Solution:
    def reverse(self, x: int) -> int:
        MIN = -(2 ** 31)
        MAX = (2 ** 31) - 1

        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x > 0:
            digit = x % 10
            x //= 10

            limit = MAX if sign == 1 else -MIN

            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

        return sign * rev