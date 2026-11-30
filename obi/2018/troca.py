# Troca
# OBI 2018 · Fase 3 · Júnior, Nível 1 — https://neps.academy/br/exercise/365
# Tópico: Soma de Prefixos / Difference Array

n, q = map(int, input().split())

pra_cima = list(map(int, input().split()))
pra_baixo = list(map(int, input().split()))

diferencas = [0] * (n+2)
for i in range(q):
    a, b = map(int, input().split())
    diferencas[a] += 1
    diferencas[b+1] -= -1

prefix = [0] * (n+1)
for i in range(1, n+1):
    prefix[i] = prefix[i-1] + diferencas[i]

for i in range(1, len(prefix)):
    if prefix[i] % 2 == 0:
        continue
    elif prefix[i] % 2 != 0:
        temp = pra_cima[i-1]
        pra_cima[i-1] = pra_baixo[i-1]
        pra_baixo[i-1] = temp

print(*pra_cima)
