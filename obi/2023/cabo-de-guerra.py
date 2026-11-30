# Cabo de Guerra
# OBI 2023 · Fase 3 · Júnior, Nível 1 — https://neps.academy/br/exercise/2565
# Tópico: Força Bruta (combinações)

from itertools import combinations

vetor = list(map(int, input().split()))

total = sum(vetor)

metade = total//2

final = "N"
if total % 2 == 0:
    for trio in combinations(vetor, 3):
        if sum(trio) == metade:
            final = 'S'
            break

print(final)
