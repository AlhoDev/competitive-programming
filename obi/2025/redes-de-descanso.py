# Redes de Descanso
# OBI 2025 · Fase 3 · Nível 1 — https://neps.academy/br/exercise/3576
# Tópico: Contagem (dicionário)

n = int(input())
arvores = list(map(int, input().split()))
freq = {}

for arvore in arvores:
    if arvore not in freq:
        freq[arvore] = 1
    else:
        freq[arvore] += 1

soma = 0
for cont in freq.values():
    total = cont//2
    soma += total

print(soma)
