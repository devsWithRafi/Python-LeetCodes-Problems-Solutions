class Solution:
    def romanToInt(self, s):
        romanCh = { "M":1000, "D":500, "C":100, "L":50, "X":10, "V":5, "I":1 }
        romanInt = 0
        for i in range(len(s)):
            if (i+1) < len(s) and romanCh[s[i]] < romanCh[s[i+1]]:
                romanInt -= romanCh[s[i]]
            else:
                romanInt += romanCh[s[i]]
        return romanInt
b=Solution()
print(b.romanToInt("MCMXCIV"))# 1994