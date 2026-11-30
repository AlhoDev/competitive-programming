# 78. Subsets
# https://leetcode.com/problems/subsets/
# Topic: Backtracking

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        results = []

        def backtrack(i, path):
            if i == len(nums):
                results.append(path[:])
                return

            path.append(nums[i])
            backtrack(i + 1, path)

            path.pop()
            backtrack(i + 1, path)

        backtrack(0, [])

        return results
