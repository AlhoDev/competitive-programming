n = int(input())
ordem = list(map(int, input().split()))

bit = [0] * (n+1)

def soma(x):
    total = 0
    while x > 0:
        total += bit[x]
        x -= x & -x
    return total

def upd(x, v):
    while x <= n:
        bit[x] += v
        x += x & -x

resp = 0
for x in reversed(ordem):
    resp += soma(x-1)
    upd(x, 1)

print(resp)