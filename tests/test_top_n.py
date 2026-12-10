import random

from pixel_logs.contagem import top_n


def test_exemplo_do_podio():
    contagens = [("prazo", 10), ("pix", 3), ("frete", 7), ("troca", 5), ("garantia", 12), ("cupom", 2)]
    assert top_n(contagens, 3) == [("garantia", 12), ("prazo", 10), ("frete", 7)]


def test_n_maior_que_a_quantidade_de_itens():
    assert top_n([("pix", 3), ("prazo", 10)], 5) == [("prazo", 10), ("pix", 3)]


def test_lista_vazia():
    assert top_n([], 3) == []


def test_n_zero():
    assert top_n([("pix", 3)], 0) == []


def test_igual_a_ordenar_tudo():
    sorteio = random.Random(3)
    contagens = [(f"pergunta {i}", sorteio.randint(0, 10_000)) for i in range(1000)]
    esperado = sorted(contagens, key=lambda item: item[1], reverse=True)[:10]
    obtido = top_n(contagens, 10)
    assert [q for _, q in obtido] == [q for _, q in esperado]