# Troféu
# OBI 2022 · Fase 2 · Júnior, Nível 2 — https://neps.academy/br/exercise/2126
# Tópico: Ordenação

pontuacao = list()

for aluno in range(0,5):
    pontos = int(input())
    pontuacao.append(pontos)

classificacao = sorted(list(set(pontuacao)), reverse=True)

maior = classificacao[0]
segundomaior = classificacao[1]

totaltrofeu = pontuacao.count(maior)
totalplaca = pontuacao.count(segundomaior) if segundomaior is not None else 0

print(totaltrofeu, end=" ")
print(totalplaca)
