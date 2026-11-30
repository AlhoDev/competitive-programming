# 462. Minimum Moves to Equal Array Elements II
# https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/
# Topic: Math (Median) / Sorting

class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        median = nums[len(nums) // 2]

        final = 0
        for i in range(len(nums)):
            final += abs(nums[i] - median)

        return final
