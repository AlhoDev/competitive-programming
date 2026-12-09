n, m = map(int, input().split())

pai = [i for i in range(n+1)]

def find(x):
    raiz = x
    while pai[raiz] != raiz:
        raiz = pai[raiz]

    while pai[x] != raiz:
        prox = pai[x]
        pai[x] = raiz
        x = prox
    return raiz

def join(a, b):
    ra, rb = find(a), find(b)

    if ra != rb:
        pai[ra] = rb


for _ in range(m):
    a, b = map(int, input().split())
    join(a, b)

estradas = []
for i in range(2, n + 1):
    if find(1) != find(i):
        estradas.append((1, i))
        join(1, i)

print(len(estradas))
for a, b in estradas:
    print(a, b)
