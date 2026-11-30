# Casamento de inteiros
# OBI 2021 · Fase 3 · Júnior, Nível 1, Nível 2 — https://neps.academy/br/exercise/1773
# Tópico: Strings

a = input()
b = input()

while len(a) != len(b):
    if len(a) > len(b):
        b = '0' + b
    else:
        a = '0' + a

size = len(a)
finalA = [int(value) for value in a]
finalB = [int(value) for value in b]

for i in range(size):
    if finalA[i] > finalB[i]:
        finalB[i] = -1
    elif finalA[i] < finalB[i]:
       finalA[i] = -1

resultadoA = ""
for v in finalA:
    if v != -1:
        resultadoA += str(v)

resultadoB = ""
for v in finalB:
    if v != -1:
        resultadoB += str(v)

if resultadoB != "":
    outB = int(resultadoB)
else:
    outB = -1

if resultadoA != "":
    outA = int(resultadoA)
else:
    outA = -1

if outB < outA:
    print(f"{outB} {outA}")
else:
    print(f"{outA} {outB}")
