# Rebobinar
# OBI 2026 · Fase 3 · Júnior — https://neps.academy/br/exercise/4243
# Tópico: Simulação reversa

n, k , q = map(int, input().split())
operacoes = []

for _ in range(q):
    l, r = map(int, input().split())
    operacoes.append((l, r))

for l, r in reversed(operacoes):
    if l <= k <= r:
        k = l + r - k

print(k)
