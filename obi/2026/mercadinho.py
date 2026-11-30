# Mercadinho
# OBI 2026 · Fase 1 · Nível 1, Nível 2 — https://neps.academy/br/exercise/3883
# Tópico: Implementação

n = int(input())
vetor = list(map(int, input().split()))
idoso = []

max_tempo = 0
qnt_jovens_na_frente = 0
for i in range(n):
    if vetor[i] < 60:
        qnt_jovens_na_frente += 1
    else:
        if qnt_jovens_na_frente > 0:
            max_tempo = max(max_tempo, qnt_jovens_na_frente)

print(max_tempo)
