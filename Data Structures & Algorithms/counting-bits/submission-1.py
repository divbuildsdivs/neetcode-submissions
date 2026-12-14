class Solution:
    def countBits(self, n: int) -> List[int]:
        dp=[0]* (n+1)
        m = 0
        lastChecker = 0

        for i in range(1, n+1):
            checker = pow(2,m)
            if i == checker:
                m += 1
                dp[i] = 1
                lastchecker = checker
            if i < checker:
                diff = i - lastchecker
                dp[i] = 1 + dp[diff]
            # print(dp)
        return dp
        
        
