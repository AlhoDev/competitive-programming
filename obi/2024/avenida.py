# Avenida
# OBI 2024 · Fase 2 · Júnior, Nível 1 — https://neps.academy/br/exercise/2791
# Tópico: Implementação

d = int(input())
dists = [0,400,800,1200,1600,2000]
difs = []
for dist in dists:
    dif = abs(d-dist)
    difs.append(dif)
minimo = min(difs)
print(minimo)
