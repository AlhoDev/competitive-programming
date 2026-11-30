# OBI
# OBI 2008 · Fase 1 · Júnior, Nível 1, Nível 2 — https://neps.academy/br/exercise/221
# Tópico: Implementação

numfases, notadecorte = input().split()
candclassificados = 0
numfases2 = int(numfases)
for candidato in range(numfases2):
    pontos = input().split()
    pontos2 = list(map(int, pontos))
    total = sum(pontos2)
    notadecorte2 = int(notadecorte)
    if total >= notadecorte2:
        candclassificados += 1
print(candclassificados)
