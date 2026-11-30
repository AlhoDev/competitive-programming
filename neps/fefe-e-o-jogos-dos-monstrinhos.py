# Fefe e o Jogos dos Monstrinhos
# Neps Academy — https://neps.academy/br/exercise/2971
# Tópico: Guloso / Two Pointers

n = int(input())
f = int(input())

monstros = []
for _ in range(n):
    monstros.append(int(input()))

fadas = []
for _ in range(f):
    poder = int(input())
    fadas.append(poder)

for i in range(f):
    poder = int(input())
    fadas[i] = [fadas[i], poder]

fadas.sort()
monstros.sort()

monstro = 0
fada = 0

qnt = 0
while monstro < n and fada < f:
    if fadas[fada][0] > monstros[monstro]:
        qnt += 1
        fadas[fada][1] -= 1
        monstro += 1

        if fadas[fada][1] == 0:
            fada += 1
    else:
        fada += 1
print(qnt)
