# 4106. Find Mismatched Segments Between Two Strings
# https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
# Topic: Strings

class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        ans = []
        i = 0
        while i < len(s1):
            v1 = ''
            v2 = ''
            flag = False
            while i < len(s1) and s1[i] != s2[i]:
                flag = True
                v1 += s1[i]
                v2 += s2[i]
                i += 1
            if flag:
                ans.append([v1, v2])

            i += 1
        return ans
