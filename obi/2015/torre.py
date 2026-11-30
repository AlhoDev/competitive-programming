# Torre
# OBI 2015 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/45
# Tópico: Matriz / Soma de linhas e colunas

dimensao = int(input())
tabuleiro = []

for i in range(dimensao):
    linha = list(map(int, input().split()))
    tabuleiro.append(linha)

soma_linhas = [0] * dimensao
soma_colunas = [0] * dimensao
for i in range(dimensao):
    for j in range(dimensao):
        soma_linhas[i] += tabuleiro[i][j]
        soma_colunas[j] += tabuleiro[i][j]

melhor_soma = 0
for i in range(dimensao):
    for j in range(dimensao):
        soma_atual = soma_linhas[i] + soma_colunas[j] - (2*tabuleiro[i][j])
        melhor_soma = max(melhor_soma, soma_atual)

print(melhor_soma)
