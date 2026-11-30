# Mapa
# OBI 2017 · Fase 2 · Nível 2, Sênior — https://neps.academy/br/exercise/26
# Tópico: Grid / DFS

linhas, colunas = map(int, input().split())

mapa = []

for _ in range(linhas):
    linha = [char for char in input()]
    mapa.append(linha)
for i in range(linhas):
    for j in range(colunas):
        if mapa[i][j] == 'o':
            posicao_inicial = (i, j)
pilha = [posicao_inicial]
visitados = {posicao_inicial: True}
direcoes = [(-1, 0), (1,0), (0, -1), (0, 1)]

while pilha:
    l, c = pilha.pop()
    for dl, dc in direcoes:
        nl, nc = l + dl, c + dc

        if 0 <= nl < linhas and 0 <= nc < colunas \
        and mapa[nl][nc] == 'H' and (nl, nc) not in visitados:
            visitados[(nl, nc)] = True
            pilha.append((nl, nc))

print(l+1, end=" ")
print(c+1)
