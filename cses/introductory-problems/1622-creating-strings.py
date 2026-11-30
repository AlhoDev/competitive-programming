# Creating Strings
# CSES — https://cses.fi/problemset/task/1622
# Tópico: Combinatória / Permutações

from math import factorial
from itertools import permutations


string = input().strip()

n = factorial(len(string))
letras = []
for letra in string:
    if letra not in letras:
        letras.append(letra)

qnts = []
for letra in letras:
    qnts.append(string.count(letra))

total = 1
for digito in qnts:
    total *= factorial(digito)

combi = n // total
print(combi)

resultado = sorted(set(permutations(string)))

for p in resultado:
    print("".join(p))
