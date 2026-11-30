# Banco
# OBI 2012 · Fase 2 · Nível 2 — https://neps.academy/br/exercise/273
# Tópico: Heap / Simulação

import heapq

num_caixas, num_clientes = map(int, input().split())

caixas = [0] * num_caixas
heapq.heapify(caixas)

clientes_atrasados = 0

for _ in range(num_clientes):
    tempo_de_chegada, tempo_atendimento = map(int, input().split())

    proximo_caixa_livre = heapq.heappop(caixas)

    momento_inicio = max(proximo_caixa_livre, tempo_de_chegada)

    tempo_de_espera = momento_inicio - tempo_de_chegada

    if tempo_de_espera > 20:
        clientes_atrasados += 1

    momento_termino = momento_inicio + tempo_atendimento

    heapq.heappush(caixas, momento_termino)

print(clientes_atrasados)
