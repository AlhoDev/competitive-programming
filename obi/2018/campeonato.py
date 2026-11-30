# Campeonato
# OBI 2018 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/206
# Tópico: Simulação

from collections import deque

chave = list(map(int, input().split()))

k = 0
a = 0
b = 0
while True:
    if len(chave) >= 2:
        a = chave.pop(0)
        b = chave.pop(0)
        maior = max(a, b)
        k += 1
        if a == 1 and b == 9 or b == 1 and a == 9:
            break
        if a == 1 or b == 1:
            chave.append(1)
        elif b == 9 or a == 9:
            chave.append(9)
        else:
            chave.append(maior)

if k <= 8:
    print('oitavas')
elif 8 < k <= 12:
    print('quartas')
elif 12 < k <= 14:
    print('semifinal')
else:
    print('final')
