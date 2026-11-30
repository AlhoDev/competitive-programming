# Arara!
# OBI 2025 · Fase 2 · Júnior — https://neps.academy/br/exercise/3262
# Tópico: Matemática

n, m = input().split()
n = int(n)
m = int(m)
arara = 1
for i in range(n-1):
    arara += 5
if arara > m:
    print('N')
elif arara <= m:
    print('S')
