# Potência
# OBI 2021 · Fase 2 · Júnior, Nível 1 — https://neps.academy/br/exercise/1722
# Tópico: Matemática

n = int(input())

soma = 0
for i in range(n):
    num = int(input())
    lista = [int(numero) for numero in str(num)]
    potencia = lista[-1]
    lista.pop()
    new_num = ''.join(map(str, lista))
    final_num = int(new_num)
    calc = final_num**potencia
    soma += calc

print(soma)
