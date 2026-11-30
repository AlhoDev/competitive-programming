# Letras
# OBI 2014 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/388
# Tópico: Strings

letter = input()
frase = input()
frase = frase.split(' ')

contador = 0
for word in frase:
    if letter in word:
        contador += 1

final = (contador/len(frase)) * 100
print(f'{final:.1f}')
