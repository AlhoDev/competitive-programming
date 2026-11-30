# 55. Jump Game
# https://leetcode.com/problems/jump-game/
# Topic: Greedy

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        if len(nums) == 1:
            return True
        n = len(nums)
        max_reach = [-1] * (n + 1)

        max_reach[0] = 0

        for i in range(1, n):
            max_reach[i] = max(max_reach[i - 1], i + nums[i - 1])
            if max_reach[i] == i:
                return False

        if max_reach[n - 1] >= n:
            return True

        return False
