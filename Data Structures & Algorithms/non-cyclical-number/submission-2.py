class Solution:
    def func(self, num) -> int:

        x = 0
        for i in num:
            x += int(i) ** 2

        return x
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            
            n = self.func(str(n))
            if n in seen:
                return False
            seen.add(n)
            
            if n == 1:
                return True

        return True