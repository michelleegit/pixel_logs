"""Heap de mínimo: usado na intercalação dos blocos e no top N."""


class HeapMinimo:
    def __init__(self):
        self._itens = []

    def __len__(self):
        return len(self._itens)

    def topo(self):
        return self._itens[0]

    def inserir(self, item):
        self._itens.append(item)
        self._subir(len(self._itens) - 1)

    def remover_minimo(self):
        menor = self._itens[0]
        ultimo = self._itens.pop()
        if self._itens:
            self._itens[0] = ultimo
            self._descer(0)
        return menor

    def _subir(self, i):
        while i > 0:
            pai = (i - 1) // 2
            if self._itens[i] >= self._itens[pai]:
                break
            self._trocar(i, pai)
            i = pai

    def _descer(self, i):
        n = len(self._itens)
        while True:
            menor = i
            for filho in (2 * i + 1, 2 * i + 2):
                if filho < n and self._itens[filho] < self._itens[menor]:
                    menor = filho
            if menor == i:
                break
            self._trocar(i, menor)
            i = menor

    def _trocar(self, a, b):
        self._itens[a], self._itens[b] = self._itens[b], self._itens[a]