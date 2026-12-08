n, m = map(int, input().split())
pai = [i for i in range(n+1)]
size = [1] * (n+1)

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

    if ra == rb:
        return 

    if size[ra] < size[rb]:
        pai[ra] = rb
        size[rb] += size[ra]
    else:
        pai[rb] = ra
        size[ra] += size[rb]

components = n
largest = 1

for _ in range(m):
    a, b = map(int, input().split())

    if find(a) != find(b):
        components -= 1

    join(a, b)
    chefe = find(a)
    tamanho = size[chefe]
    if tamanho > largest:
        largest = tamanho

    print(components, largest)

    




