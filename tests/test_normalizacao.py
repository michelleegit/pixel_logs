from pixel_logs.normalizacao import normalizar


def test_tira_acentos_e_maiusculas():
    assert normalizar("Qual É o PRAZO") == "qual e o prazo"


def test_tira_pontuacao():
    assert normalizar("aceita pix?!") == "aceita pix"


def test_junta_espacos_extras():
    assert normalizar("  qual   o  prazo  ") == "qual o prazo"


def test_jeitos_diferentes_de_escrever_viram_o_mesmo_texto():
    assert normalizar("QUAL É O PRAZO DE ENTREGA??") == normalizar("Qual é o prazo de entrega?")


def test_texto_vazio():
    assert normalizar("") == ""
