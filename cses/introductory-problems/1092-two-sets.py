# Two Sets
# CSES — https://cses.fi/problemset/task/1092
# Tópico: Matemática / Construtivo

n = int(input())
target = (n*(n+1)) / 2


if target % 2 != 0:
    print('NO')
else:
    pile1 = []
    pile2 = []

    inicio = 1
    if n % 4 == 3:
        pile1.extend((1, 2))
        pile2.append(3)
        inicio = 4

    for i in range(inicio, n+1, 4):
        pile1.append(i)
        pile1.append(i+3)

        pile2.append(i+1)
        pile2.append(i+2)
    print('YES')
    print(len(pile1))
    print(*pile1)
    print(len(pile2))
    print(*pile2)
