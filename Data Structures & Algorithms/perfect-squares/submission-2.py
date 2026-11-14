class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float("inf")] * n        
        for rem in range(1, n + 1):           
            i = 1
            while i * i <= rem:
                dp[rem] = min(dp[rem], 1 + dp[rem - i * i])
                i += 1
        return dp[n]