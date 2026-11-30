# Carnaval
# OBI 2012 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/321
# Tópico: Implementação

notas = list(map(float, input().split()))

maior = max(notas)
menor = min(notas)
notas.remove(maior)
notas.remove(menor)

final = round(sum(notas), 1)

print(final)
