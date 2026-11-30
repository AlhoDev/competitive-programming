# Auto Estrada
# OBI 2008 · Fase 2 · Júnior, Nível 1, Nível 2 — https://neps.academy/br/exercise/240
# Tópico: Strings

n = int(input())

mapa = input()

soma = 0
for char in mapa:
    if char == 'P':
        soma += 2
    elif char == 'A':
        soma += 1
    elif char == 'C':
        soma += 2
    elif char == 'D':
        pass

print(soma)
