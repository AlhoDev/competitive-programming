# Duplas de tênis
# OBI 2021 · Fase 2 · Júnior, Nível 1, Sênior — https://neps.academy/br/exercise/1653
# Tópico: Ordenação

niveis = []
for i in range(4):
    niveis.append(int(input()))

niveis.sort()

difs = []

difs.append(abs((niveis[0] + niveis[3]) - (niveis[1] + niveis[2])))
difs.append(abs((niveis[0] + niveis[2]) - (niveis[1] + niveis[3])))
difs.append(abs((niveis[0] + niveis[1]) - (niveis[2] + niveis[3])))

print(min(difs))
