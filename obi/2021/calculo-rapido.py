# Cálculo rápido
# OBI 2021 · Fase 2 · Nível 1, Nível 2 — https://neps.academy/br/exercise/1724
# Tópico: Força Bruta

s = int(input())
a = int(input())
b = int(input())
k = 0
for i in range(a,b+1):
    lista = [int(dig) for dig in str(i)]
    if sum(lista) == s:
        k += 1
print(k)
