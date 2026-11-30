# ABC479 B - Longest Rainy Streak
# AtCoder — https://atcoder.jp/contests/abc479/tasks/abc479_b
# Tópico: Strings

n = int(input())
s = input()

current = 0
maximo = 0
for i in range(len(s)):
    if s[i] == 'R':
        current += 1
        maximo = max(maximo, current)
    else:
        current = 0

print(maximo)
