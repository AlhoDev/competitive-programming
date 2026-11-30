# Overflow
# OBI 2009 · Fase 1 · Júnior, Nível 1 — https://neps.academy/br/exercise/225
# Tópico: Implementação

memoria = int(input())
conta = list(input().title().split())
num1 = int(conta[0])
num2 = int(conta[2])

soma = 0
if conta[1] == '+':
    soma = num1 + num2
elif conta[1] == '*':
    soma = num1 * num2

if soma > memoria:
    print('OVERFLOW')
else:
    print('OK')
