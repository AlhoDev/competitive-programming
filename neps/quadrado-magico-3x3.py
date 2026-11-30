# Quadrado Mágico 3x3
# Neps Academy — https://neps.academy/br/exercise/198
# Tópico: Matriz

matriz = [[0,0,0],
          [0,0,0],
          [0,0,0]]

lista_final = []

for i in range(len(matriz)):
    for j in range(len(matriz)):
        x = int(input())
        matriz[i][j] = x

#row check
for i in range(len(matriz)):
    soma = sum(matriz[i])
    lista_final.append(soma)

for i in range(len(matriz[0])):
    soma_atual = 0
    for j in range(len(matriz)):
        soma_atual += matriz[j][i]
    lista_final.append(soma_atual)

soma_diag = matriz[0][0] + matriz[1][1] + matriz[2][2]
soma_diag2 = matriz[0][2] + matriz[1][1] + matriz[2][0]

lista_final.append(soma_diag)
lista_final.append(soma_diag2)

if len(set(lista_final)) == 1:
    print('SIM')
else:
    print('NAO')
