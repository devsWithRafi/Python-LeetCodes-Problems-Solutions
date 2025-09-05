class Solution:
    def isValid(self, s):
        stake = []
        for i in range(len(s)):
            if s[i] == '(' or s[i] == '{' or s[i] == '[':
                stake.append(s[i])
            else:
                if not stake: return False
                lfSide = stake.pop()
                if s[i] == ')' and lfSide != '(': return False
                if s[i] == '}' and lfSide != '{': return False
                if s[i] == ']' and lfSide != '[': return False
        return len(stake) == 0

b = Solution()
print(b.isValid("[(){}]")) # True