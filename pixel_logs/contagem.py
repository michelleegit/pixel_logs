"""Conta as perguntas de um arquivo de logs já ordenado, em uma única passada."""

import csv

from pixel_logs.heap import HeapMinimo
from pixel_logs.ordenacao_externa import chave

COLUNA_RESULTADO = 4


def contar_ordenado(caminho: str):
    """Para cada pergunta, devolve (pergunta, total, transferidas)."""
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        next(leitor, None)

        atual, total, transferidas = None, 0, 0
        for linha in leitor:
            pergunta = chave(linha)
            if pergunta != atual:
                if atual is not None:
                    yield atual, total, transferidas
                atual, total, transferidas = pergunta, 0, 0
            total += 1
            if linha[COLUNA_RESULTADO] == "transferida":
                transferidas += 1
    if atual is not None:
        yield atual, total, transferidas

def top_n(itens, n: int) -> list:
    """Devolve os n itens (pergunta, quantidade) com as maiores quantidades.

    O heap guarda só n itens: o topo é o menor deles, o "porteiro" que
    decide se um item novo entra.
    """
    heap = HeapMinimo()
    for pergunta, quantidade in itens:
        if len(heap) < n:
            heap.inserir((quantidade, pergunta))
        elif n > 0 and quantidade > heap.topo()[0]:
            heap.remover_minimo()
            heap.inserir((quantidade, pergunta))

    maiores = [heap.remover_minimo() for _ in range(len(heap))]
    return [(pergunta, quantidade) for quantidade, pergunta in reversed(maiores)]