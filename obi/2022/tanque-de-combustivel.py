# Tanque de combustível
# OBI 2022 · Fase 2 · Nível 1, Sênior — https://neps.academy/br/exercise/2129
# Tópico: Matemática

consumo = float(input())
distancia = float(input())
tanque = int(input())

gastar_combustivel = distancia/consumo

if tanque >= gastar_combustivel:
    print('0.0')

elif tanque < gastar_combustivel:
    x = gastar_combustivel-tanque
    print(round(x, 1))
