# Cinema
# OBI 2022 · Fase 1 · Júnior, Nível 1 — https://neps.academy/br/exercise/2066
# Tópico: Implementação

id1 = int(input())
id2 = int(input())

total = 0
if id1 <= 17:
    total += 15
if id2 <= 17:
    total += 15
if 18 <= id1 <= 59:
    total += 30
if 18 <= id2 <= 59:
    total += 30
if id1 > 60:
    total += 20
if id2 > 60:
    total += 20

print(total)
