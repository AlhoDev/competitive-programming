# Consecutivos
# OBI 2012 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/110
# Tópico: Sequências

n = int(input())
vetor = list(map(int, input().split()))

current = 1
maior = 0
for i in range(n-1):
    if vetor[i] == vetor[i+1]:
        current += 1
        maior = max(maior, current)
    else:
        current = 1
print(maior)
