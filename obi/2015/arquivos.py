# Arquivos
# OBI 2015 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/64
# Tópico: Two Pointers / Guloso

n, b = map(int, input().split())
arquivos = list(map(int, input().split()))
arquivos.sort()

pastas = 0
l = 0
r = len(arquivos) - 1

while l <= r:
    soma = arquivos[l] + arquivos[r]
    if soma <= b:
        pastas += 1
        l += 1
        r -= 1
    elif soma > b:
        r -= 1
        pastas += 1

print(pastas)
