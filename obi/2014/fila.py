# Fila
# OBI 2014 · Fase 1 · Júnior — https://neps.academy/br/exercise/384
# Tópico: Listas

n = int(input())
fila = list(map(int, input().split()))
sairam = int(input())
ids = list(map(int, input().split()))

for i in range(sairam):
    fila.remove(ids[i])

print(*fila)
