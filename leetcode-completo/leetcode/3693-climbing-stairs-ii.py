# 3693. Climbing Stairs II
# https://leetcode.com/problems/climbing-stairs-ii/
# Topic: Dynamic Programming

class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [float('inf')] * (n+1)
        dp[0] = 0
        costs.insert(0,0)
        for i in range(n):
            for j in range(i+1, i+4):
                if j <= n:
                    op = dp[i] + costs[j] + (j - i) ** 2
                    dp[j] = min(dp[j], op)

        return dp[n]
