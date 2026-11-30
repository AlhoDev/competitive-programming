# Hotel
# OBI 2022 · Fase 1 · Júnior, Nível 1, Nível 2, Sênior — https://neps.academy/br/exercise/2067
# Tópico: Matemática

estadia = int(input())
aumento_diario = int(input())
chegada = int(input())

if chegada >= 16:
    multiplicador = 14
else:
    multiplicador = chegada-1

diaria = estadia + (multiplicador*aumento_diario)

dias = 32-chegada
print(dias*diaria)
