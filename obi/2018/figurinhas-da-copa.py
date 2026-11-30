# Figurinhas da Copa
# OBI 2018 · Fase 1 · Nível 2, Sênior — https://neps.academy/br/exercise/168
# Tópico: Implementação

n, c, m = map(int, input().split())
carimbadas = list(map(int, input().split()))
compradas = list(map(int, input().split()))

total = c
ja_vistas = []
for i in range(m):
    if compradas[i] in carimbadas and compradas[i] not in ja_vistas:
        total -= 1
        ja_vistas.append(compradas[i])

print(total)
