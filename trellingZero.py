## factorial----------------------
# factorial 5 = 1 x 2 x 3 x 4 x 5
# factorial 4 = 1 x 2 x 3 x 4
# factorial 2 = 1 x 2
class Solution:
    def trailingZeroes(self, x) -> int:
        sign = -1 if x < 0 else 1
        x = x * sign
        revInt = int(str(x)[::-1])
        revInt = revInt * sign
        if not (-2**31) < revInt < ((2**31)-1):
            return 0
        return revInt
b = Solution()
b.trailingZeroes(100) # 24
