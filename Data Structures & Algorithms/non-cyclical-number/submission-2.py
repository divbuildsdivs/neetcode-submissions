class Solution:
    def isHappy(self, n: int) -> bool:
        sum = n
        visitedsum = set()
        while n not in visitedsum:
            visitedsum.add(n)
            sum = 0
            while n > 0:
                sum += pow((n % 10), 2)
                n = n//10
            n = sum
            # print(sum)
        return sum == 1
            