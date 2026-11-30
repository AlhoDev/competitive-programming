# Vivo ou Morto
# OBI 2005 · Nível 2 — https://neps.academy/br/exercise/627
# Tópico: Simulação

n = 1
while True:
    p, r = map(int, input().split())
    if p == 0 and r == 0:
        break

    fila = list(map(int, input().split()))

    for _ in range(r):
        rodada = list(map(int, input().split()))
        ordem = rodada[1]
        movimentos = rodada[2:]

        nova_fila = []
        for i in range(len(fila)):
            if movimentos[i] == ordem:
                nova_fila.append(fila[i])

        fila = nova_fila

    print(f'Teste {n}')
    print(fila[0])
    print()
    n += 1
