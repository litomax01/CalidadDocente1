from busqueda import busqueda_lineal, busqueda_binaria_iterativa


def test_busqueda_lineal_elemento_existente():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_lineal(datos, 30) == 2


def test_busqueda_lineal_elemento_inexistente():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_lineal(datos, 99) == -1


def test_busqueda_lineal_primer_elemento():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_lineal(datos, 10) == 0


def test_busqueda_lineal_ultimo_elemento():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_lineal(datos, 50) == 4


def test_busqueda_binaria_iterativa_elemento_existente():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_binaria_iterativa(datos, 40) == 3


def test_busqueda_binaria_iterativa_elemento_inexistente():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_binaria_iterativa(datos, 99) == -1


def test_busqueda_binaria_iterativa_primer_elemento():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_binaria_iterativa(datos, 10) == 0


def test_busqueda_binaria_iterativa_ultimo_elemento():
    datos = [10, 20, 30, 40, 50]
    assert busqueda_binaria_iterativa(datos, 50) == 4