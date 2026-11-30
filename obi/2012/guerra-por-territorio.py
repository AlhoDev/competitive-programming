# Guerra por Território
# OBI 2012 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/237
# Tópico: Soma de Prefixos

n = int(input())
secoes = list(map(int, input().split()))

soma_objetivo = sum(secoes) // 2
soma_atual = 0

for i in range(n):
    soma_atual += secoes[i]
    if soma_atual == soma_objetivo:
        print(i + 1)
        break
