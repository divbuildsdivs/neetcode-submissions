class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [1] * (n + 1)
        print(dp)
        for i in range(2, n + 1):
            dp[i] = dp[i - 2] + dp[i-1]
            print(dp)
        return dp[n]
            
        #   dp [3] --> number of ways we can reach 1 and number of ways we can reach 2 