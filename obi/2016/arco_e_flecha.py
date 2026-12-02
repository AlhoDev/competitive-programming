# Arco e Flecha OBI 2016 F2 N1
# https://neps.academy/br/exercise/6

n = int(input())

distancias = []
for _ in range(n):
    x, y = map(int, input().split())
    dist = (x**2 + y**2) ** 0.5
    distancias.append(dist)

ordenados = sorted(set(distancias))
pos = {}

for i in range(len(ordenados)):
    pos[ordenados[i]] = i + 1

final = []
for i in distancias:
    final.append(pos[i])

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
for x in final:
    resp += soma(x)
    upd(x, 1)

print(resp)