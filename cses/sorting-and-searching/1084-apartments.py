# Apartments
# CSES — https://cses.fi/problemset/task/1084
# Tópico: Two Pointers

n, m, k = map(int, input().split())
apart_size = list(map(int, input().split()))
available = list(map(int, input().split()))

apart_size.sort()
available.sort()

l = 0
l2 = 0

c = 0

while l < n and l2 < m:
    if abs(apart_size[l]-available[l2]) <= k:
        l += 1
        l2 += 1
        c += 1
    elif available[l2] > apart_size[l]:
        l += 1
    else:
        l2 += 1

print(c)
