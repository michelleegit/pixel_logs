import csv

from pixel_logs.gerador import COLUNAS, gerar_logs
from pixel_logs.ordenacao_externa import chave, ordenar_arquivo


def ler_linhas(caminho):
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        return list(csv.reader(arquivo))


def test_resultado_igual_a_ordenar_tudo_na_memoria(tmp_path):
    entrada, saida = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 1000)
    ordenar_arquivo(entrada, saida, max_linhas=1000)

    esperado = sorted(ler_linhas(entrada)[1:], key=chave)
    obtido = ler_linhas(saida)[1:]
    assert [chave(l) for l in obtido] == [chave(l) for l in esperado]


def test_memoria_pequena_forca_varios_blocos(tmp_path):
    entrada, saida = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 100)
    blocos = ordenar_arquivo(entrada, saida, max_linhas=7)
    assert blocos == 15

    chaves = [chave(l) for l in ler_linhas(saida)[1:]]
    assert chaves == sorted(chaves)


def test_nenhuma_linha_se_perde(tmp_path):
    entrada, saida = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 300)
    ordenar_arquivo(entrada, saida, max_linhas=10)

    linhas_entrada = ler_linhas(entrada)
    linhas_saida = ler_linhas(saida)
    assert linhas_saida[0] == COLUNAS
    assert sorted(linhas_saida[1:]) == sorted(linhas_entrada[1:])


def test_arquivo_so_com_cabecalho(tmp_path):
    entrada, saida = tmp_path / "logs.csv", tmp_path / "ordenado.csv"
    gerar_logs(entrada, 0)
    blocos = ordenar_arquivo(entrada, saida, max_linhas=10)
    assert blocos == 0
    assert ler_linhas(saida) == [COLUNAS]