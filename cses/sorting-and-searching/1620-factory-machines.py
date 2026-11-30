# Factory Machines
# CSES — https://cses.fi/problemset/task/1620
# Tópico: Busca Binária na Resposta

n, t = map(int, input().split())
vetor = list(map(int, input().split()))

mini = min(vetor)

l = 0
r = mini*t

while l <= r:
    meio = (l+r) // 2
    soma = 0
    for i in range(n):
        soma += meio // vetor[i]

    if soma >= t:
        r = meio - 1
    else:
        l = meio + 1

print(l)
