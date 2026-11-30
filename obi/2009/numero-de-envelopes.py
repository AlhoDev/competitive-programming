# Número de Envelopes
# OBI 2009 · Fase 1 · Júnior, Nível 1 — https://neps.academy/br/exercise/554
# Tópico: Contagem

n, tipos = map(int, input().split())
entradas = list(map(int, input().split()))
contagem = [0] * (tipos + 1)

for item in entradas:
    contagem[item] += 1

print(min(contagem[1:]))
