# Subarray Sums I
# CSES — https://cses.fi/problemset/task/1660
# Tópico: Sliding Window

n, x = map(int, input().split())
vetor = list(map(int, input().split()))

l = 0
soma = 0
k = 0

for r in range(n):
    soma += vetor[r]

    while soma > x:
        soma -= vetor[l]
        l += 1

    if soma == x:
        k += 1

   

print(k)
