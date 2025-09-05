class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x = x * sign
        revInt = int(str(x)[::-1])
        revInt = revInt * sign
        if not (-2**31) < revInt < ((2**31)-1):
            return 0
        return revInt
b = Solution()
print(b.reverse(-123))# -321