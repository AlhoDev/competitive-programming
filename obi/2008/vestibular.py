# Vestibular
# OBI 2008 · Fase 1 · Júnior — https://neps.academy/br/exercise/160
# Tópico: Strings

n = int(input())

gabarito = list(input().upper())
respostas = list(input().upper())

pontos = 0
for i in range(n):
    if respostas[i] == gabarito[i]:
        pontos += 1

print(pontos)
