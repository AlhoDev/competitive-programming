# Campo Minado
# OBI 2011 · Fase 1 · Júnior — https://neps.academy/br/exercise/241
# Tópico: Simulação

n = int(input())
tabuleiro = []
for i in range(n):
    pos = int(input())
    tabuleiro.append(pos)

final = []
for i in range(n):
    if n == 1:
        final.append(tabuleiro[i])
        continue

    if tabuleiro[i] == 0:
        a = 0
        if i == 0:
            if tabuleiro[i+1] == 1:
                a += 1
        elif i == n - 1:
            if tabuleiro[i-1] == 1:
                a += 1
        else:
            if tabuleiro[i+1] == 1:
                a += 1
            if tabuleiro[i-1] == 1:
                a += 1
        final.append(a)
    else:
        a = 1
        if i == 0:
            if tabuleiro[i+1] == 1:
                a += 1
        elif i == n - 1:
            if tabuleiro[i-1] == 1:
                a += 1
        else:
            if tabuleiro[i+1] == 1:
                a += 1
            if tabuleiro[i-1] == 1:
                a += 1
        final.append(a)

for valor in final:
    print(valor)
