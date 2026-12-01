import pytest


def calcular_porcentaje(total, parte):
    if total == 0:
        raise ValueError("total must be nonzero")
    return (parte / total) * 100

def test_calcular_porcentaje():
    assert calcular_porcentaje(100, 50) == 50
    assert calcular_porcentaje(200, 25) == 12.5


def test_zero_part():
    assert calcular_porcentaje(100, 0) == 0


def test_zero_total():
    with pytest.raises(ValueError, match="total must be nonzero"):
        calcular_porcentaje(0, 10)
