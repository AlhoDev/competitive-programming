# Placar do Jogo
# OBI 2025 · Fase 2 · Júnior — https://neps.academy/br/exercise/3263
# Tópico: Simulação

p = list(map(int, input().split()))
c = list(map(int, input().split()))

pgols = p[0]
pminutos = p[1:]

cgols = c[0]
cminutos = c[1:]
print('0 0')

total = pgols + cgols
totalP = 0
totalC = 0

minutos = []
minutos.extend(pminutos)
minutos.extend(cminutos)
minutos.sort()

for i, v in enumerate(minutos):
    if v in pminutos:
        totalP += 1
        print(f'{totalP} {totalC}')
    elif v in cminutos:
        totalC += 1
        print(f'{totalP} {totalC}')
