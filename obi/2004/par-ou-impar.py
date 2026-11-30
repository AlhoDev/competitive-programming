# Par ou Ímpar
# OBI 2004 — https://neps.academy/br/exercise/629
# Tópico: Implementação

count = 1
while True:
    n = int(input())
    if n == 0:
        break

    j1 = input("")
    j2 = input("")

    print(f"Teste {count}")

    for i in range(n):
        a,b = input().split(" ")
        a = int(a)
        b = int(b)
        if (a + b) % 2 == 0:
            print(j1)
        else:
            print(j2)

    print()
    count += 1
