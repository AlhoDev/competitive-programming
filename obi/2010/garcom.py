# Garçom
# OBI 2010 · Fase 1 · Júnior — https://neps.academy/br/exercise/324
# Tópico: Implementação

n = int(input())

copos_quebrados = 0

for i in range(n):
    a, b = map(int, input().split())
    if a > b:
        copos_quebrados += b
print(copos_quebrados)
