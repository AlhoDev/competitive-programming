# Maximum Subarray Sum
# CSES — https://cses.fi/problemset/task/1643
# Tópico: Soma de Prefixos

n = int(input())
vetor = list(map(int, input().split()))

prefixos = [0] * (n+1)
for i in range(1, n+1):
    prefixos[i] = prefixos[i-1] + vetor[i-1]



recorde = -float('inf')
menor_prefixo = 0
for i in range(1, n+1):
    menor_prefixo = min(prefixos[i-1], menor_prefixo)
    diff = prefixos[i] - menor_prefixo
    recorde = max(recorde, diff)
print(recorde)
