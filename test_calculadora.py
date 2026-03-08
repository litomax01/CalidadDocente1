import pytest
from calculadora import sumar, restar, multiplicar, dividir


@pytest.mark.parametrize(
    "a,b,esperado",
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
    ]
)
def test_sumar(a, b, esperado):
    assert sumar(a, b) == esperado


@pytest.mark.parametrize(
    "a,b,esperado",
    [
        (5, 3, 2),
        (1, 1, 0),
        (0, 4, -4),
    ]
)
def test_restar(a, b, esperado):
    assert restar(a, b) == esperado


@pytest.mark.parametrize(
    "a,b,esperado",
    [
        (2, 3, 6),
        (-1, 4, -4),
        (0, 5, 0),
    ]
)
def test_multiplicar(a, b, esperado):
    assert multiplicar(a, b) == esperado


@pytest.mark.parametrize(
    "a,b,esperado",
    [
        (6, 3, 2),
        (10, 2, 5),
        (9, 3, 3),
    ]
)
def test_dividir(a, b, esperado):
    assert dividir(a, b) == esperado


def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        dividir(5, 0)