# Increasing Array
# CSES — https://cses.fi/problemset/task/1094
# Tópico: Guloso

n = int(input())
vetor = list(map(int, input().split()))

k = 0
for i in range(1, n):
    if vetor[i] < vetor[i-1]:
        dif = vetor[i-1] - vetor[i]
        k += dif
        vetor[i] = vetor[i-1]

print(k)
