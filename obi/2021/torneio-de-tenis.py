# Torneio de Tênis
# OBI 2021 · Fase 1 · Júnior, Nível 1, Sênior — https://neps.academy/br/exercise/1481
# Tópico: Implementação

partidas = list()

for i in range(6):
    partida = input()
    partidas.append(partida)

contador = partidas.count('V')

if contador >= 5:
    print(1)
elif 3 <= contador <= 4:
    print(2)
elif 1 <= contador <= 2:
    print(3)
else:
    print(-1)
