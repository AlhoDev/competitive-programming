# Restaurante de pizza
# OBI 2022 · Fase 3 · Nível 1 — https://neps.academy/br/exercise/2169
# Tópico: Geometria

from math import pi

a = int(input())
b = int(input())
r = int(input())
g = int(input())

diametro = r*2

if diametro <= a and diametro <= b and 360 % g == 0:
    print('S')
else:
    print('N')
