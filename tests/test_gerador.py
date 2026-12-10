import csv

from pixel_logs.gerador import COLUNAS, gerar_logs


def ler_linhas(caminho):
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        return list(csv.reader(arquivo))


def test_gera_cabecalho_e_quantidade_certa(tmp_path):
    caminho = tmp_path / "logs.csv"
    gerar_logs(caminho, 100)
    linhas = ler_linhas(caminho)
    assert linhas[0] == COLUNAS
    assert len(linhas) == 101  # cabeçalho + 100 mensagens


def test_mesma_semente_gera_o_mesmo_arquivo(tmp_path):
    gerar_logs(tmp_path / "a.csv", 50, semente=7)
    gerar_logs(tmp_path / "b.csv", 50, semente=7)
    assert ler_linhas(tmp_path / "a.csv") == ler_linhas(tmp_path / "b.csv")


def test_pergunta_fora_da_faq_e_transferida(tmp_path):
    caminho = tmp_path / "logs.csv"
    gerar_logs(caminho, 500)
    for data_hora, conversa_id, pergunta, faq_id, resultado in ler_linhas(caminho)[1:]:
        if faq_id == "":
            assert resultado == "transferida"
        else:
            assert resultado == "respondida"
