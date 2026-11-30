# Fotos de Relíquias
# OBI 2025 · Fase 3 · Júnior — https://neps.academy/br/exercise/3573
# Tópico: Sliding Window

n = int(input())
vetor = list(map(int, input().split()))

l = 0
qnt_uns = 0
ultimo_1 = -1
resp = 0

for r in range(n):

    if vetor[r] == 1:
        qnt_uns += 1
        ultimo_1 = r

    while qnt_uns > 1:
        if vetor[l] == 1:
            qnt_uns -= 1
        l += 1

    if qnt_uns == 1:
        resp += ultimo_1 - l + 1

print(resp)
