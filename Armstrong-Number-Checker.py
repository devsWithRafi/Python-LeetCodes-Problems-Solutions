class Solution1:
    def isArmstrong(self, n: int) -> bool:
        # Write your solution here
        power = len(str(n))
        result = 0
        for i in range(power):
          result += int(str(n)[i]) ** power
        return result == n
    
### Optimized way
class Solution2:
    def isArmstrong(self, n: int) -> bool:
        # Write your solution here
        digit = str(n)
        return n == sum(int(d)**len(digit) for d in digit)

### Call    
sol1 = Solution1()
print(sol1.isArmstrong(153))   # Expected: True
print(sol1.isArmstrong(9474))  # Expected: True
print(sol1.isArmstrong(123))   # Expected: False
print(sol1.isArmstrong(0))     # Expected: True

print('='*5)

sol2 = Solution2()
print(sol2.isArmstrong(153))   # Expected: True
print(sol2.isArmstrong(9474))  # Expected: True
print(sol2.isArmstrong(123))   # Expected: False
print(sol2.isArmstrong(0))     # Expected: True