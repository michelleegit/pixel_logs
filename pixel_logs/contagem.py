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

def oferecer(heap: HeapMinimo, n: int, pergunta: str, quantidade: int) -> None:
    """Coloca o item no heap se ele estiver entre os n maiores vistos até agora.

    O topo do heap é o menor dos guardados: o "porteiro" que decide se o item entra.
    """
    if len(heap) < n:
        heap.inserir((quantidade, pergunta))
    elif n > 0 and quantidade > heap.topo()[0]:
        heap.remover_minimo()
        heap.inserir((quantidade, pergunta))


def esvaziar_em_ordem(heap: HeapMinimo) -> list:
    """Tira tudo do heap e devolve [(pergunta, quantidade)], do maior para o menor."""
    menores_primeiro = [heap.remover_minimo() for _ in range(len(heap))]
    return [(pergunta, quantidade) for quantidade, pergunta in reversed(menores_primeiro)]


def top_n(itens, n: int) -> list:
    """Devolve os n itens (pergunta, quantidade) com as maiores quantidades."""
    heap = HeapMinimo()
    for pergunta, quantidade in itens:
        oferecer(heap, n, pergunta, quantidade)
    return esvaziar_em_ordem(heap)