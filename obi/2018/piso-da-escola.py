# Piso da Escola
# OBI 2018 · Fase 1 · Nível 2, Sênior — https://neps.academy/br/exercise/167
# Tópico: Matemática

import sys

data = sys.stdin.buffer.read().split()
L = int(data[0])
C = int(data[1])

tipo1 = 2 * L * C - L - C + 1
tipo2 = 2 * L + 2 * C - 4

print(tipo1)
print(tipo2)
