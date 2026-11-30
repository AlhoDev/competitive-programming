# Prêmio do Milhão
# OBI 2015 · Fase 1 · Júnior — https://neps.academy/br/exercise/48
# Tópico: Simulação

n = int(input())
vetor = [int(input()) for _ in range(n)]

soma = 0

for i in range(n):
    soma += vetor[i]
    if soma >= 1_000_000:
        print(i + 1)
        atingiu_meta = True
        break
