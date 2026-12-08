n, k = map(int, input().split())
bancos = [i for i in range(n+1)]

def find(x):
    raiz = x
    while bancos[raiz] != raiz:
        raiz = bancos[raiz]

    while bancos[x] != raiz:
        prox = bancos[x]
        bancos[x] = raiz
        x = prox
    return raiz

def join(a, b):
    ra, rb = find(a), find(b)

    if ra == rb:
        return

    bancos[ra] = rb

for _ in range(k):
    entrada = list(input().split())
    opr = entrada[0]
    a = int(entrada[1])
    b = int(entrada[2])
    if opr == 'C':
        print('S' if find(a) == find(b) else 'N')

    elif opr == 'F':
        join(a, b)