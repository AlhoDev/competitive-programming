# Caminho
# OBI 2022 · Fase 2 · Júnior — https://neps.academy/br/exercise/2127
# Tópico: Sequências (circular)

n = int(input())
lampadas = []

for _ in range(n):
    lampadas.append(int(input()))

maior_consecutivo = 0
current = 0

for i in range(n):
    if i == n-1:
        soma = lampadas[0] + lampadas[-1]
    else:
        soma = lampadas[i] + lampadas[i+1]

    if soma < 1000:
        current += 1
        maior_consecutivo = max(maior_consecutivo, current)
    else:
        current = 0

print(maior_consecutivo)
