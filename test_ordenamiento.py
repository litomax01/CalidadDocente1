from ordenamiento import ordenamiento_burbuja, ordenamiento_insercion, ordenamiento_seleccion


def test_ordenamiento_burbuja():
    datos = [5, 2, 9, 1, 3]
    assert ordenamiento_burbuja(datos) == [1, 2, 3, 5, 9]


def test_ordenamiento_insercion():
    datos = [5, 2, 9, 1, 3]
    assert ordenamiento_insercion(datos) == [1, 2, 3, 5, 9]


def test_ordenamiento_seleccion():
    datos = [5, 2, 9, 1, 3]
    assert ordenamiento_seleccion(datos) == [1, 2, 3, 5, 9]


def test_ordenamiento_lista_vacia():
    datos = []
    assert ordenamiento_burbuja(datos) == []


def test_ordenamiento_un_elemento():
    datos = [7]
    assert ordenamiento_insercion(datos) == [7]


def test_ordenamiento_ya_ordenado():
    datos = [1, 2, 3, 4]
    assert ordenamiento_seleccion(datos) == [1, 2, 3, 4]