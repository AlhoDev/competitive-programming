# Intervalo Distinto
# OBI 2023 · Fase 2 · Nível 1, Nível 2, Sênior — https://neps.academy/br/exercise/2438
# Tópico: Sliding Window

n = int(input())
vetor = []
for i in range(n):
    vetor.append(int(input()))

freq = {}

l = 0
resposta = 1
for r in range(n):
    if vetor[r] in freq:
        freq[vetor[r]] += 1
    else:
        freq[vetor[r]] = 1

    while freq[vetor[r]] > 1:
        freq[vetor[l]] -= 1
        l += 1
    resposta = max(resposta, r - l + 1)
print(resposta)
