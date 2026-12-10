"""Ordena um arquivo de logs maior que a memória pela pergunta normalizada.

Fase 1: divide o arquivo em blocos que cabem na memória e ordena cada um.
Fase 2: intercala os blocos com um heap, guardando uma linha por bloco.
"""

import csv
import os
import tempfile

from pixel_logs.heap import HeapMinimo
from pixel_logs.normalizacao import normalizar

COLUNA_PERGUNTA = 2


def chave(linha: list) -> str:
    return normalizar(linha[COLUNA_PERGUNTA])


def gravar_bloco(linhas: list, pasta: str, numero: int) -> str:
    linhas.sort(key=chave)
    caminho = os.path.join(pasta, f"bloco_{numero}.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerows(linhas)
    return caminho


def gerar_blocos(entrada: str, pasta: str, max_linhas: int) -> tuple:
    blocos = []
    with open(entrada, newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        cabecalho = next(leitor, None)
        linhas = []
        for linha in leitor:
            linhas.append(linha)
            if len(linhas) == max_linhas:
                blocos.append(gravar_bloco(linhas, pasta, len(blocos)))
                linhas = []
        if linhas:
            blocos.append(gravar_bloco(linhas, pasta, len(blocos)))
    return cabecalho, blocos


def intercalar(blocos: list, cabecalho: list, saida: str) -> None:
    arquivos = [open(caminho, newline="", encoding="utf-8") for caminho in blocos]
    try:
        leitores = [csv.reader(arquivo) for arquivo in arquivos]
        heap = HeapMinimo()

        # o número do bloco diz de onde ler a próxima linha e desempata chaves iguais
        for numero, leitor in enumerate(leitores):
            linha = next(leitor, None)
            if linha is not None:
                heap.inserir((chave(linha), numero, linha))

        with open(saida, "w", newline="", encoding="utf-8") as arquivo_saida:
            escritor = csv.writer(arquivo_saida)
            if cabecalho:
                escritor.writerow(cabecalho)
            while len(heap) > 0:
                _, numero, linha = heap.remover_minimo()
                escritor.writerow(linha)
                proxima = next(leitores[numero], None)
                if proxima is not None:
                    heap.inserir((chave(proxima), numero, proxima))
    finally:
        for arquivo in arquivos:
            arquivo.close()


def ordenar_arquivo(entrada: str, saida: str, max_linhas: int = 100_000) -> int:
    """`max_linhas` simula o limite de memória. Devolve quantos blocos foram criados."""
    with tempfile.TemporaryDirectory() as pasta:
        cabecalho, blocos = gerar_blocos(entrada, pasta, max_linhas)
        intercalar(blocos, cabecalho, saida)
        return len(blocos)