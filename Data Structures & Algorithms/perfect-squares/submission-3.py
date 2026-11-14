class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float("inf")] * n        
        for rem in range(1, n + 1):           
            i = 1
            while i * i <= rem:
                dp[rem] = min(dp[rem], 1 + dp[rem - i * i])
                i += 1
        return dp[n]

        # dp[0, ...., inf], n = 13
        # rem == 1 -> 1*1 <= rem -> dp[1] = min(dp[1], 1 + dp[0]) dp[1] = 1
        # rem == 2 -> 1*1 <= rem -> dp[2] = min(dp[2], 1 + dp[1]), dp[2] = 2
        # rem == 3 -> 1*1 <= rem -> dp[3] = min(dp[3], 1 + dp[2]), dp[3] = 3
        # i = 1 -> dp[4] = min(inf, 1 + dp[3]) = min(inf, 1 + 3) = 4   (1+1+1+1)
        # i = 2 -> dp[4] = min(4,   1 + dp[0]) = min(4,   1 + 0) = 1   (just 4)