class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return n
        
        dp = [1,1]
        for step in range(2, n+1):
            dp.append(dp[step-1] + dp[step-2])
        
        return dp[n]