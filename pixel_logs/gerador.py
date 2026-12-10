"""Gera logs fictícios de atendimento para testar o Pixel Logs.

Uso: python -m pixel_logs.gerador logs.csv 100000
"""

import csv
import random
import sys
from datetime import datetime, timedelta

COLUNAS = ["data_hora", "conversa_id", "pergunta", "faq_id", "resultado"]

# id da pergunta na FAQ -> jeitos diferentes de escrever
PERGUNTAS_DA_FAQ = {
    1: ["Qual é o prazo de entrega?", "qual o prazo de entrega", "QUAL É O PRAZO DE ENTREGA??"],
    2: ["Como acompanho meu pedido?", "como rastrear meu pedido", "Onde está meu pedido?"],
    3: ["Quanto custa o frete?", "quanto e o frete", "Qual o valor do frete?"],
    4: ["Quais formas de pagamento são aceitas?", "aceita pix?", "Quais as formas de pagamento?"],
    5: ["Posso parcelar a compra?", "posso parcelar", "Parcela em quantas vezes?"],
    8: ["Como faço para trocar um produto?", "como trocar um produto", "Quero trocar o produto"],
    9: ["Quero meu dinheiro de volta", "Como peço reembolso?", "como pedir reembolso"],
    11: ["Os produtos têm garantia?", "tem garantia?", "Qual a garantia dos produtos?"],
}

PERGUNTAS_FORA_DA_FAQ = [
    "Vocês vendem geladeira?",
    "vocês entregam no domingo?",
    "Quero falar com o gerente",
    "Meu cupom não funcionou",
    "Vocês têm loja em Ouro Preto?",
]

CHANCE_FORA_DA_FAQ = 0.15
SEGUNDOS_EM_30_DIAS = 30 * 24 * 3600


def gerar_linha(sorteio: random.Random, inicio: datetime) -> list:
    data_hora = inicio + timedelta(seconds=sorteio.randint(0, SEGUNDOS_EM_30_DIAS))
    conversa_id = sorteio.randint(1, 50_000)

    if sorteio.random() < CHANCE_FORA_DA_FAQ:
        pergunta = sorteio.choice(PERGUNTAS_FORA_DA_FAQ)
        faq_id, resultado = "", "transferida"
    else:
        faq_id = sorteio.choice(list(PERGUNTAS_DA_FAQ))
        pergunta = sorteio.choice(PERGUNTAS_DA_FAQ[faq_id])
        resultado = "respondida"

    return [data_hora.isoformat(timespec="seconds"), conversa_id, pergunta, faq_id, resultado]


def gerar_logs(caminho: str, quantidade: int, semente: int = 42) -> None:
    """A mesma semente gera sempre o mesmo arquivo, para os testes serem reproduzíveis."""
    sorteio = random.Random(semente)
    inicio = datetime(2026, 11, 1)

    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS)
        for _ in range(quantidade):
            escritor.writerow(gerar_linha(sorteio, inicio))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python -m pixel_logs.gerador <arquivo.csv> <quantidade>")
    gerar_logs(sys.argv[1], int(sys.argv[2]))
    print(f"Gerado {sys.argv[1]} com {sys.argv[2]} linhas.")