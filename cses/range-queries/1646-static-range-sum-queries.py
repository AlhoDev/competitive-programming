# Static Range Sum Queries
# CSES — https://cses.fi/problemset/task/1646
# Tópico: Soma de Prefixos

n, q = map(int, input().split())
vetor = list(map(int, input().split()))

prefixos = [0] * (n+1)

for i in range(1, n+1):
    prefixos[i] = prefixos[i-1] + vetor[i-1]


for j in range(q):
    l, r = map(int, input().split())
    soma = prefixos[r] - prefixos[l-1]
    print(soma)
