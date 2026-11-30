# Sum of Two Values
# CSES — https://cses.fi/problemset/task/1640
# Tópico: Two Pointers

n, target = map(int, input().split())

vetor = list(map(int, input().split()))

pares = []

for i in range(n):
    pares.append((vetor[i], i + 1))

pares.sort()

l = 0
r = n - 1

while l < r:
    soma = pares[l][0] + pares[r][0]

    if soma == target:
        print(pares[l][1], pares[r][1])
        break

    elif soma > target:
        r -= 1

    else:
        l += 1

else:
    print("IMPOSSIBLE")
