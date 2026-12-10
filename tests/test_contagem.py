import csv
from collections import Counter

from pixel_logs.contagem import contar_ordenado
from pixel_logs.gerador import COLUNAS, gerar_logs
from pixel_logs.ordenacao_externa import chave, ordenar_arquivo


def escrever_logs(caminho, perguntas_e_resultados):
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS)
        for pergunta, resultado in perguntas_e_resultados:
            escritor.writerow(["2026-11-01T10:00:00", 1, pergunta, "", resultado])


def test_arquivo_pequeno_com_resposta_conhecida(tmp_path):
    caminho = tmp_path / "logs.csv"
    escrever_logs(caminho, [
        ("aceita pix?", "respondida"),
        ("Aceita PIX", "respondida"),
        ("qual o prazo", "respondida"),
        ("qual o prazo", "respondida"),
        ("qual o prazo", "transferida"),
        ("vende geladeira?", "transferida"),
    ])
    assert list(contar_ordenado(caminho)) == [
        ("aceita pix", 2, 0),
        ("qual o prazo", 3, 1),
        ("vende geladeira", 1, 1),
    ]


def test_soma_das_contagens_igual_ao_total_de_registros(tmp_path):
    entrada, ordenado = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 500)
    ordenar_arquivo(entrada, ordenado, max_linhas=50)
    soma = sum(total for _, total, _ in contar_ordenado(ordenado))
    assert soma == 500


def test_igual_a_contar_com_tabela_hash(tmp_path):
    entrada, ordenado = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 500)
    ordenar_arquivo(entrada, ordenado, max_linhas=50)

    with open(entrada, newline="", encoding="utf-8") as arquivo:
        linhas = list(csv.reader(arquivo))[1:]
    esperado = Counter(chave(linha) for linha in linhas)

    obtido = {pergunta: total for pergunta, total, _ in contar_ordenado(ordenado)}
    assert obtido == dict(esperado)


def test_arquivo_vazio(tmp_path):
    caminho = tmp_path / "logs.csv"
    escrever_logs(caminho, [])
    assert list(contar_ordenado(caminho)) == []