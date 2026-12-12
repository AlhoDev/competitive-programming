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

tam = [1] * (n+1)

def join(a, b):
    ra, rb = find(a), find(b)

    if ra == rb:
        return False

    if tam[ra] < tam[rb]:
        pai[ra] = rb
        tam[rb] += tam[ra]
    else:
        pai[rb] = ra
        tam[ra] += tam[rb]

    return True

arestas = []
for _ in range(m):
    a, b, w = map(int, input().split())
    arestas.append((w, a, b))

arestas.sort()
total = 0
usadas = 0
for w, a, b in arestas:
    conectar = join(a, b)
    if conectar:
        total += w
        usadas += 1
        if usadas == n - 1:
            
            break

if usadas == n - 1:
    print(total)
else:
    print('IMPOSSIBLE')