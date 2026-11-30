# Restaurante
# OBI 2026 · Fase 1 · Júnior, Nível 2 — https://neps.academy/br/exercise/3882
# Tópico: Guloso

import math

g1, g2, g3, g4 = map(int, input().split())

mesas = g4
mesas += g3
g1 = max(0, g1 - g3)

mesas += g2 // 2

if g2 % 2 != 0:
    mesas += 1
    g1 = max(0, g1 - 2)

if g1 > 0:
    mesas += math.ceil(g1 / 4)

print(mesas)
