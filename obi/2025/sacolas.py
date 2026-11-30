# Sacolas
# OBI 2025 · Fase 3 · Júnior — https://neps.academy/br/exercise/3572
# Tópico: Guloso

n, s = map(int, input().split())
vetor = list(map(int, input().split()))

soma = 0
sacolas = 1

i = 0
while i <= len(vetor)-1:
    soma += vetor[i]
    if soma <= s:
        i += 1
    else:
        sacolas += 1
        soma = 0

print(sacolas)
