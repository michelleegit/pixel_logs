import random

from pixel_logs.heap import HeapMinimo


def test_remove_sempre_o_menor():
    heap = HeapMinimo()
    for numero in [5, 3, 8, 1, 9, 2]:
        heap.inserir(numero)
    assert [heap.remover_minimo() for _ in range(6)] == [1, 2, 3, 5, 8, 9]


def test_topo_nao_remove():
    heap = HeapMinimo()
    heap.inserir(4)
    heap.inserir(2)
    assert heap.topo() == 2
    assert len(heap) == 2


def test_igual_a_ordenar_a_lista():
    sorteio = random.Random(1)
    numeros = [sorteio.randint(0, 100) for _ in range(500)]  # com repetições
    heap = HeapMinimo()
    for numero in numeros:
        heap.inserir(numero)
    assert [heap.remover_minimo() for _ in range(len(numeros))] == sorted(numeros)
