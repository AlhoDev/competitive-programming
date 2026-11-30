# 3360. Stone Removal Game
# https://leetcode.com/problems/stone-removal-game/
# Topic: Simulation

class Solution:
    def canAliceWin(self, n: int) -> bool:
        n -= 10
        if n < 0:
            return False

        turn = 1
        remove = 9
        while True:
            n -= remove
            if n >= 0:
                remove -= 1
                turn += 1
            else:
                break

        return not(turn % 2 == 0)
