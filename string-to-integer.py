class Solution:
    def myAtoi(self, s):
        s = s.lstrip()
        if not s: return 0
        sign = 1
        if s[0] in ['-', '+']:
            if s[0] == '-': sign = -1
            s = s[1:]

        number = ""
        for ch in s:
            if ch.isdigit(): number += ch
            else: break
        if not number: return 0
        num = sign * int(number)

        iMin, iMax = -2**31, 2**31 - 1
        if num < iMin: return iMin
        if num > iMax: return iMax
        return(num)
b = Solution()
b.myAtoi("42") # 42