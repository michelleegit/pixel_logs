"""Gera o relatório do Pixel Logs a partir de um arquivo de logs.

Uso: python -m pixel_logs.relatorio logs.csv 10
"""

import os
import sys
import tempfile

from pixel_logs.contagem import contar_ordenado, esvaziar_em_ordem, oferecer
from pixel_logs.heap import HeapMinimo
from pixel_logs.ordenacao_externa import ordenar_arquivo


def gerar_relatorio(entrada: str, n: int = 10, max_linhas: int = 100_000) -> dict:
    with tempfile.TemporaryDirectory() as pasta:
        ordenado = os.path.join(pasta, "ordenado.csv")
        ordenar_arquivo(entrada, ordenado, max_linhas)

        total_mensagens = total_transferidas = 0
        mais_frequentes, mais_transferidas = HeapMinimo(), HeapMinimo()

        # uma única passada pelo arquivo ordenado alimenta todos os indicadores
        for pergunta, total, transferidas in contar_ordenado(ordenado):
            total_mensagens += total
            total_transferidas += transferidas
            oferecer(mais_frequentes, n, pergunta, total)
            if transferidas > 0:
                oferecer(mais_transferidas, n, pergunta, transferidas)

    taxa = total_transferidas / total_mensagens if total_mensagens else 0.0
    return {
        "total_mensagens": total_mensagens,
        "total_transferidas": total_transferidas,
        "taxa_transferencia": taxa,
        "mais_frequentes": esvaziar_em_ordem(mais_frequentes),
        "mais_transferidas": esvaziar_em_ordem(mais_transferidas),
    }


def formatar(relatorio: dict) -> str:
    linhas = [
        "=== Relatório Pixel Logs ===",
        f"Mensagens analisadas: {relatorio['total_mensagens']}",
        f"Transferidas para humano: {relatorio['total_transferidas']}"
        f" ({relatorio['taxa_transferencia']:.1%})",
        "",
        "Perguntas mais frequentes:",
    ]
    for posicao, (pergunta, total) in enumerate(relatorio["mais_frequentes"], start=1):
        linhas.append(f"  {posicao}. {pergunta} — {total}")
    linhas += ["", "Perguntas sem resposta mais frequentes (candidatas à FAQ):"]
    for posicao, (pergunta, total) in enumerate(relatorio["mais_transferidas"], start=1):
        linhas.append(f"  {posicao}. {pergunta} — {total}")
    return "\n".join(linhas)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("Uso: python -m pixel_logs.relatorio <logs.csv> [n]")
    n = int(sys.argv[2]) if len(sys.argv) == 3 else 10
    print(formatar(gerar_relatorio(sys.argv[1], n)))