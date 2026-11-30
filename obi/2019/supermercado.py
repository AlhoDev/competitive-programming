# Supermercado
# OBI 2019 · Fase 2 · Nível 2, Sênior — https://neps.academy/br/exercise/476
# Tópico: Implementação

n = int(input())

peso = []

for i in range(n):
    p,g = input().split(" ")
    p = float(p)
    g = int(g)
    busca = 1000/g
    conversaoPRECO = p * busca
    peso.append(conversaoPRECO)
print(f"{min(peso):.2f}")
