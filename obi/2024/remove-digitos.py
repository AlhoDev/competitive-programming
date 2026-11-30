# Remove Dígitos
# OBI 2024 · Fase 2 · Nível 2 — https://neps.academy/br/exercise/3130
# Tópico: Guloso

n = int(input())
i = 0

while n > 0:
    digitos = list(map(int, str(n)))
    maior = max(digitos)
    n -= maior
    i += 1

print(i)
