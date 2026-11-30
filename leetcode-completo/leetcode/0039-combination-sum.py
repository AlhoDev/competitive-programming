# 39. Combination Sum
# https://leetcode.com/problems/combination-sum/
# Topic: Backtracking

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        results = []

        def bt(i, path, soma):
            if soma == target:
                results.append(path[:])
                return
            elif soma > target or i == len(candidates):
                return

            path.append(candidates[i])
            bt(i, path, soma + candidates[i])
            path.pop()
            bt(i + 1, path, soma)

        bt(0, [], 0)

        return results
