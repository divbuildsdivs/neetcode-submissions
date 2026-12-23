class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        elif n == 1:
            return x
        elif n < 0:
            m = -1 * n
            return 1 / self.myPow(x, m)
        else:
            half = self.myPow(x, n//2)
            if n%2 == 0:
                return  half * half
            else:
                m = n-1
                return x * half * half