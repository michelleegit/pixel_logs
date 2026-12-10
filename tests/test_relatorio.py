import csv

from pixel_logs.gerador import COLUNAS, gerar_logs
from pixel_logs.relatorio import formatar, gerar_relatorio


def escrever_logs(caminho, perguntas_e_resultados):
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS)
        for pergunta, resultado in perguntas_e_resultados:
            escritor.writerow(["2026-11-01T10:00:00", 1, pergunta, "", resultado])


def test_relatorio_com_resposta_conhecida(tmp_path):
    caminho = tmp_path / "logs.csv"
    escrever_logs(caminho, [
        ("qual o prazo", "respondida"),
        ("Qual o prazo?", "respondida"),
        ("qual o prazo", "respondida"),
        ("aceita pix", "respondida"),
        ("vende geladeira?", "transferida"),
        ("vende geladeira", "transferida"),
        ("tem loja?", "transferida"),
    ])
    relatorio = gerar_relatorio(caminho, n=2, max_linhas=3)

    assert relatorio["total_mensagens"] == 7
    assert relatorio["total_transferidas"] == 3
    assert relatorio["taxa_transferencia"] == 3 / 7
    assert relatorio["mais_frequentes"] == [("qual o prazo", 3), ("vende geladeira", 2)]
    assert relatorio["mais_transferidas"] == [("vende geladeira", 2), ("tem loja", 1)]


def test_total_de_mensagens_bate_com_o_arquivo(tmp_path):
    caminho = tmp_path / "logs.csv"
    gerar_logs(caminho, 2000)
    relatorio = gerar_relatorio(caminho, max_linhas=150)
    assert relatorio["total_mensagens"] == 2000
    assert 0.10 < relatorio["taxa_transferencia"] < 0.20


def test_arquivo_vazio(tmp_path):
    caminho = tmp_path / "logs.csv"
    escrever_logs(caminho, [])
    relatorio = gerar_relatorio(caminho)
    assert relatorio["total_mensagens"] == 0
    assert relatorio["taxa_transferencia"] == 0.0
    assert relatorio["mais_frequentes"] == []


def test_formatar_mostra_os_indicadores(tmp_path):
    caminho = tmp_path / "logs.csv"
    escrever_logs(caminho, [("vende geladeira", "transferida"), ("qual o prazo", "respondida")])
    texto = formatar(gerar_relatorio(caminho))
    assert "Mensagens analisadas: 2" in texto
    assert "50.0%" in texto
    assert "vende geladeira" in texto