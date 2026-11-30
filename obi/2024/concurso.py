# Concurso
# OBI 2024 · Fase 1 · Júnior, Nível 1, Nível 2, Sênior — https://neps.academy/br/exercise/2711
# Tópico: Ordenação

n, passar = map(int, input().split())
notas = list(map(int, input().split()))
maiores = list()
for i in range(passar):
    maiores.append(max(notas))
    notas.remove(max(notas))
print(min(maiores))
