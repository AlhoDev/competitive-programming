# Leilão
# OBI 2023 · Fase 1 · Nível 2 — https://neps.academy/br/exercise/2322
# Tópico: Implementação

n = int(input())

maior = [()]
current_max = 0
for i in range(n):
    nome = input()
    leilao = int(input())
    if leilao > current_max:
        current_max = leilao
        maior[0] = ((current_max, nome))

print(maior[0][1])
print(maior[0][0])
