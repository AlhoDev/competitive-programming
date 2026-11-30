# Elevador
# OBI 2026 · Fase 1 · Mirim, Júnior — https://neps.academy/br/exercise/3880
# Tópico: Implementação

n = int(input())
paradas = list(map(int, input().split()))

total = 0
for i in range(n-1):
    dif = abs(paradas[i]-paradas[i+1])
    total += dif

print(total)
