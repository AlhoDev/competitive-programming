# Musical
# OBI 2024 · Fase 3 · Nível 1 — https://neps.academy/br/exercise/2926
# Tópico: Ordenação / Guloso

n = int(input())
musicas = []

for _ in range(n):
    energia = int(input())
    musicas.append(energia)

musicas.sort()
dissonancia = abs(musicas[-1]-musicas[0])

for i in range(n-1):
    soma = abs(musicas[i+1]-musicas[i])
    dissonancia += soma

print(dissonancia)
