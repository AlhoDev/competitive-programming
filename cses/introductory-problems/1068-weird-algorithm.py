# Weird Algorithm
# CSES — https://cses.fi/problemset/task/1068
# Tópico: Simulação

n = int(input())

lista = []
lista.append(str(n))
while n != 1:
    if n % 2 == 0:
        n = int(n/2)
        lista.append(str(n))
    else:
        n = int((n*3) + 1)
        lista.append(str(n))

print(' '.join(lista))
