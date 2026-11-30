# Soma de Casas
# OBI 2012 · Fase 2 · Nível 2 — https://neps.academy/br/exercise/255
# Tópico: Two Pointers

n = int(input())
casas = []

for i in range(n):
    casas.append(int(input()))

target = int(input())

l = 0
r = len(casas) - 1

while l < r:
    soma = casas[l]+casas[r]
    if soma == target:
        print(f'{casas[l]} {casas[r]}')
        break
    elif soma < target:
        l += 1
    else:
        r -= 1
